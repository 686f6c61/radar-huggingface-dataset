# Nanthasit/sakthai-coder-1.5b

## Resumen

`Nanthasit/sakthai-coder-1.5b` es un repositorio de Hugging Face que publica una copia en formato GGUF del modelo Qwen2.5-Coder-1.5B-Instruct de Alibaba Cloud, concretamente el archivo `qwen2.5-coder-1.5b-instruct-q4_k_m.gguf` (1,1 GB). El autor del repositorio, Nanthasit (bajo la marca "House of Sak"), aclara en la propia model card que no ha entrenado ni ajustado el modelo: el archivo es idéntico byte a byte al publicado por Qwen en `Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF`. Según la model card, una versión anterior de la página lo describía erróneamente como un modelo ajustado propio, con datos y puntuaciones de SakThai, y la corrección se aplicó el 25 de diciembre de 2026.

El modelo subyacente es un transformer causal de 1.777.088.000 parámetros, orientado a generación de código y a instrucciones conversacionales, con cuantización Q4_K_M para ejecución en CPU o GPU de gama baja mediante llama.cpp. Su relevancia práctica es la de un punto de partida ligero y de licencia Apache 2.0 para autocompletado, explicación y generación de código en portátiles, con un tamaño de repositorio de 1,2 GB y 2.987 descargas registradas en el momento de la consulta.

Al tratarse de una redistribución, las capacidades reales dependen del modelo base Qwen2.5-Coder-1.5B-Instruct. La model card del repositorio no documenta arquitectura interna, datos de entrenamiento ni resultados de benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (modelo base: Qwen2.5-Coder-1.5B-Instruct); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 1.777.088.000 (1,78 B) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible en la model card; el ejemplo de ejecucion usa `-c 4096` |
| Tipos de cuantizacion | GGUF Q4_K_M (archivo `qwen2.5-coder-1.5b-instruct-q4_k_m.gguf`, 1,1 GB) |
| Idiomas soportados | Ingles (`en`); el codigo fuente suele ser multilingue por naturaleza |
| Licencia | Apache 2.0 (heredada de Qwen) |
| Formato de pesos | GGUF (libreria `gguf`) |

## Arquitectura y entrenamiento

El repositorio no contiene detalles propios de arquitectura ni de entrenamiento: es una copia cuantizada del modelo base de Qwen. La unica informacion tecnica verificable es que se trata de un transformer causal de 1,78 mil millones de parametros, cuantizado en Q4_K_M, con el tag `base_model_relation: quantized` y orientado a `text-generation` conversacional (`conversational`, `endpoints_compatible`).

La model card indica explicamente que el archivo es identico al publicado por Qwen y que el autor no ha realizado ajuste fino. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF, DPO u otras). Para obtener esa informacion habria que consultar la model card del modelo base.

## Capacidades

- Generacion de texto y finalizacion de codigo, segun la descripcion del autor: "pequenas completaciones y explicaciones de codigo en un portatil".
- Modo conversacional (tag `conversational`), con soporte de plantilla de chat via `--jinja` en `llama-server`.
- Generacion de codigo asistida: el modelo base es de la familia Qwen2.5-Coder, orientada a escritura y explicacion de codigo.
- Ejecucion compatible con endpoints (`endpoints_compatible`), lo que facilita servir el modelo detras de APIs compatibles con OpenAI.
- Capacidades multilingues: la model card solo declara ingles como idioma.
- Tool calling: la model card remite a otro modelo del mismo autor (`Nanthasit/sakthai-context-3b-merged-v8.1`) para funciones de llamada a herramientas, por lo que no se garantiza esta capacidad en esta copia.
- Capacidades multimodales (vision, audio) y modo de razonamiento explicito: no disponibles.

## Casos de uso

