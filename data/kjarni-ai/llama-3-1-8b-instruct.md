# kjarni-ai/Llama-3.1-8B-Instruct

## Resumen

Llama-3.1-8B-Instruct para Kjarni es un reempaquetado del modelo original de Meta, `meta-llama/Llama-3.1-8B-Instruct`, publicado por el proyecto kjarni-ai para su uso con la libreria nativa Kjarni. No introduce ningun cambio en los pesos: el autor declara que todos los ficheros son identicos byte a byte a los del repositorio oficial de Meta (revision `0e9e39f249a16976918f6564b8830bc894c89659`), salvo el README, un fichero `NOTICE` y una copia del GGUF de cuantizacion Q4_K_M de bartowski. El objetivo es ofrecer un punto de descarga sin necesidad de cuenta ni token de Hugging Face.

El modelo subyacente es un transformer denso de 8.030.261.248 parametros, ajustado para dialogo y publicado por Meta en julio de 2024, con una ventana de contexto de hasta 128.000 tokens y soporte oficial para ocho idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes. Es un modelo de proposito general orientado a conversacion, generacion de texto y tareas de instrucciones.

Su relevancia practica reside en el empaquetado: la libreria Kjarni permite ejecutarlo sin runtime de Python ni servicio en la nube, con bindings en Python, Rust, C#, C++ (C++23) y Go, y con la opcion de usar pesos de 4 bits en CPU. El repositorio ocupa 21,0 GB y el modelo completo ronda los 16 GB, descargandose en el primer uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | Pesos completos en safetensors y GGUF Q4_K_M (bartowski) |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Llama 3.1, con 8.000 millones de parametros y una ventana de contexto de 128.000 tokens. La model card de este repositorio no aporta detalles adicionales sobre la arquitectura interna ni sobre el proceso de entrenamiento: remite explicitamente a la model card oficial de Meta para datos de entrenamiento, benchmarks, uso previsto y evaluaciones de seguridad. Por tanto, el numero de tokens de entrenamiento, la composicion del dataset y las tecnicas de alineacion (RLHF, DPO u otras) no estan disponibles en la informacion proporcionada.

