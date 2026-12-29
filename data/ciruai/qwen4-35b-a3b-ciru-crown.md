# ciruai/Qwen4-35B-A3B-Ciru-CROWN

## Resumen

Ciru CROWN (`Sovereign-78`) es una cuantización de precisión mixta, de clase Q8, del modelo multimodal Qwen4-35B-A3B, publicada por Ciru Labs (usuario `ciruai` en Hugging Face) el 11 de diciembre de 2026. El modelo base es `Qwen/Qwen4-35B-A3B`, una arquitectura MoE de unos 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token (A3B), que el autor redistribuye en formato GGUF para su ejecución en memoria unificada.

El objetivo no es otro que reducir el peso de los pesos sin degradar la fidelidad respecto a BF16: frente a una cuantización uniforme `Q8_0` RTN, Ciru CROWN combina una espina densa/atención/hiperconexión en `Q8_0` con un bloque MoE gate+up en `G7U_Fscale` de 7,25 bits y una cabeza LM en `G6U_Fscale` de 6,25 bits. El resultado son 31,55 GiB de pesos principales, 6,15 GiB menos que Unsloth `UD-Q8_K_XL` (37,7 GiB) y 3,85 GiB menos que `CiruHaloUltra` (35,4 GiB).

La relevancia actual del modelo es doble: por un lado, demuestra que se puede mantener fidelidad cercana a BF16 en un GGUF que cabe en una máquina con memoria unificada de 128 GB; por otro, está optimizado específicamente para AMD Strix Halo (`gfx1151`) sobre el runtime HRX / Loom 0.3.0, con tasas de prefill de 3.474 tok/s a 16K y decodificación de 114,5–151,7 tok/s en flujo único. El pipeline declarado es `image-text-to-text`, por lo que conserva capacidad de visión del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B); cuantización GGUF con espina dense/attention/hyperconnection en `Q8_0`, MoE gate+up en `G7U_Fscale` (7,25 bits) y LM head en `G6U_Fscale` (6,25 bits) |
| Parametros totales | 35.000 millones (según nomenclatura del base); los metadatos del Hub reportan 395.158.784 parámetros en los pesos indexados del repo GGUF |
| Parametros activos | Aproximadamente 3.000 millones (A3B en el nombre del modelo base) |
| Longitud de contexto | Hasta 32K verificados en la model card (prefill de 31.996 tokens con 100 % de acierto en needle); contexto máximo del modelo base no disponible |
| Tipos de cuantizacion | `Q8_0` (espina y MoE down), `G7U_Fscale` 7,25 bits (MoE gate+up), `G6U_Fscale` 6,25 bits (LM head), `Q4_K` Hybrid para el drafter DFlash2 (`B=8 -> B=16`) |
| Idiomas soportados | No disponible (la model card no enumera idiomas; el modelo base Qwen suele ser multilingüe, pero no se confirma aquí) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF; el repo ocupa 57,9 GB e incluye checksums SHA-256 |

## Arquitectura y entrenamiento

Ciru CROWN no se entrena desde cero: es una cuantización post-entrenamiento del modelo base `Qwen/Qwen4-35B-A3B`. El proceso aplica RTN uniforme solo a la espina densa, atención e hiperconexiones (`Q8_0`), y usa optimización más fina en los bloques MoE: `G7U_Fscale` con Col-GPTQ por cono enrutado de 80K por experto y descenso de coordenadas con Hessiana para gate+up, junto con MoE down en `Q8_0` con precisión efectiva de 16K. La cabeza LM se cuantiza a 6,25 bits (`G6U_Fscale`), lo que reduce el tráfico de memoria a `-142 MB/tok` frente a `Q8_0` completo.

Entre las innovaciones técnicas destacadas en la model card figuran una kernel de prefill QSA `B_q = 4` de unión completa y máscara exacta que elimina el límite de truncación de 640 bloques que lastraba las builds previas de Loom a partir de 2.048 tokens, y un drafter DFlash2 híbrido `B=8 -> B=16` con exactitud bit a bit (0 ULP). Además, la decodificación usa MTP (multi-token prediction) con decodificación especulativa DFlash2. No se detallan en la ficha los datos de entrenamiento del modelo base (tokens, composición del dataset ni si hubo RLHF/DPO).

## Capacidades

