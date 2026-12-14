# ElDiabolo/BioGemma-E4B-SoundWel

## Resumen

BioGemma-E4B-SoundWel es un adaptador LoRA sobre el modelo multimodal de audio y texto google/gemma-4-E4B-it, desarrollado por el usuario ElDiabolo para la competicion White Circle Halo (pista ft-gemma). El adaptador especializa el modelo base en la clasificacion de atributos acusticos de vocalizaciones porcinas: frecuencia, edad, valencia de bienestar y contexto, ademas de sexo. Se entrenó con la ruta nativa de SFT sobre forma de onda de audio de Halo, manteniendo congelada la torre de audio USM-Conformer y aplicando LoRA unicamente al modelo de lenguaje (r=16, alpha=32, BF16, una H100 via Modal).

El modelo resuelve un problema concreto de bioacustica y bienestar animal: inferir el estado y las caracteristicas de un animal a partir de su vocalizacion, algo que el modelo base resuelve a nivel de azar (46,7% en la evaluacion global de cinco tareas). El adaptador eleva esa cifra hasta el 79,6% en la mejor semilla y un 77,3 ± 2,1% de media en tres semillas, sin degradar las capacidades de texto del modelo base.

Es relevante ahora porque demuestra que un adaptador LoRA ligero (repo de 0,1 GB) sobre un modelo de audio-texto puede conseguir especializacion de dominio fuerte manteniendo la retencion de capacidades generales, y porque publica de forma transparente tanto las ganancias como los compromisos (caida en audio humano no porcino). El contexto, el numero de parametros y los idiomas no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal audio-texto (Gemma 4 E4B con torre de audio USM-Conformer congelada) |
| Parametros totales | No disponible (el adaptador LoRA ocupa 0,1 GB; el modelo base no reporta cifra en la informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado en BF16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Gemma (terminos de licencia de Gemma) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre google/gemma-4-E4B-it, un modelo multimodal que acepta audio y texto. La innovacion del entrenamiento es el uso de la ruta nativa de SFT sobre forma de onda de audio de Halo (audio_sft: true), que entrena directamente sobre la senal de audio en lugar de sobre caracteristicas preextraidas. La torre de audio USM-Conformer permanece congelada y el LoRA se aplica solo al modelo de lenguaje, con rango r=16, alpha=32, en precision BF16 y ejecutado en una unica GPU H100 mediante Modal.

El dataset de entrenamiento es ElDiabolo/SoundWel-QA, derivado de la base de datos SoundWel (Briefer et al., Scientific Reports, 2022, CC BY 4.0), centrada en vocalizaciones porcinas. La evaluacion se realiza sobre un conjunto held-out de 450 ejemplos disjuntos por fecha de equipo, con cinco tareas: frecuencia, edad (3 clases), valencia de bienestar, contexto y sexo. Se reportan resultados de la mejor semilla (42) y la media y desviacion estandar de tres semillas (42/123/456). No se detalla el numero de tokens de entrenamiento ni la composicion completa del dataset mas alla de su origen.

## Capacidades

- Clasificacion acustica de vocalizaciones porcinas en cinco tareas: frecuencia, edad, valencia de bienestar, contexto y sexo.
- Procesamiento nativo de audio en forma de onda (audio-text-to-text) heredado del modelo base.
- Generacion de texto y respuesta a preguntas de texto, con retencion de capacidades generales (ARC-Challenge sube de 89,0% a 92,0%).
- Condicionamiento acustico real: al intercambiar el audio, la precision cae del 79,6% al 18,2%, lo que confirma que el modelo usa la senal acustica y no solo el texto.
- Conservacion de rechazos de seguridad veterinaria del modelo base.
- Capacidad de alternar el adaptador (on/off) para audio no porcino.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Monitorizacion de bienestar animal en granjas: el modelo clasifica la valencia de bienestar a partir de vocalizaciones porcinas (76,0% en la mejor semilla), lo que permite detectar situaciones de estres de forma automatizada y no invasiva.
- Clasificacion de edad y sexo en estudios de comportamiento: con precisiones del 80,0% y 68,0% respectivamente, sirve para segmentar poblaciones en investigaciones etologicas sin necesidad de marcaje manual.
- Analisis de contexto vocal: distingue el contexto de emision (73,3%), util para estudiar patrones de comunicacion en diferentes situaciones (alimentacion, conflicto, aislamiento).
- Investigacion en bioacustica: como adaptador ligero y reproducible, permite a equipos academicos especializar el modelo base en nuevas especies o dominios con recursos limitados (una sola H100).
- Filtrado y anotacion asistida de grandes archivos de audio: reduce el trabajo manual de etiquetado previo en pipelines de ciencia ciudadana o archivos de grabaciones.
- Desarrollo de sistemas de alerta temprana: combinado con captura de audio en tiempo real, puede integrarse en plataformas de gestion ganadera para priorizar la revision humana de eventos anomalos.
- Base para fine-tunes de otras especies: la metodologia (LoRA sobre LM con torre de audio congelada) es reutilizable en otros dominios de bioacustica.

## Benchmarks y rendimiento

Resultados sobre ElDiabolo/SoundWel-QA (n=450, held-out disjunto por fecha de equipo):

| Tarea (n) | Base E4B-it | Solo duracion | Mejor semilla (42) | Media 3 semillas ± std | Silencio |
|---|---:|---:|---:|---:|---:|
| Global 5 tareas (450) | 46,7% | — | 79,6% / 79,8% | 77,3 ± 2,1% / 78,1 ± 1,5% | 46,7% |
| frequency (100) | 50,0% | 79,0% | 98,0% / 98,0% | 96,7 ± 1,2% | 50,0% |
| age 3 clases (90) | 33,3% | 26,7% | 80,0% / 81,1% | 81,5 ± 1,7% | 33,3% |
| welfare valence (100) | 50,0% | 60,0% | 76,0% / 74,0% | 74,0 ± 2,0% | 50,0% |
| context (60) | 50,0% | 38,3% | 73,3% / 73,3% | 72,2 ± 1,0% | 50,0% |
| sex (100) | 50,0% | 70,0% | 68,0% / 70,0% | 60,7 ± 6,7% | 50,0% |

Controles adicionales:
- Retencion de capacidades generales: ARC-Challenge (100 preguntas solo texto) pasa de 89,0% a 92,0% (+3,0 puntos), sin olvido catastrofico en texto.
- Control de intercambio de audio: la precision global cae de 79,6% a 18,2%, lo que evidencia condicionamiento acustico.
- Audio humano ESC-50 (laughing vs crying_baby, n=80): cae de 72,5% a 50,0% por la especializacion en dominio porcino.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB, por lo que el requisito real lo marca el modelo base google/gemma-4-E4B-it.
- Entrenamiento documentado: 1× H100 en BF16 via Modal.
- VRAM de inferencia: no disponible en la informacion proporcionada (depende del modelo base y de la cuantizacion elegida).
- GPU recomendadas: no disponible; el autor solo documenta H100 para entrenamiento.
- Compatibilidad con GPU de consumo: no confirmada en la informacion; el tamano del modelo base condiciona si cabe en tarjetas como RTX 4090.
- Opciones de despliegue: PEFT (libreria del adaptador); vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El propio autor proporciona como referencias internas el modelo base (google/gemma-4-E4B-it, 46,7% global) y la heuristica de solo duracion, pero no modelos de terceros.

| Modelo | Parametros | Contexto | Rendimiento global (SoundWel-QA) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BioGemma-E4B-SoundWel | No disponible (adaptador 0,1 GB) | No disponible | 79,6% (mejor semilla) | Gemma | Hugging Face |
| google/gemma-4-E4B-it (base) | No disponible | No disponible | 46,7% | Gemma | Hugging Face |
| Alternativas de terceros | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Especializacion estrecha: el adaptador esta entrenado solo con vocalizaciones porcinas; en audio humano (ESC-50) la precision cae de 72,5% a 50,0%. Se recomienda desactivar el LoRA para audio no porcino.
- El rendimiento varia entre semillas: la tarea de sexo muestra la mayor dispersion (60,7 ± 6,7%), con una caida notable frente a la mejor semilla (68,0%).
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de texto y audio, puede generar respuestas plausibles pero incorrectas en dominios fuera de entrenamiento.
- Sesgos conocidos: no documentados; el dataset SoundWel tiene una composicion concreta de grabaciones que puede no representar todas las condiciones de granja.
- Limitaciones de idioma: no disponibles.
- Licencia Gemma: el uso comercial y la redistribucion estan sujetos a los terminos de la licencia Gemma; conviene revisarlos antes de produccion.
- Modelo comunitario no afiliado a Google; Gemma es marca de Google LLC.
- No se documentan cuantizaciones, contexto maximo ni latencias, lo que limita la planificacion de despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ElDiabolo/BioGemma-E4B-SoundWel
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset: https://huggingface.co/datasets/ElDiabolo/SoundWel-QA
- Base de datos SoundWel (Briefer et al., Scientific Reports, 2022): https://doi.org/10.5281/zenodo.8252482
- Framework White Circle Halo: no disponible (no se proporciona URL en la informacion)
