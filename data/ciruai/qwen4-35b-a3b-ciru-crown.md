# ciruai/Qwen4-35B-A3B-Ciru-CROWN

## Resumen

Qwen4-35B-A3B-Ciru-CROWN es una cuantizacion de alta fidelidad (clase Q8) del modelo multimodal Qwen4-35B-A3B, publicada por Ciru Labs bajo el identificador `ciruai/Qwen4-35B-A3B-Ciru-CROWN`. El modelo base es una arquitectura Mixture-of-Experts (MoE) de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, y el pipeline declarado es `image-text-to-text`, lo que indica soporte de entrada de imagen y texto.

La aportacion principal de esta version es la cuantizacion selectiva: en lugar de un `Q8_0` uniforme, combina una espina densa/atencion en `Q8_0`, las puertas y proyecciones `up` de los expertos MoE en un formato propio de 7,25 bits (`G7U_Fscale`) y la LM head en 6,25 bits (`G6U_Fscale`), reduciendo el peso central a 31,55 GiB frente a los 37,7 GiB de Unsloth `UD-Q8_K_XL`. Ademas incorpora un kernel de prefill QSA con mascara exacta y sin truncacion, y un drafter DFlash2 hibrido `Q4_K` con decodificacion especulativa bit-exacta.

El modelo esta optimizado para AMD Strix Halo (`gfx1151`, 128 GB de memoria unificada) sobre el runtime HRX / Loom 0.3.0, con resultados declarados de 3.474 tok/s de prefill a 16K y 114,5-151,7 tok/s de decodificacion en un solo flujo. Se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, con atencion QSA y conexiones hiperconectadas segun la model card |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B); 395.158.784 parametros en los tensores publicados en el repo |
| Parametros activos | ~3B (denominacion A3B del modelo base) |
| Longitud de contexto | No disponible de forma explicita; se reportan pruebas de prefill y recuperacion de aguja hasta 32K tokens |
| Tipos de cuantizacion | GGUF; mezcla de `Q8_0`, `G7U_Fscale` (7,25 bits), `G6U_Fscale` (6,25 bits) y `Q4_K` (drafter DFlash2) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 57,9 GB; pesos centrales de 31,55 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. La model card de la cuantizacion menciona una espina de atencion y capas densas con conexiones hiperconectadas, atencion QSA (Qwen Sparse Attention) y un cabezal de decodificacion especulativa MTP/DFlash2. No se dispone de informacion sobre la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron fases de RLHF o DPO en el modelo base.

La innovacion tecnica de esta ficha reside en el proceso de cuantizacion y en los kernels asociados. Los expertos MoE se cuantizan con un esquema de 7,25 bits por experto (`G7U_Fscale`, formato Wave32-SoA) que combina GPTQ por columnas con un cono de enrutamiento de 80K y descenso de coordenadas con Hessian; las proyecciones `down` de los expertos se mantienen en `Q8_0` puro a 16K. La LM head usa 6,25 bits (`G6U_Fscale`), lo que reduce el trafico de memoria en 142 MB por token respecto a `Q8_0`. Ademas, se sustituye el limite de truncacion de 640 bloques del kernel QSA original por un kernel de union completa con mascara exacta (`B_q = 4`), eliminando la degradacion de KLD en prompts largos sin penalizacion de velocidad. El drafter DFlash2 hibrido `Q4_K` opera con precision bit-exacta entre lotes de 8 y 16.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline `image-text-to-text` indica entrada conjunta de imagen y texto.
- Generacion de codigo: la model card reporta 154,67/164 (94,31%) en HumanEval con 0/492 vallas de codigo incompletas en una evaluacion de 3 pasadas.
- Razonamiento matematico y tareas de tipo JSON, SQL, sistemas y prosa: evaluado en el conjunto Holdout-384.
- Soporte de tool calling y function calling: la model card referencia un recibo de "strict tools & composable context".
- Capacidades agenticas y de razonamiento multi-paso: se menciona un recibo de cualificacion "Agentic & Italian".
- Recuperacion de aguja en contexto largo: 100% de acierto exacto en recuperacion de passkey a 32K tokens con profundidad del 50%.
- Decodificacion especulativa integrada mediante DFlash2 y MTP.
- Capacidades multilingues: no disponibles de forma explicita; la model card menciona un recibo de evaluacion en italiano.

## Casos de uso

