# Escanor-the-sin-of-pride/floorplan-3d-vision

## Resumen

floorplan-3d-vision es un adaptador LoRA publicado por el usuario Escanor-the-sin-of-pride sobre el modelo base Qwen/Qwen2-VL-2B-Instruct. Se trata, por tanto, de un ajuste fino parametrizado eficiente (PEFT) del modelo vision-lenguaje de 2 mil millones de parametros de Alibaba Qwen, orientado segun su nombre a tareas de interpretacion de planos de planta y vision 3D. El repositorio contiene unicamente los pesos del adaptador (0,1 GB), no el modelo completo, y se distribuye en formato safetensors para su carga con la libreria PEFT y Transformers.

La relevancia de esta ficha es limitada: la model card esta practicamente vacia (conserva la plantilla original de Hugging Face con marcadores "More Information Needed" en todas las secciones), no se declara licencia, no se documentan idiomas, datos de entrenamiento, hiperparametros ni evaluacion. El modelo acumula 56 descargas y ningun "like" en el momento de la consulta, lo que sugiere un experimento personal mas que un artefacto listo para produccion.

A pesar de la escasez de informacion, el modelo hereda las capacidades del base Qwen2-VL-2B-Instruct (comprension de imagen y texto, contexto largo, soporte multilingue), por lo que esta ficha describe esas capacidades heredadas y advierte explicitamente de que cualquier dato especifico del ajuste fino no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer vision-lenguaje Qwen2-VL-2B-Instruct |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 2,2 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en el adaptador; el base Qwen2-VL-2B-Instruct soporta hasta 32 768 tokens |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion GGUF/AWQ mediante herramientas externas) |
| Idiomas soportados | No disponibles en la model card; el base declara soporte multilingue (ingles, chino y otros) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA) |
| Libreria | peft 0.21.3, transformers |
| Tamano del repositorio | 0,1 GB |
| Pipeline declarado | text-generation |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, es decir, un conjunto de matrices de bajo rango inyectadas en las capas del transformer base Qwen2-VL-2B-Instruct. El modelo base combina un encoder visual tipo ViT con un decoder de lenguaje Qwen2 de 2 mil millones de parametros, con atencion multimodal que procesa imagenes a resolucion variable. El adaptador modifica un subconjunto de pesos; no se especifica en la model card que modulos se adaptaron, el rango (r), el alpha, el dropout ni la tasa de aprendizaje empleada.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de las imagenes (planos de planta, renders 3D, capturas CAD), ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan las horas de GPU ni el hardware utilizado. La unica referencia tecnica concreta es la version de PEFT (0.21.3) y el tag arxiv:1910.09700, que corresponde al articulo de Lacoste et al. sobre impacto ambiental del aprendizaje automatico y aparece en la plantilla por defecto, no como contribucion del autor.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del base Qwen2-VL-2B-Instruct.
- Comprension de imagenes: el base acepta imagenes y las procesa junto al texto; el ajuste sugiere especializacion en planos de planta y escenas 3D, aunque no se documenta el alcance real.
- Razonamiento visual basico y respuesta a preguntas sobre imagenes (VQA).
- Soporte de tool calling y function calling heredado del base.
- Capacidades multilingues heredadas (no verificadas en el adaptador).
- No se documentan modos especiales (thinking, audio, video) ni capacidades adicionales del ajuste.

## Casos de uso

- Digitalizacion de planos de planta: el adaptador podria emplearse para extraer descripciones textuales de planos arquitectonicos (numero de habitaciones, distribucion, etiquetas), aprovechando el encoder visual del base. Requiere validacion manual porque no hay evaluacion publicada.
- Asistencia en diseno de interiores: dado un plano o render, generar sugerencias textuales de mobiliario o distribucion. Adecuado por el bajo coste del modelo de 2B, pero con calidad incierta al no haber benchmarks.
- Prototipado rapido de pipelines vision-lenguaje: sirve como ejemplo de como aplicar un LoRA sobre Qwen2-VL-2B-Instruct con PEFT, util para equipos que quieran replicar el flujo.
- Investigacion academica sobre ajuste eficiente: el adaptador puede usarse como caso de estudio de fine-tuning de bajo rango en dominios visuales especializados.
- Generacion de documentacion tecnica a partir de imagenes: convertir bocetos o capturas 3D en descripciones para manuales, con supervision humana.
- Educacion y demostraciones: por su tamano reducido (0,1 GB de adaptador + 2B de base) puede desplegarse en portatiles con GPU consumer para talleres o demos.
- No se recomienda su uso en produccion sin una evaluacion propia previa, dado que no hay licencia declarada ni metricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador requiere cargar el base Qwen2-VL-2B-Instruct. En fp16 el base ocupa aproximadamente 4,5 GB; en cuantizacion 4 bits (GGUF/AWQ) baja a unos 1,5-2 GB. El adaptador anade decenas de MB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16 (RTX 3060 12 GB, RTX 4060 Ti, RTX 4090, A100, H100). Para cuantizacion 4 bits basta con 4 GB.
- Cabe en GPU consumer: si, en RTX 3060, RTX 4060, RTX 4070 y superiores.
- Opciones de despliegue: Transformers + PEFT (carga directa del adaptador), vLLM (si se fusiona el adaptador con el base), llama.cpp/Ollama (requiere convertir y fusionar previamente), TGI.
- Latencia y throughput: no disponibles para este adaptador; el base 2B en una RTX 4090 suele generar decenas de tokens por segundo en fp16, pero no hay medicion publicada para este ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| floorplan-3d-vision (este) | Adaptador sobre 2B | No disponible (base 32k) | No disponible | Hugging Face, 56 descargas |
| Qwen/Qwen2-VL-2B-Instruct | 2,2B | 32 768 tokens | Apache 2.0 (base) | Hugging Face, ampliamente usado |
| Qwen/Qwen2-VL-7B-Instruct | 8,3B | 32 768 tokens | Apache 2.0 | Hugging Face |
| Llama-3.2-11B-Vision-Instruct | 11B | 128k tokens | Llama 3.2 Community License | Hugging Face |

La comparativa se limita a parametros y licencia porque no hay benchmarks del adaptador. Frente al base Qwen2-VL-2B-Instruct, este LoRA anade especializacion (presuntamente en planos 3D) pero pierde la garantia de licencia clara y de evaluacion publica.

## Limitaciones y advertencias

- Model card vacia: no hay informacion sobre datos, sesgos, evaluacion ni uso previsto; cualquier despliegue requiere validacion propia.
- Licencia no declarada: no se puede asumir uso comercial; el base Qwen2-VL-2B-Instruct es Apache 2.0, pero el adaptador no especifica terminos.
- Riesgo de alucinacion: como todo modelo generativo de 2B, puede inventar elementos en planos o descripciones visuales, especialmente en imagenes complejas.
- Capacidad visual limitada por el tamano del base (2B): peor rendimiento en OCR de planos densos o detalles finos que modelos de 7B o superiores.
- Idiomas no documentados: no se garantiza un buen rendimiento en castellano; el base esta optimizado para ingles y chino.
- Sin benchmarks: no se puede comparar objetivamente con alternativas ni estimar la mejora real del ajuste.
- Repositorio de 0,1 GB: solo contiene el adaptador; es imprescindible descargar el base por separado.
- Fecha de creacion futura (2026) en los metadatos: posible inconsistencia del repositorio, conviene verificar la integridad de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Escanor-the-sin-of-pride/floorplan-3d-vision
- Modelo base: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- PEFT: https://github.com/huggingface/peft
- Paper de referencia citado en la plantilla (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
