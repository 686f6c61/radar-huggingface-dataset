# harryfrz/caramel-2-malayalam

## Resumen

Caramel-2 Malayalam (`harryfrz/caramel-2-malayalam`) es un modelo de texto a voz (TTS) conversacional y expresivo en malayalam, con una tasa de muestreo de 48 kHz, desarrollado por el usuario `harryfrz` como fine-tune de `naklecha/caramel-2`, a su vez destilado de `openbmb/VoxCPM2`. Cuenta con aproximadamente 1.100 millones de parametros y esta orientado a la sintesis de habla natural de Kerala, evitando deliberadamente datasets de locucion de estudio y priorizando discurso extemporaneo y conversacional real.

Su principal novedad es una segunda fase de entrenamiento centrada en habla natural limpia (131,23 horas filtradas por tasa de habla y energia) y en code-switching Manglish (malayalam con prestamos del ingles) sobre 9.724 clips reales, junto con 8 voces nativas "horneadas" en `voices.safetensors` y un normalizador integrado de anos, fechas, horas, moneda y porcentajes. Se distribuye para ejecucion offline en Apple Silicon mediante MLX, sin dependencia de PyTorch en inferencia.

Es relevante ahora porque cubre un nicho poco servido (TTS conversacional en malayalam con code-switching ingles nativo) y porque demuestra un flujo de fine-tuning y despliegue completo sobre hardware de consumo Apple, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de `openbmb/VoxCPM2` via `naklecha/caramel-2`; la model card no detalla la arquitectura interna) |
| Parametros totales | 1.100.845.632 (aprox. 1,1B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la model card no especifica variantes cuantizadas) |
| Idiomas soportados | malayalam (`ml`) e ingles (`en`, como code-switching Manglish) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `mlx`); incluye `voices.safetensors` con 8 voces |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo; se indica que es un fine-tune de `naklecha/caramel-2`, destilado de `openbmb/VoxCPM2`, con salida de audio a 48 kHz y ejecucion en MLX sobre Apple Silicon. El entrenamiento se organiza en dos fases mas un paso de "voice baking":

- **Fase 1 (malayalam base):** 10.000 pasos en 1x A100-80GB con EMA en FP32, sobre 163,11 horas de malayalam mas datos expresivos (`val_diff`: 0,9738 → 0,8572).
- **Fase 2 (limpieza sin Rasa y pulido Manglish):** +4.000 pasos en 1x A100-80GB con EMA en FP32 y `lr=1.2e-5`, sobre 131,23 horas filtradas (63.191 clips filtrados por tasa de habla y energia, 0 % de datos Rasa) mas 9.724 clips Manglish del mismo hablante (`val_stop`: 0,0087-0,0093).
- **Voice baking:** 8 voces nativas verificadas por tono, con paridad exacta de KV-cache (`cos > 0.9999`).

La composicion del dataset de la fase 2 se reparte en: `ai4bharat/indicvoices_r` (46 %), `asr-malayalam/spring_ml_conversation` (20 %), `Hansda/malayalam-maya2-jahnavi-20h` (14 %), `ai4bharat/IndicVoices` (12 %) y `deepvk/NonverbalTTS` (8 %). No se menciona el uso de RLHF o DPO.

## Capacidades

- Sintesis de voz (text-to-speech) en malayalam a 48 kHz con entrega conversacional natural.
- Code-switching Manglish nativo: mezcla malayalam con prestamos en ingles latino (`office-ൽ`, `meeting`, `WhatsApp`, `battery`, `charger`) sin cambio de timbre.
- Ocho voces nativas preintegradas: `caramel-2-ml-kerala-f1`, `f2`, `f3`, `m1`, `m2`, `m3`, `jahnavi` y `conv-f`.
- Tonos expresivos seleccionables: `normal`, `conversational`, `thinking`, `happy`, `excited`, `serious`, `sad`, `angry`, `surprised`, `storyteller`.
- Pausas en linea mediante etiquetas `<p:200>`, `<p:500>`, `<p:900>`.
- Normalizador de malayalam integrado: expande anos (`2026` → `രണ്ടായിരത്തി ഇരുപത്തിയാറ്`), fechas, horas, moneda (`₹500`) y porcentajes, preservando los terminos en ingles.
- Ejecucion offline en Apple Silicon con MLX, sin PyTorch en inferencia.
- No se documentan capacidades de vision, audio de entrada, tool calling ni agentes.

## Casos de uso

