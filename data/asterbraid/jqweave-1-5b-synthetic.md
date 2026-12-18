# asterbraid/jqweave-1.5b-synthetic

## Resumen

Jqweave 1.5B Synthetic es un modelo de generacion de texto especializado en traduccion de peticiones en ingles a comandos `jq`, desarrollado por asterbraid. Se trata de un fine-tune con LoRA de Qwen/Qwen2.5-Coder-1.5B-Instruct, con el adaptador fusionado en pesos estandar de Transformers para inferencia local y sin necesidad de API externa. El modelo recibe una descripcion en lenguaje natural de una operacion sobre JSON junto con un ejemplo de entrada, y devuelve un unico comando `jq` sin explicaciones ni Markdown.

El modelo esta pensado para entornos offline y de recursos limitados, con 1.543.714.304 parametros y distribucion en safetensors y GGUF (Q4_K_M y Q8_0). Su relevancia radica en que aborda una tarea muy concreta (generacion de comandos `jq` verificados por ejecucion) con un modelo pequeno que cabe en GPU de consumo, y publica evaluaciones de validez y correccion ejecutando realmente los comandos generados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenamiento con longitud maxima de secuencia 1024) |
| Tipos de cuantizacion | safetensors (BF16 exportado), GGUF Q4_K_M y Q8_0 |
| Idiomas soportados | ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-1.5B-Instruct y se ha ajustado mediante LoRA de rango 32 y alpha 64, con dropout 0.05, aplicado a las proyecciones de atencion y MLP. Tras el entrenamiento, el adaptador se fusiono en los pesos estandar de Transformers. El entrenamiento uso 31.200 filas del dataset asterbraid/jqweave-data (con 3.900 filas de validacion), una epoca, decaimiento coseno, tasa de aprendizaje 5e-05, tamano de lote efectivo 64 y longitud maxima de secuencia 1024. La optimizacion se realizo en FP32 con AdamW no fusionado y norma maxima de gradiente 0.5, exportando finalmente en BF16.

Cada comando de referencia del dataset fue ejecutado sobre dos entradas con jq 1.6, de modo que el entrenamiento esta verificado por ejecucion. El contrato de salida exige un unico comando `jq` sin nombre de fichero, sin pipeline de shell, sin Markdown y sin explicaciones.

## Capacidades

- Generacion de comandos `jq` a partir de una peticion en ingles y un JSON de ejemplo.
- Salida restringida a un comando `jq` limpio, sin Markdown ni texto adicional.
- Generacion de codigo especializada en transformacion de JSON.
- Inferencia local y offline sin API key.
- Ejecucion verificada mediante la utilidad opcional `jqweave.execution.run_jq`, con limites de CPU, memoria, tamano de fichero y tiempo.
- Soporte de despliegue via Transformers, llama.cpp y Ollama.
- No dispone de tool calling generico, agentes multi-paso ni capacidades multimodales.

## Casos de uso

- Automatizacion de pipelines de datos JSON: el modelo genera el comando `jq` a partir de una descripcion y un ejemplo, y el comando puede ejecutarse en un paso de un pipeline ETL para extraer o transformar campos de forma reproducible.
- Asistentes de linea de comandos para desarrolladores: integrado en una CLI local, permite escribir la operacion en lenguaje natural y obtener el comando `jq` sin salir de la terminal ni enviar datos a un servicio externo.
- Generacion de scripts en entornos con restricciones de red: al ejecutarse en local con un modelo de 1.5B, es adecuado para equipos aislados donde no se permite acceso a APIs externas.
- Filtrado y reshaping de respuestas de API: dada una respuesta JSON de ejemplo y una peticion de extraccion de campos, el modelo produce el filtro `jq` correspondiente para normalizar la salida.
- Educacion y documentacion: sirve como ejemplo practico de generacion de codigo verificada por ejecucion y de fine-tuning LoRA sobre un modelo base pequeno.
- Procesamiento de logs y registros JSON en servidores: con el guard de ejecucion incluido, puede ejecutarse sobre stdin sin acceso a ficheros ni variables de entorno, limitando la superficie de riesgo.
- Evaluacion de tecnicas de generacion de codigo: el split `challenge_test` de 30 tareas sinteticas permite medir generalizacion fuera de la distribucion de entrenamiento.

