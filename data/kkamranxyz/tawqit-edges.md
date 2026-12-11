# kkamranxyz/tawqit-edges

## Resumen

tawqit-edges es un modelo de reconocimiento automático del habla especializado en la recitación del Corán, desarrollado por el usuario kkamranxyz como segundo componente del proyecto tawqit. Su función no es transcribir texto, sino producir, para cada intervalo de 10 ms de una grabación, dos logits que indican la fuerza con la que comienza o termina una palabra en ese instante, sin necesidad de conocer de antemano qué palabras se recitan. Resuelve así el problema de la alineación forzada y la detección de límites de palabra en recitación coránica, una tarea donde los alineadores fonéticos convencionales fallan en las uniones entre palabras sin pausa.

El modelo parte de Cohere Transcribe 2.0 nano (450M parámetros) y se reentrena sobre recitación para aprovechar simultáneamente sus tres salidas: la lectura, la colocación aproximada de cada palabra y las marcas de inicio y fin de palabra. La arquitectura es la del modelo base (transformer encoder-decoder para ASR), con 455.985.527 parámetros totales y pesos en safetensors. Está disponible bajo licencia Apache 2.0 y solo soporta árabe, en la riwaya Hafs.

Es relevante porque mejora de forma medible la precisión temporal en los puntos donde el propio sonido revela el inicio de una palabra: en las uniones con sibilante (س ش ص) tras sonido sonoro pasa del 64 % del motor base al 95 % dentro de 20 ms, y en las uniones con ف ت ك ق tras vocal, donde la boca se cierra, alcanza el 95-100 %. En el Corán completo de Hani ar-Rifai (25 horas), el 98,5 % de los inicios con sibilante quedan dentro de 20 ms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (heredada de Cohere Transcribe 2.0 nano) |
| Parametros totales | 455.985.527 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (riwaya Hafs) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura del modelo base Cohere Transcribe 2.0 nano, un transformer encoder-decoder orientado a reconocimiento automático del habla, y lo entrena de nuevo sobre recitación coránica explotando conjuntamente sus tres salidas: la transcripción de la lectura, la colocación aproximada de cada palabra y las marcas de inicio y fin de palabra. La innovación principal es el enfoque de etiquetado: en lugar de depender de un alineador fonético, se usan como etiquetas exactas los inicios que la propia señal acústica evidencia (una sibilante, un cierre de boca), generadas por el motor tawqit.

El conjunto de entrenamiento comprende 39 horas: recitaciones de EveryAyah (16 recitadores; ese sitio no declara licencia para sus grabaciones) y recitaciones telefónicas de tarteel-ai/tlog (CC BY 4.0), etiquetadas por el motor tawqit. Solo se cubre la riwaya Hafs. No se especifica en la información disponible si hubo RLHF, DPO ni el número de tokens de entrenamiento.

## Capacidades

- Detección de límites de palabra en recitación coránica: genera dos logits por cada 10 ms (inicio y fin de palabra) sin conocer el texto recitado.
- Alineación forzada de recitación: localiza palabras y pausas dentro de una grabación.
- Mejora de precisión temporal en uniones con sibilantes (س ش ص) y con oclusivas tras vocal (ف ت ك ق).
- Procesamiento de audio a través de la pila transformers (necesita torch y transformers).
- Integración con la herramienta tawqit mediante el subcomando `--marks`.
- No soporta tool calling ni function calling (no disponible en la información).
- No soporta agentes ni razonamiento multi-paso (no disponible).
- Capacidad multilingüe limitada al árabe; no cubre otras lenguas.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Segmentación temporal de recitaciones para plataformas de aprendizaje del Corán: el modelo marca inicio y fin de cada palabra cada 10 ms, lo que permite resaltar la palabra que se está recitando en tiempo real sobre la grabación.
- Sincronización de audio y texto en aplicaciones de memorización (hifz): al detectar los límites de palabra, se puede alinear el texto coránico con el audio del estudiante para señalar errores de posición o pausas indebidas.
- Generación de subtítulos palabra a palabra para recitaciones: los logits de inicio y fin permiten construir subtítulos con marcas temporales precisas, útiles en vídeos de recitación o en retransmisiones.
- Control de calidad de grabaciones de recitadores: comparar las marcas detectadas con las pausas esperadas permite detectar uniones incorrectas o pausas omitidas en una recitación.
- Análisis de tajwid y ritmo: la detección de pausas y uniones sin pausa sirve para estudiar el ritmo de la recitación y validar reglas de parada.
- Herramienta de anotación asistida: los logits por cada 10 ms pueden usarse como propuesta inicial para que anotadores humanos corrijan límites de palabra en corpus de recitación.
- Procesamiento por lotes de archivos de audio en pipelines de investigación: con 500-900 veces más rápido que tiempo real en una RTX 5070 Ti, permite procesar corpus completos de recitación en minutos.

