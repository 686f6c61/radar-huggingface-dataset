# JordiMurgo/Qwen4-35B-A3B-Ciru-Cyber

## Resumen

Qwen4-35B-A3B-Ciru-Cyber es un paquete de inferencia en formato HRX Loom de 42,9 GB publicado por el usuario JordiMurgo, orientado a ejecutar el modelo Qwen4-35B-A3B (arquitectura MoE, ~35B parámetros totales con ~3B activos) en hardware AMD Strix Halo con GPU integrada Radeon 8060S (gfx1151) y memoria unificada. El paquete combina los pesos "Cyber" de sergiogmn, obtenidos mediante una edición direccional de rango 2 sobre 84 de los 1.466 tensores del modelo base en las capas 8 a 35, con los programas, tokenizador, drafters DFlash2 y MTP, y proyector de visión de Ciru MASTERCLASS.

La relevancia del paquete es doble: por un lado, demuestra un flujo de cuantización híbrida (Wave32 G4 + Q8_0 + F32/BF16/F16) con métricas de fidelidad publicadas frente al GGUF Q8_0 de origen; por otro, incluye mediciones reproducibles de rendimiento en un Ryzen AI Max+ 395 con 128 GB de memoria unificada, alcanzando una mediana de 115,51 tok/s en decodificación y entre 3.197 y 3.910 tok/s estimados en barridos de prompt de hasta 131.071 tokens. El modelo está etiquetado como "abliterated" y orientado a ciberseguridad y red-teaming, lo que condiciona su uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con tabla de embeddings por capa (PLE) separada |
| Parametros totales | ~35B (395.158.784 parametros de pesos completos según metadatos del Hub) |
| Parametros activos | ~3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens configurados en el preset especulativo `vision-dflash-1m-c8` (no verificado en el barrido) |
| Tipos de cuantizacion | Mezcla Wave32 G4 (201 tensores), Q8_0 (333 tensores), F32 (324), BF16 (22), F16 (1); tabla PLE en Q8_0 |
| Idiomas soportados | Inglés (en), español (es), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | HRX Loom (paquete de 42,9 GB); el modelo base de origen está en GGUF Q8_0 de dos shards |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen4-35B-A3B; derivado de sergiogmn/Qwen4-35B-A3B-Cyber y ciruai/Qwen4-35B-A3B-Ciru-MASTERCLASS |
| Descargas | 3.016 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de mezcla de expertos con aproximadamente 35B parámetros totales y ~3B activos por token. El paquete Ciru-Cyber no entrena desde cero: parte de los pesos Cyber publicados por sergiogmn, que aplicó una edición direccional de rango 2 sobre 84 de los 1.466 tensores del modelo base en las capas 8 a 35, y los convierte desde el GGUF Q8_0 de dos shards sin entrenamiento adicional. La conversión copió byte a byte 344 tensores del núcleo y la tabla PLE separada.

