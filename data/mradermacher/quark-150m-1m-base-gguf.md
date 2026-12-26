# mradermacher/Quark-150M-1M-Base-GGUF

## Resumen

Quark-150M-1M-Base-GGUF es la coleccion de cuantizaciones en formato GGUF generada por mradermacher a partir del modelo base empero-ai/Quark-150M-1M-Base, un modelo de lenguaje pequeno orientado a investigacion. El modelo original cuenta con aproximadamente 165 millones de parametros (165.254.560 segun los metadatos del Hub) y se distribuye bajo licencia Apache 2.0, lo que facilita tanto su uso academico como su integracion en experimentos de produccion.

La relevancia de esta publicacion radica en que traduce un modelo base de 150M de parametros a una docena de formatos GGUF con tamanos que van de 0,2 GB a 0,4 GB, permitiendo ejecutar el modelo en CPU o en GPUs de gama consumer con muy pocos recursos. El nombre del modelo sugiere una ventana de contexto de aproximadamente 1 millon de tokens (el sufijo "1M"), aunque la model card no proporciona detalles tecnicos explicitos sobre arquitectura, datos de entrenamiento o capacidades.

Esta ficha describe la version cuantizada; para conocer la arquitectura interna, los datos de entrenamiento y el rendimiento del modelo original es necesario consultar la ficha de empero-ai/Quark-150M-1M-Base, de la que esta publicacion solo hereda los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no disponible en detalle; el repo base usa `custom_code`) |
| Parametros totales | 165.254.560 (~165M) |
| Parametros activos | no disponible (no es un MoE segun la informacion disponible) |
| Longitud de contexto | no disponible explicitamente; el nombre "1M" sugiere contexto de 1 millon de tokens, sin confirmar en la ficha |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con cuantizacion estatica, `quantize_version: 2`, salida `output_tensor_quantised: 1`) |
| Tamano del repositorio | 1,6 GB (incluye todos los archivos GGUF) |
| Libreria | transformers (modelo original); GGUF compatible con llama.cpp/all-MiniML |
| Uso previsto | Generacion de texto base (etiqueta `conversational` en el Hub, aunque el modelo original es "Base") |

## Arquitectura y entrenamiento

La informacion disponible no incluye detalles sobre la arquitectura interna del modelo original: se desconoce si emplea atencion estandar, atencion eficiente, mecanismos lineales o alguna variante hibrida. El repositorio base utiliza la bandera `custom_code` en transformers, lo que indica que el modelo requiere codigo personalizado para cargarse en ese framework. El nombre "Quark-150M-1M-Base" sugiere un modelo base de 150 millones de parametros con una ventana de contexto de 1 millon de tokens, pero no hay confirmacion en la ficha.

Tampoco se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo tecnicas de alineacion (RLHF, DPO, SFT) o innovaciones tecnicas como decodificacion especulativa. Los archivos GGUF de esta publicacion son cuantizaciones estaticas (no imatrix ni weighted quants), segun indica el autor, lo que significa que la calidad por bit puede ser inferior a la de cuantizaciones con matriz de importancia.

## Capacidades

- Generacion de texto en ingles (etiqueta `language: en`; no se confirma soporte multilingue).
- Modelo base (sufijo "Base"), no ajustado para seguimiento de instrucciones final.
- Etiqueta `conversational` en el Hub, lo que implica que puede usarse en formato de conversacion, aunque el modelo original no se presenta como chat.
- Capacidad de razonamiento: no disponible en la informacion proporcionada.
- Generacion de codigo: no disponible en la informacion proporcionada.
- Matematicas: no disponible en la informacion proporcionada.
- Vision: no disponible; el modelo es solo de texto.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multipaso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, audio, etc.): no disponible en la informacion proporcionada.
- Contexto de 1M de tokens: sugerido por el nombre, no confirmado en la ficha.

## Casos de uso

