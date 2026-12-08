# mariojacob/zerocloud-models

## Resumen

zerocloud-models es un repositorio agregador publicado por el usuario mariojacob en Hugging Face que no contiene un modelo propio, sino una coleccion de pesos cuantizados de terceros destinados a una aplicacion concreta. El repositorio empaqueta conversiones LiteRT-LM de Qwen3.5-0.8B (texto y vision-lenguaje), Hy-MT3-1.8B (traduccion) y ficheros GGUF de Gemma 3n, todos ellos bajo licencias heredadas de sus publicadores originales (Apache-2.0 para los Qwen y el Hy-MT3, y los terminos de uso de Gemma para los GGUF de Google).

El dato de parametros reportado por la plataforma (4.455.632.480) corresponde al recuento agregado de los tensores safetensors alojados en el repo, no a un unico modelo. El tamano total del repositorio es de 25,7 GB. La relevancia de este repositorio es operativa mas que tecnica: sirve como espejo de artefactos cuantizados listos para desplegar en entornos LiteRT-LM y llama.cpp, con compatibilidad declarada con endpoints conversacionales.

No se dispone de informacion sobre el pipeline, los idiomas soportados ni una arquitectura unica, ya que el contenido es heterogeneo. Cualquier evaluacion tecnica debe hacerse modelo por modelo consultando las fichas originales de Qwen, Tencent y Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio agregador de varios modelos; no define una arquitectura propia) |
| Parametros totales | 4.455.632.480 (suma agregada de tensores en el repo, no de un modelo unico) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8, mixed48/h1024 (LiteRT-LM), GGUF (Gemma 3n) |
| Idiomas soportados | no disponible |
| Licencia | model-specific (Apache-2.0 para Qwen3.5 y Hy-MT3; Gemma Terms of Use para Gemma 3n) |
| Formato de pesos | litertlm, gguf, safetensors |

## Arquitectura y entrenamiento

El repositorio no entrena ni define arquitectura propia. Agrupa artefactos derivados de cuatro lineas de modelos: Qwen3.5-0.8B en variante texto (fichero `Qwen3.5-0.8B_mixed48_h1024.litertlm`), Qwen3.5-0.8B-VL en int8 para imagen y texto, Hy-MT3-1.8B en int8 para traduccion, y ficheros GGUF de Gemma 3n. Las conversiones LiteRT-LM proceden del espacio de la comunidad litert-community, y el autor enlaza cada fichero a su conversion original.

No hay informacion en la model card sobre volumen de tokens de entrenamiento, composicion del dataset, ni procesos de RLHF/DPO, ya que esos detalles pertenecen a las fichas de los modelos originales (Qwen, Tencent, Google) y no se reproducen aqui. La innovacion practica del repo es el empaquetado en formatos LiteRT-LM (orientados a despliegue en dispositivos y edge) y GGUF (orientado a llama.cpp y derivados), con etiqueta `endpoints_compatible` que sugiere compatibilidad con APIs conversacionales.

## Capacidades

- Generacion de texto conversacional mediante Qwen3.5-0.8B (variante texto).
- Vision y lenguaje (image and text chat) mediante Qwen3.5-0.8B-VL en int8.
- Traduccion automatica de texto mediante Hy-MT3-1.8B en int8.
- Inferencia en formatos LiteRT-LM, pensados para despliegue en dispositivos y entornos con recursos limitados.
- Compatibilidad con endpoints conversacionales (tag `endpoints_compatible`).
- Soporte de GGUF para Gemma 3n, lo que habilita ejecucion en llama.cpp y runtimes compatibles.
- No se documentan en la model card capacidades de tool calling, function calling, agentes, modo thinking, audio ni multilingueismo especifico mas alla de lo que aporten los modelos subyacentes.

## Casos de uso

