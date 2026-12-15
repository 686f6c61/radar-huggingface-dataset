# kkamranxyz/tawqit-edges

## Resumen

`tawqit-edges` es un modelo de reconocimiento automático del habla (ASR) especializado en recitación del Corán, desarrollado por el usuario kkamranxyz como segundo componente del proyecto tawqit. Se construye mediante ajuste fino sobre Cohere Transcribe 2.0 nano (un modelo de 450 millones de parámetros) y tiene como objetivo detectar, para cada 10 ms de audio, la probabilidad de que empiece o termine una palabra, sin recibir información previa sobre qué palabras son.

El problema que resuelve es la alineación forzada de precisión a nivel de palabra en recitación coránica: los motores ASR habituales colocan las uniones entre palabras con errores de 20 a 50 ms cuando dos palabras se leen sin pausa. `tawqit-edges` aprende a detectar marcas acústicas concretas (siseos, cierres de boca) para colocar los inicios y finales de palabra con precisión de 20 ms o menos en los casos verificables.

Es relevante porque combina un modelo base compacto (450M parámetros, Apache 2.0) con un ajuste especializado en un dominio concreto (recitación del Corán, riwayah Hafs), ofreciendo un pipeline de inferencia muy rápido (500 a 900 veces más rápido que tiempo real en una RTX 5070 Ti) y una licencia permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Cohere Transcribe 2.0 nano, tipo transformer ASR) |
| Parametros totales | 455.985.527 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Árabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Cohere Transcribe 2.0 nano, un modelo ASR de 450 millones de parámetros. El ajuste fino se realizó entrenando simultáneamente las tres salidas del modelo base: la transcripción (lectura), la colocación aproximada de cada palabra y las marcas de inicio y fin de palabra. La salida específica de `tawqit-edges` son dos logits por cada 10 ms de audio (inicio y fin de palabra), que se leen en su pico como logit, ya que como probabilidades saturan durante varios fotogramas.

El entrenamiento utilizó 39 horas de audio: recitaciones de EveryAyah (16 recitadores; el sitio no declara licencia para sus grabaciones) y recitaciones telefónicas de `tarteel-ai/tlog` (CC BY 4.0). Las etiquetas se generaron con el motor tawqit, usando como etiquetas exactas los inicios que la propia señal acústica evidencia (un siseo, un cierre de boca). El modelo cubre únicamente la riwayah Hafs. No se menciona el uso de RLHF ni DPO. No se dispone de información sobre el número de tokens de entrenamiento ni la composición detallada del dataset más allá de lo indicado.

## Capacidades

- Detección de inicio y fin de palabra a resolución de 10 ms en audio de recitación coránica.
- Alineación forzada de precisión a nivel de palabra sin conocer el texto de antemano.
- Detección de pausas y uniones entre palabras en recitación continua.
- Reconocimiento de marcas acústicas concretas (siseos de س ش ص, cierres de boca de ف ت ك ق) para colocar inicios de palabra con precisión de 20 ms o menos.
- Salida de logits por fotograma (dos valores cada 10 ms) para inicio y fin de palabra.
- Soporte exclusivo del árabe en riwayah Hafs.
- No se documentan capacidades de tool calling, agentes, visión, audio adicional ni modo de razonamiento.

## Casos de uso

- Alineación de recitaciones coránicas para aplicaciones de seguimiento de texto: el modelo permite sincronizar una recitación con el texto del Corán colocando las marcas de inicio y fin de palabra con precisión de 20 ms en los casos verificables, lo que habilita interfaces de resaltado de palabra en tiempo real.
- Generación de datasets de temporización a nivel de palabra: a partir de grabaciones de recitadores, el modelo produce marcas por fotograma que pueden usarse para construir o ampliar corpus de alineación (como el dataset tawqit-quran-timings del mismo autor).
- Sistemas de evaluación de recitación (tajwid): las marcas de inicio y fin de palabra permiten medir pausas, duraciones y uniones entre palabras para evaluar la corrección de la recitación de un estudiante.
- Integración en pipelines de transcripción con marcas temporales: combinado con el motor tawqit, el modelo refina la colocación de palabras en transcripciones de recitación donde el motor base tiene errores de 20 a 50 ms en uniones sin pausa.
- Procesamiento masivo de grabaciones: con un rendimiento de 500 a 900 veces más rápido que tiempo real en una RTX 5070 Ti, es viable procesar horas de recitación (por ejemplo, el Corán completo de 25 horas de Hani ar-Rifai) en minutos.
- Herramientas de búsqueda y navegación por audio coránico: las marcas de inicio y fin de palabra permiten segmentar grabaciones largas y ofrecer navegación o búsqueda por versículos y palabras.
- Investigación en alineación forzada y ASR especializado: el modelo sirve como referencia reproducible (código en GitHub, demo en Spaces) para estudiar la precisión de alineación en dominios con marcas acústicas verificables.

