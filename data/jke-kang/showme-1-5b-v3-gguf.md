# jke-kang/showme-1.5b-v3-gguf

## Resumen

ShowMe-1.5B-v3 GGUF es la version cuantizada en formato GGUF (concretamente Q8_0) del modelo ShowMe-1.5B-v3 de Null Labs, publicada por el usuario jke-kang. Se trata de un modelo de 1.543.714.304 parametros (aproximadamente 1.5B) derivado de Qwen2.5-Coder-1.5B-Instruct mediante fine-tuning sobre preguntas sinteticas de una sola tabla y ejemplos de cuando no devolver propuestas.

Su proposito no es responder preguntas sobre hojas de calculo, sino proponer interpretaciones alternativas de una pregunta formulada sobre una tabla, de modo que la aplicacion ShowMe pueda mostrar al usuario un ejemplo minimo donde esas interpretaciones discrepan, dejarle elegir y exportar una formula con pruebas. El modelo devuelve un array JSON de lecturas (interpretaciones) y programas (por ejemplo, `{"op":"agg","fn":"avg","col":"Revenue"}`), o una lista vacia si la pregunta no es soportable.

Es relevante porque permite ejecutar el flujo de clarificacion de forma completamente local y sin GPU: al estar cuantizado en Q8_0 y en formato GGUF, se puede servir con `llama-server` de llama.cpp en CPU, lo que facilita desplegar el asistente de hojas de calculo en entornos sin acelerador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (aproximadamente 1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (valor usado en la invocacion de ejemplo con `-c 4096`; no se especifica el maximo del modelo) |
| Tipos de cuantizacion | Q8_0 (archivo `showme-1.5b-v3-q8_0.gguf`); se desconoce si hay otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con `convert_hf_to_gguf.py --outtype q8_0`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de los pesos fusionados (`merged`) del modelo base jke-kang/showme-1.5b-v3, no un adaptador. No hubo entrenamiento adicional tras la cuantizacion. El modelo upstream fue afinado a partir de Qwen2.5-Coder-1.5B-Instruct sobre un conjunto sintetico de preguntas de una sola tabla y ejemplos de cuando devolver una lista vacia de propuestas (es decir, cuando la pregunta no puede soportarse).

La conversion a GGUF se realizo con llama.cpp (commit `6a1e889f728c662bff50916d71152465b059c69f`) mediante `convert_hf_to_gguf.py --outtype q8_0`. El archivo resultante pesa 1.646.572.704 bytes y tiene SHA-256 `b9b76cf25a6fce179c99f44a7b8d379659d21b2df79657c2a439c259ef98bc7f`. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de interpretaciones de una pregunta sobre una tabla en forma de array JSON de lecturas y programas.
- Produccion de programas en un lenguaje estructurado para agregaciones y expresiones aritmeticas sobre una unica tabla (por ejemplo, `{"op":"agg","fn":"avg","col":"Revenue"}`).
- Deteccion de preguntas no soportadas, devolviendo una lista vacia de propuestas.
- Generacion de multiples interpretaciones cuando una pregunta es ambigua (por ejemplo, "ingreso medio por cliente" frente a "transaccion media" frente a la media de totales por cliente).
- Integracion con la aplicacion ShowMe para clarificacion interactiva: el modelo propone, la aplicacion encuentra un ejemplo donde las interpretaciones discrepan y el usuario elige.
- Ejecucion en CPU mediante llama.cpp y `llama-server` con API compatible con `/v1/chat/completions`.
- No se documentan capacidades de generacion de texto general, codigo fuera del dominio de hojas de calculo, razonamiento multi-paso, tool calling ni multilingues mas alla de lo que indique el modelo base.

## Casos de uso

- Clarificacion interactiva de preguntas sobre hojas de calculo: el usuario pregunta "ingreso medio por cliente" sobre una tabla y el modelo devuelve varias interpretaciones; ShowMe muestra un ejemplo minimo donde discrepan y exporta la formula elegida con pruebas.
- Asistente local sin GPU: desplegando `llama-server` con Q8_0 en CPU, se puede ofrecer la funcionalidad de clarificacion en una maquina de desarrollo o portatil sin tarjeta grafica.
- Generacion de formulas con pruebas para exportacion a Excel: el flujo `python -m showme clarify sales.csv "Average revenue per customer" --llama-port 8788 --out result.xlsx` produce un libro con formulas y pruebas verificables.
- Integracion en un pipeline interno de hojas de calculo: como endpoint compatible con `/v1/chat/completions`, el modelo se puede invocar desde scripts o servicios propios que necesiten interpretaciones estructuradas de consultas sobre tablas.
- Prototipado de interfaz web de clarificacion: con `python -m showme.web --llama-port 8788` y la UI en `http://127.0.0.1:8765/`, se valida el flujo completo de pegar una tabla, invoke al modelo y elegir interpretacion.
- Filtrado de preguntas no soportadas: el modelo devuelve lista vacia cuando una pregunta queda fuera de su alcance (agregado escalar o expresion aritmetica sobre una sola tabla), lo que sirve como senal para derivar la consulta a otro sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta un smoke run local (`job_035`, commit ShowMe `6fce743`) en el que una clarificacion scriptada exporto un libro y dos pruebas registradas pasaron en el evaluador de ShowMe, y advierte que los numeros de precision del modelo sin cuantizar no son directamente aplicables al modelo cuantizado.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; al ser Q8_0 con un archivo de 1.646.572.704 bytes, la huella de pesos ronda 1.6 GB y puede ejecutarse en CPU.
- GPU recomendadas: no disponible; el ejemplo oficial arranca con `--n-gpu-layers 0`, es decir, sin capas en GPU.
- Cabe en GPU de consumo: no se documenta, pero por tamano y cuantizacion es plausible en GPU de consumo aunque la model card no lo confirma.
- Opciones de despliegue: `llama-server` de llama.cpp (release b13747) con `-m showme-1.5b-v3-q8_0.gguf -c 4096 -t 4 --n-gpu-layers 0 --host 127.0.0.1 --port 8788 --cors-origins localhost`; otras herramientas compatibles con GGUF no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| showme-1.5b-v3-gguf (este) | 1.543.714.304 | 4096 (valor de ejemplo; maximo no disponible) | Sin benchmarks publicados; smoke run local reportado | Apache 2.0 | Hugging Face |
| jke-kang/showme-1.5b-v3 | no disponible | no disponible | no disponible | Apache 2.0 (segun la card base) | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct (modelo base upstream) | 1.5B (aproximadamente) | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos suficientes para comparar rendimiento o contexto con alternativas.

## Limitaciones y advertencias

- La cuantizacion y la eleccion de runtime pueden cambiar las respuestas; los numeros de precision del modelo sin cuantizar no aplican directamente.
- El modelo propone interpretaciones, no respuestas finales; el significado pretendido puede faltar y programas validos pueden ser incorrectos aunque pasen algunas pruebas. Es necesario verificar el resultado de forma independiente.
- Alcance limitado: un agregado escalar o una expresion aritmetica sobre una sola tabla; no es automatizacion general de hojas de calculo.
- El prompt de ejemplo (`example.json`) no valida ni ejecuta programas por si solo.
- Riesgo de alucinacion inherente a un modelo de 1.5B afinado sobre datos sinteticos; no se documentan sesgos conocidos ni evaluaciones de robustez.
- Idiomas soportados no documentados; no hay garantia de comportamiento fuera del dominio de la tabla y del formato JSON de interpretaciones.
- El servidor local recibe la pregunta y los datos de muestra y puede registrarlos o almacenarlos en cache; se recomienda usar solo un servidor local de confianza en la propia maquina y detener los procesos tras el uso.
- Licencia Apache 2.0: se deben consultar LICENSE y NOTICE para atribucion y modificaciones.
- El repositorio registra 0 descargas en el momento de la consulta, por lo que el modelo carece de validacion comunitaria extensa.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/jke-kang/showme-1.5b-v3-gguf
- Modelo base ShowMe-1.5B-v3: https://huggingface.co/jke-kang/showme-1.5b-v3
- Modelo upstream Qwen2.5-Coder-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Release de llama.cpp b13747: https://github.com/ggml-org/llama.cpp/releases/tag/b13747
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