- Experimentacion academica con modelos de lenguaje pequenos: los archivos GGUF permiten cargar el modelo en una CPU domestica con 0,2-0,4 GB de RAM, lo que facilita reproducir experimentos de investigacion sobre modelos de 150M en equipos modestos.
- Pruebas de inferencia en el borde (edge): al ocupar menos de 0,5 GB de almacenamiento, el modelo puede probarse en dispositivos con recursos limitados (Raspberry Pi, mini-PC, telefonos) para evaluar la viabilidad de tareas de generacion de texto local.
- Desarrollo y depuracion de pipelines de llama.cpp: los quants de este modelo sirven como banco de pruebas rapido para integrar GGUF en aplicaciones, dado su bajo coste de descarga y ejecucion.
- Evaluacion de tecnicas de cuantizacion: al ofrecer una escala completa de Q2_K a f16, el modelo permite comparar la degradacion de perplejidad y calidad entre niveles de cuantizacion en un modelo pequeno y rapido.
- Generacion de texto base para investigacion sobre prompts: con un modelo de 150M se pueden estudiar efectos de longitud de prompt y tecnicas de few-shot sin incurrir en costes de GPU elevados.
- Integracion en demos de bajo coste: gracias a su licencia Apache 2.0 y a los formatos GGUF, puede incluirse en demos publicas de chatbots o completado de texto sin restricciones de licencia ni requisitos de hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha de cuantizacion no incluye datos de MMLU, HumanEval, GSM8K ni de perplejidad, y el modelo base tampoco aparece con metricas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,2 GB (Q2_K/Q3_K) y 0,4 GB (f16) segun el archivo GGUF elegido.
- GPU recomendadas: practicamente cualquier GPU con al menos 1 GB de VRAM; el modelo cabe sin problemas en RTX 2060, RTX 3060, RTX 4090, A100 o H100. En CPU se puede ejecutar con 8-16 GB de RAM del sistema.
- Cabe en GPU consumer: si, en todas las GPU consumer recientes e incluso en integradas; es un modelo de menos de 500 MB.
- Opciones de despliegue: llama.cpp, Ollama (se puede importar como GGUF), LM Studio, y cualquier runtime compatible con GGUF; el modelo original se puede cargar en transformers con `trust_remote_code=True` por la bandera `custom_code`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; no obstante, por su tamano (150M parametros) cabria esperar decenas o cientos de tokens por segundo en CPU moderna con Q4_K_M.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible y no hay datos de rendimiento del modelo para comparar con alternativas. Las alternativas mas proximas por tamano y categoria (modelos de 100-200M en GGUF) son SmolLM-135M, Qwen2.5-0.5B o Llama-3.2-1B, pero no hay informacion sobre el rendimiento relativo de Quark-150M-1M-Base frente a ellos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Quark-150M-1M-Base-GGUF | ~165M | 1M (no confirmado) | Apache 2.0 | GGUF publico | no disponible |
| SmolLM-135M | 135M | no disponible en esta ficha | Apache 2.0 | GGUF publico | no disponible |
| Qwen2.5-0.5B | 0.5B | 32K aprox. | Apache 2.0 | GGUF publico | no disponible |
| Llama-3.2-1B | 1B | 128K | Llama 3.2 | GGUF publico | no disponible |

## Limitaciones y advertencias

- El modelo original es "Base": no esta afinado para seguimiento de instrucciones, por lo que puede responder a prompts con texto generico o repetitivo.
- Solo soporta ingles; no se garantiza comportamiento adecuado en castellano.
- Es un modelo de 150M de parametros, con una capacidad de razonamiento muy limitada en comparacion con modelos de 7B o superiores.
- La ventana de contexto de 1M de tokens sugerida por el nombre no esta confirmada en la ficha; ademas, en modelos tan pequenos es comun que el rendimiento degrade mucho antes de alcanzar contextos tan largos.
- Riesgo de alucinacion: al ser un modelo base pequeno, puede generar contenido factualmente incorrecto con alta frecuencia.
- Cuantizaciones estaticas sin imatrix: segun el autor, "weighted/imatrix quants seem not to be available"; los quants Q2_K y Q3_K pueden degradar notablemente la calidad.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones de campo de uso, pero no elimina las limitaciones tecnicas citadas.
- En produccion, conviene validar calidad con evaluaciones especificas del dominio; no hay benchmarks publicados que respalden su uso en tareas criticas.

## Enlaces

- Repositorio Hugging Face (cuantizaciones GGUF): https://huggingface.co/mradermacher/Quark-150M-1M-Base-GGUF
- Modelo base original: https://huggingface.co/empero-ai/Quark-150M-1M-Base
- Pagina de conveniencia del autor (overview y descargas): https://hf.tst.eu/model#Quark-150M-1M-Base-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Preguntas frecuentes y solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Reflexiones sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Web del autor (nethype GmbH): https://www.nethype.de/
