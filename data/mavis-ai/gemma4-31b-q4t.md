# mavis-ai/Gemma4-31B-Q4T

## Resumen

mavis-ai/Gemma4-31B-Q4T es una cuantizacion derivada del modelo multimodal denso Gemma 4 31B de Google DeepMind, empaquetada por el desarrollador mavis-ai para su ejecucion en R.E.V.I.S., un sistema operativo cognitivo local para Mac orientado a IA multiagente. No se trata de un fine-tune ni de un modelo entrenado: es una conversion sin datos de calibracion (data-free) del checkpoint oficial `google/gemma-4-31B-it`, en la que las proyecciones MLP se almacenan como tensores codificados en trellis y las proyecciones de atencion en 6 bits afines.

El modelo conserva la arquitectura del original: 60 capas (50 de atencion de ventana deslizante de 1.024 tokens y 10 de atencion completa), tamano oculto 5.376, tamano intermedio MLP de 21.504, vocabulario de 262.144 tokens y una longitud de contexto de 262.144 tokens. Acepta entradas de texto, imagen y video, y se distribuye acompanado de un drafter de decodificacion especulativa (MTP) en 8 bits, lo que permite acelerar la generacion en hardware Apple Silicon.

La relevancia de esta ficha es doble. Por un lado, ilustra una via de cuantizacion poco habitual (trellis-coded, estilo EXL3) aplicada a un modelo multimodal de gran contexto. Por otro, presenta una limitacion de compatibilidad importante: los tensores MLP requieren un decodificador trellis especifico que solo implementa el motor de inferencia de R.E.V.I.S. v1.3.4 o superior, por lo que el modelo no funciona en mlx-lm, mlx-vlm, transformers ni vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (60 capas: 50 sliding-window attention de 1.024 tokens + 10 full attention) |
| Parametros totales | 15.671.184.236 (segun safetensors); el modelo base se denomina "31B" |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q4T: MLP en trellis K4 (4 bits, codebook MCG estilo EXL3, receta `v3-gss110`); proyecciones de atencion 6 bits afines (grupo 64); embeddings y LM head 8 bits afines (grupo 64); normas, scalars de capa, torre de vision y proyeccion multimodal en BF16; KV cache en 8 bits en tiempo de ejecucion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | safetensors (con tensores trellis `.trellis`, `.suh`, `.svh`); libreria `trellis` |
| Tamano de pesos | 19,95 GB decimales (18,6 GiB); repo de 20,6 GB |
| Drafter incluido | MTP `Draft-Q8` + `ProposalHead` (0,63 GB en total) |
| Hidden size | 5.376 |
| MLP intermediate size | 21.504 |
| Vocabulario | 262.144 tokens |
| Modalidades de entrada | texto, imagen, video |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer denso multimodal con 60 capas que combina atencion de ventana deslizante (ventana de 1.024 tokens en 50 capas) con atencion completa en 10 capas, un patron habitual para reducir el coste del contexto largo manteniendo capacidad de atencion global. El tamano oculto es de 5.376 y la capa MLP tiene un tamano intermedio de 21.504. Incluye una torre de vision y una proyeccion multimodal que se conservan en BF16 en esta cuantizacion.

Esta build concreta no aplica entrenamiento de ningun tipo: es una conversion data-free del checkpoint oficial (revision de origen `ba74f5b6`). La receta Q4T es fija y se elige por regla escrita, no por evaluacion: las 180 proyecciones MLP (gate, up y down de las 60 capas) se codifican en trellis a 4 bits por peso con un codebook MCG estilo EXL3, una rotacion Hadamard de 128 puntos y vectores de signo por canal. El encoder minimiza el MSE sobre los pesos rotados, sin conjunto de calibracion, sin redondeo Hessian, sin matriz de importancia y sin quantization-aware training. Las proyecciones de atencion q/k/v/o se cuantizan a 6 bits afines con grupo 64 mediante `mx.quantize` (redondeo al mas cercano). La regla R1 preve almacenar en 8 bits afines cualquier tensor MLP cuyo error de encode trellis supere 1,5 veces la mediana de su clase, aunque ningun tensor de este pack la activa.