- Asistente de codigo en produccion: el modelo mantiene una fidelidad de cuantizacion proxima a BF16 (KLD 0,0168 en WikiText-2 4K) y genera codigo sin vallas incompletas en HumanEval, por lo que es adecuado para autocompletado y generacion de funciones en pipelines de CI/CD con validacion posterior.
- Atencion al cliente multimodal: al aceptar imagen y texto, puede procesar capturas de pantalla, documentos escaneados o fotos de producto junto con la consulta del usuario en conversaciones multi-turno.
- Agentes con uso de herramientas: el soporte de tool calling y de contexto composable permite integrarlo en orquestadores que encadenan llamadas a APIs, busquedas y ejecucion de codigo.
- Analisis de documentos largos en local: con prefill de 3.474 tok/s a 16K y recuperacion exacta de aguja a 32K, es viable procesar contratos, informes o expedientes completos en una maquina de escritorio con memoria unificada.
- Despliegue soberano en hardware AMD Strix Halo: al estar optimizado para `gfx1151` con 128 GB de memoria unificada, encaja en estaciones de trabajo sin GPU discreta para inferencia privada de un modelo de 35B.
- Generacion aumentada por recuperacion (RAG) con cache de prefijo en NVMe: la model card incluye un recibo de cache de prefijo en NVMe, lo que permite reutilizar prefijos largos entre consultas y reducir el TTFT en cargas repetitivas.
- Evaluacion de calidad de cuantizacion: util como referencia para investigadores que comparan esquemas de cuantizacion mixta frente a `Q8_0` uniforme o `Q4_K_XL` en terminos de KLD y Top-1.

## Benchmarks y rendimiento

Fidelidad frente a BF16 (WikiText-2 4K y Holdout-384):

| Build | Pesos principales | Wiki-4K KLD | Wiki-4K Top-1 | Holdout-384 KLD | Holdout-384 Top-1 | HumanEval 3-Pass |
|---|---:|---:|---:|---:|---:|---:|
| Unsloth `UD-Q8_K_XL` | 37,7 GiB | 0,0142 | 94,72% | 0,0157 | 96,09% (369/384) | no disponible |
| Ciru CROWN (esta ficha) | 31,55 GiB | 0,0168 (full) / 0,0155 (prefill) | 94,24% / 94,12% | 0,0182 | 96,61% (371/384) | 154,67/164 (94,31%, 0/492) |
| `CiruHaloUltra` (`Q8_0` RTN) | 35,4 GiB | 0,0171 | 94,36% | 0,0182 | 95,83% (368/384) | no disponible |
| AtomicChat `Q8_0` | 35,0 GiB | 0,0262 | 91,70% | 0,0197 | 96,09% (369/384) | no disponible |
| Unsloth `UD-Q4_K_XL` | 23,0 GiB | 0,0321 | 91,96% | 0,0331 | 95,05% (365/384) | no disponible |
| `Ciru MASTERCLASS v6.0` (`G4`) | 17,59 GiB | 0,0759 | 87,32% | 0,0484 | 93,49% (359/384) | 154,33/164 (94,11%, 0/492) |

Prefill sin cache en AMD Strix Halo (`gfx1151`, 128 GB unificados, Loom 0.3.0):

| Longitud de contexto | Tokens de prompt | TTFT | Velocidad de prefill | Notas |
|---|---:|---:|---:|---|
| 4K | 4.094 | 1,22 s (1,21 s en caliente) | 3.359 tok/s (3.381 en caliente) | Prefill QSA con mascara exacta |
| 16K | 16.387 | 4,72 s (4,70 s mejor) | 3.474 tok/s (3.484 mejor) | Media de 2 ejecuciones sin cache |
| 32K Needle | 31.996 | 9,43 s | 3.393 tok/s | 100% de recuperacion exacta de passkey al 50% de profundidad (90,5 tok/s de generacion) |

Verificacion de KLD en prefill largo (WikiText-2, 255 posiciones x 2 fragmentos = 510 posiciones):

| Corte de prefill | KLD medio | Top-1 | PPL (referencia BF16) |
|---|---:|---:|---:|
| Corte 2048 | 0,0209 | 93,33% (476/510) | 9,31 (BF16 9,04) |
| Corte 3072 | 0,0142 | 94,12% (480/510) | 6,11 (BF16 6,05) |
| Corte 3840 | 0,0113 | 94,90% | 8,66 (BF16 8,65) |
| Pool de 6 cortes (1.530 posiciones, 2K-4K) | 0,0155 (mediana 0,0066, p95 0,0598) | 94,12% (1.440/1.530) | 7,90 (BF16 7,79) |

