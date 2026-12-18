# imodels/ilogs-lm-long

## Resumen

ilogs-lm-long es un modelo de lenguaje de 470 millones de parametros derivado de Qwen3-0.6B-Base, desarrollado por imodels (Voyage AI) como componente central de ilogs, un compresor sin perdidas para logs y texto que combina un modelo de lenguaje pequeno con codificacion aritmetica. No es un modelo generativo al uso: su proposito es estimar distribuciones de probabilidad sobre tokens para comprimir datos, alcanzando ratios de compresion de 14,6x en su configuracion por defecto (segmentos de 16K tokens) sobre una mezcla de logs de agentes de codigo y Wikipedia.

El modelo se distribuye en un formato entero propietario (ilogs-int-v3) con pesos int8 y escalas de punto fijo, disenado para que la descompresion sea bit-exacta en cualquier maquina independientemente de la GPU, el tamano de lote o el kernel utilizado. No carga en `transformers` y no esta pensado para generacion de texto. Su relevancia radica en que supera a compresores clasicos como xz o zstd por un factor de casi 3x en ratio, y a compresores basados en modelos como llama-zip en velocidad (27 minutos por GB frente a 19 dias), con licencia Apache-2.0 y solo 0,5 GB de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-0.6B-Base (20 de 28 capas, atencion hibrida con ventanas deslizantes) |
| Parametros totales | 470M (487.399.856 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens (segmentos configurables de 8K, 16K o 32K) |
| Tipos de cuantizacion | int8 con escalas de punto fijo (formato ilogs-int-v3); no soporta otras cuantizaciones |
| Idiomas soportados | Multilingue (15 idiomas en el conjunto de entrenamiento) |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato entero propietario ilogs-int-v3 (safetensors en el repo, 508 MB, sha256 `cd1a215bdb54b344139565221c614de83f1c803f386b36b39199604510b86a09`) |

## Arquitectura y entrenamiento

El modelo conserva 20 de las 28 capas de Qwen3-0.6B-Base (capas 0-6, 10, 11, 16-22, 24-27), con tamano oculto de 1024, 16 cabezas de consulta y 8 de clave-valor, MLP de 3072 y embeddings atados. Dos capas atienden al contexto completo mientras el resto usa ventanas deslizantes de 256, 1.024 o 2.048 tokens mas 4 tokens sink. Incluye un token extra solo de entrada (id 151669) que marca repeticiones largas, las cuales el motor copia en lugar de codificar. Toda la inferencia, incluido softmax y la distribucion de codificacion, se ejecuta en aritmetica entera: pesos y activaciones int8 con escalas estaticas potencia de dos, claves y valores int8, y flujo residual Q16.

El entrenamiento consistio en un ajuste fino completo de 15.000 pasos (11,9B tokens) en 16 H100 durante 50 H100-horas, con AdamW, tasa de aprendizaje 6e-5 con 100 pasos de calentamiento y decaimiento coseno hasta el 10%, filas de 16.512 tokens cortadas en unidades de 512 hasta 32.768 tokens, destilacion de conocimiento de un modelo ilogs anterior (peso 0,5) y entrenamiento con cuantizacion consciente (QAT) coincidente con el formato entero final. Los datos (Mix v7, 11,7B tokens de 131 fuentes publicas) se reparten en 50% logs de agentes de codigo, 20% logs de sistema, 11% prosa (FineWeb-Edu), 8% codigo (Stack v2 con licencias permisivas), 6% datos estructurados y 6% prosa multilingue en 15 idiomas (FineWeb-2).

## Capacidades

- Estimacion de distribuciones de probabilidad sobre tokens para compresion aritmetica sin perdidas.
- Compresion y descompresion bit-exacta de logs de agentes de codigo, logs de sistema, codigo, JSON, CSV, transcripciones de chat, documentacion y prosa multilingue.
- Manejo de repeticiones largas mediante un token especial de entrada que el motor copia sin codificar.
- Contexto efectivo de hasta 32.768 tokens por segmento, configurable en 8K, 16K o 32K.
- Inferencia en aritmetica entera con resultados identicos en GPU NVIDIA, GPU de Apple Silicon y CPU.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo de compresion.

## Casos de uso

- Archivado de logs de agentes de codigo en produccion: el modelo comprime trazas de OpenCode, Claude Code o Codex con ratios superiores a 22x en ficheros de logs, reduciendo el coste de almacenamiento de telemetria de agentes.
- Compresion de logs de sistema y CI/CD: con un 20% del entrenamiento dedicado a logs de aplicacion, cloud, CI y seguridad, es adecuado para pipelines que archivan logs de infraestructura con requisitos de integridad bit-exacta.
- Almacenamiento de codigo fuente y JSON: ratios de 18,1x en codigo y 15,9x en JSON permiten reducir repositorios de artefactos y respuestas de API archivadas.
- Archivado de transcripciones de chat: con 15,1x en transcripciones, sirve para retener conversaciones de soporte o de agentes conversacionales con verificacion de integridad al descomprimir.
- Repositorios de documentacion tecnica: 13,3x en documentacion, util para archivar wikis y manuales con descompresion verificable.
- Compresion de corpus multilingues: 8,8x en prosa multilingue (15 idiomas) para datasets de investigacion que deben conservarse sin perdidas.
- Verificacion de integridad en entornos regulados: al ser la descompresion bit-exacta en cualquier maquina, el archivo generado en un H100 se puede verificar en CPU o Apple Silicon sin diferencias.

## Benchmarks y rendimiento

Resultados de compresion en un H100 con 8 nucleos de CPU sobre la mezcla de benchmark del informe de ilogs (logs de agentes de codigo ponderados 3/4, enwik8 1/4):

| Compresor | Ratio | Zip por GB | Unzip por GB |
|---|---:|---:|---:|
| ilogs-lm-long, segmentos de 32K tokens | 15,0 | 32 min | 2,4 h |
| ilogs-lm-long, segmentos de 16K (por defecto) | 14,6 | 27 min | 1,7 h |
| ilogs-lm-long, segmentos de 8K | 14,1 | 25 min | 1,3 h |
| ilogs-lm (modelo por defecto, 16K) | 12,7 | 8 min | 12 min |
| llama-zip (Llama-3.1-8B) | 15,0 | 19 dias | no disponible |
| cmix v21 | 9,4 | 18,6 h | 17,6 h |
| paq8px -8 | 8,7 | 4,1 h | 3,9 h |
| xz -9e | 5,3 | 33 s | no disponible |
| zstd -19 --long | 5,2 | 23 s | no disponible |

Ratios en ficheros retenidos de otros tipos: logs 22,4; codigo 18,1; JSON 15,9; transcripciones de chat 15,1; documentacion 13,3; codigo minificado 12,1; CSV 11,2; prosa multilingue 8,8. Todos los archivos se decodificaron exactamente.

## Requisitos de hardware

- VRAM estimada: aproximadamente 12 GB libres en GPU NVIDIA para ejecutar el motor ilogs.
- GPU recomendadas: NVIDIA H100 (referencia de los benchmarks), cualquier GPU NVIDIA con ~12 GB libres; tambien GPU de Apple Silicon y CPU (exacta pero muy lenta).
- Cabe en GPU de consumo: si, en tarjetas NVIDIA con al menos 12 GB de VRAM (por ejemplo RTX 3060 12GB, RTX 4070, RTX 4090).
- Opciones de despliegue: paquete `ilogs` (pip install ilogs), CLI `ilogs --long` e interfaz Python `ilogs.compress`/`ilogs.decompress`. No usa vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de entorno: Python 3.11+ y compilador de C en Linux o macOS.
- Latencia y throughput: 27 min por GB para comprimir y 1,7 h por GB para descomprimir con segmentos de 16K en un H100; 32 min y 2,4 h con segmentos de 32K; 25 min y 1,3 h con 8K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ratio en benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ilogs-lm-long | 470M | 32K tokens | 14,6 (16K) | Apache-2.0 | Hugging Face, paquete ilogs |
| ilogs-lm | No disponible | 16K tokens | 12,7 | Apache-2.0 (segun repo) | Hugging Face (imodels/ilogs-lm) |
| llama-zip (Llama-3.1-8B) | 8B | No disponible | 15,0 | Licencia de Llama 3.1 | No disponible como paquete |
| cmix v21 | No es un LM | No aplica | 9,4 | No disponible | Software libre |
| paq8px -8 | No es un LM | No aplica | 8,7 | No disponible | Software libre |
| xz -9e | No es un LM | No aplica | 5,3 | Dominio publico | Estandar del sistema |
| zstd -19 --long | No es un LM | No aplica | 5,2 | BSD | Estandar del sistema |

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para generacion de texto, razonamiento, codigo ni tool calling, y no carga en `transformers`.
- El formato de pesos es propietario (ilogs-int-v3) y solo lo ejecuta el motor ilogs; no hay conversion a GGUF ni a safetensors estandar.
- La descompresion en CPU es exacta pero muy lenta; en produccion conviene GPU NVIDIA o Apple Silicon.
- El ratio de compresion depende del tipo de fichero: cae a 8,8x en prosa multilingue frente a 22,4x en logs.
- La evaluacion se realizo sobre una mezcla concreta (3/4 logs de agentes, 1/4 enwik8); el rendimiento en otros dominios puede diferir.
- El modelo se entreno con datos de licencias permisivas (Apache-2.0, MIT, CC-BY-4.0, CC0, ODC-By) y excluyo fuentes copyleft, no comerciales y con marcas canary, pero no se detallan sesgos especificos.
- Riesgo de alucinacion no aplica en el sentido generativo, pero errores en la estimacion de probabilidades degradarian el ratio, no la integridad (la descompresion es bit-exacta por diseno).
- Requiere Python 3.11+ y compilador de C; no hay soporte Windows mencionado.
- La licencia Apache-2.0 permite uso comercial, pero el motor ilogs y su soporte dependen del proyecto voyage-ai/ilogs.

## Enlaces

- Hugging Face: https://huggingface.co/imodels/ilogs-lm-long
- Modelo por defecto ilogs-lm: https://huggingface.co/imodels/ilogs-lm
- Repositorio ilogs: https://github.com/voyage-ai/ilogs
- Datos de evaluacion: https://github.com/voyage-ai/ilogs/blob/main/research/compress_v1/data/benchmarks/eval_data/README.md
- Dataset PairLogs: https://huggingface.co/datasets/zanwenfu/PairLogs
- enwik8/enwik9: https://mattmahoney.net/dc/textdata.html
- Modelo base Qwen3-0.6B-Base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
