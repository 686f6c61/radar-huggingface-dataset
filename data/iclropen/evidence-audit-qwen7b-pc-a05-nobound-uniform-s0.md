# iclropen/evidence-audit-qwen7b-pc-a05-nobound-uniform-s0

## Resumen

`evidence-audit-qwen7b-pc-a05-nobound-uniform-s0` es un adaptador LoRA para Qwen2.5-VL-7B-Instruct desarrollado por el grupo de investigacion de iclropen (autores de arXiv:2611.30320) y liberado como material de revision de ICLR 2027. Su proposito es el ground-temporal de evidencia en video: localizar el intervalo temporal donde ocurre un evento descrito por texto, pero forzando al modelo a basar su prediccion en la evidencia visual del evento y no en atajos del dataset.

El adaptador se entrena con un objetivo "placebo-controlled" sobre 2.400 pares del split de entrenamiento de Charades-STA, aplicando operadores de edicion (swap, mask, blur, tshift, shuffle) y comparando la verosimilitud de la respuesta anotada con la de videos editados. La configuracion aqui publicada corresponde a una ablacion concreta: pesos de operador uniformes, alpha = 0,5, beta = 0,1 y sin cota de placebo.

Es relevante ahora porque la tesis del articulo es que la precision de un modelo de temporal grounding no garantiza que este usando la evidencia visual correcta; este checkpoint sirve como referencia reproducible para elites de investigacion sobre dependencia de evidencia. El repo ocupa 0,2 GB y solo contiene los pesos LoRA, por lo que requiere cargar la base Qwen2.5-VL-7B-Instruct (que no se incluye).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=16, alpha=32, dropout 0.05) sobre Qwen2.5-VL-7B-Instruct (transformer multimodal, atencion a vision y texto) |
| Parametros totales | No disponible (los parametros del adaptador no se detallan; el repo completo pesa 0,2 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (el input de video se limita a 2 fps y un maximo de 768 frames; la ventana de contexto textual no se detalla) |
| Tipos de cuantizacion | No disponible (adapter en safetensors; la cuantizacion dependera de la base Qwen2.5-VL-7B-Instruct) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |
| Modelo base | Qwen/Qwen2.5-VL-7B-Instruct |
| Libreria | peft, transformers 5.x (probado con 5.12.1 y peft 0.19.1+) |
| Operadores de edicion | swap, mask, blur, tshift, shuffle (dos por ejemplo) |
| Hiperparametros de entrenamiento | 2.400 pares, 300 pasos, grad. accumulation 8, lr 5e-6, seed 0 |
| Entrada de video | 2 fps, maximo 768 frames |
| Prompt template | `timer1_default` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-7B-Instruct, un transformer multimodal de 7.000 millones de parametros con modulo visual, pero no se anaden parametros nuevos al backbone: se insertan matrices LoRA de rango 16 (alpha 32, dropout 0.05) en las proyecciones q/k/v/o y gate/up/down. La red de atencion del backbone, la torre de vision y el tokenizador no se modifican.

El entrenamiento sigue el objetivo placebo-controlled descrito en la seccion 4 del articulo. Para cada par (video, query) se genera una respuesta anotada y se aplican dos operadores de edicion de video: uno que altera el evento (para que el modelo deba rechazarlo) y otro "placebo" que edita fuera del evento (que no deberia cambiar la prediccion). El objetivo combina la verosimilitud de la respuesta anotada ponderada por alpha y dos margenes de hinge por operador, con una cota de placebo (aqui desactivada). Concretamente, se entrena con 2.400 pares del split de entrenamiento de Charades-STA, 300 pasos de optimizacion, acumulacion de gradientes de 8, tasa de aprendizaje 5e-6 y semilla 0.

## Capacidades

- Grounding temporal de video: estima el intervalo (inicio y fin en segundos) donde ocurre el evento descrito por una query en lenguaje natural.
- Razonamiento multimodal sobre video: Qwen2.5-VL-7B-Instruct aporta comprension visual y de secuencias de frames a 2 fps.
- Resistencia a atajos de evidencia: el objetivo placebo-controlled busca que la prediccion dependa del contenido visual del evento y no de sesgos del dataset o de caracteristicas irrelevantes.
- Auditabilidad de evidencia: el repo proporciona scripts que miden la caida de verosimilitud cuando se edita el evento y la estabilidad con ediciones placebo.
- Adaptacion parametro-eficiente: solo se entrenan matrices LoRA r=16, sin reentrenar el modelo base.
- No se documentan capacidades de tool calling, agentes, multilingue o generacion de codigo especificas para este adaptador.
- No se documentan capacidades de vision de imagenes fijas, audio o thinking mode en el adaptador.

## Casos de uso

- Investigacion en grounding temporal: usar el adaptador para reproducir las metricas de las tablas 2, 6, 7, 10 y 13 del articulo y validar la dependencia de evidencia frente a la precision bruta.
- Auditoria de modelos de video: aplicar los operadores swap, mask, blur, tshift y shuffle a los videos de prueba y medir si el modelo cambia su prediccion cuando se edita el evento frente a ediciones placebo fuera del evento.
- Comparacion de objetivos de entrenamiento: usar este checkpoint como baseline (ablacion con pesos uniformes y sin cota de placebo) frente a variantes del mismo articulo para decidir que regularizacion adoptar en produccion.
- Deteccion de atajos en datasets: emplear la diferencia entre caida de verosimilitud con edicion del evento y con edicion placebo para diagnosticar si un conjunto de datos permite soluciones sin mirar la evidencia.
- Investigacion academica: servir como material reproducible para ICLR 2027 y para grupos que estudien interpretabilidad de modelos VLM en video.
- Seleccion de datos de entrenamiento: identificar ejemplos de Charades-STA donde el modelo base confia en la anotacion pese a editar el evento, y priorizarlos para re-etiquetado o descarte.
- Prototipo de localizacion de eventos en video: integrar el adaptador sobre Qwen2.5-VL-7B-Instruct para localizar acciones descritas por texto en clips cortos (por ejemplo, en analisis de video deportivo o vigilancia, a 2 fps y hasta 768 frames).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el checkpoint aparece en las tablas 2, 6, 7, 10 y 13 y en la figura 3 del articulo arXiv:2611.30320, pero no reproduce las cifras en la ficha publica.

## Requisitos de hardware

- El adaptador pesa 0,2 GB, por lo que el requisito real es el modelo base Qwen2.5-VL-7B-Instruct (no incluido).
- VRAM estimada para el base en bfloat16: aproximadamente 15-16 GB solo para pesos, mas la cache de activaciones y el modulo visual; con video de hasta 768 frames la memoria adicional de vision puede ser significativa.
- No hay datos de VRAM exactos para el checkpoint completo en la informacion disponible.
- GPUs recomendadas: no documentadas en la model card; por tamano del base, se requiere una GPU de al menos 24 GB (por ejemplo, RTX 3090/4090) para bfloat16 a 7B, o una A100/H100 de 40-80 GB para cargas concurrentes y procesamiento de video mas largo.
- Cuantizacion para consumer GPU: se aplica sobre la base Qwen2.5-VL-7B-Instruct (GGUF, AWQ o GPTQ), no sobre el adaptador; no se documentan recetas especificas en la model card.
- Opciones de despliegue: transformers 5.x (probado 5.12.1) con peft >= 0.19.1; la model card no menciona vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.
- Advertencia de versiones: cargar un adaptador guardado con transformers 4.51 bajo 5.x (o viceversa) no lanza error pero deja las matrices LoRA sin usar; usar el script `tools/check_lora_keys.py` para verificarlo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Grounding temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `evidence-audit-qwen7b-pc-a05-nobound-uniform-s0` | LoRA r=16 sobre Qwen2.5-VL-7B | No disponible (video 2 fps, max 768 frames) | Adaptado con objetivo placebo-controlled; sin cifras publicas en la ficha | Apache-2.0 | Publico en Hugging Face (15 descargas, 0 likes) |
| Qwen/Qwen2.5-VL-7B-Instruct | 7B | No disponible en la informacion | Base multimodal sin adaptar | Apache-2.0 | Publico en Hugging Face |
| Otros adaptadores del mismo articulo (`jinzijie-bupt`) | LoRA sobre el mismo base | Igual al base | Variantes con cota de placebo y pesos no uniformes | No disponible | Publicos en huggingface.co/jinzijie-bupt |
| Modelos dedicados de Charades-STA (por ejemplo, ActionFormer, InternVideo) | No disponible | No disponible | Evaluados en Charades-STA | No disponible | No disponible en la informacion proporcionada |

No se han proporcionado cifras comparativas en la informacion disponible mas alla de los identificadores de las variantes del propio articulo.

## Limitaciones y advertencias

- El adaptador depende de Qwen2.5-VL-7B-Instruct y solo contiene pesos LoRA (0,2 GB); no es utilizable de forma autonoma.
- Incompatibilidad silenciosa entre transformers 4.51 y 5.x: sin verificacion explicita (`tools/check_lora_keys.py`) las LoRA pueden no cargarse y el resultado parece correcto sin serlo.
- Sea una ablacion: pesos uniformes de operador y sin cota de placebo, lo que segun el articulo puede dar peor compromiso entre precision y dependencia de evidencia que las variantes completas.
- Dominio de entrenamiento restringido a Charades-STA (videos de actividades cotidianas, 2.400 pares); no hay evidencia de generalizacion a otros dominios como cine, vigilancia o clips largos.
- Entrada de video limitada a 2 fps y 768 frames; eventos muy breves o videos longs pueden no resolverse bien.
- No se documentan sesgos linguisticos, culturales ni de idioma; los idiomas soportados figuran como no disponibles.
- Riesgo de alucinacion: no se han publicado cifras de precision en la ficha, por lo que no puede dimensionarse la tasa de falsos intervalos.
- Licencia Apache-2.0 en el adaptador; la base Qwen2.5-VL-7B-Instruct tambien es Apache-2.0 segun los tags, pero conviene revisar la model card de la base antes de uso comercial.
- Checkpoint de revision: la model card indica que se mantiene sin cambios como material de ICLR 2027; puede quedar obsoleto frente a las versiones con autor visible en `huggingface.co/jinzijie-bupt`.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/iclropen/evidence-audit-qwen7b-pc-a05-nobound-uniform-s0
- Articulo (arXiv): https://arxiv.org/abs/2611.30320
- Codigo: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos de los autores: https://huggingface.co/jinzijie-bupt
- Pagina del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
- Codigo y scripts de evaluacion en Hugging Face: https://huggingface.co/iclropen/evidence-audit-code
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
