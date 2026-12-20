# Charomi-AI/Charomi-1.5-Mini-60B-FP8

## Resumen

Charomi-1.5-Mini-60B-FP8 es un modelo multimodal de tipo Mixture-of-Experts (MoE) publicado por Charomi-AI en el Hub de Hugging Face, derivado por cuantizacion a FP8 del modelo base Qwen/Qwen4-35B-A3B-FP8. La model card lo describe como un modelo "equilibrado" orientado a analisis, generacion de codigo y uso de herramientas (tool calling), con arquitectura MoE de aproximadamente 60.000 millones de parametros totales y unos 3.000 millones activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso de tamano equivalente.

El pipeline declarado es `image-text-to-text`, por lo que el modelo admite entradas de imagen y texto, aunque la model card no detalla la arquitectura del codificador visual ni la resolucion soportada. La publicacion se realiza en formato FP8 (safetensors) con soporte declarado para vLLM, lo que apunta a despliegue en GPU con aceleracion de hardware para operaciones de 8 bits. El repositorio ocupa 60,2 GB y el recuento de parametros de los pesos completos en el Hub es de 56.823.261.843.

La relevancia de esta ficha radica en que se trata de una publicacion reciente (creada el 19 de diciembre de 2026) con cero descargas y cero "likes" en el momento de la consulta, sin resultados de benchmarks publicados ni documentacion tecnica detallada en la informacion disponible. Esto obliga a tratar el modelo como no validado por la comunidad y a recomendar evaluacion propia antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts), tag `qwen4_moe`, derivada de Qwen/Qwen4-35B-A3B-FP8 |
| Parametros totales | 56.823.261.843 (segun metadatos del Hub); ~60B declarados en la model card |
| Parametros activos | ~3B (declarado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (formato del repositorio); no se documentan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8) |
| Pipeline declarado | image-text-to-text |
| Tamano del repositorio | 60,2 GB |
| Motor de inferencia recomendado | vLLM (tag `vllm`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts identificada por el tag `qwen4_moe` y declarada como derivada de Qwen/Qwen4-35B-A3B-FP8. La nomenclatura del modelo base sugiere una familia Qwen4 con 35B de parametros totales y 3B activos, mientras que la model card de Charomi indica 60B totales y 3B activos; esta discrepancia entre el nombre del modelo base y las cifras declaradas no se resuelve en la informacion disponible. El tag de cuantizacion del modelo base (`base_model:quantized:Qwen/Qwen4-35B-A3B-FP8`) indica que Charomi-1.5-Mini-60B-FP8 es, a su vez, una cuantizacion FP8 de un modelo ya cuantizado, lo que introduce una doble etapa de cuantizacion cuyas implicaciones de precision no se documentan.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card se limita a una descripcion de una linea en ruso e ingles. Tampoco se detalla la arquitectura del componente multimodal (codificador visual, proyector, estrategia de fusion de tokens de imagen) pese a que el pipeline es `image-text-to-text`.

## Capacidades

- Generacion de texto y analisis: la model card menciona explicitamente "analisis" como dominio objetivo.
- Generacion de codigo: declarada como capacidad principal en la model card.
- Uso de herramientas (tool calling / function calling): mencionado como "tools" en la model card.
- Multimodalidad imagen-texto: el pipeline declarado es `image-text-to-text`, por lo que se espera soporte de entrada de imagenes junto con texto.
- Razonamiento multi-paso y agentes: no disponible de forma explicita; el soporte de herramientas sugiere uso en flujos agenticos, pero no hay documentacion que lo confirme.
- Capacidades multilingues: no disponible; no se listan idiomas soportados.
- Modo de pensamiento (thinking): no disponible.
- Audio: no disponible.

## Casos de uso

- Asistente de codigo en IDE: el modelo puede integrarse como backend de autocompletado y generacion de funciones en un plugin de editor, aprovechando su tamano activo reducido (~3B) para mantener latencias bajas en GPUs de gama alta. Adecuado por su orientacion declarada a codigo y su formato FP8 compatible con vLLM.
- Analisis de documentos con imagenes: al soportar entrada `image-text-to-text`, puede extraer informacion de capturas de pantalla, diagramas o facturas escaneadas y devolver resumenes estructurados. Util en pipelines de digitalizacion documental.
- Agente con tool calling en automatizacion de tareas: el soporte declarado de herramientas permite conectar el modelo a APIs externas (busqueda, bases de datos, ejecucion de codigo) en flujos multi-paso. Requiere evaluacion previa de fiabilidad en llamadas a funciones, dado que no hay benchmarks publicados.
- Generacion de codigo en pipelines de CI/CD: puede emplearse para revision automatica de pull requests, generacion de tests o explicacion de errores de compilacion, con el modelo servido mediante vLLM en un cluster interno.
- Chat de soporte tecnico especializado en desarrollo: conversaciones multi-turno sobre APIs, configuracion de infraestructura o depuracion, aprovechando la ventana de contexto (no documentada, por lo que habria que medirla antes de fijar el diseno).
- Prototipado de aplicaciones multimodales: al ser un modelo MoE de ~3B activos, resulta viable para experimentacion en entornos de investigacion con una o dos GPUs, sirviendo como base para comparar con alternativas densas de tamano similar.
- Clasificacion y extraccion de informacion sobre imagenes: tareas de etiquetado o extraccion de campos de documentos visuales en procesos internos de bajo volumen, donde la licencia Apache 2.0 permite uso comercial sin restricciones de atribucion complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales (MMMU, DocVQA u otras), y el repositorio no presenta comparativas con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 60,2 GB en FP8, por lo que la carga completa de pesos requiere al menos ~61 GB de memoria de GPU, mas el espacio para la cache KV. Con cuantizacion adicional a 4 bits (no publicada por el autor) el modelo podria situarse en torno a 30-35 GB.
- GPU recomendadas: para FP8 nativo, GPUs con soporte de FP8 y al menos 80 GB de memoria, como H100 80GB, H200 o A100 80GB (este ultimo sin aceleracion FP8 nativa, con posible conversion a BF16 y mayor consumo). Para cargas de trabajo mas ligeras, un par de GPUs de 48 GB (L40S, A6000) con tensor parallelism.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en FP8 sin cuantizacion adicional y offload, dado el tamano de 60,2 GB del repositorio. Seria necesario cuantizar a 4 bits o usar descarga parcial a CPU/RAM, con penalizacion severa de latencia.
- Opciones de despliegue: vLLM es el motor explicitamente etiquetado en el repositorio y el mas adecuado para FP8 en GPUs Hopper. Tambien podria servirse con TGI o SGLang si admiten el formato de pesos; llama.cpp/Ollama requeririan conversion a GGUF y cuantizacion adicional, no proporcionada por el autor.
- Latencia y throughput estimados: no disponibles. Al tratarse de un MoE con ~3B parametros activos, se espera un throughput por token superior al de un modelo denso de 60B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Charomi-1.5-Mini-60B-FP8 | ~56,8B totales / ~3B activos (MoE) | no disponible | Apache 2.0 | safetensors FP8 | Multimodal (image-text-to-text), derivado de Qwen4-35B-A3B-FP8 |
| Qwen/Qwen4-35B-A3B-FP8 (modelo base) | 35B totales / 3B activos (MoE) | no disponible | Apache 2.0 (heredada) | safetensors FP8 | Modelo base declarado; sin informacion adicional disponible |
| Alternativas MoE de ~3B activos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de informacion suficiente para una comparativa cuantitativa con alternativas concretas: no hay benchmarks del modelo ni datos de contexto o idiomas que permitan contrastarlo con otros modelos MoE de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de validacion comunitaria: 0 descargas y 0 "likes" en el momento de la consulta; no hay evidencia de uso ni evaluacion independiente.
- Sin benchmarks publicados: no es posible estimar su calidad en codigo, matematicas, razonamiento o tareas multimodales sin evaluacion propia.
- Discrepancia en el recuento de parametros: la model card declara 60B totales y 3B activos, mientras que el modelo base se denomina Qwen4-35B-A3B-FP8 y los metadatos del Hub reportan 56.823.261.843 parametros. Esta inconsistencia debe verificarse antes de planificar el despliegue.
- Doble cuantizacion: el modelo es una cuantizacion FP8 de un modelo base ya cuantizado en FP8, lo que puede degradar la precision respecto al modelo original en tareas sensibles (matematicas, codigo de baja frecuencia, razonamiento largo).
- Contexto e idiomas no documentados: no se puede garantizar el soporte de ventanas largas ni de idiomas distintos del ingles y el ruso (los dos idiomas presentes en la model card).
- Riesgo de alucinacion: no hay informacion sobre alineacion (RLHF/DPO) ni sobre tasas de alucinacion medidas; en tareas de codigo y tool calling esto es especialmente critico.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; conviene revisar tambien las condiciones del modelo base Qwen4-35B-A3B-FP8, ya que la licencia derivada debe ser compatible.
- Documentacion minima: la model card es una sola linea; no hay guia de prompt, plantilla de chat, parametros de muestreo recomendados ni instrucciones de despliegue mas alla del tag `vllm`.
- Compatibilidad FP8: el despliegue en GPUs sin soporte nativo de FP8 (por ejemplo, A100 o RTX 4090) puede requerir conversion a BF16, lo que duplica el requisito de memoria a ~120 GB.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Charomi-AI/Charomi-1.5-Mini-60B-FP8
- Modelo base declarado: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Perfil del autor en Hugging Face: https://huggingface.co/Charomi-AI
- No se han encontrado en la informacion disponible papers, blogs, repositorios de codigo ni demos adicionales.