- Asistente de autocompletado en IDE o editor local: el archivo Q4_K_M de 1,1 GB puede ejecutarse con `llama-server` o `llama.cpp` en un portatil y servir sugerencias linea a linea, aprovechando su tamano reducido para baja latencia en CPU.
- Explicacion de fragmentos de codigo: con una ventana practica de 4096 tokens (segun el ejemplo de la model card), el modelo puede resumir funciones, comentar bloques o describir errores en un entorno de desarrollo local sin conexion.
- Generacion de tests unitarios en pipelines ligeros: el modelo puede proponer casos de prueba a partir de una funcion dada y validarse despues en un paso de CI; su licencia Apache 2.0 permite integrarlo sin restricciones de licencia.
- Prototipado de scripts de automatizacion: util para generar pequenos scripts de shell, Python o SQL en tareas de administracion repetitivas, dado su caracter instructivo y su bajo coste de despliegue.
- Servidor de API local compatible con OpenAI: al ser `endpoints_compatible`, puede exponerse detras de una capa de compatibilidad para pruebas de integracion de aplicaciones que consumen un endpoint de chat.
- Educacion y aprendizaje de programacion: en entornos educativos con recursos limitados, un modelo de 1,5 B cuantizado permite experimentar con tecnicas de cuantizacion, plantillas de chat y despliegue en llama.cpp en equipos modestos.
- Evaluacion de cuantizaciones: como el archivo es una copia directa de Qwen, sirve como referencia para comparar la calidad de Q4_K_M frente a otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni similares; una version anterior de la pagina atribuia puntuaciones propias que la propia model card desmiente.

## Requisitos de hardware

- VRAM estimada: alrededor de 1,1-1,5 GB para el archivo Q4_K_M en inferencia aislada; con contexto de 4096 tokens y overhead de KV cache conviene reservar 2-3 GB.
- GPU recomendadas: no especificadas en la model card. Por tamano, cualquier GPU consumer con al menos 4 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060, RTX 4070 o RTX 4090 pueden moverlo sobradamente. GPUs de datacenter (A100, H100) no son necesarias y estan sobredimensionadas.
- Cabe en GPU consumer: si, incluidas GPUs integradas y portatiles con 4 GB o mas; tambien funciona en CPU.
- Opciones de despliegue: llama.cpp (`llama-server -m qwen2.5-coder-1.5b-instruct-q4_k_m.gguf -c 4096 --jinja`), y por compatibilidad de formato GGUF, Ollama y otros motores basados en llama.cpp. vLLM y TGI no son los formatos naturales de este repositorio (requieren safetensors del modelo base).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `Nanthasit/sakthai-coder-1.5b` | 1,78 B | No disponible (ejemplo con 4096) | Apache 2.0 | GGUF en Hugging Face, 2.987 descargas | Copia cuantizada Q4_K_M del base |
| `Qwen/Qwen2.5-Coder-1.5B-Instruct` | 1,78 B | No disponible en la informacion proporcionada | Apache 2.0 | Modelo base oficial en Hugging Face | Recomendado por la model card para proyectos nuevos |
| `Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF` | 1,78 B | No disponible en la informacion proporcionada | Apache 2.0 | GGUF oficial de Qwen | Origen byte a byte del archivo publicado aqui |
| `Nanthasit/sakthai-context-3b-merged-v8.1` | 3 B | No disponible | No disponible | Hugging Face | Recomendado por el autor para tool calling |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al ser una copia del modelo base, heredara los sesgos de Qwen2.5-Coder en lo relativo a idiomas y dominio de entrenamiento.
- Riesgo de alulcinacion: relevante en explicaciones tecnicas y en generacion de codigo; conviene validar y ejecutar el codigo generado en entornos controlados.
- Limitaciones de contexto: la model card no declara la ventana nativa; el ejemplo de ejecucion usa 4096 tokens, por lo que no debe asumirse un contexto mayor sin verificar el base.
- Idioma: la model card solo declara ingles; el rendimiento en castellano no esta verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, con obligaciones de atribucion y aviso de licencia.
- Caveat de procedencia: el propio autor aclara que una version anterior de la pagina atribuia datos inexactos (ajuste fino, datos de entrenamiento y puntuaciones). Para proyectos nuevos, usar la pagina de Qwen.
- Tool calling: el autor redirige a otro modelo de su familia para esta capacidad, por lo que no se recomienda usar esta copia como motor de agentes.
- Estado de mantenimiento: la model card sugiere mantener el repositorio solo por compatibilidad con enlaces existentes.

## Enlaces

- [Repositorio en Hugging Face: Nanthasit/sakthai-coder-1.5b](https://huggingface.co/Nanthasit/sakthai-coder-1.5b)
- [Modelo base Qwen2.5-Coder-1.5B-Instruct-GGUF](https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF)
- [SakThai 3B v8.1 (recomendado por el autor para tool calling)](https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1)
- [Coleccion SakThai Model Family](https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02)
- [SakThai Leaderboard (Space)](https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard)
