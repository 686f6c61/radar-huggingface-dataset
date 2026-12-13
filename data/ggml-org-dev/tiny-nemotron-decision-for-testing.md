# ggml-org-dev/tiny-nemotron-decision-for-testing

## Resumen

tiny-nemotron-decision-for-testing es un modelo sintetico publicado por la organizacion ggml-org-dev con el unico proposito de servir como banco de pruebas para el software de inferencia llama.cpp. No es un modelo entrenado: sus pesos son aleatorios y su salida es ruido sin sentido, tal como advierte explicitamente su model card. Su valor, por tanto, no esta en las capacidades cognitivas sino en reproducir el diseno de ficheros y la estructura de pesos que llama.cpp espera encontrar en el checkpoint real NVIDIA Nemotron 3.5 Decision 8B, un modelo cuyo checkpoint no es publico.

El modelo imita el esquema de un clasificador de decision basado en un encoder Ministral 3 bidireccional, con etiquetas de decision y temperaturas definidas en `decision.json`, una plantilla de prompt en `decision_template.jinja`, un token de mascara al final del prompt y un token de fin de estado. Con 16.851.264 parametros y un repositorio de 0,1 GB, su tamano esta calibrado para ejecutarse en pipelines de integracion continua sin consumir recursos significativos.

Es relevante unicamente para desarrolladores que trabajen en el soporte de la familia Nemotron Decision dentro de llama.cpp o en herramientas de conversion GGUF: permite validar `convert_hf_to_gguf.py` y `llama-server` contra una arquitectura realista sin depender de un checkpoint privado. Cualquier otro uso esta desaconsejado por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional tipo Ministral 3 (etiqueta `ministral3`), con cabecera de decision |
| Parametros totales | 16.851.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens de entrada (segun la model card) |
| Tipos de cuantizacion | no disponible (existe version GGUF en repo aparte) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF en repositorio separado |

## Arquitectura y entrenamiento

La arquitectura declarada es un encoder Ministral 3 bidireccional con 2 capas, dimension oculta de 64, 2 cabezas de atencion, 1 cabeza KV, dimension de cabeza 32, FFN de 128 y vocabulario de 131.072 tokens. Sobre esa base se anade una cabecera de decision que emite 512 etiquetas de un solo token (las letras mayusculas seguidas de fragmentos alfanumericos cortos del vocabulario), con capacidad para hasta 512 preguntas y 8192 tokens de entrada. El tokenizador procede de mistralai/Ministral-3-8B-Base-2512, con `<SPECIAL_20>` como token de mascara y `<SPECIAL_21>` como token de fin de estado.

No existe entrenamiento real: los pesos se generan aleatoriamente mediante el script `make_tiny_nemotron_decision.py`. Los ficheros `decision.json` y `decision_template.jinja` no se copian del modelo original, sino que se redactan para coincidir con lo que esperan `convert_hf_to_gguf.py` y `llama-server`. No hay datos de preentrenamiento, RLHF ni DPO, y no se documenta ninguna innovacion tecnica mas alla de la replicacion del layout.

## Capacidades

- Generacion de texto: no aplicable; la salida es ruido aleatorio por diseno.
- Razonamiento, codigo y matematicas: no aplicable.
- Clasificacion por etiquetas de decision: estructura presente (512 etiquetas de un token), pero sin semantica aprendida.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: token de mascara y token de fin de estado para el flujo de decision; plantilla de prompt en Jinja.

## Casos de uso

- Pruebas de integracion continua en llama.cpp: ejecutar el pipeline completo de carga, tokenizacion y decodificacion con un modelo de 0,1 GB que reproduce la estructura de Nemotron Decision, sin coste de GPU significativo.
- Validacion de `convert_hf_to_gguf.py`: comprobar que la conversion de safetensors a GGUF maneja correctamente la arquitectura `ministral3` con cabecera de decision y los metadatos asociados.
- Pruebas de `llama-server`: verificar el arranque del servidor, la carga de `decision.json`, la aplicacion de `decision_template.jinja` y el manejo de los tokens especiales de mascara y fin de estado.
- Desarrollo de parsers de etiquetas de decision: validar que el codigo cliente interpreta correctamente las 512 etiquetas de un solo token y las temperaturas asociadas.
- Pruebas de regresion en cambios de tokenizador: al usar el tokenizador de Ministral 3, permite detectar roturas en el manejo de vocabularios de 131.072 entradas y tokens especiales.
- Docencia y experimentacion con formatos GGUF: ejemplo minimo y reproducible para quienes estudian el formato de pesos y los metadatos de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un modelo con pesos aleatorios, cualquier metrica de calidad carece de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquier cuantizacion razonable, dado el tamano de 16,85 M de parametros (unos 34 MB en fp16).
- GPU recomendadas: cualquier GPU consumer; tambien funciona en CPU sin problema.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090, etc.) y en entornos sin GPU.
- Opciones de despliegue: llama.cpp y `llama-server` son el destino previsto; la version GGUF esta en el repositorio enlazado. Otras herramientas no estan documentadas.
- Latencia y throughput: no disponibles; al ser un modelo de juguete, seran muy bajos en terminos absolutos pero irrelevantes para su proposito.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-nemotron-decision-for-testing | 16,85 M | 8192 | Pruebas de software (pesos aleatorios) | Apache 2.0 | Publico en HF |
| NVIDIA Nemotron 3.5 Decision 8B | ~8 B (no confirmado) | no disponible | Clasificador de decision real | no disponible | Checkpoint no publico |
| mistralai/Ministral-3-8B-Base-2512 | ~8 B | no disponible | Modelo base de lenguaje | Apache 2.0 | Publico en HF |

La comparacion con alternativas de la misma categoria (modelos de prueba para llama.cpp) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Pesos aleatorios: la salida es ruido sin sentido; el propio autor prohibe cualquier uso distinto de las pruebas de software.
- No reproduce el comportamiento del modelo real: `decision.json` y `decision_template.jinja` se redactaron para coincidir con lo que esperan las herramientas, no se copiaron del checkpoint original.
- Sin datos de sesgo, alucinacion o calidad: no aplica ni se ha documentado nada al respecto.
- Contexto limitado a 8192 tokens de entrada y 512 preguntas maximas por el diseno del banco de pruebas.
- Licencia Apache 2.0 permite uso comercial del codigo y los pesos, pero el tokenizador subyacente procede de Ministral 3 de Mistral AI bajo la misma licencia; conviene revisar los terminos de ese modelo si se redistribuye.
- No apto para produccion bajo ninguna circunstancia: es una herramienta de CI, no un modelo desplegable.

## Enlaces

- Repositorio principal: https://huggingface.co/ggml-org-dev/tiny-nemotron-decision-for-testing
- Version GGUF: https://huggingface.co/ggml-org-dev/tiny-nemotron-decision-for-testing-GGUF
- Tokenizador de origen: https://huggingface.co/mistralai/Ministral-3-8B-Base-2512
- Script de generacion: `make_tiny_nemotron_decision.py` (incluido en el repositorio)
- Licencia: `LICENSE` (Apache 2.0) en el repositorio
