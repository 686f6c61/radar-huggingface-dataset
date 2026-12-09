# Litap007/indic-citizen-information-board-pmgsy-florence2-lora

## Resumen

IndicCivic-VLM es un adaptador LoRA sobre el modelo vision-language Florence-2-base de Microsoft (232 millones de parametros), desarrollado por Rohit Manikrao Patil bajo el identificador Litap007. El modelo esta especializado en la extraccion directa de informacion estatutaria estructurada en formato JSON a partir de fotografias de carteles de obra rural india del programa PMGSY (Pradhan Mantri Gram Sadak Yojana). Resuelve un problema muy concreto: los sistemas de OCR seguidos de NLP fallan con carteles deteriorados, oxidados, inclinados o con barro, y el modelo propone un pipeline imagen-a-JSON de extremo a extremo.

Tecnicamente se trata de un adaptador PEFT de rango bajo (r=8, alpha=16) aplicado sobre las proyecciones de atencion `q_proj` y `v_proj` del backbone, con solo 442.368 parametros entrenables (0,1908% del total). Se entrena sobre un dataset propio de carteles informativos ciudadanos en seis idiomas indios: ingles, hindi, marati, tamil, telugu y bengali. La tarea objetivo es DocVQA orientada a la extraccion de campos como coste de sancion, chainage, contratista, ratios de mantenimiento y calendarios DLP.

Su relevancia es doble: por un lado, demuestra que un adaptador de menos de medio millon de parametros puede transformar un modelo generalista en un extractor de dominio muy especifico; por otro, aborda un caso de civic-tech con impacto real en la auditoria de infraestructura publica rural. El modelo es muy ligero y se distribuye con licencia MIT, aunque su alcance esta deliberadamente acotado al dominio de carteles PMGSY.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Florence-2-base (transformer vision-language) + adaptador LoRA (PEFT) |
| Parametros totales | 232 millones (backbone) + 442.368 (adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Florence-2-base usa ventana de texto corta; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (la model card usa float32 en el ejemplo de inferencia) |
| Idiomas soportados | en, hi, mr, ta, te, bn |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT) |
| Libreria | peft |
| Rango LoRA | r=8, alpha=16, dropout=0,05 |
| Modulos objetivo | q_proj, v_proj |
| Modelo base | microsoft/Florence-2-base |
| Dataset de entrenamiento | Litap007/indic-citizen-information-board-pmgsy |
| Tarea pipeline | image-to-text (DocVQA) |

## Arquitectura y entrenamiento

El modelo base Florence-2-base es un transformer vision-language con un encoder visual (DaViT) y un decoder de texto, entrenado originalmente por Microsoft para tareas unificadas de vision como captioning, deteccion, segmentacion y OCR. Sobre el se aplica un adaptador LoRA de bajo rango unicamente en las proyecciones de query y value de la atencion, lo que congela practicamente todo el backbone y entrena solo 442.368 parametros.

El entrenamiento se realiza sobre el dataset Indic Citizen Information Board PMGSY, compuesto por fotografias de carteles de obra rural en seis idiomas indios, con anotaciones estructuradas de campos estatutarios. La model card indica 300 pasos de entrenamiento LoRA. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO; tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El enfoque es deliberadamente minimalista: adaptar un modelo ligero a un dominio estrecho mediante un adaptador de muy bajo rango.

## Capacidades

- Extraccion de informacion estructurada (JSON) a partir de imagenes de carteles de obra: coste de sancion, chainage, contratista, ratios de mantenimiento y calendarios DLP.
- Tarea DocVQA de dominio especifico sobre documentos visuales deteriorados (oxidacion, barro, inclinacion de perspectiva).
- Generacion de texto condicionada a imagen mediante el decoder de Florence-2.
- Soporte multilingue para seis idiomas indios en el dominio de los carteles.
- Capacidad de producir salida JSON valida (76% de sintaxis correcta en el split de test).
- Reconocimiento de entidades numericas de ingenieria civil (costes, fechas, distancias).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision general, audio ni modo thinking.

## Casos de uso

