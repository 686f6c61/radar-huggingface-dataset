# DreamStarPaint/Poetry-Standard-Transformer

## Resumen

Poetry-Standard-Transformer es un Transformer estandar de 4 capas y 12,11 millones de parametros, entrenado desde cero (sin preentrenamiento ni destilacion) por el usuario DreamStarPaint para la generacion de poesia clasica china en verso regulado. El modelo recibe como entrada etiquetas tematicas discretas de una taxonomia fija de 100 etiquetas y una forma metrica objetivo (por ejemplo, 七律: 7 caracteres por verso y 8 versos), y genera un titulo y un cuerpo de poema que debe respetar el patron tonal (平仄), el esquema de rima, el paralelismo entre pareados y la coherencia tematica.

Su relevancia no reside en el rendimiento absoluto, sino en su funcion como ancla de comparacion experimental dentro de un proyecto que evalua cinco arquitecturas sobre la misma tarea: dos redes neuronales basadas en fisica, una modificacion de Transformer con bucle (looped Transformer) y dos controles Transformer puros. Sin una linea base convencional entrenada bajo un protocolo identico, las afirmaciones sobre las otras arquitecturas no serian interpretables. El repositorio publica dos checkpoints: uno de 3.000 pasos (artefacto recomendado) y otro de 20.000 pasos (entrenamiento largo, no recomendado para produccion). El tamano del repositorio es de 0,1 GB y el modelo se publica bajo licencia Apache 2.0 segun la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estandar de 4 capas |
| Parametros totales | 12,11 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 65 tokens (secuencia fija; poemas mas largos se truncan) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch, ficheros `.pt`) |
| Idiomas soportados | chino clasico (caracteres tradicionales) |
| Licencia | Apache 2.0 (segun la model card) |
| Formato de pesos | PyTorch (`std_tf_best.pt`, `std_tf_20k_best.pt`) |

## Arquitectura y entrenamiento

El modelo es un Transformer convencional de 4 capas con 12,11 millones de parametros, entrenado completamente desde cero sin preentrenamiento ni destilacion. La entrada sigue un formato de secuencia unico con tokens especiales: `<d>` y `<e>` delimitan el tramo de etiquetas, `<t>` introduce el titulo, `<p>` introduce el cuerpo del poema y `<eos>` marca el final. Las etiquetas tematicas se colocan al principio de la secuencia, de modo que la condicion tematica se lee antes de generar el primer caracter.

El corpus procede del repositorio abierto `chinese-poetry/chinese-poetry`: 413.356 poemas tras la extraccion de campos, de los cuales 362.012 secuencias se usan para entrenamiento y 200 quedan reservadas como conjunto de evaluacion. El vocabulario es de 8.016 caracteres tradicionales, compartido por los cinco modelos del proyecto. La particion train/held-out es determinista (semilla 20261129, 200 ejemplos reservados tras un shuffle reproducible), lo que permite comparar valores de NLL entre modelos entrenados con la misma receta. El checkpoint de 3.000 pasos corresponde al punto de convergencia y el de 20.000 pasos explora el efecto de 6,7 veces mas pasos de entrenamiento.

## Capacidades

- Generacion condicionada por etiquetas tematicas de una taxonomia fija de 100 etiquetas.
- Generacion de poesia clasica china en verso regulado (por ejemplo, 七律) con titulo y cuerpo.
- Respeto del patron tonal (平仄) en cada posicion, esquema de rima consistente y paralelismo (对仗) entre pareados, segun la definicion de la tarea en la model card.
- Generacion autoregresiva de secuencias de hasta 65 tokens.
- No dispone de tool calling, function calling, modo de razonamiento extendido, vision, audio ni capacidades de agente.
- Cobertura linguistica limitada al chino clasico en caracteres tradicionales; no hay soporte multilingue declarado.

## Casos de uso

