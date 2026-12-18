# mahyar1w/LFM3-1.7B-fa-v2

## Resumen

LFM3-1.7B-fa-v2 es un ajuste fino experimental del modelo LiquidAI/LFM3-1.7B orientado a mejorar el modelado de texto en persa (farsi) y el razonamiento numerico en ese idioma. Lo publica el usuario mahyar1w en Hugging Face y se distribuye bajo la licencia lfm-open-license-v1.0. El checkpoint parte del modelo original de LiquidAI y se ha reentrenado con un vocabulario persa ampliado, preentrenamiento continuado bilingue persa/ingles, SFT con LoRA y GRPO sobre problemas numericos verificables.

El modelo tiene aproximadamente 1,76 mil millones de parametros (segun el registro de entrenamiento del autor) y se almacena en precision F16 con un tamano de pesos de 3,22 GiB. Su relevancia es acotada: es una adaptacion linguistica de un modelo pequeno, no un modelo de proposito general. El propio autor advierte que no es un modelo de produccion ni un avance general en razonamiento, y que frente a la version V1 empeora en seguimiento de instrucciones, calidad como asistente y llamadas a herramientas no familiares.

La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos de Hugging Face; los datos de evaluacion son autoinformados por el autor y de escala reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm3 (tipo de modelo declarado; detalles internos no disponibles) |
| Parametros totales | Aproximadamente 1,76B (registro de entrenamiento); 1.728.869.120 elementos de tensor almacenados |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos almacenados en F16; no se listan cuantizaciones publicadas) |
| Idiomas soportados | Persa (fa) e ingles (en) |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (F16, 3,22 GiB) |

## Arquitectura y entrenamiento

El modelo se declara de tipo "lfm3" y parte del checkpoint LiquidAI/LFM3-1.7B, sin inicializacion aleatoria. El entrenamiento se realizo en Kaggle con 2 x Tesla T4 y DDP. El vocabulario de la configuracion es de 128.033 tokens, ampliado respecto al modelo base para cubrir persa. La receta consta de cuatro etapas: preentrenamiento continuado (CPT) con 300 pasos de warm-up para las filas de tokens nuevos y 2.345 pasos de fase B, con aproximadamente 38,37M tokens procesados (objetivo de 40M) y perdida de entrenamiento de 2,827; SFT con mascara de finalizacion durante 2 epocas (aproximadamente 23,95M tokens procesados, perdida de entrenamiento 1,105, perdida de evaluacion 0,5617, precision de token en evaluacion del 83,86%); LoRA con 32.210.944 parametros entrenables (alrededor del 1,83% en la configuracion registrada de SFT/GRPO); y GRPO durante 100 pasos (47 min 36 s de tiempo de entrenamiento), que paso del 70,67% al 91,33% en 150 problemas numericos generados y reservados (de 106 a 137 correctos).

El adaptador LoRA final se fusiono en el checkpoint. No se reportan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; la principal aportacion es la extension del tokenizador y el ajuste bilingue con razonamiento numerico verificado.

## Capacidades

- Generacion de texto conversacional en persa e ingles.
- Razonamiento numerico sintetico en persa e ingles, con soporte de modo de pensamiento controlado mediante `enable_thinking` y etiquetas think.
- Seguimiento de instrucciones en persa, aunque con regresion respecto a V1 segun la evaluacion del autor.
- Llamadas a herramientas (tool calling) con resultados mixtos: el propio autor senala limitaciones en herramientas no familiares.
- Modelado de lenguaje persa (perplejidad/bits por byte sobre fa_web y fa_wiki) y evaluacion gramatical MultiBLiMP-fa.
- No se documentan capacidades de vision, audio ni agentes multi-paso.

## Casos de uso

- Investigacion linguistica en persa: el modelo sirve como base para experimentos de adaptacion linguistica y evaluacion de perplejidad sobre corpus persas, dado que el autor reporta bpb sobre fa_web y fa_wiki.
- Prototipado de asistentes conversacionales en persa: puede gestionar dialogos simples de un turno o pocos turnos con respuestas directas (`enable_thinking=False`), aunque el autor advierte de que la calidad de asistente es inferior a V1.
- Razonamiento numerico educativo controlado: los problemas aritmeticos de tipo "X paquetes con Y lapices" son un caso demostrado en la propia model card, con un 89,6% de media en las cuatro condiciones de razonamiento numerico de la comparativa del autor.
- Pruebas de destilacion o comparacion de recetas de ajuste: sirve como referencia reproducible de una receta CPT + SFT + LoRA + GRPO sobre un modelo de 1,7B en hardware consumer (2 x T4).
- Experimentos de tokenizacion persa: el vocabulario ampliado de 128.033 tokens permite estudiar el efecto de la extension del tokenizador en tareas persas.
- Evaluacion de seguridad y robustez en modelos pequenos: los resultados de referencias falsas y repeticion (0,042 en ambos) permiten montar paneles de prueba de alucinacion en persa.
- No se recomienda su uso en produccion ni en tareas criticas de atencion al cliente o generacion de codigo, segun las advertencias del autor.

## Benchmarks y rendimiento

Los datos son una comparativa autoinformada del autor (notebook 05, escala reducida, modo de ejecucion no verificado). OG = modelo original LiquidAI, V1 = version persa publicada, V2 = este checkpoint. En precision/pass rate, mayor es mejor; en bpb, referencias falsas y repeticion, menor es mejor.

