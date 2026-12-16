# GCSA-AiLab/GLM-5.3-Flash-Uncensored

## Resumen

GLM-5.3-Flash-Uncensored es una derivacion no oficial de zai-org/GLM-5.3-Flash publicada por GCSA-AiLab. El modelo base, desarrollado por Z.ai, es el primer GLM-5 entrenado de forma nativa con multiples modalidades: interpreta texto, imagenes y video para generar codigo o planificar secuencias de llamadas a herramientas. Su preentrenamiento utilizo aproximadamente 30 billones de tokens multimodales y combina atencion dispersa y lineal para reducir el coste de entradas largas.

La arquitectura es un transformer MoE de 320.000 millones de parametros totales con 18.000 millones activos por token, 45 capas y 8 de 288 expertos enrutados mas un experto compartido por capa. La ventana de contexto del modelo original alcanza 1.048.576 tokens y ofrece tres niveles de esfuerzo de razonamiento.

Esta variante aplica un ajuste de comportamiento de rechazo (etiquetado como "abliteration") mediante LoRA v2 ya fusionado en los pesos, con cuantizaciones FP8 y NVFP4 publicadas. Es relevante para quienes necesitan un modelo multimodal de gran contexto sin filtros de rechazo, aunque su caracter no oficial y la ausencia de evaluaciones publicadas exigen validacion propia antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (45 capas, 288 expertos enrutados, 8 activos + 1 compartido por capa), atencion dispersa y lineal |
| Parametros totales | 320.000 millones (320B) |
| Parametros activos | 18.000 millones (18B) por token |
| Longitud de contexto | Hasta 1.048.576 tokens en la configuracion original |
| Tipos de cuantizacion | FP8 y NVFP4 (carpetas publicadas); pesos en safetensors |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | Safetensors (LoRA v2 fusionado) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo mixture-of-experts con 45 capas. Cada capa MoE selecciona 8 de 288 expertos enrutados y suma un experto compartido, lo que da 18.000 millones de parametros activos sobre un total de 320.000 millones. El preentrenamiento del modelo original consumio unos 30 billones de tokens multimodales (texto, imagen y video) y emplea atencion dispersa junto con atencion lineal para contener el coste computacional en secuencias muy largas.

La derivacion de GCSA-AiLab no documenta datos de entrenamiento propios: se limita a indicar que el LoRA v2 de "abliteration" ya esta fusionado en los pesos y que no debe reaplicarse el adaptador original. No se especifican detalles del dataset de ajuste, si hubo DPO o RLHF, ni la metodologia exacta del ajuste de rechazo. El modelo base soporta tres niveles de esfuerzo de razonamiento, pero la model card no indica si esta variante los conserva intactos.

## Capacidades

- Generacion de texto en modo multimodal: entrada de texto, imagenes y video, salida de texto.
- Generacion y edicion de codigo a partir de descripciones textuales o visuales (capturas, diagramas, video).
- Planificacion de secuencias de llamadas a herramientas para aplicaciones (tool calling multi-paso).
- Razonamiento con tres niveles de esfuerzo configurables en el modelo base.
- Procesamiento de contexto muy largo (hasta 1.048.576 tokens en la configuracion original).
- Comportamiento de rechazo alterado experimentalmente respecto al modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de soporte tecnico con imagenes: el modelo puede recibir capturas de pantalla o fotos de errores junto con texto y generar diagnosticos o pasos de resolucion, aprovechando su entrada image-text-to-text.
- Generacion de codigo desde video o diagramas: a partir de una grabacion de una interfaz o un esquema de arquitectura, el modelo puede producir scaffolding de codigo o documentacion tecnica.
- Agentes de automatizacion con tool calling: su capacidad para planificar secuencias de llamadas a herramientas permite integrarlo en pipelines que consultan APIs, ejecutan comandos o encadenan acciones multi-paso.
- Analisis de documentos extensos: con hasta 1.048.576 tokens de contexto en la configuracion original, es adecuado para resumir o extraer informacion de repositorios, expedientes o transcripciones largas.
- Asistencia en investigacion con contenido sensible: al eliminar el comportamiento de rechazo, puede emplearse en analisis de seguridad, red teaming o estudio de contenido que el modelo base filtraria, siempre con validacion humana.
- Prototipado de asistentes visuales: para demos que combinan imagen y texto (accesibilidad, descripcion de escenas, extraccion de datos de formularios escaneados) con despliegue en GPU de alta gama.
- Evaluacion comparativa de cuantizaciones: las variantes FP8 y NVFP4 permiten medir el impacto de la precision reducida en tareas multimodales dentro de un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos en FP8 ocupan aproximadamente 320 GB (320B parametros a 8 bits); en NVFP4, aproximadamente 160 GB. El repo completo pesa 511,0 GB.
- GPU recomendadas: para FP8, configuraciones multi-GPU con H100 80 GB (al menos 4-5 unidades) o H200; para NVFP4, GPUs Blackwell (B200) con soporte nativo de FP4.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) ni en una unica GPU de datacenter de 80 GB en ninguna de las cuantizaciones publicadas.
- Opciones de despliegue: no documentadas en la informacion proporcionada; por formato safetensors y tamano, requiere frameworks de inferencia distribuida (vLLM, TGI o SGLang) con soporte de FP8/FP4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Uncensored (esta variante) | 320B totales / 18B activos | 1.048.576 tokens (original) | Texto, imagen, video | MIT | Hugging Face, no oficial |
| zai-org/GLM-5.3-Flash (base) | 320B totales / 18B activos | 1.048.576 tokens | Texto, imagen, video | MIT | Hugging Face, oficial |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion directa documentada es con el modelo base: misma arquitectura y contexto, con la diferencia del LoRA de abliteration fusionado y las cuantizaciones FP8/NVFP4. No se dispone de datos de rendimiento que permitan comparar con otros modelos de la misma categoria.

## Limitaciones y advertencias

- El ajuste de comportamiento de rechazo es experimental y puede alterar las salvaguardas del modelo; la propia model card recomienda validar salidas y medidas de seguridad antes de usarlo.
- Derivacion no oficial: no cuenta con soporte ni garantias de Z.ai, y las actualizaciones del modelo base no se propagan automaticamente.
- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa del impacto del ajuste en calidad, razonamiento o multimodalidad.
- Riesgo de alucinacion no evaluado en esta variante; en modelos de este tamano y con contexto muy largo conviene verificar hechos y citas.
- Idiomas soportados no documentados.
- Requisitos de hardware muy elevados: incluso en NVFP4 necesita aproximadamente 160 GB de VRAM, lo que excluye GPUs de consumo.
- El LoRA v2 ya esta fusionado; aplicar de nuevo el adaptador original corromperia los pesos.
- Licencia MIT heredada del modelo base; el uso comercial esta permitido, pero la responsabilidad legal por el contenido generado recae en el usuario.
- El repo ocupa 511,0 GB, lo que implica costes de almacenamiento y descarga considerables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Configuracion oficial: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/config.json
- Documentacion de Z.ai: https://docs.z.ai/guides/vlm/glm-5.3-flash
- Licencia upstream: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/LICENSE
- Guia en ingles: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored/blob/main/docs/en.md
- Detalles tecnicos en ingles: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored/blob/main/docs/technical-en.md
- Pesos FP8: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored/tree/main/FP8
- Pesos NVFP4: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored/tree/main/NVFP4