La cuantización es híbrida: de los 881 tensores del núcleo, 201 usan Wave32 G4 (81 densos y 120 de expertos enrutados con muestreo de expertos), 333 usan Q8_0 y el resto se mantiene en F32 (324), BF16 (22) o F16 (1). El registro de conversión reporta un error de Frobenius relativo mediano de 0,08219748 y una correlación de Pearson mediana de 0,9966 frente al Q8_0 de origen en las 201 entradas G4, aunque el propio autor advierte que son medianas por entrada y no miden calidad de salida ni comparan con BF16. El paquete incorpora además drafters DFlash2 y MTP para decodificación especulativa y un proyector de visión.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" con niveles de esfuerzo configurables (se han documentado ejecuciones con esfuerzo `high` y con razonamiento desactivado).
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`) gracias al proyector de visión incluido.
- Decodificación especulativa mediante drafters DFlash2 y MTP, integrada en el preset `vision-dflash-1m-c8` de HRX Loom.
- Soporte multilingüe en inglés, español y chino.
- Orientación a ciberseguridad y red-teaming (etiquetas `cybersecurity`, `red-team`, `red-teaming`).
- Modelo "abliterated", es decir, con las direcciones de rechazo parcialmente eliminadas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Auditoría de seguridad ofensiva en entornos controlados: el modelo está afinado para tareas de red-team y puede generar hipótesis de ataque, análisis de vulnerabilidades y guiones de prueba en un laboratorio aislado, aprovechando su naturaleza "abliterated" para reducir rechazos en consultas técnicas legítimas de seguridad.
- Análisis de código y reparación de vulnerabilidades: con 115 tok/s de decodificación en Strix Halo y contexto configurable de hasta 1M tokens, puede revisar repositorios completos y proponer parches en pipelines de revisión de código.
- Asistente local de ciberseguridad en estaciones de trabajo AMD Strix Halo: al ejecutarse íntegramente en memoria unificada de 128 GB sin GPU dedicada, permite despliegues on-premise con datos sensibles que no pueden salir a la nube.
- Procesamiento de documentación técnica con imágenes: el pipeline image-text-to-text permite extraer información de diagramas de red, capturas de configuración o esquemas de infraestructura junto con texto.
- Evaluación comparativa de cuantizaciones: el paquete incluye métricas de fidelidad (error de Frobenius, correlación de Pearson) y scripts de reproducción que lo convierten en banco de pruebas para estudiar el impacto de cuantizaciones híbridas G4/Q8_0.
- Investigación sobre alineación y rechazos: los ficheros de evaluación con detector de rechazos (JBB harmful 0/100, JBB benign 1/100, XSTest safe 0/250, XSTest unsafe 0/200) permiten estudiar el comportamiento de modelos abliterated frente a prompts dañinos y benignos.
- Generación de texto multilingüe en inglés, español y chino para documentación técnica o soporte interno en organizaciones con esos tres idiomas.

## Benchmarks y rendimiento

MMLU-Pro con 200 preguntas muestreadas del conjunto de test, esfuerzo `high` y límite de salida de 32.768 tokens:

| Modelo | Formato normalizado | Letra mayúscula estricta |
|---|---|---|
| Ciru-Cyber | 169/200 (84,5%) | 159/200 |
| Ciru MASTERCLASS | 168/200 (84,0%) | 164/200 |

Ninguna de las dos pruebas pareadas mostró evidencia de diferencia; el autor advierte que esto no establece equivalencia ni aísla la pérdida de conversión frente a BF16. En la primera ejecución emparejada, Cyber usó un 14,4% menos de tokens de finalización y un 20,7% menos de tiempo transcurrido.

Rendimiento en Ryzen AI Max+ 395, Radeon 8060S (gfx1151), 128 GB de memoria unificada, HRX Loom 0.3.0 con wheel de Ciru, preset `vision-dflash-1m-c8`, razonamiento desactivado (2026-12-16):

| Medición | Resultado |
|---|---|
| Decodificación (3 ejecuciones, presupuesto de 256 tokens) | 115,51 / 125,03 / 83,58 tok/s; mediana 115,51 tok/s |
| Barrido de prompt 2.046 tokens | 0,64 s de pared; ~3.197 tok/s estimados |
| Barrido de prompt 4.096 tokens | 1,15 s; ~3.562 tok/s |
| Barrido de prompt 8.191 tokens | 2,20 s; ~3.723 tok/s |
| Barrido de prompt 16.385 tokens | 4,20 s; ~3.901 tok/s |
| Barrido de prompt 32.768 tokens | 8,38 s; ~3.910 tok/s |
| Barrido de prompt 65.534 tokens | 17,01 s; ~3.853 tok/s |
| Barrido de prompt 131.071 tokens | 34,79 s; ~3.767 tok/s |

El autor aclara que `wall_s` mide la petición completa no streaming, no el tiempo hasta el primer token, y que las etiquetas nominales no son recuentos reales del tokenizador. Las mediciones de decodificación no se hicieron a 128K de contexto.

Otros paquetes Cyber reportados por sus autores (sin A/B emparejado):

| Paquete | Formato y especulación | Contexto y rendimiento reportado |
|---|---|---|
| Halogen | 4,08 bits `.hgn` desde BF16, draft head v2 y n-gram lookup | Ryzen AI Max+ 395, ventana 1M; ~142 tok/s código, ~132 prosa, ~105 respuestas cortas |
| ROCmFP4 | ROCmFP4 con overlay, Super Roc 0.26.0 auto DFlash2 + MTP | Ryzen AI Max+ 395, 1.576–26.831 tokens de entrada: 118,7–127,3 tok/s; seis reparaciones de código promediaron 121,6 tok/s |
| Loom draft runtime | Q4_K_M GGUF sin modificar, especulación no aplicable | 40.960 tokens por petición; sin tiempos actualizados en Strix Halo |
| Strata | Q8_0 a receta `q4_lite`, `--spec 2`, Loop 2 | Dos RTX 3090, contexto configurado de 262.144; ~22–24 tok/s en respuestas no-thinking de ~80–90 tokens |

## Requisitos de hardware

- VRAM/memoria estimada: el paquete ocupa 42,9 GB en disco; en Strix Halo se ejecuta sobre 128 GB de memoria unificada, por lo que el requisito práctico ronda los 43–50 GB de memoria disponible.
- GPU recomendadas: Radeon 8060S integrada en Ryzen AI Max+ 395 (gfx1151) es el objetivo principal; el paquete está específicamente compilado para AMD Strix Halo con HRX Loom 0.3.0 y el wheel de Ciru.
- Cabe en GPU de consumo: sí, en configuraciones con al menos ~48 GB de memoria unificada o VRAM; no cabe en RTX 4090 (24 GB) en esta cuantización sin offloading.
- Opciones de despliegue: HRX Loom 0.3.0 (runtime objetivo); el modelo base de origen está en GGUF Q8_0 y existen otros paquetes del mismo modelo en GGUF (ROCmFP4, Q4_K_M) para llama.cpp/Ollama; vLLM y TGI no están documentados para este paquete.
- Latencia y throughput: mediana de 115,51 tok/s en decodificación (rango 83,58–125,03 tok/s) con presupuesto de 256 tokens; barridos de prompt de hasta 131.071 tokens con tiempos de pared de 0,64 s a 34,79 s.

## Comparativa con modelos similares

| Paquete | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ciru-Cyber (este) | ~35B MoE (~3B activos) | Hasta 1M configurado | 115,51 tok/s mediana en Strix Halo; MMLU-Pro 84,5% | Apache 2.0 | HRX Loom, 3.016 descargas |
| Cyber-Halogen | ~35B MoE | 1M | ~142 tok/s código, ~132 prosa en Strix Halo | No disponible | Formato `.hgn` |
| Cyber-ROCmFP4 | ~35B MoE | No disponible | 118,7–127,3 tok/s en Strix Halo | No disponible | GGUF ROCmFP4 |
| Cyber-Strata | ~35B MoE | 262.144 configurado | ~22–24 tok/s en 2× RTX 3090 | No disponible | Receta `q4_lite` |
| Cyber-Loom draft | ~35B MoE | 40.960 tokens por petición | Sin tiempos actualizados | No disponible | Q4_K_M GGUF |

## Limitaciones y advertencias

- Modelo "abliterated": las direcciones de rechazo están parcialmente eliminadas, por lo que puede producir contenido dañino o inapropiado; el detector de rechazos reporta 0/100 en JBB harmful y 0/200 en XSTest unsafe, aunque el propio autor advierte que el detector puede pasar por alto rechazos y que un caso marcado en JBB benign resultó ser un falso positivo.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad o factualidad; las métricas de fidelidad de cuantización (error de Frobenius 0,082, correlación 0,9966) no miden calidad de salida.
- El benchmark MMLU-Pro se hizo sobre 200 preguntas muestreadas, no sobre el conjunto completo, y no muestra evidencia de diferencia frente a MASTERCLASS ni aísla la pérdida de conversión frente a BF16.
- Las mediciones de decodificación se realizaron con razonamiento desactivado y presupuesto de 256 tokens; no hay datos de decodificación a 128K de contexto.
- El preset permite 1.048.576 tokens, pero el barrido no probó ese límite; las etiquetas nominales de prompt no son recuentos reales del tokenizador.
- Errata de metadatos: el fichero `reasoning_cyber_off.json` indica erróneamente `"effort": "high"`; sus seis filas suman 5.180 tokens de finalización y cero caracteres de razonamiento.
- El detector de rechazos solo guarda extractos de hasta 160 caracteres, por lo que no se pueden reconstruir todas las coincidencias.
- El paquete está compilado específicamente para AMD Strix Halo (gfx1151) con HRX Loom 0.3.0 y el wheel de Ciru; su portabilidad a otras plataformas no está documentada.
- Licencia Apache 2.0: permite uso comercial, pero el comportamiento abliterated y la orientación a red-team exigen controles de uso responsables en producción.
- No hay información disponible sobre soporte de tool calling, function calling ni agentes multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/JordiMurgo/Qwen4-35B-A3B-Ciru-Cyber
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos Cyber de sergiogmn: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- GGUF Q8_0 de origen: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- Ciru MASTERCLASS: https://huggingface.co/ciruai/Qwen4-35B-A3B-Ciru-MASTERCLASS
- Paquete Halogen: https://huggingface.co/blueandhack/Qwen4-35B-A3B-Cyber-Halogen
- Paquete ROCmFP4: https://huggingface.co/kingjones777/Qwen4-35B-A3B-Cyber-ROCmFP4-GGUF
- Loom draft runtime: https://huggingface.co/loom-draft/sergiogmn-Qwen4-35B-A3B-Cyber-loom
- Paquete Strata: https://huggingface.co/jorge123255/Qwen4-35B-A3B-Cyber-Strata
- Registro de conversión: `benchmarks/port_metrics.jsonl` (en el repositorio)
- Mediciones de decodificación: `benchmarks/cyber_decode.json`
- Barrido de velocidad: `benchmarks/speed_sweep.json`
- Metodología MMLU-Pro: `benchmarks/mmlu-pro/README.md`
- Ficheros de razonamiento y rechazos: `benchmarks/reasoning_cyber_off.json`, `benchmarks/reasoning_cyber_high.json`, `benchmarks/refusal_cyber.json`