- Generación de texto y visión (pipeline `image-text-to-text`, conserva la torre multimodal del base).
- Razonamiento, matemáticas, SQL, JSON y sistemas, verificados por el conjunto Holdout-384 con 96,61 % de Top-1 (371/384).
- Generación y edición de código, con HumanEval 3-pass de 154,67/164 (94,31 %) y 0 de 492 fences incompletos.
- Tool calling y uso de herramientas estrictas: el autor publica un recibo de "strict tools & composable context".
- Trabajo agéntico de múltiples pasos, con un recibo específico de cualificación agéntica.
- Contexto largo verificado hasta 32K, con 100 % de recuperación exacta de passkey (needle) al 50 % de profundidad.
- Multilingüe según el modelo base, aunque la model card no especifica los idiomas soportados.
- Prefill rápido: 3.359 tok/s a 4K, 3.474 tok/s a 16K y 3.393 tok/s a 32K sin caché.
- Decodificación especulativa 0 ULP con DFlash2 a 114,5–151,7 tok/s en flujo único.

## Casos de uso

- Asistente de código en producción: con 94,31 % en HumanEval y 0 de 492 fences incompletos, puede integrarse en pipelines de CI/CD para generación y revisión de parches sin romper el formato de los bloques de código.
- Atención al cliente con documentos largos: la ventana verificada de 32K y el acierto del 100 % en recuperación de needle permiten mantener conversaciones multiturno con contratos o manuales extensos y un TTFT de 9,43 s a 32K.
- Agentes de automatización con herramientas: el soporte de tool calling estricto y el recibo agéntico publicado lo hacen apto para orquestar llamadas encadenadas a APIs con contexto componible.
- Análisis multimodal de capturas y diagramas: al conservar el pipeline `image-text-to-text` del base, sirve para extraer texto y estructura de imágenes en flujos de documentación.
- Generación de SQL y consultas de sistemas: el Holdout-384, que cubre SQL, sistemas y JSON, arroja 96,61 % de Top-1, apto para copilotos de bases de datos.
- Despliegue local soberano en hardware AMD: con 31,55 GiB de pesos y 128 GB de memoria unificada en Ryzen AI Max+ 395, cabe una instancia completa sin GPU dedicada, con caché de prefijo en NVMe verificada por el autor.
- Servicio con contexto muy largo y presión de memoria: la variante de prefill en trozos de 8.192 tokens libera unos 11 GB de memoria de trabajo a costa de un 3 % de velocidad de prefill, útil para servidores multi-stream.

## Benchmarks y rendimiento

Fidelidad frente a BF16 (WikiText-2 4K con 4.094 posiciones y Holdout-384 con 384 posiciones):

| Build | Pesos principales | Wiki-4K KLD ↓ | Wiki-4K Top-1 ↑ | Holdout-384 KLD ↓ | Holdout-384 Top-1 ↑ | HumanEval 3-Pass |
|---|---:|---:|---:|---:|---:|---:|
| Unsloth `UD-Q8_K_XL` | 37,7 GiB | 0,0142 | 94,72 % | 0,0157 | 96,09 % (369/384) | — |
| Ciru CROWN (esta release) | 31,55 GiB | 0,0168 (completo) / 0,0155 (prefill 2K-4K) | 94,24 % (completo) / 94,12 % (prefill) | 0,0182 | 96,61 % (371/384) | 154,67/164 (94,31 %, 0/492 fences) |
| `CiruHaloUltra` (`Q8_0` RTN) | 35,4 GiB | 0,0171 | 94,36 % | 0,0182 | 95,83 % (368/384) | — |
| AtomicChat `Q8_0` | 35,0 GiB | 0,0262 | 91,70 % | 0,0197 | 96,09 % (369/384) | — |
| Unsloth `UD-Q4_K_XL` | 23,0 GiB | 0,0321 | 91,96 % | 0,0331 | 95,05 % (365/384) | — |
| `Ciru MASTERCLASS v6.0` (`G4`) | 17,59 GiB | 0,0759 | 87,32 % | 0,0484 | 93,49 % (359/384) | 154,33/164 (94,11 %, 0/492 fences) |

Prefill sin caché en AMD Strix Halo (Loom 0.3.0, `cached_tokens = 0`):

| Contexto | Tokens de prompt | TTFT | Velocidad de prefill | Notas |
|---|---:|---:|---:|---|
| 4K | 4.094 | 1,22 s (1,21 s en caliente) | 3.359 tok/s (3.381 en caliente) | Prefill QSA con máscara exacta |
| 16K | 16.387 | 4,72 s (4,70 s mejor) | 3.474 tok/s (3.484 mejor) | Media de dos ejecuciones sin caché |
| 32K Needle | 31.996 | 9,43 s | 3.393 tok/s | 100 % de acierto exacto de passkey al 50 % de profundidad (90,5 tok/s en TG) |

## Requisitos de hardware

