# langrad/qwen2.5-coder-0.5b-4bit

## Resumen

`langrad/qwen2.5-coder-0.5b-4bit` es una copia cuantizada a 4 bits de `Qwen/Qwen2.5-Coder-0.5B-Instruct`, el modelo de generacion de codigo de 0,5 mil millones de parametros desarrollado por el equipo Qwen de Alibaba Cloud. El modelo original se entreno para responder preguntas de programacion y asistir en tareas de generacion y completado de codigo; esta version, preparada por Langrad, reduce el almacenamiento de pesos de 988 MB a 352 MB para ejecutarse en equipos pequenos y dentro de un navegador web.

La cuantizacion aplicada es de tipo Q4_0: cada 32 pesos contiguos de una fila comparten una escala y cada peso se representa con 4 bits, mientras que la tabla de tokens se mantiene en 8 bits. No se ha realizado ningun entrenamiento ni modificacion adicional de los pesos: unicamente cambia el formato de almacenamiento.

Su relevancia actual reside en que permite ejecutar un asistente de codigo conversacional en hardware muy limitado (Mac con chip M4, equipos consumer, o directamente en el navegador mediante la aplicacion de Langrad), distribuyendose en GGUF para Ollama, llama.cpp y LM Studio, ademas de un archivo safetensors con el formato propio de Langrad. La licencia es Apache-2.0, igual que la del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen2.5-Coder-0.5B-Instruct); detalles completos no disponibles en la informacion proporcionada |
| Parametros totales | 494.032.768 (segun metadatos del Hub, pesos completos del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits, esquema Q4_0 (bloques de 32 pesos con una escala compartida; tabla de tokens en 8 bits) |
| Idiomas soportados | No disponibles; el autor indica que el modelo rinde mejor en ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`qwen2.5-coder-0.5b-4bit.gguf`, 352 MB) y safetensors con layout propio de Langrad (`langrad/model.safetensors`, 346 MB); este ultimo no es legible por la libreria Transformers |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base `Qwen/Qwen2.5-Coder-0.5B-Instruct` (version `ea3f2471cf1b1f0db85067f1ef93848e38e88c25`), desarrollado por el equipo Qwen de Alibaba Cloud. Langrad no ha entrenado ni ajustado el modelo: la unica transformacion es la cuantizacion de los pesos a 4 bits mediante la herramienta `langrad models shrink`, incluida en su repositorio de codigo abierto. En ese esquema, cada bloque de 32 pesos adyacentes de una fila comparte una escala y cada peso se almacena como un entero de 4 bits multiplicado por dicha escala; la tabla de palabras permanece en 8 bits.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo original. El autor advierte de que la cuantizacion introduce perdida de calidad: como referencia, en copias cuantizadas de Qwen3 1.7B sobre 78 pequenos bugs en Rust, el original resolvio 24, la copia en 8 bits 21 y la copia en 4 bits 16. El modelo cuantizado no cambia el perfil conversacional ni la plantilla de chat, que se distribuye en el archivo `Modelfile`.

## Capacidades

- Generacion de texto conversacional orientada a preguntas de programacion.
- Generacion y completado de codigo, incluida la creacion de funciones documentadas (por ejemplo, en Python).
- Razonamiento basico y respuesta en lenguaje natural corto y factual (el autor verifico la respuesta a la pregunta sobre la capital de Francia).
- Soporte de conversacion multi-turno segun la plantilla de chat definida en el `Modelfile`.
- Compatibilidad con el pipeline `text-generation` y con endpoints compatibles (`endpoints_compatible`).
- Etiquetas think (no se ha confirmado si el modelo base las utiliza; la model card no las menciona explicitamente).
- No disponible: soporte de tool calling, function calling, agentes, vision o audio. Nicht se documenta en la informacion proporcionada.

## Casos de uso

