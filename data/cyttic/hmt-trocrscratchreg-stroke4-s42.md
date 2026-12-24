# cyttic/hmt-trocrscratchreg-stroke4-s42

## Resumen

`cyttic/hmt-trocrscratchreg-stroke4-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *Handwritten Text Recognition*) en hebreo, publicado por el usuario cyttic en Hugging Face. Se trata de un checkpoint experimental dentro de un estudio de aumento de datos denominado `htr-metrics-transfer`: el modelo base es `trocrscratchreg` (una variante de TrOCR entrenada desde cero, sin inicialización desde pesos preentrenados de visión-lenguaje) y se ha entrenado con una configuración de *augmentation* etiquetada como `stroke4` y semilla 42.

El modelo resuelve el problema de transcripción automática de líneas o regiones de texto manuscrito en hebreo mediante un esquema CTC (Connectionist Temporal Classification), tal como indican sus etiquetas `htr` y `ctc`. Tiene 22.421.004 parámetros totales y un tamaño de repositorio de 0,1 GB, lo que lo sitúa en la gama de modelos ligeros, desplegables en hardware modesto.

Su relevancia es fundamentalmente de investigación: el autor lo publica para documentar el efecto de distintas estrategias de aumento de datos sobre métricas de HTR (CER y WER). Los resultados reportados en la model card son CER 0,4669 y WER 1,0605 sobre el conjunto de test HHD Option-B, con decodificación greedy y sin modelo de lenguaje. Es, por tanto, un modelo de bajo rendimiento en términos absolutos, útil como referencia experimental y no como solución de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (encoder de visión + decoder de texto con CAB, entrenado desde cero), salida CTC |
| Parametros totales | 22.421.004 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en FP32/FP16 presumible, sin confirmar) |
| Idiomas soportados | hebreo (he) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El nombre del modelo (`trocrscratchreg`) indica una variante de TrOCR con decoder construido desde cero en lugar de inicializarse desde un modelo preentrenado tipo RoBERTa, junto con alguna forma de regularización o configuración específica que el autor encapsula bajo el sufijo `reg`. La salida es CTC, lo que permite decodificar secuencias sin necesidad de un módulo de atención cruzada autoregresivo completo, o bien combinado con el decoder del Transformer.

Los datos de entrenamiento proceden de `cyttic/hhd-optionb-split`, tomando la partición de entrenamiento menos los escritores del conjunto de desarrollo. La configuración de aumento de datos es `stroke4` y la semilla de experimento es 42. La model card no detalla el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO; solo remite a un archivo `results.json` que no aparece listado en los metadatos del repositorio.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo sobre imágenes de texto.
- Decodificación CTC (greedy) de la secuencia reconocida.
- Generación de transcripciones sin modelo de lenguaje externo (según la evaluación declarada).
- Entrenamiento desde cero del decoder (no depende de pesos preentrenados de visión-lenguaje).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general ni audio.
- No se documentan modos de *thinking* ni etiquetas think.

## Casos de uso

- Investigación sobre aumento de datos en HTR: el modelo sirve como punto de comparación reproducible (semilla fija 42, augmentation `stroke4`) frente a otras configuraciones del mismo estudio `htr-metrics-transfer`.
- Evaluación de transferencia de métricas (CER/WER): el autor lo usa explícitamente para medir cómo cambian las métricas al variar la augmentation sobre el dataset HHD Option-B.
- Línea base de bajo coste en reproducción académica: con 22,4 M de parámetros y 0,1 GB, permite entrenar y evaluar en una única GPU consumer para validar pipelines de HTR en hebreo.
- Prototipado de sistemas de digitalización de manuscritos hebreos: como primer eslabón para comprobar el formato de entrada/salida del pipeline CTC antes de sustituir por un modelo de mayor precisión.
- Estudio de ablaciones de arquitectura: al usar TrOCR "desde cero" frente a versiones preentrenadas, permite aislar el impacto del preentrenamiento en tareas HTR de alfabetos no latinos.
- Docencia y experimentación: repositorio pequeño y licencia abierta (aunque no comercial) facilitan su uso en cursos de aprendizaje automático para ilustrar HTR con CTC y aumentos sobre datos.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Configuracion |
|---|---|---|---|
| CER | 0,4669 | HHD Option-B test | Greedy decoding, sin LM |
| WER | 1,0605 | HHD Option-B test | Greedy decoding, sin LM |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 22,4 M de parámetros, la inferencia en FP32 ocupa aproximadamente 90 MB de pesos, más los activaciones del encoder de visión; cabe con holgura en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; para entrenamiento puede bastar una T4 o incluso CPU con paciencia.
- Cabe en GPU consumer: sí, en prácticamente todas (GTX 1660 superiores).
- Opciones de despliegue: carga directa con `transformers` (safetensors) es la vía documentada implícitamente por el formato; vLLM, llama.cpp, Ollama o TGI no están confirmados ni son especialmente adecuados para un modelo HTR de este tamaño.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/hmt-trocrscratchreg-stroke4-s42` | 22,4 M | no disponible | HTR/CTC hebreo | cc-by-nc-sa-4.0 | Hugging Face |
| TrOCR base (microsoft/trocr-base-handwritten) | ~334 M | 512 tokens | HTR inglés | MIT | Hugging Face |
| Alternativas de HTR hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada; la comparativa con TrOCR base se limita a parámetros y licencia, no a rendimiento.

## Limitaciones y advertencias

- Calidad de transcripción muy limitada: CER 0,4669 y WER 1,0605 implican una tasa de error alta, no apta para producción sin un modelo de lenguaje o postprocesado sustancial.
- Evaluado sin modelo de lenguaje (greedy decoding), por lo que el rendimiento en un pipeline real con LM podría diferir; el autor no lo reporta.
- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial y obligación de compartir derivados bajo la misma licencia.
- Modelo específico de hebreo; no está entrenado para otros idiom as ni alfabetos.
- Repositorio con 0 descargas y 0 likes: sin evidencia de validación comunitaria ni mantenimiento más allá del autor.
- La model card es muy escueta y remite a `results.json`; ante la falta de ese archivo en los metadatos, no se puede verificar la configuración completa de entrenamiento.
- Sesgos conocidos no documentados; al ser un modelo sobre un dataset concreto (HHD Option-B) y sin escritores del split de desarrollo, puede generalizar mal a nuevas manos o dominios.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchreg-stroke4-s42
- Dataset de entrenamiento: `cyttic/hhd-optionb-split` (referenciado en la model card, sin URL directa proporcionada)
- Resultados completos: `results.json` (referenciado en la model card, no incluido en los metadatos del repositorio)
- No se han encontrado otros enlaces (papers, blogs, repos) en la búsqueda web.
