# ElDiabolo/BioGemma-E4B-SoundWel

## Resumen

BioGemma-E4B-SoundWel es un adaptador LoRA sobre el modelo multimodal google/gemma-4-E4B-it, desarrollado por ElDiabolo para la competición White Circle Halo (pista `ft-gemma`, equipo liderado por `@lorenzpfei`). El adaptador especializa al modelo base en la interpretación de vocalizaciones porcinas: clasificación de frecuencia, estimación de edad, valencia de bienestar animal, contexto conductual y sexo del animal, a partir de audio de forma de onda nativa.

El modelo se entrena con el framework Halo 1.3.0 mediante su ruta de SFT de audio nativo (`audio_sft: true`), manteniendo congelada la torre de audio USM-Conformer y aplicando LoRA únicamente al modelo de lenguaje (r=16, alpha=32, BF16, una H100 vía Modal). El conjunto de datos de entrenamiento y evaluación es ElDiabolo/SoundWel-QA, derivado de la base de datos SoundWel (Briefer et al., Scientific Reports, 2022).

Su relevancia es doble: por un lado, demuestra que un adaptador LoRA de bajo rango sobre un modelo de audio-lenguaje generalista puede mejorar drásticamente tareas de bioacústica especializada (del 46,7 % al 79,6 % en la tarea agregada de cinco tareas) sin degradar capacidades textuales; por otro, documenta de forma honesta el coste de la especialización, con una caída en la discriminación de sonidos humanos no verbales (ESC-50).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal Gemma 4 E4B (torre de audio USM-Conformer congelada + LM con LoRA) |
| Parametros totales | No disponible (adaptador LoRA de bajo rango; el modelo base es google/gemma-4-E4B-it) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado en BF16; el adaptador se distribuye en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-E4B-it, un modelo multimodal que combina un modelo de lenguaje con una torre de audio USM-Conformer. En este ajuste fino, la torre de audio permanece congelada y solo se entrena un LoRA de rango 16 y alpha 32 sobre el modelo de lenguaje, en precisión BF16 y sobre una única GPU H100 mediante Modal. El entrenamiento utiliza la ruta de SFT de audio nativo del framework Halo 1.3.0 (`audio_sft: true`), que procesa directamente la forma de onda en lugar de características preextraídas.

Los datos provienen de ElDiabolo/SoundWel-QA, un conjunto de preguntas y respuestas construido a partir de la base de datos SoundWel (Briefer et al., 2022, CC BY 4.0), centrada en vocalizaciones porcinas. La evaluación se realiza sobre 450 ejemplos retenidos, disjuntos por fecha de equipo, con cinco tareas: frecuencia, edad (3 clases), valencia de bienestar, contexto y sexo. No se documentan en la información disponible detalles sobre volumen total de tokens, composición exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Clasificación de frecuencia de vocalizaciones porcinas (100 ejemplos de evaluación, 98,0 % de acierto en el mejor seed).
- Estimación de edad en tres clases a partir de audio (80,0 % en el mejor seed).
- Predicción de valencia de bienestar animal (76,0 % en el mejor seed).
- Inferencia de contexto conductual (73,3 % en el mejor seed).
- Clasificación de sexo del animal (68,0 % en el mejor seed).
- Procesamiento de audio de forma de onda nativa mediante la torre USM-Conformer del modelo base.
- Conservación de capacidades textuales generales: ARC-Challenge pasa de 89,0 % a 92,0 % tras el ajuste.
- Mantenimiento de rechazos de seguridad veterinaria del modelo base.
- El adaptador puede desactivarse (toggle off) para recuperar el comportamiento del modelo base en audio no porcino.

## Casos de uso

- Monitorización de bienestar en explotaciones porcinas: el modelo clasifica la valencia de las vocalizaciones para detectar estrés o malestar, permitiendo alertas tempranas sin inspección visual continua.
- Gestión reproductiva y de censo: la clasificación de sexo y edad a partir de audio facilita el seguimiento demográfico del rebaño en granjas con muchos animales.
- Investigación en bioacústica: sirve como línea base reproducible para estudiar la relación entre frecuencia, contexto y estado del animal, con un conjunto de evaluación público (SoundWel-QA).
- Etiquetado asistido de grandes archivos de audio: el adaptador puede preanotar grabaciones con las cinco etiquetas aprendidas, reduciendo el trabajo manual de anotadores.
- Sistemas de alerta acústica en tiempo real: integrado en pipelines de captura continua, el modelo identifica cambios de contexto o frecuencia que sugieren incidentes.
- Evaluación comparativa de adaptadores de audio: al documentar métricas held-out y controles (audio swap, ESC-50), sirve como referencia metodológica para otros equipos que ajusten Gemma 4 con Halo.
- Docencia y prototipado en IA aplicada a bienestar animal: su licencia Gemma y su tamaño de adaptador (0,1 GB) permiten experimentar en entornos académicos con recursos limitados.