## Benchmarks y rendimiento

Resultados medidos en recitadores no vistos durante el entrenamiento, en uniones donde el sonido evidencia el momento de inicio de palabra:

| Inicio de palabra, inmediatamente tras la anterior, dentro de 20 ms | Motor solo | Alineador a nivel de fonema | tawqit-edges |
|---|---|---|---|
| Con siseo (س ش ص) tras sonido sonoro | 64% | 83% | 95% |
| Con ف ت ك ق tras vocal, donde la boca se cierra | 71 a 85% | 72 a 94% | 95 a 100% |

En el Corán completo de Hani ar-Rifai (25 horas), el 98,5% de los inicios con siseo quedan dentro de 20 ms. Donde el modelo no mejora: aprende las pausas del motor y no encuentra más pausas de las que este detecta; en otras uniones devuelve los tiempos del propio motor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 456 millones de parámetros en safetensors y un repo de 1,8 GB, la inferencia en precisión completa requiere del orden de 2 GB de VRAM, aunque no se confirma oficialmente.
- GPU recomendadas: no se especifican; el autor reporta 500 a 900 veces más rápido que tiempo real en una RTX 5070 Ti.
- Cabe en GPU de consumo: sí, según el dato de rendimiento en RTX 5070 Ti; no se detallan otros modelos.
- Opciones de despliegue: transformers (librería declarada), con scripts propios `tools/marks.py` y `tawqit`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 500 a 900 veces más rápido que tiempo real en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en alineación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tawqit-edges | 455.985.527 | No disponible | 95-100% dentro de 20 ms en uniones verificables | Apache 2.0 | Hugging Face, código en GitHub |
| Motor tawqit (base) | No disponible | No disponible | 64-85% dentro de 20 ms en uniones verificables | No disponible | Proyecto tawqit |
| Alineador a nivel de fonema | No disponible | No disponible | 72-94% dentro de 20 ms en uniones verificables | No disponible | No disponible |
| Cohere Transcribe 2.0 nano | 450M (aproximado) | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- Aprende las pausas del motor tawqit y no detecta más pausas de las que el motor encuentra.
- En uniones que no son verificables por la señal acústica, devuelve los tiempos del propio motor, sin mejora.
- Cubre únicamente la riwayah Hafs del árabe; no hay soporte documentado para otras lecturas, dialectos ni idiomas.
- Las etiquetas de entrenamiento se generaron con el motor tawqit, por lo que el modelo hereda sus sesgos y errores.
- El dataset EveryAyah no declara licencia para sus grabaciones, lo que puede afectar a la redistribución o al uso comercial de los datos de entrenamiento (la licencia del modelo es Apache 2.0, pero la procedencia de los datos es un caveat a considerar).
- La salida son logits por fotograma que saturan como probabilidades; deben leerse en su pico como logit, no como probabilidad directa.
- No se documentan sesgos específicos, riesgo de alucinación en el sentido de generación de texto (el modelo produce marcas temporales, no texto libre), ni requisitos de contexto.
- No se especifican requisitos de hardware oficiales ni opciones de cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kkamranxyz/tawqit-edges
- Demo en Spaces: https://huggingface.co/spaces/kkamranxyz/tawqit
- Dataset: https://huggingface.co/datasets/kkamranxyz/tawqit-quran-timings
- Modelo hermano tawqit-letters: https://huggingface.co/kkamranxyz/tawqit-letters
- Código en GitHub: https://github.com/spa5k/tawqit
- Modelo base Cohere Transcribe 2.0 nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Dataset tarteel-ai/tlog: https://huggingface.co/datasets/tarteel-ai/tlog
