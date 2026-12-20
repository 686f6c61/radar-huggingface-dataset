# 1bit-MONSTER/GLM-4.7-Flash-GGUF

## Resumen

GLM-4.7-Flash-GGUF, publicado por 1bit-MONSTER, es un reempaquetado en formato GGUF de la cuantizacion dinamica UD-Q4_K_XL de Unsloth para el modelo GLM-4.7-Flash, desarrollado originalmente por zai-org. El modelo base es un transformer de tipo mixture-of-experts (MoE) de aproximadamente 30.000 millones de parametros totales —29.943.393.920 segun los metadatos del Hub— con unos 3.000 millones de parametros activos por token, lo que permite una inferencia notablemente mas barata que su tamano total sugiere.

El repositorio no contiene pesos originales ni una cuantizacion propia: el autor re-hospeda sin cambios los bytes de Unsloth en una revision concreta (`0d32489ecb9db6d2a4fc93bd27ef01519f95474d`), declarando la licencia MIT heredada del modelo base. Su valor anadido es documentar el rendimiento medido del fichero en el motor propio del autor (1bit engine) sobre hardware Strix Halo con backend Vulkan.

Es relevante ahora porque ofrece una via de despliegue local de un MoE de ~30B con cuantizacion de ~4 bits en un unico fichero GGUF de 17,5 GB, compatible con endpoints y con el ecosistema llama.cpp, lo que lo hace apto para equipos con 24 GB de VRAM o aceleracion grafica integrada de gran ancho de banda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) |
| Parametros totales | 29.943.393.920 (~30B) |
| Parametros activos | ~3B (segun la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (Dynamic 2.0 de Unsloth), ~4 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada de zai-org/GLM-4.7-Flash) |
| Formato de pesos | GGUF (fichero `GLM-4.7-Flash-UD-Q4_K_XL.gguf`) |

## Arquitectura y entrenamiento

La model card identifica el modelo como MoE y lo describe como "~30B, ~3B active MoE", lo que implica que en cada paso de decodificacion solo se activa aproximadamente una decima parte de los parametros. No se proporcionan detalles sobre el numero de capas, dimensiones de atencion, numero de expertos ni mecanismo de enrutamiento; estos datos no estan disponibles en la informacion consultada.

Tampoco hay informacion sobre el entrenamiento del modelo base: numero de tokens, composicion del dataset, fases de preentrenamiento, ajuste supervisado o tecnicas de alineacion como RLHF o DPO. La model card de este repositorio es una ficha de reempaquetado: no documenta el proceso de entrenamiento, solo la procedencia de los bytes y las mediciones de rendimiento. La cuantizacion empleada es la UD-Q4_K_XL de Unsloth, que utiliza un metodo de cuantizacion dinamica con matriz de importancia (imatrix) para asignar mayor precision a las capas mas sensibles.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repositorio.
- Razonamiento y generacion de codigo: capacidades esperables en la familia GLM, aunque no se documentan explicitamente en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se listan idiomas en los metadatos del Hub.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integracion con infraestructura de inferencia gestionada, sin mas detalle.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de 24 GB: el fichero GGUF de 17,5 GB en cuantizacion ~4 bits cabe en una RTX 4090 o similar, permitiendo ejecutar un MoE de ~30B con solo ~3B activos y obtener velocidades de generacion superiores a las de un modelo denso del mismo tamano.
- Inferencia en hardware con memoria unificada de gran ancho de banda: la model card documenta 63,4 tok/s de generacion y 1185 tok/s de prefill en Strix Halo con backend Vulkan, lo que lo hace adecuado para portatiles y mini-PC con GPU integrada potente.
- Servicio de chat conversacional de bajo coste: el modelo esta etiquetado como conversacional y puede servirse con llama.cpp o motores compatibles para atender conversaciones multi-turno, aunque la longitud de contexto no esta documentada.
- Prototipado y evaluacion de modelos MoE: al ser un reempaquetado fiel de la cuantizacion de Unsloth, sirve para comparar el comportamiento de GLM-4.7-Flash cuantizado frente a otras variantes sin necesidad de reconvertir pesos.
- Integracion en pipelines de generacion de codigo: si el modelo base hereda las capacidades de codigo de la familia GLM, puede usarse como asistente de programacion local; no obstante, la ausencia de datos de benchmarks en esta ficha impide cuantificar su calidad.
- Experimentacion con el motor 1bit: el repositorio existe principalmente para validar el motor 1bit (`1bit serve --device hrx`) sobre un MoE cuantizado, por lo que es util para desarrolladores que evaluen ese runtime.
- Uso en entornos con requisitos de licencia permisiva: la licencia MIT facilita la integracion en productos comerciales sin obligaciones de atribucion mas alla de las habituales de MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medicion documentada es de rendimiento de inferencia, no de calidad:

