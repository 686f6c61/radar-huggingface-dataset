# FlashUniQ/Gemma-4-12B-it-FlashUniQ-GGUF

## Resumen

Gemma-4-12B-it-FlashUniQ-GGUF es una cuantizacion GGUF del modelo google/gemma-4-12B-it publicada por FlashUniQ. Utiliza un esquema de cuantizacion propio basado en un codebook universal 2D de 1 KB (VQ2D_K256 + H16) a 4,25 bits por peso, con un LM Head MIPS exacto de dos etapas invariante a escala. El resultado pasa de 23,83 GB en BF16 a 7,22 GB, una reduccion del 69,7 %, con un tiempo de conversion de 9,0 segundos y sin datos de calibracion.

El modelo base es un transformer denso de 11.907.350.576 parametros con atencion hibrida (sliding window attention y atencion completa) y KV compartida, vocabulario de 262k con softcapping. La relevancia de esta ficha esta en el ahorro de memoria y el aumento de velocidad en Apple Silicon: en un M5 Pro con 64 GB de memoria unificada, la decodificacion pasa de 5,96 tok/s en BF16 a 13,48-14,45 tok/s con FlashUniQ, y hasta 52,73 tok/s combinando MTP y ngram-mod.

La contrapartida principal es que el formato de pesos VQ2D_K256 no lo lee el llama.cpp estandar: requiere el runtime Metal parcheado de FlashUniQ, disponible solo para Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido SWA / atencion completa + KV compartida (gemma4, vocabulario 262k con softcapping) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | Verificado hasta 128k con `--kv-unified`; benchmarks en 2k-8k en flujo unico y 15k-30k en lote |
| Tipos de cuantizacion | FlashUniQ VQ2D_K256 + H16 (4,25 bpw, codebook universal 2D de 1 KB); el modelo base esta en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (7,22 GB; repo de 7,2 GB) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-12B-it es un transformer denso con atencion hibrida: combina capas de sliding window attention (SWA) con capas de atencion completa y KV compartida entre capas, lo que reduce el coste de memoria de la cache KV a contextos largos. El vocabulario es de 262k tokens con softcapping. Los detalles de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

La innovacion de esta publicacion es el metodo FlashUniQ de cuantizacion: convierte los pesos BF16 a 4,25 bpw mediante un codebook vectorial 2D universal de 1 KB (VQ2D_K256) con escalado H16, sin imatrix ni dataset de calibracion, en 9,0 segundos. Incluye un LM Head MIPS exacto de dos etapas invariante a escala, verificado 100 % bit-exacto en 7.560 tokens consecutivos. El runtime soporta decodificacion especulativa con el modelo draft mtp-gemma-4-12b-it.gguf y ngram-mod; con MTP activado se recomienda MIPS=0 para maximo throughput.

## Capacidades

- Generacion de texto conversacional en modo instrucciones (it), con etiquetas think segun la model card.
- Razonamiento y matematicas: evaluado en GSM8K (92,5 %) y MATH-500 (90,0 %).
- Conocimiento general: evaluado en MMLU-Pro (70,0 %).
- Generacion y evaluacion de codigo: evaluado en CRUXEval-O (82,5 %).
- Contexto largo verificado hasta 128k tokens con `--kv-unified`.
- Decodificacion especulativa compatible con draft model MTP (80 % de aceptacion de draft en la prueba reportada).
- Soporte de tool calling, agentes y vision: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con memoria unificada limitada: el modelo ocupa 7,22 GB frente a 23,83 GB en BF16, lo que permite cargarlo en equipos Apple Silicon de 16-32 GB junto con cache KV para contextos de varios miles de tokens.
- Asistente conversacional de contexto largo: con 128k tokens verificados y KV compartida, es adecuado para resumir o consultar documentos extensos en local sin dividirlos en fragmentos.
- Prototipado de agentes en escritorio: la compatibilidad con endpoints (tag `endpoints_compatible`) y el formato conversacional permiten exponerlo como servidor local compatible con APIs estilo OpenAI.
- Evaluacion de cuantizacion en investigacion: sirve como caso de estudio de cuantizacion sin calibracion a 4,25 bpw, comparando su perdida de precision (2,5 puntos porcentuales en la suite de 160 preguntas) frente a BF16.
- Generacion de codigo asistida en local: CRUXEval-O del 82,5 % lo hace util para autocompletado y revision de codigo en entornos sin conexion.
- Razonamiento matematico en flujo unico: GSM8K del 92,5 % y MATH-500 del 90,0 % permiten usarlo para resolver problemas paso a paso en modo think.
- Aceleracion de throughput con decodificacion especulativa: combinado con el draft MTP alcanza 52,73 tok/s en M5 Pro, adecuado para tareas interactivas de generacion larga.

## Benchmarks y rendimiento

