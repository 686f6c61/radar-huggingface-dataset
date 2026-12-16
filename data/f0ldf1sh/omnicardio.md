# F0LDF1SH/OmniCardio

## Resumen

OmniCardio es una familia de modelos preentrenados de generación autoregresiva de señales cardiovasculares desarrollada por Zheyu Wang, Yuyang Miao, Haoran Chen, Luyun Fan, Danilo P. Mandic y Liyuan Wang (grupo THU-NeuroML), presentada en el trabajo "A scalable autoregressive foundation model for versatile cardiovascular signal generation". El modelo genera y manipula formas de onda de electrocardiograma (ECG), fotopletismograma (PPG) y presión arterial (ABP) a una frecuencia de muestreo de 125 Hz.

La familia se organiza en dos componentes: tres checkpoints de códec (CardioCodec small, medium y large) que tokenizan y reconstruyen las señales, y nueve generadores CardioLM que operan sobre el espacio latente del códec. Las tareas cubiertas incluyen eliminación de ruido, imputación de segmentos faltantes, traducción entre modalidades (PPG a ECG, PPG a ABP) y reconstrucción de ECG de doce derivaciones a partir de la derivación II.

Es relevante porque propone un enfoque de modelo fundacional para señales fisiológicas, análogo a los modelos de lenguaje, que unifica múltiples tareas clínicas de reconstrucción y síntesis de señal en una sola arquitectura escalable, con variantes adaptadas a ventanas de 4 y 10 segundos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Autoregresiva sobre espacio latente de códec (CardioCodec + CardioLM) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | Ventanas de 4 s (Small, Medium, Medium-F) y 10 s (Large, Extra, 12Lead) a 125 Hz |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (señales fisiológicas, no texto) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`) |
| Librería | pytorch |
| Tamaño del repositorio | 1.0 GB |
| Frecuencia de muestreo | 125 Hz |
| Modalidades | ECG, PPG, ABP |

## Arquitectura y entrenamiento

OmniCardio sigue un esquema de dos etapas: un códec (CardioCodec) que comprime y reconstruye formas de onda fisiológicas en tokens discretos o latentes, y un generador autoregresivo (CardioLM) que modela secuencias de esos tokens. Los checkpoints se emparejan según la tarea: Small y Medium operan sobre ventanas de 4 segundos (500 muestras por fila a 125 Hz), mientras que Large y Extra trabajan con ventanas de 10 segundos (1250 muestras). La variante Medium-F reutiliza el códec medium con generadores afinados para tareas específicas de imputación y traducción entre modalidades.

Los datos de entrenamiento varían según la variante: Small, Medium y Medium-F se entrenan con el dataset Cuffless BP; Large y Extra usan el subconjunto de MIMIC-III de PulseDB; y OmniCardio-12Lead se obtiene afinando Large sobre la Harvard–Emory ECG Database (HEEDB). La reconstrucción de doce derivaciones (variante 12Lead) retiene la derivación II medida y genera conjuntamente las otras once (I, III, aVR, aVL, aVF y V1–V6). Para HEEDB se emplea decodificación por muestreo con promedio de 50 realizaciones (`--draws 50`), mientras que los experimentos en PTB-XL usan decodificación greedy. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta de los datasets ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de formas de onda de ECG, PPG y ABP a 125 Hz.
- Eliminación de ruido (denoising) de señales fisiológicas.
- Imputación de segmentos faltantes en señales de ECG y PPG.
- Traducción entre modalidades: PPG a ECG y PPG a ABP.
- Reconstrucción de ECG de doce derivaciones a partir de 10 s de derivación II.
- Completado de una grabación de 10 s a partir de un prefijo de 2, 4, 6 u 8 s (variante Extra).
- Decodificación greedy y por muestreo con promediado de múltiples realizaciones (`--draws 50`).
- Clasificación diagnóstica aguas abajo sobre ECG reconstruidos (clasificador PTB-XL entrenado por separado).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de texto o visión.

## Casos de uso

- Traducción PPG a ECG en dispositivos wearables: a partir de una ventana de PPG de 4 s capturada por un sensor óptico, el modelo genera una estimación de ECG normalizada, útil cuando no hay electrodos disponibles.
- Estimación no invasiva de presión arterial: la variante Medium-F traduce PPG a ABP, lo que permite estimar la forma de onda de presión arterial a partir de señal óptica en investigación de monitorización continua.
- Reconstrucción de ECG de doce derivaciones: a partir de 10 s de derivación II se generan las once derivaciones restantes, lo que reduce el número de electrodos necesarios en cribado cardiológico.
- Imputación de señales con artefactos: eliminación de ruido y relleno de segmentos perdidos en registros de ECG o PPG para su posterior análisis clínico o entrenamiento de clasificadores.
- Aumento de datos para investigación: generación de formas de onda sintéticas para ampliar datasets de entrenamiento de modelos de clasificación cardiológica.
- Completado de grabaciones parciales: la variante Extra completa una señal de 10 s a partir de un prefijo de 2 a 8 s, útil en escenarios de adquisición interrumpida.
- Evaluación de pipelines de clasificación diagnóstica: los ECG reconstruidos se usan como entrada a clasificadores entrenados en PTB-XL para estudiar la robustez frente a señal sintética.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 1.0 GB, lo que sugiere que la inferencia con un único checkpoint puede caber en GPU de consumo, pero no se confirma el tamaño de cada checkpoint).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: inferencia mediante el paquete Python del repositorio (`python3 -m omnicardio.inference` y `python3 -m omnicardio.workflow.lead_ii_q0`), con dependencias instaladas vía `requirements.txt`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de generación de señales fisiológicas ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Las formas de onda generadas pueden diferir de la señal medida en el tiempo entre latidos, la morfología y la presión; no deben usarse como sustituto de medidas clínicas reales.
- Los checkpoints están destinados a investigación en señales cardiovasculares, no a uso diagnóstico directo.
- La licencia no está especificada, por lo que el uso comercial queda sin aclarar y requiere consulta al autor.
- No se documentan sesgos conocidos ni tasas de alucinación, pero al ser un modelo generativo autoregresivo existe riesgo de producir morfologías plausibles pero fisiológicamente incorrectas.
- La variante de doce derivaciones retiene la derivación II medida y genera las once restantes de forma conjunta; la fidelidad de las derivaciones generadas depende de la calidad de la entrada.
- El clasificador diagnóstico de PTB-XL se entrena por separado sobre ECG reales, no forma parte del generador.
- No se especifican los idiomas ni el contexto textual porque el modelo opera sobre señales, no sobre texto.

## Enlaces

- Hugging Face: https://huggingface.co/F0LDF1SH/OmniCardio
- Repositorio de código y ejemplos: https://github.com/THU-NeuroML/OmniCardio
- Configuración de entrenamiento y evaluación: https://github.com/THU-NeuroML/OmniCardio/blob/main/configs/README.md
- Dataset Cuffless BP: https://doi.org/10.24432/C5B602
- PulseDB (subconjunto MIMIC-III): https://github.com/pulselabteam/PulseDB
- Harvard–Emory ECG Database (HEEDB): https://bdsp.io/content/heedb/
