# Attahir/afriguard-qwen35-4b-task-b-moe

## Resumen

AfriGuard-AfriQwen-MOE-TB es un adaptador PEFT de tipo Mixture-of-Experts construido sobre el modelo base McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1, un transformer de aproximadamente 4.000 millones de parametros afinado para lenguas africanas. Lo desarrolla el usuario Attahir en el contexto de la tarea compartida AfriGuard, concretamente en su Task B, centrada en la clasificacion multilingue de contenido danino por categorias. El modelo recibe un prompt de usuario junto con la respuesta del asistente y debe asignarles una de diez categorias de dano predefinidas.

La propuesta tecnica no es un MoE clasico con capas de expertos entrenadas desde cero, sino una organizacion de tres adaptadores LoRA especializados por familia linguistica y sistema de escritura: afroasiatico con escritura etiopica, afroasiatico con escritura latina y nigerocongoles con escritura latina. Un fichero de configuracion de enrutamiento decide que experto se aplica segun el idioma de entrada. El modelo cubre diez lenguas africanas (amharico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba y zulu) y se distribuye con licencia MIT.

Es relevante ahora porque aborda un hueco poco cubierto: la moderacion y evaluacion de seguridad en lenguas africanas de bajos recursos, donde los modelos genericos suelen rendir mal. No obstante, los resultados publicados en el propio model card son muy desiguales y la media global es baja, lo que lo situa como una pieza de investigacion mas que como un sistema listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B-Instruct) con tres adaptadores LoRA organizados como MoE por enrutamiento |
| Parametros totales | Aproximadamente 4.000 millones en el modelo base; el adaptador LoRA anade un subconjunto no cuantificado en la informacion disponible |
| Parametros activos | No aplica en sentido estricto: se activa un unico adaptador LoRA por inferencia segun el idioma |
| Longitud de contexto | 256 tokens (longitud maxima de secuencia configurada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Amharico (am), hausa (ha), igbo (ig), oromo (om), shona (sn), suajili (sw), twi (tw), wolof (wo), yoruba (yo), zulu (zu) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte de AfriqueQwen3.5-4B-Instruct-v1, un transformer decoder-only de unos 4.000 millones de parametros orientado a lenguas africanas. Sobre esa base se anaden tres adaptadores LoRA con rango 16, alpha 32 y dropout 0,05, cada uno asociado a un grupo linguistico. El enrutamiento se define en `routing_config.json` y es determinista por familia y escritura, no aprendido: no hay un router neuronal que decida el experto, sino una asignacion fija por idioma. Esto simplifica el despliegue pero limita la capacidad de generalizar a lenguas no contempladas.

El ajuste fino se realizo sobre el dataset israel/AfriGuard, usando todas las filas de `train.csv` y evaluando sobre `dev.csv`. Los hiperparametros indicados son una epoca, learning rate 2e-4, batch efectivo de 32 (batch 4 con acumulacion de 8), weight decay 0,01, scheduler coseno y semilla 42. No se mencionan fases de RLHF ni DPO, ni el volumen de tokens de entrenamiento. La innovacion principal es la organizacion por familia y escritura, que permite reutilizar un unico modelo base compartido y cargar solo el adaptador relevante por idioma, reduciendo coste de almacenamiento y de inferencia frente a mantener diez modelos independientes.

## Capacidades

- Clasificacion de contenido danino en diez categorias predefinidas a partir de un par prompt-respuesta.
- Procesamiento multilingue en diez lenguas africanas con enrutamiento por familia linguistica y escritura.
- Tarea de seguridad (AI safety) orientada a moderacion y evaluacion de sistemas conversacionales.
- Clasificacion de texto segun el tag `text-classification` del repositorio.
- Generacion de texto segun el pipeline declarado (`text-generation`), heredada del modelo base, aunque el ajuste esta orientado a clasificacion.
- Capacidad conversacional limitada por el modelo base AfriqueQwen3.5-4B-Instruct.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Moderacion de contenido en plataformas dirigidas a lenguas africanas: el modelo clasifica pares prompt-respuesta en una de diez categorias de dano, lo que permite filtrar conversaciones en suajili, hausa o yoruba antes de publicarlas o reenviarlas a revision humana.
- Evaluacion de seguridad de asistentes conversacionales multilingues: se puede usar como clasificador auxiliar en pipelines de red-teaming para etiquetar respuestas generadas por otros modelos en las diez lenguas soportadas.
- Investigacion en enrutamiento por expertos para lenguas de bajos recursos: su diseno de tres adaptadores por familia y escritura sirve como banco de pruebas para estudiar si el enrutamiento linguistico mejora frente a un unico adaptador monolingue.
- Construccion de datasets etiquetados de dano: con la licencia MIT y el formato PEFT, se puede desplegar en pipelines de anotacion semiautomatica para preetiquetar grandes volumenes de texto africano y reducir el coste de anotacion manual.
- Deteccion temprana en foros y redes sociales de comunidades africanas: el modelo puede integrarse como filtro de primera pasada en colas de moderacion, derivando solo los casos dudosos a revisores humanos.
- Experimentacion academica en seguridad multilingue: sirve para comparar estrategias de adaptacion (LoRA unico frente a MoE por enrutamiento) sobre un mismo modelo base y un mismo conjunto de evaluacion.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el split de desarrollo de AfriGuard Task B (120 ejemplos por idioma, 1.200 en total). La media indicada es la media aritmetica no ponderada de los diez idiomas, no una metrica agrupada sobre las 1.200 predicciones.

| Idioma | Muestras | Weighted F1 | Macro F1 |
|---|---:|---:|---:|
| Amharico (am) | 120 | 0,0212 | 0,0195 |
| Hausa (ha) | 120 | 0,0333 | 0,0250 |
| Igbo (ig) | 120 | 0,5813 | 0,5689 |
| Oromo (om) | 120 | 0,0724 | 0,0724 |
| Shona (sn) | 120 | 0,4587 | 0,4587 |
| Suajili (sw) | 120 | 0,4460 | 0,4432 |
| Twi (tw) | 120 | 0,4003 | 0,4003 |
| Wolof (wo) | 120 | 0,4419 | 0,4419 |
| Yoruba (yo) | 120 | 0,4757 | 0,4649 |
| Zulu (zu) | 120 | 0,4399 | 0,4399 |
| **Media** | **1.200** | **0,3371** | **0,3335** |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo base de unos 4.000 millones de parametros mas adaptadores LoRA, en FP16 requiere del orden de 8-9 GB para los pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits baja a unos 4-5 GB y en 4 bits a unos 2,5-3 GB, aunque el autor no publica mediciones.
- GPU recomendadas: A100 o H100 para despliegues de alto throughput; RTX 4090 (24 GB) para desarrollo y pruebas; RTX 3090 o 4080 (16-24 GB) suficientes en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 8 o 4 bits, y en 16 GB o mas en FP16. No se documenta cuantizacion oficial del adaptador.
- Opciones de despliegue: Hugging Face Transformers junto con PEFT (metodo nativo del repositorio); vLLM y TGI pueden servir el modelo base con adaptadores LoRA, aunque no se confirma compatibilidad explicita en la informacion disponible. llama.cpp y Ollama requeririan conversion a GGUF, no documentada.
- Latencia y throughput: no disponibles. La longitud maxima de 256 tokens reduce el coste por peticion frente a contextos largos.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas por el autor. Como referencia estructural se pueden considerar alternativas de la misma categoria (clasificacion de dano multilingue en lenguas africanas o modelos de ~4B con adaptadores LoRA), pero no hay datos de rendimiento comparables en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AfriGuard-AfriQwen-MOE-TB | ~4B (base) + LoRA | 256 | MIT | Hugging Face |
| McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1 | ~4B | no disponible | no disponible | Hugging Face |
| Alternativas de moderacion multilingue | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento muy desigual: Amharico (0,0212 weighted F1) y Hausa (0,0333) estan practicamente en el nivel de azar, mientras que Igbo alcanza 0,5813. La media global de 0,3371 es baja para uso en produccion.
- El enrutamiento es fijo por familia y escritura, no aprendido; una lengua fuera de las diez soportadas no tiene experto asignado y el comportamiento no esta documentado.
- Ventana de contexto de solo 256 tokens, insuficiente para conversaciones largas o documentos extensos.
- Entrenamiento de una sola epoca sobre el dataset AfriGuard, lo que sugiere riesgo de infraajuste y de sobreajuste a las categorias y distribucion del corpus.
- No se documentan sesgos especificos, pero al entrenarse sobre un unico dataset de seguridad en lenguas africanas puede heredar los sesgos de anotacion y de composicion del mismo.
- Riesgo de alucinacion y de clasificacion erronea en expresiones dependientes de contexto, tal como advierte el propio autor.
- Uso fuera de alcance segun el autor: no debe sustituir a revisores humanos en decisiones de alto riesgo, ni usarse para decisiones legales, ni como asistente conversacional general.
- Licencia MIT permite uso comercial, pero la ausencia de garantias de deteccion y los bajos F1 en varias lenguas desaconsejan su despliegue sin validacion adicional y supervision humana.
- No hay informacion sobre cuantizaciones oficiales ni sobre compatibilidad con motores de inferencia distintos de Transformers + PEFT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Attahir/afriguard-qwen35-4b-task-b-moe
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1
- Dataset AfriGuard: https://huggingface.co/datasets/israel/AfriGuard
