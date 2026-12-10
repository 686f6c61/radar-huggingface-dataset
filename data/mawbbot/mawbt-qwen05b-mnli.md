# mawbbot/mawbt-qwen05b-mnli

## Resumen

MawbT NLI LoRA es un adaptador PEFT/LoRA de rango 8 entrenado sobre el modelo base Qwen2.5-0.5B para la tarea de inferencia de lenguaje natural (NLI). Dado un par formado por una premisa y una hipótesis, el adaptador debe clasificar la relacion entre ambas en una de tres categorias: implicacion (entailment), neutral o contradiccion. Lo desarrolla el usuario mawbbot como cuarto artefacto de un portafolio de auto-suficiencia denominado MawbT, cuyo objetivo es demostrar un pipeline completo de entrenamiento, publicacion y verificacion remota.

El modelo es relevante no por su calidad final, sino por su honestidad metodologica: el autor publica explicitamente que el adaptador es debil para NLI real de tres clases y lo etiqueta como BETA. El adaptador entrena solo 1.081.344 parametros sobre los aproximadamente 498 millones del modelo base, con un dataset reducido de 2.000 filas de entrenamiento y 256 de evaluacion procedentes de setfit/mnli.

La relevancia practica es limitada para produccion: en una evaluacion con datos realmente frescos (60 filas fuera de todo el conjunto de entrenamiento) el adaptador alcanza solo un 46,7% de acierto y predice cero veces la clase contradiccion. Sirve como demostracion de infraestructura y como ejemplo de reporte transparente de resultados, no como clasificador NLI desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B) con adaptador LoRA (r=8, alpha=16, dropout=0.05 sobre q/k/v/o_proj) |
| Parametros totales | Aproximadamente 498M en el modelo base; 1.081.344 parametros entrenables en el adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-0.5B) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; el modelo base admite las cuantizaciones habituales de la familia Qwen2.5) |
| Idiomas soportados | No disponible (el dataset MNLI es predominantemente en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen2.5-0.5B |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-0.5B, un transformer decoder-only de la familia Qwen2.5. La tecnica de ajuste es LoRA con rango 8, alpha 16 y dropout 0.05 aplicada a las proyecciones q_proj, k_proj, v_proj y o_proj. El entrenamiento se realizo en fp16 sobre una GPU Quadro P2200 de 5 GB, con un pico de memoria de 2,50 GB y un tiempo de pared de 1.696 segundos para 1.000 pasos con batch de 2 y learning rate 2e-4, usando gradient checkpointing.

El dataset es setfit/mnli, con 2.000 filas de entrenamiento y 256 de evaluacion obtenidas por streaming (las filas de evaluacion corresponden al rango 2000-2256). La perdida bajo de 4,1451 a 0,0048 a lo largo de los 1.000 pasos. El autor advierte de que el fichero de entrenamiento de MNLI esta ordenado por historia de origen, de modo que la particion de evaluacion es adyacente a los datos de entrenamiento y produce una estimacion optimista. No se menciona uso de RLHF ni DPO; se trata de un ajuste supervisado clasico sobre una tarea de clasificacion reformulada como generacion de una unica palabra.

## Capacidades

- Clasificacion NLI de tres clases (entailment, neutral, contradiction) a partir de un par premisa-hipotesis formateado con una plantilla de prompt concreta.
- Generacion de texto condicionada al prompt de chat del modelo base Qwen2.5-0.5B.
- Salida restringida a una unica palabra entre las tres etiquetas, con max_new_tokens=8 y decodificacion greedy.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; el entrenamiento se realizo sobre MNLI, predominantemente en ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Demostracion de pipeline MLOps: el adaptador sirve para validar de extremo a extremo el flujo de entrenamiento, publicacion en Hugging Face y verificacion remota de inferencia sobre una tarea nueva, tal como declara el autor.
- Prueba de integracion de PEFT: util para verificar que una aplicacion que carga adaptadores LoRA con la libreria peft funciona correctamente sobre Qwen2.5-0.5B antes de desplegar adaptadores de mayor calidad.
- Docencia y formacion: ejemplo didactico de como montar un adaptador NLI, como construir prompts de clasificacion y como evaluar de forma honesta separando conjuntos adyacentes de conjuntos frescos.
- Reproduccion de experimentos: al estar el codigo en work/lora4/train_mnli.py, permite reproducir el entrenamiento en hardware modesto (una GPU de 5 GB) y comparar resultados.
- Base para reentrenamiento: punto de partida para un ajuste con holdout barajado correctamente, que corrija el sesgo hacia neutral y la ausencia de predicciones de contradiccion.
- Filtrado de pares en experimentos de investigacion: en entornos controlados y con supervision humana, puede usarse para separar entailment de no-entailment, ya que esa distincion la aprende razonablemente, aunque no debe confiarse en su clase neutral ni en contradiccion.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Modelo base | Con LoRA | Nota |
|---|---|---|---|
| Slice adyacente al entrenamiento (64 filas) | 40,6% | 87,5% | Optimista: filas adyacentes a las de entrenamiento |
| Filas realmente frescas (60 filas) | No disponible | 46,7% (28/60) | Distribucion: neutral 35, entailment 22, contradiction 0 |

En la evaluacion fresca el adaptador predice 35 veces neutral, 22 veces entailment y ninguna vez contradiction, lo que confirma un sesgo fuerte hacia neutral y una practica ausencia de la clase contradiccion. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,50 GB en fp16 durante el entrenamiento; la inferencia con el adaptador en fp16 requiere un orden de magnitud similar, en torno a 1-3 GB segun el lote.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor entreno en una Quadro P2200 de 5 GB.
- Cabe en GPU de consumo: si, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores.
- Opciones de despliegue: transformers junto con peft (ruta oficial documentada); el modelo base puede servirse con llama.cpp, Ollama o vLLM, aunque el adaptador LoRA requiere fusion o carga dinamica segun el runtime.
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento completo de 1.000 pasos tardo 1.696 segundos en una Quadro P2200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento NLI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MawbT NLI LoRA (este) | 1,08M entrenables sobre 498M base | No disponible | 46,7% en 60 filas frescas (3 clases) | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B base | Aproximadamente 498M | No disponible | 40,6% en slice adyacente (sin adaptador) | Apache 2.0 | Hugging Face |
| Clasificadores NLI dedicados tipo DeBERTa-MNLI | No disponible | No disponible | No disponible en la informacion proporcionada | No disponible | No disponible |

La comparativa con clasificadores NLI especializados no puede completarse con los datos disponibles; se indica como no disponible.

## Limitaciones y advertencias

- Calidad debil para NLI real de tres clases: 46,7% de acierto en datos frescos, lejos de un clasificador desplegable.
- Sesgo fuerte hacia la clase neutral: 35 de 60 predicciones frescas fueron neutral.
- Practicamente nunca predice contradiction: 0 de 60 en la evaluacion fresca.
- El 87,5% reportado en el log de entrenamiento es enganoso por fuga de datos: la particion de evaluacion es adyacente al entrenamiento y MNLI esta ordenado por historia de origen.
- Dataset de entrenamiento muy reducido (2.000 filas) para una tarea de tres clases.
- Idiomas no documentados; el entrenamiento se realizo sobre MNLI, predominantemente en ingles, por lo que el rendimiento en castellano es incierto.
- Riesgo de alucinacion y de etiquetas fuera del conjunto esperado si el prompt no sigue exactamente la plantilla documentada.
- Licencia Apache 2.0 permite uso comercial, pero el autor recomienda explicitamente no usarlo como clasificador NLI en produccion.
- El adaptador requiere cargar el modelo base Qwen2.5-0.5B; no es un modelo autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/mawbbot/mawbt-qwen05b-mnli
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset: https://huggingface.co/datasets/setfit/mnli
- Libreria PEFT: https://github.com/huggingface/peft
- Repositorio MawbT (referenciado en la model card, ruta work/lora4): no disponible como URL publica en la informacion proporcionada