| Metrica | Valor | Contexto |
|---|---|---|
| Prefill (pp512) | 1185 tok/s | Strix Halo, backend Vulkan, medido en 2026-09 |
| Generacion (tg128) | 63,4 tok/s | Strix Halo, backend Vulkan, medido en 2026-09 |

La propia model card advierte de que el backend Vulkan fue eliminado del motor y que las cifras en la ruta HRX GPU estan pendientes de volver a medirse, por lo que estos numeros deben tomarse como referencia historica.

## Requisitos de hardware

- VRAM estimada para inferencia: ~17,5 GB para el fichero GGUF UD-Q4_K_XL, mas overhead de contexto KV; con ventanas de contexto largas puede acercarse a los 20-24 GB.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para ejecucion completa en VRAM; A100/H100 si se necesita mayor contexto o concurrencia.
- Cabe en consumer GPU: si, en tarjetas de 24 GB o superiores. En tarjetas de 16 GB requeriria descargar parte de las capas a RAM del sistema, con la penalizacion de velocidad correspondiente.
- Opciones de despliegue: llama.cpp (formato nativo del fichero), motores compatibles con GGUF, el motor 1bit del autor (`1bit serve -m GLM-4.7-Flash-UD-Q4_K_XL.gguf --device hrx`) y, con conversion previa, vLLM o TGI; Ollama puede importar ficheros GGUF.
- Latencia y throughput: 63,4 tok/s de generacion y 1185 tok/s de prefill en Strix Halo con Vulkan (mediciones de 2026-09, backend ya retirado). No hay datos para GPU dedicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GLM-4.7-Flash-GGUF (este) | ~30B totales, ~3B activos | no disponible | MIT | GGUF UD-Q4_K_XL | Reempaquetado de Unsloth |
| zai-org/GLM-4.7-Flash | ~30B totales, ~3B activos | no disponible | MIT | safetensors (original) | Modelo base sin cuantizar |
| unsloth/GLM-4.7-Flash-GGUF | ~30B totales, ~3B activos | no disponible | MIT | GGUF (varias cuantizaciones) | Fuente de los bytes re-hospedados |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con modelos de otras familias; la informacion disponible solo permite comparar variantes del mismo modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al no haber model card tecnica del modelo base en este repositorio, no hay analisis de sesgos.
- Riesgo de alucinacion: no cuantificado; no hay benchmarks de fiabilidad ni de tasas de alucinacion.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles, lo que impide planificar despliegues que dependan de ventanas largas o de cobertura multilingue.
- Restricciones de licencia: la licencia MIT es permisiva, pero el repositorio no incluye fichero LICENSE porque el modelo base no publica texto de licencia; el autor declara la licencia de la model card upstream y no inventa un texto. Para uso comercial conviene verificar la declaracion en zai-org/GLM-4.7-Flash.
- Caveat de produccion: las mediciones de rendimiento corresponden a un backend Vulkan ya retirado del motor 1bit; no hay cifras actualizadas en la ruta HRX GPU.
- Caveat de procedencia: los pesos no han sido verificados ni modificados por el autor del repositorio; la integridad depende de la revision concreta de Unsloth referenciada.
- El repositorio tiene 0 likes y 1015 descargas, lo que sugiere una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/GLM-4.7-Flash-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Cuantizacion de origen: https://huggingface.co/unsloth/GLM-4.7-Flash-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Revision concreta de Unsloth referenciada: https://huggingface.co/unsloth/GLM-4.7-Flash-GGUF/tree/0d32489ecb9db6d2a4fc93bd27ef01519f95474d
- Revision del modelo base citada para la licencia: https://huggingface.co/zai-org/GLM-4.7-Flash/tree/7dd20894a642a0aa287e9827cb1a1f7f91386b67
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
