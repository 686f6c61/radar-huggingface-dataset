# grant-ai/Inkling-2-Mini-EXL3

## Resumen

Inkling-2-Mini-EXL3 es una cuantización de alta fidelidad del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario grant-ai. Se trata de un VLM (image-text-to-text) de arquitectura MoE con 26,4B parámetros totales y 3,4B activos por pasada, empaquetado en un formato EXL3 universal de 2,67 bpw que ocupa 10,08 GB en disco. El objetivo es ejecutar el modelo completo en Apple Silicon (Metal, 0-ULP) sin perder calidad apreciable respecto al checkpoint oficial, y mantener compatibilidad con NVIDIA.

La build V2 sustituye a la V1 de 2,5 bpw y reduce la distorsión (KLD estándar de 6 dominios) un 11,9%, de 0,0591 a 0,0520, manteniendo Top-1 del 93,42% y Top-5 del 99,52%. Incorpora un drafter especulativo DFlash2 r4 cuantizado en NVFP4-4/6 (297,7 MB) que se carga automáticamente, y una ventana de contexto configurada de 1.048.576 tokens, verificada con needle-in-a-haystack hasta 76.884 tokens.

El modelo base pertenece a Thinking Machines y combina atención local/global híbrida con 24 capas MoE únicas (48 aplicaciones efectivas por el bucle de las capas 6..17). La licencia es Apache 2.0 tanto para el modelo base como para esta cuantización, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop`: MoE con 24 capas únicas (48 aplicaciones efectivas, bucle en capas 6..17), atención híbrida local/global, 8 de 128 expertos activos |
| Parametros totales | 26,4B (5.488.730.176 según safetensors del repo de cuantización) |
| Parametros activos | 3,4B por pasada; 5,4B efectivos considerando 3 pasadas del bucle |
| Longitud de contexto | 1.048.576 tokens configurados; 76.884 tokens verificados en needle-in-a-haystack |
| Tipos de cuantizacion | EXL3 `mcg` a 2,67 bpw efectivos (5.888 matrices `K=3`, 3.328 `K=2`); Block-FP8 exacto 128x128 en 145 lineales densas y `unembed`; EXL3-K4 en embeddings; NVFP4-4/6 en visión (140 lineales) y en el drafter |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, Block-FP8, NVFP4) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con atención híbrida local/global y un esquema de bucle (`inkling2_loop`) que reaplica las capas 6 a 17, de modo que 24 capas únicas producen 48 aplicaciones efectivas. Cada capa MoE activa 8 de 128 expertos. El pipeline es image-text-to-text, por lo que incluye un codificador visual junto al tronco de lenguaje.

La cuantización se construyó con varias técnicas: reasignación de presupuesto de bits sin coste de ancho de banda (convertir embeddings a EXL3-K4, visión y codebooks del drafter a NVFP4-4/6, liberando 531,7 MB que se reinvirtieron en subir a `K=3` las 1.536 matrices `down_proj` de expertos no bucleados), Block-FP8 exacto 128x128 con acumulación FP32 en Metal para las 145 proyecciones densas, y destilación KL con longitudes mixtas (currículo 1K/4K/8K, 65% de 1K en 6 dominios y 35% de 4K/8K en trayectorias agénticas y de uso de herramientas) contra el checkpoint oficial. El drafter DFlash2 r4 se afinó con QAT sobre este tronco V2 con un shortlist de vocabulario de 32K tokens.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto de entrada (pipeline image-text-to-text), con codificador visual cuantizado en NVFP4-4/6.
- Razonamiento agéntico y trayectorias de uso de herramientas (el currículo de destilación incluye trayectorias agénticas de 4K/8K).
- Decodificación especulativa integrada mediante el drafter DFlash2 r4, cargado automáticamente sin flags.
- Modo "Think ON" (razonamiento extendido) empleado en las mediciones de decodificación del autor.
- Contexto largo: hasta 1M de tokens configurados, con dimensionado automático de RAM para Macs de 16, 24, 36 y 96+ GB.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional de contexto largo: con 1M de tokens configurados y 76,8K verificados, puede mantener conversaciones multi-turno con documentos extensos en memoria sin truncar.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, permite extraer y razonar sobre capturas, diagramas o páginas escaneadas junto al texto asociado.
- Inferencia local en Apple Silicon: el formato EXL3 con ejecución Metal 0-ULP y el dimensionado automático de RAM lo hacen apto para Macs de 16 GB en adelante, sin GPU dedicada.
- Agentes con uso de herramientas: las trayectorias agénticas incluidas en el currículo de destilación y el modo Think ON lo orientan a flujos multi-paso con llamadas a funciones.
- Servicio multiusuario en estación de trabajo: el autor reporta 561,4 tok/s agregados con 8 streams en un M5 Ultra de 64 núcleos, útil para servir a varios usuarios concurrentes en local.
- Prototipado rápido de pipelines VLM: al ocupar 10,08 GB all-in (frente a los 20,19 GB del checkpoint oficial más 0,99 GB del drafter), cabe en discos y memorias modestas para experimentación.
- Evaluación de cuantizaciones: sirve como referencia para comparar fidelidad (KLD, Top-1/Top-5) frente al modelo original en tareas de investigación sobre compresión.

## Benchmarks y rendimiento

Métricas de fidelidad frente al checkpoint oficial (reportadas por el autor):

| Metrica | V2 (2,67 bpw) | V1 (2,5 bpw) |
|---|---:|---:|
| KLD estándar 6 dominios | 0,0520 | 0,0591 |
| Top-1 | 93,42% | 92,58% |
| Top-5 | 99,52% | no disponible |
| KLD agéntico 131K | 0,1413 | 0,1508 |

Rendimiento de decodificación en M5 Ultra 64c, Think ON, 0-ULP (tok/s):

| Escenario | Código | Prosa | Chat | Agregado |
|---|---:|---:|---:|---:|
| 1 stream (sin TTFT) | 251,7 | 170,6 | 151,7 | 184,2 |
| 8 streams agregado | 667,3 | 518,5 | 513,5 | 561,4 |
| 8 streams por stream (mediana) | 99,8 | 82,0 | 75,2 | 85,5 |

Prefill en frío (caché vacía, 0-ULP): 5.462 tok/s a 2K, 6.214 tok/s a 8K y 5.708 tok/s a 32K. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 10,08 GB all-in (9,39 GiB) para el modelo completo con drafter y tokenizer; el autor indica dimensionado automático para Macs de 16, 24, 36 y 96+ GB.
- GPU recomendadas: Apple Silicon M1-M6 con Metal (runtime oficial TensorFold v1.3.8+); el formato EXL3 es universal y compatible con NVIDIA, aunque no se detallan GPUs concretas.
- Cabe en GPU de consumo: sí en equipos Apple Silicon desde 16 GB de memoria unificada; para NVIDIA no se especifican modelos concretos en la información disponible.
- Opciones de despliegue: TensorFold v1.3.8+ (runtime oficial del autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; 184,2 tok/s agrupados en 1 stream y 561,4 tok/s agregados en 8 streams sobre M5 Ultra 64c.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/tamano | Licencia |
|---|---|---|---|---|
| Inkling-2-Mini-EXL3 (esta ficha) | 26,4B totales / 5,4B efectivos | 1.048.576 configurados, 76.884 verificados | EXL3 2,67 bpw, 10,08 GB all-in | Apache 2.0 |
| thinkingmachines/Inkling-2-Mini (oficial) | 26,4B totales / 3,4B activos | no disponible | BF16, 20,19 GB + 0,99 GB drafter | Apache 2.0 |
| incoai/Inkling-2-Mini-DFlash2 | drafter especulativo | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce pérdida respecto al checkpoint oficial: KLD de 0,0520 en 6 dominios y 0,1413 en contexto agéntico de 131K, por lo que no es equivalente bit a bit al modelo original.
- El contexto verificado en needle-in-a-haystack es de 76.884 tokens, muy por debajo de los 1.048.576 configurados; el rendimiento más allá de esa marca no está validado.
- El runtime oficial es TensorFold v1.3.8+ sobre Apple Silicon; el soporte NVIDIA se anuncia como compatible por el formato, pero no se documentan pruebas ni requisitos concretos.
- No se especifican idiomas soportados ni sesgos conocidos en la información disponible; se desconoce el comportamiento en castellano.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones específicas de factualidad para esta cuantización.
- Los usuarios de la V1 deben volver a descargar el modelo y actualizar a la rama `inkling2-exl3` / `inkling2-exl3-speedups` de TensorFold, ya que la V2 reemplaza a la anterior.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del drafter de terceros incluidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/grant-ai/Inkling-2-Mini-EXL3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter original: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Runtime TensorFold v1.3.8: https://github.com/ashhart/TensorFold/releases/tag/v1.3.8
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