- **Asistentes de voz locales en Apple Silicon:** el modelo se ejecuta en MLX sin PyTorch, por lo que encaja en aplicaciones macOS/iOS que requieran sintesis malayalam offline y con privacidad de datos.
- **Atencion al cliente en malayalam conversacional:** la mezcla de fuentes extemporaneas y conversacionales (indicvoices_r, spring_ml_conversation, IndicVoices) produce una entrega natural adecuada para respuestas IVR y chatbots telefonicos.
- **Locucion de contenido divulgativo y narracion:** la voz `caramel-2-ml-jahnavi` y el tono `storyteller` estan pensados para audiolibros, podcasts y videos divulgativos en malayalam.
- **Publicidad y mensajes con carga emocional:** los tonos `happy`, `excited`, `surprised`, `serious` y `sad` permiten ajustar la interpretacion sin reentrenar.
- **Integracion Manglish en producto digital:** el modelo pronuncia correctamente prestamos ingleses frecuentes en entornos de oficina, mensajeria y dispositivos, util en notificaciones y avisos de aplicaciones.
- **Accesibilidad y lectura de datos estructurados:** el normalizador integrado expande fechas, horas, importes y porcentajes, lo que facilita leer en voz alta horarios, precios y estadisticas.
- **Prototipado rapido de TTS en malayalam:** las 8 voces preintegradas en `voices.safetensors` permiten generar varias alternativas de locutor sin necesidad de clonacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas de entrenamiento (`val_diff`, `val_stop` y paridad de KV-cache `cos > 0.9999`).

## Requisitos de hardware

- **VRAM estimada:** no disponible; el modelo tiene 1,1B parametros, pero la model card no detalla huella de memoria en inferencia ni cuantizaciones disponibles.
- **GPU recomendadas:** entrenado en 1x A100-80GB (con EMA en FP32). Para inferencia se promociona Apple Silicon (MLX) como objetivo principal.
- **Consumer GPU:** el repositorio apunta a Apple Silicon mediante MLX; no se indican requisitos para GPUs NVIDIA de consumo (RTX 4090 y similares).
- **Despliegue:** MLX (script `caramel.py`), con instalacion mediante `huggingface-cli download` y entorno `uv` con Python 3.12. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput:** no disponibles.
- **Tamano del repositorio:** 22,4 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `harryfrz/caramel-2-malayalam` | 1,1B | no disponible | ml, en | Apache 2.0 | Hugging Face, MLX |
| `naklecha/caramel-2` (modelo base) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| `openbmb/VoxCPM2` (origen de la destilacion) | no disponible | no disponible | no disponible | Apache 2.0 (segun la model card) | Hugging Face |

No se han encontrado en la informacion disponible otros modelos TTS en malayalam comparables con datos verificables.

## Limitaciones y advertencias

- La model card no detalla la arquitectura interna, el contexto ni los tipos de cuantizacion disponibles; la evaluacion tecnica queda limitada a los datos reportados.
- Solo se ha validado en Apple Silicon con MLX; no hay documentacion de despliegue en NVIDIA, servidores Linux o entornos cloud.
- El modelo esta especializado en malayalam y en code-switching con ingles; no se garantiza calidad en otros idiomas.
- El rendimiento en dominios alejados del habla conversacional de Kerala (registros formales, tecnicos o acentos de otras regiones de India) no esta evaluado.
- La model card no reporta metricas objetivas (MOS, WER, CER) de calidad de sintesis; no es posible comparar con rigor frente a alternativas.
- Como todo modelo TTS, existe riesgo de pronunciacion incorrecta de nombres propios, siglas y terminos fuera del vocabulario entrenado.
- El uso de datasets upstream (`ai4bharat/indicvoices_r`, `IndicVoices`, etc.) implica respetar sus licencias especificas ademas de la Apache 2.0.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2027-01-01; no hay validacion de la comunidad.
- No se documentan mitigaciones frente a usos indebidos (suplantacion de voz, deepfakes); las 8 voces son sinteticas y no clonadas, pero no se aportan politicas de uso responsable.

## Enlaces

- Hugging Face: https://huggingface.co/harryfrz/caramel-2-malayalam
- Modelo base: https://huggingface.co/naklecha/caramel-2
- Modelo origen de la destilacion: https://huggingface.co/openbmb/VoxCPM2
- Datasets referenciados en la model card: `ai4bharat/indicvoices_r`, `asr-malayalam/spring_ml_conversation`, `Hansda/malayalam-maya2-jahnavi-20h`, `ai4bharat/IndicVoices`, `deepvk/NonverbalTTS`.
