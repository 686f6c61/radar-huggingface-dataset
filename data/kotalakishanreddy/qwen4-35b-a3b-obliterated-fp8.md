# KotalaKishanReddy/Qwen4-35B-A3B-OBLITERATED-FP8

## Resumen

Qwen4-35B-A3B-OBLITERATED-FP8 es una reexportacion en precision FP8 del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, publicada por el usuario KotalaKishanReddy el 30 de diciembre de 2026. El modelo base es Qwen/Qwen4-35B-A3B, un modelo Mixture-of-Experts de la familia Qwen con 35B de parametros totales y 3B activos por token (segun el nombre del repositorio; el recuento de parametros de Hugging Face figura sin verificar). La conversion a FP8 se ha realizado con un script propio, convert_fp8.py, y esta orientada al despliegue en Modal Dedicated Endpoints usando la receta FP8 de SGLang.

La relevancia de esta publicacion es practica mas que cientifica: no es un entrenamiento nuevo, sino una cuantizacion/reexportacion pensada para reducir el espacio en disco y la memoria necesaria para servir un modelo MoE de 35B en infraestructura dedicada. El repositorio ocupa 66,1 GB en safetensors y apenas tiene traccion (0 descargas, 1 like en el momento de la consulta), por lo que debe tratarse como un artefacto experimental de terceros antes que como una opcion de produccion consolidada.

