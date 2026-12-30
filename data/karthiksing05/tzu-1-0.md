# karthiksing05/Tzu-1.0

## Resumen

Tzu-1.0 es un adaptador LoRA entrenado por karthiksing05 sobre el modelo base google/gemma-4-E4B-it, orientado a escritura creativa en inglés con el estilo de la traducción de Lionel Giles de *El arte de la guerra*. Su objetivo es responder a preguntas cotidianas con máximas breves que extrapolan principios de una situación a otra («transferencia» entre ámbitos), manteniendo una voz literaria concreta y sin atribuir los textos al autor histórico.

El proyecto combina un ajuste supervisado (SFT) inicial, una primera ronda de GRPO con crítica por relevancia, criterio, voz, franqueza y originalidad, un entrenamiento de transferencia con familias de situaciones contrapuestas y una segunda ronda de GRPO que añade criterios de transferencia y sensibilidad al contexto. El adaptador público corresponde al checkpoint `sft2` (época 2 del SFT), seleccionado tras validación frente a los checkpoints de GRPO.

Es relevante ahora como ejemplo reproducible y de bajo coste de ajuste fino de un modelo Gemma 4 con LoRA a rango 16 y cuantización NF4 en una GPU T4 de Colab, con 2,85 millones de parámetros entrenables sobre un estudiante de aproximadamente 4,5B parámetros efectivos y 7,94B totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA (PEFT) sobre google/gemma-4-E4B-it; rango 16, alpha 32 en proyecciones query y output de las últimas 18 capas de texto |
| Parametros totales | 7,94B en el modelo base; el adaptador LoRA tiene 2.850.816 parámetros entrenables |
| Parametros activos | aproximadamente 4,5B efectivos (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 para entrenamiento y evaluación; Q4_K_M en el Space público (CPU) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo no es un entrenamiento desde cero: es un delta LoRA aplicado sobre Gemma 4 E4B IT, cargado con la librería `peft`. El checkpoint publicado en la raíz del repositorio es `sft2`, la segunda época del ajuste supervisado inicial; el directorio `checkpoints` conserva además el ganador SFT inicial, la primera ronda de GRPO, las dos épocas supervisadas posteriores y la segunda ronda de GRPO.

El entrenamiento se realizó en Colab con una T4 usando NF4 y LoRA de rango 16 sobre las proyecciones query y output de las últimas 18 capas de texto. El proceso consta de cuatro etapas documentadas: (1) SFT inicial con 1.703 respuestas originales y 232 extractos verificados de Giles; (2) primera ronda de GRPO con cuatro respuestas muestreadas por cada una de 192 preguntas, evaluadas por un crítico en relevancia, criterio, voz, franqueza y originalidad; (3) entrenamiento de transferencia con 160 familias, cada una con una máxima para dos situaciones distintas y una máxima contrastada para un hecho modificado; tras revisión con un asistente de código que reescribió 225 de 320 máximas, las 480 filas originales se mezclaron con 48 ejemplos verificados; (4) segunda ronda de GRPO con cuatro respuestas por cada 192 preguntas adicionales, añadiendo criterios de transferencia y sensibilidad al contexto. Ambas rondas de GRPO usaron ratios de verosimilitud con recorte por token, coeficiente KL de 0,035 contra la política al inicio de cada ronda y dos actualizaciones por cada cuatro grupos informativos.

Gemma 4 26B A4B IT generó ejemplos y Gemma 4 31B IT los calificó. Las anotaciones breves de planificación se mantuvieron privadas y fuera de la función de pérdida. La selección de etapa ponderó utilidad guiada al 65 % y utilidad simple al 35 %, con penalizaciones por aperturas repetitivas, reservando un 20 % del agregado a las dos tasas de éxito emparejadas guiadas. Se probaron siete configuraciones extra, incluido el modelo base como control, SFT a media y plena intensidad y GRPO a cuatro intensidades bajo instrucciones de dos o tres frases.

## Capacidades

- Generación de texto en inglés con voz literaria inspirada en la traducción de Lionel Giles de *El arte de la guerra*.
- Respuesta a preguntas cotidianas mediante máximas breves (típicamente dos o tres frases).
- Transferencia de principios: extrae una lección aplicable a un ámbito distinto al planteado.
- Contraste de situaciones: maneja preguntas con matices o hechos modificados y ajusta la máxima en consecuencia.
- Salida limpia: el wrapper devuelve únicamente la respuesta y re-muestrea hasta tres veces si el formato es defectuoso.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- Multilingüismo limitado al inglés.

## Casos de uso

- Asesoramiento breve sobre decisiones cotidianas: preguntas del tipo «¿debo dar el primer paso en una reconciliación?» reciben una máxima concreta y transferible, sin texto de referencia ni recuperación en inferencia.
- Herramienta de escritura creativa: generación de aforismos y frases con una voz estilizada consistente para juegos, narrativa interactiva o contenido editorial.
- Medios sociales o productos de consumo: respuestas cortas y memorables en tarjetas diarias o asistentes de reflexión.
- Banco de pruebas para evaluación de estilo: el diseño con familias emparejadas (transferencia y contraste) sirve como metodología reproducible para medir fidelidad de voz en ajustes LoRA.
- Educación en pensamiento estratégico: exposición de principios aplicados a dilemas cotidianos como ejemplo didáctico, siempre como imitación contemporánea y no como cita histórica.
- Investigación en RLHF/GRPO: el pipeline multietapa (SFT → GRPO → transferencia → GRPO) y los scripts publicados permiten replicar o comparar estrategias de alineamiento en modelos pequeños.
- Prototipado en CPU: el Space público ejecuta el adaptador en Q4_K_M sobre CPU, útil para demostraciones sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El repositorio incluye una evaluación cualitativa (`REVIEW.md` y el informe `voice-final-review.md`), métricas de selección de etapa (`metrics/selection.json`) y de calibración de entrega (`metrics/delivery.json`), pero no cifras de benchmarks estándar como MMLU, HumanEval o GSM8K. Las salidas difieren entre la evaluación NF4 y la ejecución Q4_K_M en CPU.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo base declara aproximadamente 4,5B parámetros efectivos y 7,94B totales. Con NF4 en una GPU T4 (16 GB) se entrenó y evaluó; en Q4_K_M para CPU el adaptador funciona en el Space público.
- GPU recomendadas: para entrenamiento, T4 de Colab con NF4; para inferencia, se ha usado el adaptador cuantizado en CPU.
- Cabe en GPU de consumo: previsiblemente sí con cuantización 4 bits, aunque no se especifica un modelo concreto de GPU de consumo.
- Opciones de despliegue: notebook de Colab (`demo.ipynb`), `requirements.txt` con PyTorch CUDA, Hugging Face Spaces; se menciona Q4_K_M, lo que implica soporte de cuantización tipo GGUF, aunque no se detallan herramientas de despliegue adicionales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tzu-1.0 (karthiksing05) | Gemma 4 E4B IT | 7,94B totales, ~4,5B activos; 2,85M entrenables | no disponible | no disponible | adaptador LoRA en HF |
| Gemma 4 E4B IT (control documentado) | — | 7,94B totales, ~4,5B activos | no disponible | no disponible en la información disponible | modelo base en HF |
| Checkpoints del mismo proyecto (sft inicial, GRPO 1 y 2, épocas SFT) | Gemma 4 E4B IT | iguales al adaptador | no disponible | no disponible | directorio `checkpoints` |

No se han identificado en la información disponible otros modelos comparables de la misma categoría (aforismos con voz estilo Giles); la única referencia directa es el propio modelo base y los checkpoints del mismo proyecto.

## Limitaciones y advertencias

- Los textos son imitaciones contemporáneas del estilo de la traducción de Giles y no deben atribuirse a Sun Tzu ni a la obra histórica.
- Evaluación con un conjunto de ocho familias; la generalización fuera de situaciones cotidianas no está garantizada.
- El wrapper limita la salida a una respuesta breve y re-muestrea hasta tres veces, lo que condiciona la longitud y puede ocultar fallos de formato.
- Lenguaje exclusivamente inglés; sin soporte documentado de otros idiomas.
- Las salidas varían según la cuantización (NF4 frente a Q4_K_M).
- Licencia no disponible: no se puede asumir uso comercial sin consultar el repositorio y los términos del modelo base.
- Repositorio recién publicado (0 descargas, 0 likes en los datos disponibles); sin validación externa.
- Riesgo de alucinación y de sonar apologético o excesivamente aforístico; el informe de revisión documenta explícitamente casos de fallo.
- No se recomienda su uso como asesoría legal, médica o financiera.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/karthiksing05/Tzu-1.0
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Checkpoint SFT inicial: https://huggingface.co/karthiksing05/art-of-war-gemma-4-e4b-persona-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/karthiksing05/art-of-war-persona
- Space de demostración: https://huggingface.co/spaces/karthiksing05/sun-tzai
- Repositorio GitHub: https://github.com/karthiksing05/sun-tzai
- Revisión cualitativa: https://github.com/karthiksing05/sun-tzai/blob/main/reports/voice-final-review.md
- Notebook de GPU: `demo.ipynb` (en el repositorio)
- Créditos: `ATTRIBUTION.md` (en el repositorio)
- Directorio de checkpoints: `checkpoints/` (en el repositorio)
- Métricas: `metrics/selection.json`, `metrics/delivery.json` (en el repositorio)