Como innovacion destacable, el paquete incluye un drafter de decodificacion especulativa basado en MTP (multi-token prediction) en 8 bits afines, junto con una cabeza de propuestas (`ProposalHead`), que el motor de R.E.V.I.S. usa para acelerar la generacion. El decodificador trellis y sus kernels forman parte del motor de inferencia propietario de R.E.V.I.S., no de librerias estandar.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 262.144 tokens.
- Entrada multimodal: procesa texto, imagenes y video (pipeline image-text-to-text).
- Razonamiento y comprension de documentos e imagenes gracias a la torre de vision conservada en BF16.
- Decodificacion especulativa integrada mediante el drafter MTP incluido, orientada a reducir latencia en Apple Silicon.
- Soporte de plantilla de chat (`chat_template.jinja`) y procesador multimodal (`processor_config.json`).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada del modelo; R.E.V.I.S. se describe como plataforma multiagente, pero no se detallan capacidades de agente del modelo en si.
- Modo thinking y etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia conversacional local en Mac: el modelo esta empaquetado para R.E.V.I.S., un sistema operativo cognitivo 100% local, por lo que encaja en escenarios de privacidad estricta donde los datos no pueden salir del equipo y se requiere conversacion multi-turno con contexto largo.
- Analisis de documentos e imagenes combinados: al aceptar texto e imagen, puede emplearse para extraer y resumir informacion de capturas, facturas o documentos escaneados dentro de un flujo local, con la torre de vision intacta en BF16.
- Procesamiento de video en local: la modalidad de video permite tareas de descripcion, resumen o pregunta-respuesta sobre clips, util en revision de material audiovisual sin subida a la nube.
- Razonamiento sobre contexto muy largo: con 262.144 tokens de ventana, es adecuado para resumir o consultar repositorios de documentacion extensos, expedientes o transcripciones largas en una sola pasada.
- Aceleracion de inferencia en Apple Silicon: el drafter MTP incluido y el KV cache en 8 bits permiten desplegar generacion especulativa en hardware de Apple, reduciendo la latencia percibida en aplicaciones interactivas.
- Prototipado de agentes locales multi-paso: dentro de R.E.V.I.S. v1.3.4 o superior, el modelo puede integrarse como motor de un pipeline multiagente que combine vision y texto en un entorno de escritorio.
- Evaluacion de tecnicas de cuantizacion trellis: investigadores interesados en esquemas de cuantizacion sin calibracion (estilo EXL3) pueden usar este pack como referencia de comparacion frente a cuantizaciones afines convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio de pesos: 19,95 GB decimales (18,6 GiB) para los pesos del modelo, mas 0,63 GB del drafter MTP y su cabeza de propuestas.
- Memoria adicional: el KV cache se gestiona en 8 bits en tiempo de ejecucion; el consumo depende de la longitud de contexto utilizada.
- Hardware objetivo: Apple Silicon (tag `apple-silicon`). El modelo esta disenado para R.E.V.I.S. en Mac; no se detallan modelos de chip concretos ni cantidades de memoria unificada minimas.
- GPU NVIDIA (A100, H100, RTX 4090): no soportado en la informacion disponible, ya que el modelo no funciona en vLLM, transformers ni mlx-lm por los tensores trellis.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.4 y posteriores, cuyo motor de inferencia incluye los kernels de decodificacion trellis. No es compatible con llama.cpp, Ollama, TGI, vLLM, mlx-lm ni mlx-vlm.
- Latencia y throughput: no disponibles; no se publican cifras de rendimiento en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Compatibilidad de despliegue |
|---|---|---|---|---|---|
| mavis-ai/Gemma4-31B-Q4T | 15,67 B (safetensors) | 262.144 | Trellis K4 MLP + 6 bits atencion | Apache 2.0 | Solo R.E.V.I.S. v1.3.4+ |
| google/gemma-4-31B-it (base) | no disponible (denominado 31B) | 262.144 | BF16 original | Licencia Gemma 4 (Apache 2.0 segun la model card) | Ecosistema estandar (transformers, etc.) |
| Cuantizaciones afines convencionales del mismo base (Q4/Q5/Q8 estilo MLX) | no disponible | 262.144 | Afin por grupo | Apache 2.0 | mlx-lm, mlx-vlm |

La comparacion con alternativas de terceros no esta disponible en la informacion proporcionada. La diferencia clave frente al modelo base y frente a cuantizaciones afines convencionales es el esquema trellis, que reduce el tamano pero exige un motor de inferencia especifico.

## Limitaciones y advertencias

- Compatibilidad restringida: los tensores MLP trellis requieren el decodificador de R.E.V.I.S.; el modelo no funciona en mlx-lm, mlx-vlm, transformers ni vLLM. Esto limita gravemente su portabilidad y su uso en produccion fuera de ese ecosistema.
- Cuantizacion sin calibracion: al ser data-free, no se ha medido la degradacion de calidad frente al modelo base; no hay datos de evaluacion publicados.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan mitigaciones especificas en esta build.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Idiomas: no se especifican los idiomas soportados.
- Licencia: se redistribuye bajo Apache 2.0, pero la model card enlaza a la licencia de Gemma 4; conviene revisar los terminos del modelo base antes de un uso comercial.
- Propiedad: mavis-ai declara no reclamar la propiedad del modelo; todos los derechos del modelo subyacente permanecen en sus autores originales.
- Verificacion: los indicadores del conversor (`runtime_forward_verified`, `inference_test_run`) describen la verificacion de bytes frente a la especificacion, no una pasada forward del motor; el soporte real del motor llego despues, con R.E.V.I.S. v1.3.4.
- Reputacion del repo: 610 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 2026-12-04) con poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mavis-ai/Gemma4-31B-Q4T
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- Perfil en X de mavis-ai: https://x.com/mavis_ai_jp
- Paper de referencia (arxiv:2607.02770): https://arxiv.org/abs/2607.02770