La unica innovacion tecnica destacable de este repositorio no esta en el modelo, sino en el empaquetado: la libreria Kjarni carga los pesos sin Python y ofrece una ruta de inferencia nativa en varios lenguajes, con soporte para GPU (`--gpu` o `device="gpu"`) y para pesos de 4 bits en CPU (`--gguf` o `quantized=True`). El GGUF incluido es la cuantizacion Q4_K_M de bartowski, copiada sin modificaciones desde `bartowski/Meta-Llama-3.1-8B-Instruct-GGUF` en la revision `bf5b95e96dac0462e2a09145ec66cae9a3f12067`.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo chat.
- Seguimiento de instrucciones y respuesta a preguntas de proposito general.
- Razonamiento basico y tareas de conocimiento general (heredado del modelo de Meta).
- Generacion de codigo y explicaciones tecnicas (el ejemplo de la model card responde a una pregunta sobre tablas hash).
- Soporte multilingue oficial en ocho idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes.
- Contexto largo de hasta 128.000 tokens para documentos extensos o historiales de conversacion amplios.
- Ejecucion local sin cuenta de Hugging Face ni servicio en la nube, mediante la libreria Kjarni.
- Integracion en Python, Rust, C#, C++23 y Go a traves de los bindings de Kjarni.
- Soporte de tool calling, function calling, agentes o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno con contexto de hasta 128.000 tokens, lo que permite mantener historiales largos sin truncar. Es adecuado para aplicaciones de escritorio o herramientas internas que requieran privacidad y no quieran depender de una API en la nube.
- Despliegue sin Python en entornos embebidos o de sistema: gracias a los bindings de Kjarni en Rust, C++, C# y Go, puede integrarse en servicios nativos o aplicaciones de escritorio donde un runtime de Python seria un lastre.
- Procesamiento de documentos largos: con 128.000 tokens de contexto puede resumir, extraer informacion o responder preguntas sobre contratos, informes o manuales tecnicos en una sola pasada.
- Atencion al cliente automatizada en varios idiomas: el soporte oficial de espanol, aleman, frances, italiano, portugues, hindi y tailandes permite atender usuarios en esas lenguas con un unico modelo.
- Generacion y explicacion de codigo: util para asistentes de programacion locales, generacion de fragmentos y explicaciones tecnicas, con la ventaja de ejecutarse en hardware propio.
- Prototipado rapido con cuantizacion en CPU: usando el GGUF Q4_K_M y `quantized=True`, se puede probar el modelo en equipos sin GPU dedicada antes de escalar a inferencia con pesos completos.
- Educacion y tutoria: respuestas explicativas en varios idiomas para plataformas de aprendizaje que necesiten ejecucion on-premise.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card oficial de Meta para los datos de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia con pesos completos (fp16/bf16): en torno a 16 GB, coherente con el tamano del modelo indicado en la model card.
- VRAM estimada con cuantizacion Q4_K_M: aproximadamente 5-6 GB, al ser una cuantizacion de 4 bits de un modelo de 8.000 millones de parametros.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, los pesos completos requieren GPU con al menos 16-24 GB de memoria; la cuantizacion de 4 bits cabe en GPU de consumo con 8 GB o mas.
- Cabe en GPU de consumo: si, con la cuantizacion Q4_K_M; con pesos completos depende de la VRAM disponible.
- Opciones de despliegue: libreria Kjarni (CLI, Python, Rust, C#, C++23, Go). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles. La model card solo indica que los pesos de 4 bits generan mas rapido en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kjarni-ai/Llama-3.1-8B-Instruct (este) | 8.030.261.248 | 128.000 tokens | Llama 3.1 Community License | Hugging Face, via Kjarni |
| meta-llama/Llama-3.1-8B-Instruct | 8.000 millones | 128.000 tokens | Llama 3.1 Community License | Hugging Face (requiere cuenta/token) |
| bartowski/Meta-Llama-3.1-8B-Instruct-GGUF | 8.000 millones | 128.000 tokens | Llama 3.1 Community License | Hugging Face (solo GGUF) |

Las tres variantes contienen el mismo modelo subyacente; las diferencias estan en el empaquetado, el formato de pesos y el metodo de acceso. No se dispone de datos de benchmarks para comparar rendimiento numerico.

## Limitaciones y advertencias

- El repositorio no modifica el modelo: cualquier sesgo, riesgo de alucinacion o limitacion del Llama-3.1-8B-Instruct original se hereda sin cambios.
- No se han publicado evaluaciones de sesgo, seguridad o alucinacion en la informacion proporcionada; hay que consultar la model card de Meta.
- El soporte multilingue oficial se limita a los ocho idiomas listados; el rendimiento en otras lenguas no esta garantizado.
- La licencia Llama 3.1 Community License impone condiciones al uso comercial y obliga a cumplir la Acceptable Use Policy de Meta (`USE_POLICY.md`); no es una licencia permisiva tipo Apache o MIT.
- Kjarni y este hosting no estan afiliados ni respaldados por Meta, segun la propia model card.
- La cuantizacion Q4_K_M introduce perdida de precision respecto a los pesos completos; conviene validar la calidad en la tarea concreta antes de usarla en produccion.
- El repositorio tiene un volumen de descargas bajo (496) y cero likes en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad.
- El modelo completo ronda los 16 GB y el repositorio 21,0 GB, lo que exige espacio en disco y ancho de banda considerables en la primera descarga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/Llama-3.1-8B-Instruct
- Modelo base oficial: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- GGUF de origen (bartowski): https://huggingface.co/bartowski/Meta-Llama-3.1-8B-Instruct-GGUF
- Documentacion y web de Kjarni: https://kjarni.ai
- Script de instalacion de Kjarni: https://kjarni.ai/install.sh