- Asistencia de programacion en local para portatiles y equipos sin GPU dedicada: el modelo ocupa 352 MB y puede cargarse en CPU con llama.cpp u Ollama, sirviendo como autocompletado o chatbot de codigo sin conexion a internet.
- Ejecucion dentro del navegador: la aplicacion web de Langrad carga esta copia directamente en el dispositivo del usuario, habilitando un asistente de codigo con privacidad total en entornos donde no se permite enviar codigo a servicios externos.
- Integracion en herramientas de escritorio tipo IDE ligero o plugins: al ser compatible con GGUF y con la interfaz de Ollama, puede embeberse como backend de bajo consumo para sugerencias de funciones y explicaciones de fragmentos de codigo.
- Educacion y aprendizaje de programacion: el modelo responde dudas concretas de sintaxis y explica codigo en conversaciones cortas, con coste de inferencia minimo y ejecucion en hardware de aula.
- Prototipado rapido de asistentes conversacionales especializados en codigo: al distribuirse con `Modelfile`, puede desplegarse en segundos con `ollama create` para pruebas internas de prompts y plantillas de chat.
- Filtrado y clasificacion de fragmentos de codigo en herramientas de revision: como modelo de 0,5B, puede usarse para tareas ligeras de etiquetado o resumen de codigo en pipelines donde el coste de GPU es prohibitivo, siempre validando la salida.
- Experimentacion con cuantizacion e investigacion sobre calidad en modelos pequenos: el repositorio expone los hashes SHA-256 de cada archivo y la metodologia de cuantizacion, permitiendo reproducir y comparar el impacto del esquema Q4_0 frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente documenta una verificacion cualitativa manual (pregunta sobre la capital de Francia y generacion de una funcion Python documentada, cortada a 120 tokens) y una referencia indirecta sobre perdida de calidad en copias cuantizadas de Qwen3 1.7B (24/78 bugs Rust resueltos por el original, 21/78 en 8 bits y 16/78 en 4 bits).

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 350-500 MB de memoria para los pesos en 4 bits, mas la memoria de la ventana de contexto. No se proporcionan mediciones exactas.
- GPU recomendadas: no se especifican; el autor lo ha probado en un Mac con chip M4 (memoria unificada) ejecutando Ollama 0.40.26.
- Cabe en GPU consumer: si, por el tamano reducido del modelo (352 MB en GGUF), cabe en cualquier GPU consumer actual e incluso en CPU.
- Opciones de despliegue: Ollama (verificado por el autor), llama.cpp y LM Studio (compatibles con GGUF segun la model card, aunque no probados por el autor), y la aplicacion Langrad para escritorio y navegador. El safetensors de Langrad no es compatible con la libreria Transformers; para Transformers debe usarse el modelo original.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion / tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `langrad/qwen2.5-coder-0.5b-4bit` | 494.032.768 (pesos completos del base) | 4 bits Q4_0, 352 MB GGUF / 346 MB safetensors | No disponible | Apache-2.0 | Hugging Face, Ollama, app Langrad, navegador |
| `Qwen/Qwen2.5-Coder-0.5B-Instruct` (original) | 0,5B | Precision original, 988 MB | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face, compatible con Transformers |
| `langrad/langrad-tiny` | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face (modelo propio de Langrad, mencionado en la model card) |

La comparativa con otras alternativas de codigo de 0,5B (por ejemplo, modelos tipo StarCoderBase-1B o CodeLlama-7B) no puede elaborarse con datos verificados en la informacion proporcionada; se indica como no disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion: el propio autor advierte de que los modelos pequenos afirman cosas incorrectas con confianza, tambien sobre programacion; es necesario verificar las salidas.
- Perdida por cuantizacion: la copia en 4 bits responde peor que el original en tareas dificiles; la evidencia indirecta del propio autor sobre Qwen3 1.7B muestra una caida de 24/78 a 16/78 en resolucion de bugs Rust.
- Idioma: el modelo rinde mejor en ingles; no se documentan idiomas soportados oficialmente en esta ficha.
- Capacidades no confirmadas: no hay informacion sobre tool calling, agentes, vision ni longitud de contexto; no debe asumirse su disponibilidad.
- Compatibilidad: el archivo `langrad/model.safetensors` usa un layout propio de Langrad y no puede cargarse con Transformers; para esa libreria debe usarse el modelo original.
- Licencia: Apache-2.0 permite uso comercial, pero se mantienen las condiciones y la politica de uso del modelo original de Qwen, que deben consultarse en su pagina.
- Contexto de entrenamiento original: no disponible; el modelo no esta pensado para tareas de razonamiento largo ni para contextos extensos.
- Uso en produccion: el autor no ha medido el modelo contra el original; no hay datos de latencia, throughput ni calidad cuantitativa en esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/langrad/qwen2.5-coder-0.5b-4bit
- Modelo original: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Web de Langrad: https://langrad.com
- Probar en el navegador: https://langrad.com/try/
- Descargar la aplicacion Langrad: https://uselangrad.github.io/langrad-app/
- Codigo fuente de Langrad: https://github.com/useLangrad/langrad
- Modelo propio de Langrad mencionado en la model card: https://huggingface.co/langrad/langrad-tiny
- Imagen de portada: https://huggingface.co/langrad/qwen2.5-coder-0.5b-4bit/resolve/main/assets/hero.png
- Archivo GGUF: https://huggingface.co/langrad/qwen2.5-coder-0.5b-4bit/resolve/main/qwen2.5-coder-0.5b-4bit.gguf