| Metrica | OG | V1 | V2 |
|---|---:|---:|---:|
| bpb fa_web (↓) | 1,067 | 0,873 | 0,918 |
| bpb fa_wiki (↓) | 0,840 | 0,727 | 0,772 |
| bpb english (↓) | 0,783 | 0,771 | 0,768 |
| MultiBLiMP-fa (↑) | 0,750 | 0,875 | 0,850 |
| assistant pass | 0,667 | 0,583 | 0,458 |
| assistant stops | 0,792 | 1,000 | 0,958 |
| assistant persian | 1,000 | 1,000 | 1,000 |
| assistant fake_refs | 0,042 | 0,000 | 0,042 |
| assistant repetition | 0,000 | 0,000 | 0,042 |
| assistant mean_tokens | 133,125 | 32,458 | 59,167 |
| IF-fa all (↑) | 0,560 | 0,810 | 0,540 |
| MMLU-fa (↑) | 0,467 | 0,333 | 0,500 |
| english pass (↑) | 1,000 | 1,000 | 0,800 |
| english stops (↑) | 1,000 | 1,000 | 1,000 |
| tools test (↑) | 0,375 | 0,625 | 0,500 |
| tools test_unseen (↑) | 0,500 | 0,500 | 0,125 |
| reasoning fa_False (↑) | 0,417 | 0,083 | 0,583 |
| reasoning fa_False with stop (↑) | 0,417 | 0,083 | 0,583 |
| reasoning fa_False stop rate (↑) | 0,750 | 1,000 | 1,000 |
| reasoning en_False (↑) | 0,250 | 0,000 | 1,000 |
| reasoning en_False with stop (↑) | 0,250 | 0,000 | 1,000 |
| reasoning en_False stop rate (↑) | 1,000 | 1,000 | 1,000 |
| reasoning fa_True (↑) | 1,000 | 0,083 | 1,000 |
| reasoning fa_True with stop (↑) | 1,000 | 0,083 | 1,000 |
| reasoning fa_True stop rate (↑) | 1,000 | 1,000 | 1,000 |
| reasoning en_True (↑) | 0,250 | 0,250 | 1,000 |
| reasoning en_True with stop (↑) | 0,250 | 0,250 | 1,000 |
| reasoning en_True stop rate (↑) | 1,000 | 1,000 | 1,000 |

La media no ponderada de las cuatro condiciones de razonamiento numerico es OG 47,9%, V1 10,4% y V2 89,6%. La comparativa es exploratoria: los paneles de asistente e ingles son pequenos y las pruebas de razonamiento sintetico comparten familias de problemas con el entrenamiento (operandos reservados, no un benchmark independiente). Los valores del 100% no implican rendimiento perfecto en el mundo real.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos F16 (3,22 GiB) se necesitan aproximadamente 4-5 GB de VRAM solo para los pesos, mas memoria para el contexto y activaciones; no se publican cifras oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada. El autor entreno con 2 x Tesla T4 en Kaggle, lo que indica que el modelo cabe en GPUs de 16 GB con precision reducida.
- GPU consumer: por tamano de pesos (3,22 GiB en F16), es compatible con GPUs consumer de 8 GB o mas, como RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070 y superiores, siempre que se disponga de memoria suficiente para el contexto.
- Opciones de despliegue: el autor solo documenta uso con Transformers (`AutoModelForCausalLM`, `trust_remote_code=True`, `device_map="auto"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput: no disponible.
- Entorno probado para entrenamiento: transformers 5.20.2, torch 2.14.1, peft 0.21.2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mahyar1w/LFM3-1.7B-fa-v2 | ~1,76B | No disponible | lfm-open-license-v1.0 | Hugging Face (0 descargas, 0 likes) | Ajuste persa experimental; mejor razonamiento numerico, peor seguimiento de instrucciones |
| hosseinhabibi2004/LFM3-1.7B-fa (V1) | No disponible | No disponible | No disponible | Hugging Face | Version persa previa; mejor IF-fa (0,810) y herramientas (0,625), peor razonamiento numerico (10,4%) |
| LiquidAI/LFM3-1.7B (OG) | ~1,76B | No disponible | lfm-open-license-v1.0 | Hugging Face | Modelo base original; mejor asistente en ingles (pass 1,000) y herramientas (0,375) |

## Limitaciones y advertencias

- El autor declara explicitamente que no es un modelo de produccion ni un avance general en razonamiento.
- Regresion frente a V1 en seguimiento de instrucciones en persa (IF-fa 0,540 frente a 0,810), calidad como asistente (pass 0,458 frente a 0,583) y llamadas a herramientas no familiares (0,125 frente a 0,500).
- Riesgo de alucinacion y referencias falsas: el panel de asistente reporta 0,042 en fake_refs y 0,042 en repeticion, frente a 0,000 de V1.
- La evaluacion es autoinformada, de escala reducida y con problemas de razonamiento que comparten familias con el entrenamiento; no sustituye a una evaluacion independiente.
- El contexto maximo no esta documentado, lo que dificulta planificar despliegues con ventanas largas.
- Licencia lfm-open-license-v1.0: hay que revisar sus terminos antes de cualquier uso comercial, ya que se etiqueta como "other" en Hugging Face.
- El modelo requiere `trust_remote_code=True` y `custom_code`, lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de usarlo.
- Solo se declaran persa e ingles; no hay garantia de comportamiento en otros idiomas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mahyar1w/LFM3-1.7B-fa-v2
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Version V1: https://huggingface.co/hosseinhabibi2004/LFM3-1.7B-fa