- Linea base de investigacion en generacion de poesia: el modelo sirve como ancla de comparacion para medir el efecto de modificaciones arquitectonicas (weight sharing, bucle, redes basadas en fisica) bajo un protocolo de entrenamiento y evaluacion identico.
- Evaluacion reproducible de modelos: gracias a la particion determinista del dataset (semilla 20261129, 200 ejemplos reservados), cualquier modelo entrenado con la misma receta cae sobre el mismo conjunto de evaluacion, lo que permite comparar NLL de forma directa.
- Generacion de poemas condicionados por tema: dado un conjunto de etiquetas de la taxonomia de 100 clases, el modelo produce titulo y cuerpo coherentes con el tema solicitado, util en aplicaciones educativas o de demostracion sobre poesia clasica.
- Estudio del sobreajuste en dominios pequenos: el checkpoint de 20.000 pasos permite analizar si la brecha de rendimiento frente a otras arquitecturas es un problema de capacidad o de optimizacion, al comparar 3.000 y 20.000 pasos sobre el mismo corpus.
- Prototipado de sistemas de generacion de texto con vocabulario cerrado: con 8.016 caracteres y secuencias de 65 tokens, el modelo es ligero y adecuado para experimentar con decodificacion, muestreo y restricciones de formato en un entorno controlado.
- Docencia e investigacion en arquitecturas Transformer: al ser un Transformer plano de 4 capas y 12,11 M de parametros entrenado desde cero, resulta adecuado para ilustrar el funcionamiento de la atencion, el condicionamiento por prefijo y el entrenamiento autoregresivo sin la complejidad de modelos preentrenados a gran escala.

## Benchmarks y rendimiento

La model card menciona una evaluacion ciega con cinco jueces en la que el checkpoint de 20.000 pasos quedo en primer lugar de 8 con acuerdo unanime de los cinco jueces. No se publican en la informacion disponible valores numericos de benchmarks estandar (MMLU, HumanEval, GSM8K u otros), ni tablas de NLL comparativas con cifras concretas.

| Evaluacion | Resultado |
|---|---|
| Evaluacion ciega con 5 jueces | 1.º de 8 (checkpoint de 20.000 pasos, acuerdo unanime) |
| NLL en held-out | no disponible (se menciona como metrica comparable entre modelos, sin cifras) |
| Benchmarks estandar (MMLU, HumanEval, GSM8K) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 12,11 M de parametros, los pesos en precision completa ocupan aproximadamente 48 MB (12,11 M x 4 bytes), por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) es mas que suficiente; no se requiere hardware de datacenter (A100, H100).
- Cabe en GPU consumer: si, en practicamente cualquier modelo con al menos 1 GB de VRAM.
- Opciones de despliegue: los pesos se distribuyen en formato PyTorch (`.pt`), por lo que la inferencia se realiza con PyTorch; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

La model card indica que este modelo forma parte de una comparacion de cinco arquitecturas sobre la misma tarea, e incluye un Transformer con bucle (looped Transformer) de 1 bloque y 7,68 M de parametros como alternativa directa. No se dispone de datos detallados de las otras arquitecturas en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Poetry-Standard-Transformer (este modelo) | 12,11 M | 65 tokens | Apache 2.0 | Hugging Face y ModelScope |
| Looped Transformer (1 bloque) | 7,68 M | no disponible | no disponible | mismo proyecto (no disponible en detalle) |
| Otras arquitecturas del proyecto | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El checkpoint de 20.000 pasos no se recomienda para uso en produccion segun la propia model card; el artefacto recomendado es el de 3.000 pasos.
- Los Transformers sobreajustan rapidamente en poesia clasica, segun se indica en la model card; el entrenamiento largo se realizo precisamente para estudiar esa hipotesis.
- La longitud de contexto esta fijada en 65 tokens y los poemas mas largos se truncan, lo que limita las formas metricas que pueden generarse completas.
- El vocabulario esta restringido a 8.016 caracteres tradicionales y el dominio a poesia clasica china; no hay capacidades generales de texto, codigo ni matematicas.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- La licencia declarada en la model card es Apache 2.0, pero el campo de licencia de la ficha de Hugging Face figura como no disponible; conviene verificar el fichero LICENSE del repositorio antes de un uso comercial.
- No se documentan integraciones con servidores de inferencia estandar (vLLM, llama.cpp, TGI), por lo que el despliegue requiere codigo PyTorch propio.

## Enlaces

- Hugging Face: https://huggingface.co/DreamStarPaint/Poetry-Standard-Transformer
- ModelScope: https://www.modelscope.cn/models/DreamStarPaint/Poetry-Standard-Transformer
- Demo en ModelScope Studio: https://modelscope.cn/studios/DreamStarPaint/Poetry-Standard-Transformer-demo
- Dataset AetherPoem-Poem-Corpus: https://www.modelscope.cn/datasets/DreamStarPaint/AetherPoem-Poem-Corpus
- Dataset AetherPoem-Seq-Cache: https://www.modelscope.cn/datasets/DreamStarPaint/AetherPoem-Seq-Cache
- Corpus original chinese-poetry: https://github.com/chinese-poetry/chinese-poetry