Otros datos reportados: 114,5-151,7 tok/s de decodificacion en un solo flujo con DFlash2 0-ULP; 380,4 tok/s agregados en la evaluacion HumanEvalSweep.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos centrales ocupan 31,55 GiB; el repo completo pesa 57,9 GB. En Strix Halo se ejecuta sobre 128 GB de memoria unificada con `--pool_backing=elastic`.
- GPU recomendadas: el objetivo declarado es AMD Strix Halo (`gfx1151`, Ryzen AI Max+ 395 / Radeon 8060S). No se proporcionan datos de rendimiento para A100, H100 ni RTX 4090.
- Encaje en GPU de consumo: no disponible de forma explicita; 31,55 GiB de pesos no caben en una GPU de consumo de 24 GB sin descarga a memoria del sistema.
- Opciones de despliegue: runtime HRX / Loom 0.3.0 (perfil `vision-dflash-1m-c8` y variante `vision-dflash-1m-c8-prefill8k`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: prefill de 3.359-3.474 tok/s (4K-16K), TTFT de 1,22 s a 4K y 4,72 s a 16K, decodificacion de 114,5-151,7 tok/s en un flujo. La variante de prefill en bloques de 8.192 tokens libera unos 11 GB de memoria de trabajo y reduce a la mitad la pausa de otros flujos durante un prefill de 100K tokens (2,8 s frente a 5,4 s), con una perdida de aproximadamente el 3% de velocidad de prefill masivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ciru CROWN (esta ficha) | 35B MoE (~3B activos) | hasta 32K probados | KLD 0,0168 en Wiki-4K; HumanEval 94,31% | Apache 2.0 | GGUF en Hugging Face, optimizado para Strix Halo |
| Unsloth `UD-Q8_K_XL` (Qwen4-35B-A3B) | 35B MoE (~3B activos) | no disponible | KLD 0,0142 en Wiki-4K; 37,7 GiB | Apache 2.0 (heredada del base) | GGUF en Hugging Face |
| `CiruHaloUltra` (`Q8_0` RTN) | 35B MoE (~3B activos) | no disponible | KLD 0,0171 en Wiki-4K; 35,4 GiB | Apache 2.0 | GGUF en Hugging Face |
| Ciru MASTERCLASS v6.0 (`G4`) | 35B MoE (~3B activos) | no disponible | KLD 0,0759 en Wiki-4K; HumanEval 94,11%; 17,59 GiB | Apache 2.0 | GGUF en Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser una cuantizacion del modelo base, hereda los sesgos de Qwen4-35B-A3B.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion; la cuantizacion introduce una deriva adicional medible (KLD 0,0168 frente a BF16 en WikiText-2 4K).
- Limitaciones de contexto o idioma: la longitud maxima de contexto no se declara de forma explicita; las pruebas llegan a 32K. No hay lista de idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y el archivo NOTICE.md del repositorio.
- Caveats para produccion: el rendimiento reportado se ha medido exclusivamente en AMD Strix Halo con el runtime HRX / Loom 0.3.0; no hay datos de latencia ni de compatibilidad con otros backends. Los formatos de cuantizacion `G7U_Fscale` y `G6U_Fscale` son propios y pueden no ser interpretables por herramientas GGUF estandar. El repo completo ocupa 57,9 GB, muy por encima de los 31,55 GiB de pesos centrales, por lo que hay que planificar el almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ciruai/Qwen4-35B-A3B-Ciru-CROWN
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermano de 4 bits (Ciru MASTERCLASS v6.0): https://huggingface.co/ciruai/Qwen4-35B-A3B-Ciru-MASTERCLASS
- Recibo de cualificacion Sozo: benchmarks/sovereign78-sozo-qualification.json (en el repositorio del modelo)
- Recibo agentico e italiano: benchmarks/subproject1-crown-sozo-qualification.json (en el repositorio del modelo)
- Recibo de cache de prefijo en NVMe: benchmarks/subproject2-nvme-prefix-cache-sozo-qualification.json (en el repositorio del modelo)
- Recibo de herramientas estrictas y contexto composable: benchmarks/subproject3-strict-tools-composable-context-sozo-qualification.json (en el repositorio del modelo)
- Sumas de verificacion SHA-256: SHA256SUMS (en el repositorio del modelo)
- Creditos y licencias: NOTICE.md (en el repositorio del modelo)