- Memoria para pesos: 31,55 GiB de pesos principales; el repo GGUF completo ocupa 57,9 GB en disco.
- Hardware objetivo declarado: AMD Ryzen AI Max+ 395 con Radeon 8060S y 128 GB de LPDDR5X en memoria unificada (`gfx1151`), ejecutando HRX / Loom 0.3.0 con `--pool_backing=elastic`.
- Memoria de trabajo adicional: la opción de prefill en trozos de 8.192 tokens libera unos 11 GB respecto a la lectura completa de un prompt largo.
- GPU NVIDIA: no se han publicado resultados en la información disponible; por tamaño, una GPU con 40–48 GB o más de VRAM sería necesaria para los pesos completos, pero no hay mediciones.
- GPU de consumo: no cabe completa en ninguna GPU de consumo actual por el tamaño de los pesos (31,55 GiB); sí es viable en placas con memoria unificada como la Strix Halo citada.
- Opciones de despliegue: el formato GGUF es compatible con llama.cpp y Ollama; el autor ha medido exclusivamente sobre Loom 0.3.0. vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput medidos: TTFT de 1,22 s a 4K, 4,72 s a 16K y 9,43 s a 32K; prefill de 3.359–3.474 tok/s; decodificación de 114,5–151,7 tok/s en flujo único con DFlash2; 90,5 tok/s en TG durante la prueba needle de 32K; 380,4 tok/s agregados en el barrido HumanEval de 492 tareas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ciru CROWN (esta release) | 35B totales / ~3B activos | 32K verificados | KLD Wiki-4K 0,0168; HumanEval 154,67/164; 3.474 tok/s prefill 16K | Apache-2.0 | GGUF en Hugging Face |
| Unsloth `UD-Q8_K_XL` | Mismo base (35B A3B) | No disponible | KLD Wiki-4K 0,0142; 37,7 GiB | Apache-2.0 (heredada del base) | GGUF en Hugging Face |
| `CiruHaloUltra` (`Q8_0` RTN) | Mismo base (35B A3B) | No disponible | KLD Wiki-4K 0,0171; 35,4 GiB | Apache-2.0 | GGUF en Hugging Face |
| `Ciru MASTERCLASS v6.0` (`G4`) | Mismo base (35B A3B) | No disponible | KLD Wiki-4K 0,0759; HumanEval 154,33/164; 17,59 GiB | Apache-2.0 | GGUF en Hugging Face |

## Limitaciones y advertencias

- La cuantización corta la cabeza LM a 6,25 bits y el MoE gate+up a 7,25 bits; el KLD Wiki-4K empeora ligeramente respecto a Unsloth `UD-Q8_K_XL` (0,0168 frente a 0,0142).
- Todos los datos de rendimiento se han medido en un único hardware (AMD Strix Halo, `gfx1151`) con Loom 0.3.0; no hay evidencia publicada de rendimiento en CUDA ni en otras GPU.
- El modelo depende de kernels específicos del runtime Loom (`@qsa_wp_softmax_blk4_f16`, DFlash2); fuera de ese entorno, las optimizaciones de prefill y decodificación especulativa pueden no estar disponibles.
- La model card no especifica los idiomas soportados, por lo que no se puede garantizar calidad multilingüe sin evaluación propia.
- Los benchmarks se limitan a un subconjunto evaluado por el propio autor (WikiText-2 4K, Holdout-384, HumanEval 3-pass); no hay resultados publicados de MMLU, GSM8K u otros estándares en la información disponible.
- Los datos de entrenamiento del modelo base no se detallan, por lo que no se pueden evaluar sesgos heredados del dataset de origen.
- Aunque la licencia es Apache-2.0, conviene revisar el archivo `NOTICE.md` del repositorio por si incluye créditos o atribuciones adicionales del modelo base.
- Riesgo de alucinación inherente al modelo base: no se han publicado evaluaciones específicas de veracidad ni de tasa de alucinación.

## Enlaces

- Repositorio del modelo: https://huggingface.co/ciruai/Qwen4-35B-A3B-Ciru-CROWN
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermano de 4 bits: https://huggingface.co/ciruai/Qwen4-35B-A3B-Ciru-MASTERCLASS
- Recibo de cualificación Sozo: `benchmarks/sovereign78-sozo-qualification.json` (en el repositorio)
- Recibo agéntico e italiano: `benchmarks/subproject1-crown-sozo-qualification.json`
- Recibo de caché de prefijo NVMe: `benchmarks/subproject2-nvme-prefix-cache-sozo-qualification.json`
- Recibo de herramientas estrictas y contexto componible: `benchmarks/subproject3-strict-tools-composable-context-sozo-qualification.json`
- Checksums SHA-256: `SHA256SUMS` (en el repositorio)
- Créditos y licencias: `NOTICE.md` (en el repositorio)
- Paper: no disponible
- Blog: no disponible
- Demo: no disponible