## Benchmarks y rendimiento

Resultados held-out sobre ElDiabolo/SoundWel-QA (n=450, disjunto por fecha de equipo):

| Tarea (n) | Base E4B-it | Duration-Only | BioGemma (mejor seed 42) | Media 3 seeds ± std (42/123/456) | Silence |
|---|---:|---:|---:|---:|---:|
| Overall 5 tareas (450) | 46,7 % | — | 79,6 % / 79,8 % | 77,3 ± 2,1 % / 78,1 ± 1,5 % | 46,7 % |
| `frequency` (100) | 50,0 % | 79,0 % | 98,0 % / 98,0 % | 96,7 ± 1,2 % | 50,0 % |
| `age` 3 clases (90) | 33,3 % | 26,7 % | 80,0 % / 81,1 % | 81,5 ± 1,7 % | 33,3 % |
| `welfare` valencia (100) | 50,0 % | 60,0 % | 76,0 % / 74,0 % | 74,0 ± 2,0 % | 50,0 % |
| `context` (60) | 50,0 % | 38,3 % | 73,3 % / 73,3 % | 72,2 ± 1,0 % | 50,0 % |
| `sex` (100) | 50,0 % | 70,0 % | 68,0 % / 70,0 % | 60,7 ± 6,7 % | 50,0 % |

Controles adicionales:

| Prueba | Base | BioGemma | Nota |
|---|---:|---:|---|
| ARC-Challenge (100 preguntas texto) | 89,0 % | 92,0 % | +3,0 pts, sin olvido catastrófico textual |
| Audio swap control | — | 79,6 % → 18,2 % | Confirma condicionamiento acústico real |
| ESC-50 humano no verbal (laughing vs crying_baby, n=80) | 72,5 % | 50,0 % | Caída por especialización porcina |

## Requisitos de hardware

- Entrenamiento: 1× H100 con BF16, usando Modal; el adaptador LoRA resultante ocupa 0,1 GB.
- Inferencia: requiere cargar el modelo base google/gemma-4-E4B-it junto con el adaptador; la VRAM depende de la cuantización del base (no documentada en la información disponible).
- GPU recomendadas: H100 o A100 para el modelo base en BF16; no se especifican requisitos para GPUs de consumo.
- Despliegue: el adaptador es compatible con el ecosistema PEFT/LoRA; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Rendimiento SoundWel-QA | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BioGemma-E4B-SoundWel | gemma-4-E4B-it + LoRA | No disponible | No disponible | 79,6 % (mejor seed) | Gemma | Hugging Face |
| google/gemma-4-E4B-it (base) | — | No disponible | No disponible | 46,7 % | Gemma | Hugging Face |
| Duration-Only (baseline del autor) | — | No disponible | No disponible | 26,7–79,0 % según tarea | No disponible | No disponible |

No se dispone de información sobre otros adaptadores comparables de bioacústica porcina en la documentación proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el adaptador está entrenado exclusivamente con vocalizaciones porcinas; su uso en audio humano u otras especies degrada el rendimiento (ESC-50 cae del 72,5 % al 50,0 %).
- La tarea de sexo es la más débil (60,7 ± 6,7 % en media de 3 seeds) y muestra alta varianza entre semillas.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar justificaciones plausibles no fundamentadas en el audio; las predicciones deben validarse en contextos de alto riesgo.
- Sesgos: el dataset SoundWel puede no representar todas las razas, edades o condiciones de cría; el rendimiento fuera de la distribución de entrenamiento es incierto.
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use, que imponen restricciones y obligaciones de atribución.
- Idiomas y contexto: no se documentan idiomas soportados ni longitud de contexto; no asumir capacidades multilingües o de contexto largo.
- Para audio no porcino, se recomienda desactivar el adaptador y usar el modelo base.
- No se han publicado datos de latencia, throughput ni requisitos de VRAM para inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ElDiabolo/BioGemma-E4B-SoundWel
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset: https://huggingface.co/datasets/ElDiabolo/SoundWel-QA
- SoundWel Database (Briefer et al., Scientific Reports, 2022): https://doi.org/10.5281/zenodo.8252482