- Auditoria de infraestructura rural: el modelo permite convertir fotografias de carteles PMGSY en registros JSON estructurados, facilitando la verificacion de costes sancionados y contratistas por parte de organismos publicos.
- Digitalizacion de archivos fisicos de obra: se puede usar para poblar bases de datos de proyectos rurales a partir de fotos tomadas por inspectores en campo, sin necesidad de introducir datos manualmente.
- Verificacion de cumplimiento de plazos: al extraer fechas de finalizacion y calendarios DLP, el modelo permite detectar retrasos en obras publicas de forma automatizada.
- Civic-tech y transparencia: aplicaciones ciudadanas que fotografian un cartel y obtienen los datos clave en su idioma, mejorando el acceso a la informacion publica en zonas rurales.
- Monitorizacion por parte de ONG y periodismo de datos: procesamiento masivo de imagenes de carteles para detectar patrones de contratacion o sobrecostes.
- Pipeline de inspeccion movil: integracion en aplicaciones de campo que envian la foto y reciben el JSON para su validacion posterior, dado el bajo coste computacional del adaptador.
- Investigacion en adaptacion de dominio: sirve como referencia metodologica para fine-tuning LoRA de modelos vision-language en dominios muy especializados con pocos datos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 50 carteles de test no vistos, con inclinacion de perspectiva, oxidacion y barro:

| Modelo | Pasos de entrenamiento | JSON valido (%) | Recall de entidades numericas (%) |
|---|---|---|---|
| Florence-2 Base (zero-shot) | 0 | 0,00% | 0,00% (solo tokens de localizacion) |
| IndicCivic-VLM (este adaptador) | 300 | 76,00% | 51,64% (252/488 aciertos) |

El modelo base sin adaptar falla por completo en el dominio, generando tokens de localizacion espacial alucinados. El adaptador mejora hasta un 76% de sintaxis JSON valida y un 51,64% de recall en entidades numericas. No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K, ya que el modelo no esta orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada: al tratarse de un backbone de 232 millones de parametros en float32, la inferencia requiere aproximadamente 1 GB de VRAM, mas el overhead del procesador de imagen.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; funciona bien en RTX 3060, RTX 4090, A100 o H100, aunque el modelo es tan pequeno que no necesita hardware de gama alta.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer con 2 GB o mas de VRAM; tambien puede ejecutarse en CPU o en Apple Silicon (MPS), como muestra el ejemplo de la model card.
- Opciones de despliegue: transformers + PEFT es el camino documentado; al ser un adaptador LoRA sobre Florence-2, se puede fusionar con el backbone para simplificar el despliegue. No se documenta soporte explicito de vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndicCivic-VLM (este) | 232M + 0,44M adaptador | no disponible | DocVQA de dominio (carteles PMGSY) | MIT | Hugging Face |
| microsoft/Florence-2-base | 232M | no disponible | Vision-language general | MIT | Hugging Face |
| Donut (base) | ~200M | 2048 tokens | Document understanding / OCR-free | MIT | Hugging Face |
| LayoutLMv3-base | ~125M | 512 tokens | Document understanding con layout | MIT | Hugging Face |

La comparativa se limita a modelos de document understanding de tamano similar, ya que no existen alternativas publicas equivalentes especializadas en carteles PMGSY. Frente a Donut o LayoutLMv3, la ventaja de IndicCivic-VLM es el ajuste especifico al dominio y el soporte de seis idiomas indios; su desventaja es que no es un modelo generalista y su rendimiento fuera del dominio PMGSY es previsiblemente bajo.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente para carteles PMGSY; su rendimiento fuera de ese dominio no esta evaluado y probablemente sea deficiente.
- El recall de entidades numericas es del 51,64%, lo que implica que aproximadamente la mitad de los numeros criticos (costes, fechas, chainage) pueden no extraerse correctamente en produccion.
- Un 24% de las salidas no son JSON valido, por lo que se requiere validacion y manejo de errores en cualquier pipeline real.
- El modelo base Florence-2 tiene sesgos inherentes a sus datos de preentrenamiento, no documentados en la model card.
- Riesgo de alucinacion en campos no presentes en la imagen o en carteles muy deteriorados.
- No se documenta el comportamiento en condiciones de iluminacion extrema, angulos muy oblicuos o resoluciones bajas.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre la exactitud de los datos extraidos, algo critico en contextos de auditoria publica.
- El tamano del repositorio es de 0,0 GB, coherente con un adaptador LoRA pequeno; no incluye los pesos del backbone, que deben descargarse por separado.
- No se documentan limitaciones especificas de contexto o de idioma mas alla de los seis idiomas soportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Litap007/indic-citizen-information-board-pmgsy-florence2-lora
- Dataset: https://huggingface.co/datasets/Litap007/indic-citizen-information-board-pmgsy
- Modelo base Florence-2-base: https://huggingface.co/microsoft/Florence-2-base
- Licencia MIT: https://opensource.org/licenses/MIT