### Velocidad de decodificacion (Apple M5 Pro, 64 GB, Metal, flujo unico N=30)

| Configuracion | Tamano | Velocidad | Notas |
|---|---:|---:|---|
| BF16 (origen, MTP=0) | 23,83 GB | 5,96 tok/s | Linea base |
| FlashUniQ (MIPS=0, MTP=0) | 7,22 GB | 13,48 tok/s | +126,2 % vs BF16 |
| FlashUniQ (MIPS=1, MTP=0) | 7,22 GB | 14,45 tok/s | +142,4 % vs BF16; MIPS bit-exacto |
| FlashUniQ (MIPS=0) + MTP + ngram-mod | 7,22 GB | 52,73 tok/s | 80 % de aceptacion de draft (270/337) |

### Precision (suite Unsloth de 4 benchmarks, decodificacion greedy)

| Modelo | MMLU-Pro | GSM8K | MATH-500 | CRUXEval-O | Media (160 preguntas) | Delta vs BF16 (IC 95 %) |
|---|---:|---:|---:|---:|---:|---:|
| BF16 | 75,0 % | 92,5 % | 92,5 % | 85,0 % | 86,25 % | Linea base |
| FlashUniQ | 70,0 % | 92,5 % | 90,0 % | 82,5 % | 83,75 % | -2,50 pp (-6,25 a +0,63) |

## Requisitos de hardware

- VRAM/memoria: 7,22 GB para los pesos en FlashUniQ; el BF16 de origen requiere 23,83 GB. Hay que sumar la cache KV, cuyo coste crece con el contexto (verificado hasta 128k con `--kv-unified`).
- GPU recomendadas: Apple Silicon exclusivamente, porque el runtime Metal parcheado solo existe para esa plataforma. Probado en Apple M5 Pro con 64 GB de memoria unificada.
- GPU consumer NVIDIA/AMD: no soportadas por el runtime actual; el llama.cpp estandar no lee el formato VQ2D_K256.
- Cabe en Mac con 16 GB de memoria unificada para contextos cortos; 32 GB o mas recomendable para contextos largos.
- Despliegue: clonar el repositorio FlashUniQ, compilar el backend Metal con `./metal/build_metal.sh ~/.unsloth/llama.cpp` y ejecutar con `./scripts/run_mac.sh Gemma-4-12B-it-FlashUniQ.gguf`. No es compatible con vLLM, TGI, Ollama ni llama.cpp sin parchear.
- Throughput: 13,48-14,45 tok/s en flujo unico sin MTP; 52,73 tok/s con MTP y ngram-mod; 42,94 tok/s con MIPS=1 y MTP.
- Latencia: no disponible de forma desagregada; el tiempo de carga es reducido por el tamano de 7,22 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-it (BF16) | 11,9B | Hasta 128k verificado | BF16, 23,83 GB | apache-2.0 | Hugging Face, llama.cpp estandar |
| Gemma-4-12B-it-FlashUniQ-GGUF | 11,9B | Hasta 128k verificado | GGUF VQ2D_K256, 7,22 GB | apache-2.0 | Solo runtime FlashUniQ Metal (Apple Silicon) |
| Cuantizaciones GGUF convencionales del modelo base | 11,9B | Segun runtime | GGUF estandar | apache-2.0 | llama.cpp, Ollama, LM Studio |

No se dispone de datos de benchmarks de cuantizaciones GGUF convencionales del mismo modelo base en la informacion proporcionada, por lo que no se puede comparar la precision frente a Q4_K_M u otros esquemas.

## Limitaciones y advertencias

- Incompatibilidad de formato: el llama.cpp estandar no puede leer VQ2D_K256; sin el runtime FlashUniQ parcheado el modelo es inutilizable.
- Restriccion de plataforma: el runtime Metal solo funciona en Apple Silicon; no hay backend CUDA ni ROCm documentado.
- Perdida de precision: -2,50 puntos porcentuales de media frente a BF16 en la suite de 160 preguntas, con la mayor caida en MMLU-Pro (75,0 % a 70,0 %). El intervalo de confianza del 95 % incluye cero, por lo que la muestra es pequena.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad ni de tasas de alucinacion.
- Idiomas soportados: no disponible; no se puede confirmar el comportamiento multilingue del modelo base.
- Sesgos: no se han publicado analisis de sesgos en la informacion disponible.
- Licencia: apache-2.0 segun los metadatos del repositorio; conviene verificar las condiciones del modelo base google/gemma-4-12B-it antes de uso comercial.
- Madurez del proyecto: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el runtime y el formato son recientes y poco validados por la comunidad.
- El ahorro de velocidad relativo disminuye a contextos muy largos, porque la atencion sobre la cache KV gana peso en el tiempo total.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FlashUniQ/Gemma-4-12B-it-FlashUniQ-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio del runtime FlashUniQ: https://github.com/mohdyaser/FlashUniQ