La model card es muy breve: describe unicamente el esquema de cuantizacion y el comando de despliegue en Modal, y remite al repositorio original para cualquier detalle. No se documentan datos de entrenamiento, idiomas, benchmarks ni evaluaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen4_moe`, basado en la familia Qwen4) |
| Parametros totales | 35B segun el nombre del repositorio (recuento de parametros sin verificar) |
| Parametros activos | 3B segun el nombre del repositorio (modo A3B); sin verificar |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 con bloques 128x128 y `weight_scale_inv`; pesos de attention lineal y expertos en FP8; `linear_attn.in_proj_a/in_proj_b`, embeddings, lm_head, vision y MTP en BF16; tabla n-gram en FP8 con escala global |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo de origen, segun la model card) |
| Formato de pesos | safetensors (repo de 66,1 GB) |

## Arquitectura y entrenamiento

El modelo es un Transformer con capas Mixture-of-Experts, identificado por el tag `qwen4_moe` y la nomenclatura A3B, que apunta a 35B parametros en total con 3B activos por token. La model card menciona componentes propios de la reexportacion: pesos de atencion lineal con tensores `linear_attn.in_proj_a` e `in_proj_b`, una rama de vision, un modulo MTP (multi-token prediction) y una tabla de n-gram, lo que sugiere una arquitectura hibrida con mecanismos de atencion no estandar, decodificacion especulativa basada en MTP y asistencia de n-gramas. No hay informacion disponible sobre el numero de capas, dimensiones de atencion, numero de expertos ni top-k.

Respecto al entrenamiento, no se dispone de datos: la model card no describe el dataset, el numero de tokens, ni fases de RLHF o DPO. Se trata de una reexportacion de precision de un modelo ya existente (OBLITERATUS/Qwen4-35B-A3B-OBLITERATED), que a su vez deriva de Qwen/Qwen4-35B-A3B, por lo que las caracteristicas de entrenamiento serian las del modelo de origen y no estan documentadas en la informacion proporcionada.

El detalle tecnico relevante de esta publicacion es la politica de cuantizacion: FP8 por bloques 128x128 con `weight_scale_inv` en los pesos lineales y de expertos, mientras que se preservan en BF16 los tensores sensibles a la precision (embeddings, lm_head, rama de vision, MTP y proyecciones de atencion lineal). La conversacion se hizo con `convert_fp8.py`, cuyo codigo esta en GitHub.

## Capacidades

- Generacion de texto y razonamiento por parte del modelo base Qwen4 (no evaluado en esta reexportacion).
- Capacidades de codigo y matematicas: no disponible de forma explicita en la informacion; dependen del modelo de origen.
- Capacidades de vision: la model card menciona tensores de vision mantenidos en BF16, por lo que el modelo base incluiria vision multimodal, aunque la model card de esta reexportacion no lo documenta como funcionalidad verificada.
- Decodificacion asistida: el modulo MTP se conserva en BF16, lo que habilita speculative decoding en servidores que lo soporten (SGLang).
- Tabla de n-gramas en FP8 con escala global, mecanismo de asistencia a la generacion presente en el formato de pesos.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia de un MoE de 35B con hardware limitado: la reexportacion FP8 reduce la huella de pesos respecto a BF16, lo que permite servir el modelo en GPUs de 80 GB con menos presion de memoria y dejando espacio para KV cache. Es el caso de uso principal declarado.
- Endpoints dedicados en Modal: la model card incluye el comando exacto para crear un endpoint con `modal endpoint create --model Qwen/Qwen4-35B-A3B --custom-hf-repo <this-repo> --min-containers 0 --max-containers 1 --scaledown-window 120`, pensado para cargas intermitentes con escalado a cero.
- Servicio con SGLang: el esquema de cuantizacion sigue la receta FP8 de SGLang, por lo que es el motor previsto para explotar el formato por bloques 128x128.
- Experimentacion con decodificacion especulativa: conservar el modulo MTP en BF16 permite investigar throughput con MTP frente a una cuantizacion total a FP8.
- Evaluacion de impactos de cuantizacion: permite comparar el comportamiento del modelo original BF16 frente a FP8 por bloques en tareas concretas, una vez disponibles evaluaciones.
- Prototipado de aplicaciones con asistencia multimodal: la rama de vision en BF16 podria mantener capacidades de imagen si el pipeline del modelo base las expone en el servidor elegido; no hay documentacion que lo confirme.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Tampoco hay metricas de latencia, throughput ni degradacion por cuantizacion.

## Requisitos de hardware

- Repositorio de pesos: 66,1 GB en safetensors, lo que confirma que la reexportacion no reduce drasticamente el tamano frente a un modelo de 35B en BF16 (los expertos en BF16 ocuparian bastante mas) y que la inferencia necesita al menos una GPU de 80 GB (A100/H100) o varias para KV cache y activaciones.
- No es viable en GPU de consumo con 24-48 GB para una carga completa en este formato; requeriria ejecuciones parciales por CPU o cuantizaciones adicionales no publicadas.
- Opciones de despliegue documentadas: SGLang con receta FP8 y Modal Dedicated Endpoints via el comando de la model card.
- Otros motores (vLLM, llama.cpp, Ollama, TGI): no disponible; no se ha publicado compatibilidad ni versiones GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KotalaKishanReddy/Qwen4-35B-A3B-OBLITERATED-FP8 | 35B totales / 3B activos (sin verificar) | no disponible | no disponible | Apache-2.0 (heredada) | Hugging Face, 0 descargas |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | no disponible | no disponible | no disponible | no disponible | Hugging Face, modelo de origen |
| Qwen/Qwen4-35B-A3B | 35B / 3B segun nomenclatura | no disponible | no disponible | no disponible | Hugging Face, modelo base |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos originales en la informacion proporcionada, por lo que la comparativa se limita a parametros, existencia y origen.

## Limitaciones y advertencias

- Es una reexportacion de terceros sin evaluacion publicada: el autor no aporta benchmarks ni comparaciones de calidad frente al modelo BF16.
- La licencia se declara Apache-2.0 en la model card como heredada del origen, pero el campo de licencia de Hugging Face figura como no disponible; conviene verificar la licencia aplicable en el repositorio original antes de un uso comercial.
- El recuento de parametros de Hugging Face esta sin verificar; el tamano de 35B/3B proviene solo del nombre del repositorio.
- No se documentan idiomas, contexto, sesgos ni politicas de seguridad. El riesgo de alucinacion y sesgo debe evaluarse contra el modelo base.
- La cuantizacion FP8 puede degradar tareas sensibles a precision numerica; el autor solo especifica que tensores se mantienen en BF16, sin cuantificar el efecto.
- La model card menciona un tensor de n-gramas en FP8 con escala global; la interaccion de ese mecanismo con el motor de inferencia puede requerir una version concreta de SGLang que no se indica.
- El despliegue se documenta unicamente para Modal y SGLang; no hay soporte anunciado para vLLM, llama.cpp, Ollama ni TGI.
- El repositorio tiene 0 descargas y 1 like: no hay evidencia de uso comunitario ni de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/KotalaKishanReddy/Qwen4-35B-A3B-OBLITERATED-FP8
- Modelo de origen: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Codigo de conversion y guia de relanzamiento: https://github.com/KotalaKishanReddy/qwen4-obliterated-modal