## Benchmarks y rendimiento

Resultados medidos en recitadores no vistos durante el entrenamiento, en uniones donde el sonido evidencia el inicio de palabra, con precisión dentro de 20 ms:

| Inicio de palabra | Motor base solo | Alineador fonético | tawqit-edges |
|---|---|---|---|
| Con sibilante (س ش ص) tras sonido sonoro | 64 % | 83 % | 95 % |
| Con ف ت ك ق tras vocal (cierre de boca) | 71-85 % | 72-94 % | 95-100 % |

En el Corán completo de Hani ar-Rifai (25 horas), el 98,5 % de los inicios con sibilante quedan dentro de 20 ms. En uniones sin evidencia acústica clara, el modelo devuelve los tiempos del motor base y no se ha medido su precisión. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 455.985.527 parámetros en safetensors y un repositorio de 1,8 GB, la inferencia en fp16 requiere aproximadamente 1 GB de pesos más memoria de activaciones.
- GPU recomendadas: el autor reporta 500-900 veces más rápido que tiempo real en una RTX 5070 Ti; por tamaño, cabe en GPUs consumer con al menos 4-6 GB de VRAM.
- Cabe en GPU consumer: sí, por el tamaño del modelo (450M parámetros), en tarjetas como RTX 3060, RTX 4060, RTX 4090 o RTX 5070 Ti.
- Opciones de despliegue: transformers con torch (script `tools/marks.py`); despliegue mediante la herramienta tawqit (`uv run tawqit --marks`). No se documentan opciones vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 500-900 veces más rápido que tiempo real en una RTX 5070 Ti, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tawqit-edges | 455.985.527 | no disponible | Deteccion de limites de palabra en recitacion coranica | Apache 2.0 | Hugging Face |
| Cohere Transcribe 2.0 nano (base) | no disponible (modelo nano) | no disponible | ASR general | no disponible en la informacion | Hugging Face |
| Alineador fonetico (referencia del autor) | no disponible | no disponible | Alineacion forzada | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de alineación forzada coránica en la información proporcionada.

## Limitaciones y advertencias

- Aprende las pausas del motor base tawqit y no encuentra más pausas que él; en uniones sin evidencia acústica devuelve los tiempos del motor, que pueden desviarse entre 20 y 50 ms.
- Solo cubre la riwaya Hafs y el idioma árabe; no es multilingüe.
- El etiquetado de entrenamiento depende del motor tawqit, por lo que hereda sus sesgos y errores.
- Las grabaciones de EveryAyah no declaran licencia en su sitio de origen, lo que puede afectar a la redistribución o al uso comercial de derivados.
- Riesgo de alucinación de marcas en audio con ruido o recitadores muy distintos a los 16 de entrenamiento; la precisión solo se ha medido en los casos reportados.
- No se documentan cuantizaciones ni despliegue con vLLM, llama.cpp u Ollama.
- No hay información sobre sesgos demográficos ni sobre el comportamiento en acentos no árabes.
- Uso comercial permitido por la licencia Apache 2.0 del modelo, pero sujeto a la licencia de los datos de entrenamiento subyacentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kkamranxyz/tawqit-edges
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio del proyecto tawqit: https://github.com/spa5k/tawqit
- Dataset tarteel-ai/tlog: https://huggingface.co/datasets/tarteel-ai/tlog