## Benchmarks y rendimiento

Generacion greedy, una prediccion por fila. "Valido" indica que `jq` ejecuta el comando sobre la entrada primaria; "correcto" exige igualdad exacta de salida en la entrada primaria y en la secundaria.

| Modelo | Test valido | Test correcto |
|---|---:|---:|
| Qwen/Qwen2.5-Coder-1.5B-Instruct (base) | 0,0 % (0/3900) | 0,0 % (0/3900) |
| Jqweave 1.5B Synthetic | 100,0 % (3900/3900) | 100,0 % (3900/3900) |

Split de desafio de generalizacion (30 tareas sinteticas fuera de las familias de entrenamiento):

| Modelo | Sintetico valido | Sintetico correcto | Challenge valido | Challenge correcto |
|---|---:|---:|---:|---:|
| Jqweave 0.5B Synthetic, Transformers | 3900/3900 | 3900/3900 | 19/30 | 8/30 |
| Jqweave 0.5B Synthetic, Q4_K_M | 3900/3900 | 3900/3900 | 19/30 | 9/30 |
| Jqweave 1.5B Synthetic, Transformers | 3900/3900 | 3900/3900 | 24/30 | 12/30 |
| Jqweave 1.5B Synthetic, Q4_K_M | 3897/3900 | 3897/3900 | 23/30 | 12/30 |

El split de test contiene 3900 filas generadas por gramatica de las mismas 39 familias de tareas que el entrenamiento, con registros aleatorios distintos; mide comportamiento en distribucion, no competencia general en el mundo real. El build Q8_0 no fue evaluado por separado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en BF16/safetensors para los 1.543.714.304 parametros, y del orden de 1-2 GB en GGUF Q4_K_M.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16; el build Q4_K_M cabe en GPU de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: Transformers, llama.cpp (`llama-server -m jqweave-1.5b-synthetic.Q4_K_M.gguf --host 127.0.0.1 --port 8080`), Ollama (`ollama create jqweave-1.5b-synthetic -f Modelfile`), Text Generation Inference (tag `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jqweave 1.5B Synthetic | 1.543.714.304 | no disponible | 100 % valido y correcto en test sintetico; 24/30 valido y 12/30 correcto en challenge | Apache-2.0 | Hugging Face, GGUF, Ollama |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | 1.543.714.304 | no disponible | 0 % valido y correcto en test sintetico | Apache-2.0 | Hugging Face |
| Jqweave 0.5B Synthetic | no disponible | no disponible | 100 % en test sintetico; 19/30 valido y 8/30 correcto en challenge | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo ingles: las peticiones en otros idiomas no estan soportadas.
- Solo entrada unica de `jq`: no genera comandos con nombres de fichero, modulos, acceso a variables de entorno ni entradas adicionales.
- El test es sintetico y en distribucion; no establece precision amplia en casos reales.
- La salida puede ser sensible a la formulacion de la peticion; conviene ser explicito con operaciones, campos y valores.
- Riesgo de alucinacion: un comando puede ser valido y ejecutarse correctamente pero implementar una operacion distinta de la solicitada; revisar siempre los comandos generados antes de usarlos.
- El guard de ejecucion incluido en la CLI y en el Space rechaza ficheros, opciones adicionales, modulos, acceso al entorno y entradas extra, pero no sustituye la revision humana.
- El build Q8_0 no tiene evaluacion de precision separada.
- El dataset de entrenamiento es CC-BY-4.0 y requiere atribucion a Asterbraid al redistribuirlo; el codigo y los pesos fusionados son Apache-2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/jqweave-1.5b-synthetic
- Dataset de entrenamiento: https://huggingface.co/datasets/asterbraid/jqweave-data
- Demo (Space): https://huggingface.co/spaces/asterbraid/jqweave-synthetic-demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
