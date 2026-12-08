# kjarni-ai/Qwen3.5-4B

## Resumen

Qwen3.5-4B es un modelo de lenguaje de 4.660 millones de parametros desarrollado por Qwen (Alibaba Cloud) y orientado a chat, razonamiento, generacion de codigo y uso de herramientas. Esta ficha concreta, publicada por kjarni-ai bajo el identificador `kjarni-ai/Qwen3.5-4B`, no introduce ninguna modificacion sobre el modelo original: los pesos safetensors, la configuracion, el tokenizer y la plantilla de chat son identicos byte a byte a los de `Qwen/Qwen3.5-4B` en la revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`. El repositorio existe para facilitar el despliegue local mediante Kjarni, una libreria nativa sin runtime de Python, servidor ni servicio en la nube.

La arquitectura combina capas de atencion lineal Gated DeltaNet con atencion completa en una proporcion de tres a uno, lo que abarata el coste computacional en contextos largos. El modelo admite hasta 262.144 tokens de contexto y Qwen declara soporte para 201 idiomas y dialectos. Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

El repositorio incluye tanto los pesos completos en safetensors (9,3 GB) como una cuantizacion de 4 bits en GGUF de 2,7 GB, copiada sin cambios de `unsloth/Qwen3.5-4B-GGUF` (revision `e87f176479d0855a907a41277aca2f8ee7a09523`). Esta variante de 4 bits hace viable la inferencia en CPU, lo que convierte al modelo en una opcion practica para entornos sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet (atencion lineal) y atencion completa en proporcion 3:1 |
| Parametros totales | 4.659.865.088 (aproximadamente 4,66 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Pesos completos (safetensors) y Q4_K_M GGUF de 4 bits |
| Idiomas soportados | 201 idiomas y dialectos (segun Qwen); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida que intercala capas de atencion lineal Gated DeltaNet con capas de atencion completa en una relacion de tres a uno. Este diseno reduce el coste de memoria y computo asociado al contexto largo, ya que la mayoria de las capas evitan el mecanismo cuadratico de la atencion completa, al tiempo que las capas de atencion completa preservan la capacidad de recuperacion exacta de informacion. El resultado es un modelo de 4,66 mil millones de parametros que puede procesar secuencias de hasta 262.144 tokens de forma practica.

El modelo fue entrenado por Qwen para tareas de chat, razonamiento, codigo y uso de herramientas. Los detalles concretos sobre el numero de tokens de entrenamiento, la composicion del dataset y las tecnicas de alineacion (RLHF, DPO u otras) no estan disponibles en la informacion proporcionada; la model card remite a la documentacion oficial de Qwen para esos datos. El modelo soporta un modo de razonamiento paso a paso (etiquetas think) que Kjarni desactiva por defecto y activa con la opcion `--think`.

## Capacidades

- Generacion de texto conversacional multi-turno para chat y escritura.
- Razonamiento paso a paso mediante modo thinking (etiquetas think), desactivable.
- Generacion de codigo y resolucion de problemas tecnicos.
- Uso de herramientas y function calling, segun la orientacion del modelo original.
- Capacidades multimodales (lectura de imagenes y video) en el modelo original de Qwen; Kjarni solo implementa la parte de texto.
- Soporte multilingue declarado de 201 idiomas y dialectos.
- Ejecucion local sin runtime de Python, servidor ni servicio en la nube mediante la libreria Kjarni.
- API disponible en linea de comandos, Python, Rust, C#, C++23 y Go.

## Casos de uso

- Asistente de chat local en estaciones de trabajo sin GPU: con los pesos Q4_K_M de 2,7 GB el modelo se ejecuta en CPU, lo que permite desplegar un asistente conversacional en equipos de sobremesa o portatiles sin acelerador dedicado.
- Generacion de codigo en entornos aislados: el modelo puede integrarse en flujos de trabajo de desarrollo que requieran un asistente de programacion sin conexion a servicios externos, preservando la confidencialidad del codigo.
- Procesamiento de documentos largos: con 262.144 tokens de contexto, el modelo puede resumir, extraer informacion o responder preguntas sobre contratos, informes o bases de codigo extensas en una sola pasada.
- Automatizacion de atencion al cliente: conversaciones multi-turno con contexto amplio que permiten mantener el hilo de la conversacion y consultar historiales extensos sin truncar.
- Uso como motor de razonamiento en pipelines de agentes: el modo thinking y el soporte de tool calling permiten construir agentes que planifican varios pasos y llaman a funciones externas.
- Despliegue embebido en aplicaciones de escritorio o moviles: la libreria Kjarni ofrece enlaces nativos en Rust, C#, C++ y Go, lo que facilita integrar el modelo en aplicaciones compiladas sin dependencias de Python.
- Traduccion y procesamiento multilingue: el soporte declarado de 201 idiomas permite tareas de traduccion, clasificacion y generacion en una amplia variedad de lenguas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la documentacion oficial de Qwen para consultar los resultados de evaluacion del modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,3 GB con pesos completos en precision original; alrededor de 2,7 GB con la cuantizacion Q4_K_M.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, una GPU consumer con 12 GB o mas de VRAM (por ejemplo, RTX 3060 de 12 GB, RTX 4070, RTX 4090) puede alojar los pesos completos, y cualquier GPU con 4 GB o mas puede alojar la variante de 4 bits.
- Cabe en GPU consumer: si, tanto en la variante completa como en la cuantizada.
- Opciones de despliegue: libreria Kjarni (linea de comandos, Python, Rust, C#, C++23, Go) con soporte de CPU y GPU mediante `--gpu` o `device="gpu"`. Otras opciones como vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-4B (kjarni-ai) | 4,66 mil millones | 262.144 tokens | Apache 2.0 | Hugging Face, libreria Kjarni |
| Qwen3.5-4B (Qwen original) | 4,66 mil millones | 262.144 tokens | Apache 2.0 | Hugging Face |
| Modelos comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos alternativos en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; como modelo entrenado por Qwen, puede heredar sesgos presentes en sus datos de entrenamiento.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, puede producir contenido plausible pero incorrecto.
- Limitaciones de contexto o idioma: aunque se declaran 201 idiomas, no se detalla el nivel de calidad por idioma; el contexto maximo de 262.144 tokens puede degradar la calidad en los extremos de la ventana.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales; se incluye el archivo LICENSE original de Qwen.
- La implementacion de Kjarni solo cubre la parte de texto; las capacidades de vision y video del modelo original no estan disponibles a traves de esta libreria.
- El modo thinking esta desactivado por defecto en Kjarni y debe activarse explicitamente con `--think`.
- Kjarni y este alojamiento no estan afiliados ni respaldados por Qwen ni por Alibaba Cloud.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/Qwen3.5-4B
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuantizacion GGUF de Unsloth: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Documentacion de Kjarni: https://kjarni.ai
- Repositorio de Kjarni en GitHub: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Instalacion de Kjarni (README): https://github.com/kjarni-ai/kjarni#install
- Paquete Go de Kjarni: https://github.com/kjarni-ai/kjarni-go