- Chat conversacional en edge: desplegar `Qwen3.5-0.8B_mixed48_h1024.litertlm` en dispositivos con LiteRT-LM para asistentes locales con requisitos de memoria reducidos.
- Asistencia visual en movil: usar `Qwen3.5-0.8B-VL_int8.litertlm` para descripcion de imagenes o respuesta a preguntas sobre fotos capturadas por el usuario, aprovechando la cuantizacion int8 para caber en memoria de dispositivo.
- Traduccion automatica integrada: incorporar `Hy-MT3-1.8B_int8.litertlm` en una app de traduccion de texto con inferencia local, sin depender de servicios en la nube.
- Prototipado rapido de aplicaciones conversacionales: al estar etiquetado como `endpoints_compatible`, el repo sirve para levantar un endpoint compatible con APIs de chat y validar flujos antes de migrar a modelos mayores.
- Despliegue con llama.cpp: los ficheros GGUF de Gemma 3n permiten ejecutar el modelo en CPU o GPU consumer mediante llama.cpp u Ollama para pruebas de concepto.
- Evaluacion comparativa de cuantizaciones: el repositorio reune variantes int8, mixed48 y GGUF, lo que facilita medir el impacto de la cuantizacion en calidad y latencia sobre los mismos modelos base.
- Educacion y experimentacion: util para demos docentes de inferencia local con modelos pequenos (0,8B y 1,8B) sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; por modelo, Qwen3.5-0.8B y Hy-MT3-1.8B en int8 son compatibles con GPUs consumer de gama media, mientras que el total del repo (25,7 GB) no debe confundirse con el peso de un unico modelo en memoria.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano de los modelos base (0,8B y 1,8B), caben en GPUs consumer tipo RTX 3060/4060 y superiores.
- Cabe en GPU consumer: si, para los modelos individuales de 0,8B y 1,8B; no aplica al repo completo como unidad.
- Opciones de despliegue: LiteRT-LM (formatos litertlm), llama.cpp y runtimes GGUF (Gemma 3n), y endpoints conversacionales compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zerocloud-models (este repo) | 4.455.632.480 agregados (modelos de 0,8B y 1,8B) | no disponible | model-specific (Apache-2.0 y Gemma Terms) | Hugging Face, 33 descargas |
| Qwen3.5-0.8B (original) | 0,8B | no disponible | Apache-2.0 | Hugging Face (Qwen) |
| Hy-MT3-1.8B (original) | 1,8B | no disponible | Apache-2.0 | Hugging Face (tencent) |
| Gemma 3n (original) | no disponible | no disponible | Gemma Terms of Use | Hugging Face / Google |

La comparativa relevante es contra los modelos originales, ya que este repositorio solo redistribuye conversiones cuantizadas. Para decisiones de produccion conviene consultar las fichas de Qwen, Tencent y Google, donde si se publican contextos, benchmarks y condiciones de uso.

## Limitaciones y advertencias

- El repositorio no es un modelo unico: los parametros agregados (4.455.632.480) no representan el tamano de ningun artefacto individual y no deben usarse para estimar VRAM de despliegue.
- Licencia heterogenea: los ficheros Qwen3.5 y Hy-MT3 son Apache-2.0, pero los GGUF de Gemma 3n estan sujetos a los Gemma Terms of Use, con restricciones adicionales para uso comercial.
- No se documentan idiomas soportados ni contexto maximo en la model card; hay que remitirse a las fichas originales.
- Riesgo de alucinacion inherente a los modelos base de 0,8B y 1,8B, especialmente en tareas de razonamiento complejo o contextos largos.
- Las cuantizaciones int8 y mixed48 pueden degradar calidad respecto a los pesos originales en precisión completa; no se aportan metricas de esa perdida.
- El repositorio tiene 33 descargas y 0 likes, sin senales de validacion comunitaria; conviene verificar integridad y procedencia de cada fichero antes de usarlo en produccion.
- No hay informacion sobre sesgos especificos, tool calling ni soporte de agentes en la model card de este repo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mariojacob/zerocloud-models
- Qwen3.5-0.8B (original): https://huggingface.co/Qwen/Qwen3.5-0.8B
- Hy-MT3-1.8B (original): https://huggingface.co/tencent/Hy-MT3-1.8B
- Conversion LiteRT de Qwen3.5-0.8B: https://huggingface.co/litert-community/Qwen3.5-0.8B
- Conversion LiteRT de Hy-MT3-1.8B: https://huggingface.co/litert-community/Hy-MT3-1.8B
- Licencia Qwen3.5 (copia en el repo): https://huggingface.co/mariojacob/zerocloud-models/blob/main/licenses/Qwen3.5-LICENSE.txt
- Licencia Hy-MT3 (copia en el repo): https://huggingface.co/mariojacob/zerocloud-models/blob/main/licenses/Hy-MT3-LICENSE.txt
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Seccion de licencias del repo: https://huggingface.co/mariojacob/zerocloud-models#model-licenses
