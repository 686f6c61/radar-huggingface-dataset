# iclropen/evidence-audit-qwen7b-twostage-a05-b003-s0

## Resumen

`evidence-audit-qwen7b-twostage-a05-b003-s0` es un adaptador LoRA (PEFT) sobre el modelo multimodal Qwen/Qwen2.5-VL-7B-Instruct, publicado por el grupo iclropen como parte de la revisión anónima del artículo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (ICLR 2027, arXiv:2611.30320). No es un modelo independiente: necesita cargarse sobre los pesos base de Qwen2.5-VL-7B-Instruct.

El adaptador aborda un problema concreto del *video temporal grounding*: que un modelo acierte la ventana temporal predicha no garantiza que su decisión dependa de la evidencia visual real. Para corregirlo se entrena con un objetivo "placebo-controlled" que penaliza respuestas correctas obtenidas cuando se editan las regiones del vídeo que contienen el evento (swap, mask, blur, tshift, shuffle), manteniendo la fidelidad de la respuesta mediante un término ponderado por α = 0,5 y un margen de placebo β = 0,03.

Es relevante porque aplica un esquema de entrenamiento en dos fases (primero SFT, después este objetivo de auditoría de evidencia) sobre un VLM de 7B ampliamente desplegable, y publica el checkpoint exacto usado en las Tablas 6, 13 y 16 y la Figura 5 del artículo, lo que permite reproducir la evaluación sobre Charades-STA con un coste de hardware moderado (repo de 0,2 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal Qwen2.5-VL-7B-Instruct |
| Parametros totales | No disponible para el adaptador (repo de 0,2 GB); el modelo base Qwen2.5-VL-7B-Instruct tiene ~7B |
| Parametros activos | No aplica (no es MoE; LoRA r=16 sobre proyecciones q/k/v/o y gate/up/down) |
| Longitud de contexto | No disponible en la informacion proporcionada; heredada del modelo base |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen2.5-VL-7B-Instruct |
| Libreria | peft (transformers 5.x, probado con 5.12.1 y peft 0.19.1+) |
| Tamano del repositorio | 0,2 GB |
| Modelo base | Qwen/Qwen2.5-VL-7B-Instruct |
| Hiperparametros LoRA | r=16, alpha=32, dropout 0.05 |
| Dataset de entrenamiento | 2.400 pares del split de entrenamiento de Charades-STA |
| Entrada de video | 2 fps, maximo 768 fotogramas |
| Etiquetas de razonamiento | No aplica / no disponible |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-7B-Instruct, un VLM transformer que procesa vídeo a 2 fps con un máximo de 768 fotogramas en el pipeline de entrenamiento. Los LoRA (r=16, alpha=32, dropout 0,05) cubren las proyecciones q/k/v/o y gate/up/down, es decir, atención y MLP del bloque transformer.

El entrenamiento sigue un esquema en dos etapas: primero un adaptador SFT (`evidence-audit-qwen7b-sft-s0`) y después el objetivo *placebo-controlled* descrito en la Sección 4 del artículo. El objetivo conserva la probabilidad de la respuesta anotada (ponderada por α = 0,5) y añade dos márgenes por operador de edición: la respuesta anotada debe ser más probable en el vídeo limpio y en un vídeo con una edición placebo emparejada fuera del evento que en el vídeo con el evento editado. Un término hinge limita la caída bajo la edición placebo a `≤ 1,25 × caída de referencia + 0,10`. Se usan pesos de operador con Group-DRO, cinco operadores de edición (swap, mask, blur, tshift, shuffle) con dos por ejemplo, 300 pasos de optimizador, acumulación de gradiente 8, learning rate 5e-6 y semilla 0. El trainer es `code/27_papo_train_qcdro_v3seln_r5.py`. Las plantillas de prompt utilizan `timer1_default`.

## Capacidades

- Localización temporal de eventos en vídeo (*video temporal grounding*): devuelve intervalos temporales para una consulta en lenguaje natural sobre un vídeo de entrada.
- Dependencia de evidencia: el objetivo de entrenamiento busca que la predicción cambie cuando se edita la región del evento y permanezca estable ante ediciones placebo fuera del evento.
- Razonamiento multimodal sobre vídeo heredado del Qwen2.5-VL-7B-Instruct base (descripción y comprensión de secuencias de vídeo a 2 fps).
- Procesamiento de vídeo largo: hasta 768 fotogramas en el pipeline de entrenamiento.
- No se documentan en la información disponible capacidades de *tool calling*, agentes o *multi-step reasoning* específicas del adaptador.
- No se documentan modos de *thinking*, audio ni capacidades multilingües específicas del adaptador.

## Casos de uso

- **Auditoría de robustez de modelos de grounding**: usar el adaptador para comprobar si un sistema de localización temporal depende realmente del contenido del vídeo o solo de sesgos del dataset. La evaluación reproduce el protocolo de edición (swap, mask, blur, tshift, shuffle) del artículo.
- **Búsqueda de momentos en vídeo en archivos de vigilancia o deporte**: dado un vídeo largo (hasta 768 fotogramas a 2 fps) y una consulta textual, el adaptador predice la ventana temporal del evento, útil para indexar clips.
- **Reproducción de resultados de investigación**: los checkpoints exactos del artículo permiten validar las Tablas 6, 13 y 16 y la Figura 5 sobre Charades-STA sin reentrenar.
- **Generación de datos de entrenamiento con control de evidencia**: el mismo objetivo placebo-controlled se puede aplicar como filtro para descartar ejemplos donde el modelo acierta por atajos.
- **Evaluación de pipelines de VLM**: como caso de prueba en suites de evaluación que midan fidelidad de la respuesta ante perturbaciones controladas del input visual.
- **Prototipado de asistentes sobre vídeo**: sobre el base Qwen2.5-VL-7B-Instruct, el adaptador puede servir para prototipos de consulta temporal en demostraciones o *demos* internas con GPU de consumo medio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las Tablas 6, 13 y 16 y la Figura 5 del artículo (arXiv:2611.30320) para los datos cuantitativos del checkpoint.

## Requisitos de hardware

- El adaptador pesa 0,2 GB; el modelo base Qwen2.5-VL-7B-Instruct necesita cargarse además (aprox. 14–15 GB en bf16, ~8 GB en cuantización de 4 bits; estimación orientativa, no disponible en la documentación del autor).
- Necesita transformadores 5.x (probado con 5.12.1) y peft 0.19.1 o posterior; los adaptadores guardados con transformers 4.51 usan nombres de módulo distintos y se cargan sin error pero dejando los pesos LoRA sin usar. Usar `tools/check_lora_keys.py` del repositorio de código para verificar la carga.
- GPU recomendadas: A100/H100 para la evaluación completa del artículo; en consumo, una RTX 4090 o superior puede cargar el modelo base en bf16 o cuantizado (estimación orientativa).
- Video de entrada: 2 fps y máximo 768 fotogramas, lo que implica un volumen de tokens visuales elevado y un requisito de VRAM adicional en inferencia.
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` + `qwen-vl-utils` con `device_map="auto"`. No se documentan en la información disponible soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Licencia | Concentrado en evidencia | Disponibilidad |
|---|---|---|---|---|---|
| `iclropen/evidence-audit-qwen7b-twostage-a05-b003-s0` | Qwen2.5-VL-7B-Instruct | LoRA (PEFT) | Apache 2.0 | Sí (objetivo placebo-controlled) | Hugging Face (repo público de revisión) |
| Qwen/Qwen2.5-VL-7B-Instruct | — | Modelo completo | Apache 2.0 | No | Hugging Face |
| `iclropen/evidence-audit-qwen7b-sft-s0` (fase SFT) | Qwen2.5-VL-7B-Instruct | LoRA (PEFT) | Apache 2.0 | No (SFT inicial) | Hugging Face |
| Otros VLM de grounding temporal de 7B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se ha identificado en la información disponible una comparativa cuantitativa frente a modelos de grounding temporal de la misma categoría; los datos de comparación están en el artículo.

## Limitaciones y advertencias

- **Solo experimenta con Charades-STA**: el entrenamiento usa 2.400 pares del split de entrenamiento de ese dataset; la generalización a otros datasets o dominios no está documentada.
- **Dependencia de la versión de transformers**: si se carga con transformers 4.x, los pesos LoRA quedan sin usar silenciosamente; se recomienda la versión 5.12.1 con peft 0.19.1 o superior.
- **Licencia del modelo base**: el adaptador es Apache 2.0, pero Qwen2.5-VL-7B-Instruct tiene su propia licencia y condiciones de uso; revisar la model card del base antes de uso comercial.
- **Sesgos y alucinación**: no se documentan análisis específicos; el *grounding* temporal puede producir intervalos incorrectos o invenciones en consultas sin evento en el vídeo.
- **Idiomas**: no disponibles en la información del modelo.
- **Estado de publicación**: el repositorio corresponde a la copia anónima de la revisión de ICLR 2027; aunque el artículo ya fue aceptado y publicado con autores, el checkpoint se mantiene sin cambios.
- **Evaluación parcial**: el checkpoint es uno de varios del artículo y debe usarse junto con los scripts del repositorio de código para reproducir resultados.

## Enlaces

- Hugging Face: https://huggingface.co/iclropen/evidence-audit-qwen7b-twostage-a05-b003-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Repositorio de código (identificadores y scripts): https://huggingface.co/iclropen/evidence-audit-code
- Paper: https://arxiv.org/abs/2611.30320
- Código en GitHub: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos del grupo: https://huggingface.co/jinzijie-bupt
- Página del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
