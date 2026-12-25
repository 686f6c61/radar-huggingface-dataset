# finanfa-tech/fon-asr-tiny

## Resumen

fon-asr-tiny es un modelo de reconocimiento automático del habla (ASR) para fon (fongbe), una lengua tonal de Benin, desarrollado por Finanfa Tech (AWADEME Ronaldo). El modelo transcribe audio a texto fon conservando las marcas tonales (por ejemplo `ɖò`, `ɔ́`, `ǎ`), un requisito crítico en lenguas tonales donde el tono es fonémico. Su propuesta central es la eficiencia: un modelo acústico Conformer-CTC cuantizado a int8 que ocupa 10,2 MB, acompañado de un modelo de lenguaje de caracteres de 1,4 MB, para un total de 12,1 MB.

El modelo está diseñado para ejecutarse en un solo núcleo de CPU a velocidad superior al tiempo real (factor de tiempo real ≈ 0,013 para el modelo acústico), sin GPU ni conexión a Internet. Esto lo hace relevante para despliegue en dispositivos de gama baja y entornos con conectividad limitada, donde la infraestructura de ASR para lenguas africanas de bajos recursos es escasa. Cuenta con 10,3 M de parámetros y está entrenado desde cero sobre habla fon, complementado con etiquetas automáticas generadas por destilación de un modelo mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer-CTC con submuestreo convolucional 4x, 14 bloques, dimension 176, 4 cabezas, nucleo 15 |
| Parametros totales | 10,3 M (modelo acustico); el repositorio incluye ademas un modelo de lenguaje de n-gramas de caracteres de orden 6 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; segmentos de audio de 1 a 20 s (no disponible en tokens) |
| Tipos de cuantizacion | int8 por canal (pesos del modelo acustico); el resto en fp16 |
| Idiomas soportados | fon (fongbe) |
| Licencia | CC BY 4.0 (atribucion obligatoria) |
| Formato de pesos | PyTorch (`.pt`); modelo de lenguaje en `.bin.gz` |

## Arquitectura y entrenamiento

El modelo acustico es un Conformer-CTC con submuestreo convolucional de factor 4, 14 bloques de dimension 176, 4 cabezas de atencion y nucleo de convolucion 15, con un vocabulario de salida de 36 caracteres. Los pesos se cuantizan a int8 por canal y el resto de tensores se mantienen en fp16. La decodificacion combina el modelo acustico con un modelo de lenguaje de n-gramas de caracteres de orden 6 (descuento absoluto interpolado) mediante busqueda en haz CTC; los ajustes reportados para el modelo de lenguaje son peso 0,4, bonus de longitud 0,5 y haz de 24.

El entrenamiento se realizo desde cero sobre habla fon con voces fiables, textos leidos y enunciados filtrados. Se anadieron etiquetas automaticas obtenidas por destilacion de un modelo mayor, grabaciones cortas de voces reales, variacion de velocidad y SpecAugment. Parte de los datos proviene del corpus abierto JML-Hackathon-fon-asr-data (CC BY 4.0) de J'aime Ma Langue, y colaboraron 229Langues y FonikaLearn. No se menciona RLHF ni DPO.

## Capacidades

- Transcripcion de voz a texto en fon con marcas tonales explicitas.
- Decodificacion con modelo de lenguaje (recomendada) o decodificacion greedy (`--sans-lm`).
- Procesamiento automatico de audio mono, con remuestreo a 16 kHz si es necesario.
- Ejecucion en un solo hilo de CPU a factor de tiempo real ≈ 0,013 (modelo acustico), sin GPU ni red.
- Utilidades de normalizacion de texto y segmentacion silabica con tonos (`normalize.py`, `syllabify.py`) para evaluacion por tasa de error silabica.
- No soporta tool calling, agentes, vision ni audio de entrada mas alla de la transcripcion.

## Casos de uso

- Ayuda a la escritura en dispositivos de gama baja: dictado de frases cortas (1-20 s) en moviles o equipos sin GPU, usando el modelo int8 en CPU para reducir la friccion de escribir fon con diacriticos tonales.
- Primer borrador de transcripciones: con un error silabico de ~0,17-0,20 sobre voces desconocidas, sirve como primer paso para transcripcion revisada por humanos en documentacion de lengua fon.
- Aplicaciones educativas offline: ejercicios de lectura y pronunciacion fon en escuelas sin conectividad, donde el modelo corre localmente y no depende de servicios en la nube.
- Archivado y indexacion de grabaciones leidas: sobre textos leidos de libros no vistos el error baja a 0,046-0,052, lo que permite indexar corpus leidos de forma semiautomatica.
- Integracion en pipelines de recogida de datos: transcripcion preliminar de grabaciones de voluntarios para acelerar la anotacion y alimentar futuros corpus.
- Investigacion en ASR de lenguas tonales: linea base reproducible y ligera (12,1 MB) para comparar tecnicas de decodificacion con modelo de lenguaje o cuantizacion en lenguas de bajos recursos.

## Benchmarks y rendimiento

Tasa de error en **sillabas** (cada sillaba cuenta error si falla el tono o las letras; mas bajo es mejor), sobre voces reales de locutores no vistos, con pesos int8 y en CPU:

| Juego de evaluacion | Greedy | Con modelo de lenguaje |
|---|---|---|
| Voces generales, parte A (125 enunciados) | 0,185 | 0,172 |
| Voces generales, parte B (125 enunciados) | 0,226 | 0,205 |
| Textos leidos de libros no vistos (150 enunciados) | 0,052 | 0,046 |

El modelo de lenguaje se evaluo retirando de su texto cualquier frase que compartiera una secuencia de 4 palabras con la evaluacion, para medir solo su efecto sobre texto nuevo. Reduce el error entre un 7 % y un 12 % segun el conjunto. La parte B se uso para ajustar sus hiperparametros. No se publican resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo completo ocupa 12,1 MB en disco (10,2 MB de modelo acustico int8 + 1,4 MB de modelo de lenguaje).
- CPU: funciona en un solo nucleo, a factor de tiempo real ≈ 0,013 para el modelo acustico (es decir, unas 77 veces mas rapido que el tiempo real en ese componente).
- GPU: no necesaria. El repositorio solo incluye pesos cuantizados para inferencia en CPU.
- Despliegue: script Python propio (`fon_asr_tiny.py`, `lm_decode.py`) con dependencias `torch`, `torchaudio`, `soundfile`, `numpy` y `scipy`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM y no aplican a este formato).
- Latencia y throughput: no se proporcionan cifras absolutas de latencia ni de throughput; solo el factor de tiempo real indicado.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables de ASR para fon con los que contrastar parametros, contexto, rendimiento y licencia. Los modelos ASR multilingues genericos (por ejemplo, variantes de Whisper) no aparecen referenciados en la informacion disponible y no se dispone de sus resultados sobre fon para una comparacion rigurosa.

| Modelo | Parametros | Contexto / duracion | Rendimiento en fon | Licencia |
|---|---|---|---|---|
| finanfa-tech/fon-asr-tiny | 10,3 M (acustico) | 1-20 s por segmento | Error silabico 0,172-0,205 (voces no vistas) | CC BY 4.0 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Alrededor de 1 sillaba de cada 5 es erronea en voces desconocidas; es adecuado para usos ligeros (ayuda a la escritura, primer borrador, dispositivos poco potentes), no para transcripcion fiable sin revision.
- Los tonos son la principal fuente de error, seguidos de palabras cortadas o unidas; nombres propios, palabras francesas y palabras raras suelen fallar.
- Los enunciados muy cortos (menos de 2 s) son menos fiables.
- Entrenado con habla leida o semiespontanea y pocos locutores distintos; no evaluado con habla con ruido ni con otras variantes dialectales.
- El modelo de lenguaje puede corregir una palabra de forma incorrecta; `--sans-lm` devuelve la salida bruta del modelo acustico.
- Licencia CC BY 4.0: el uso comercial esta permitido, pero exige atribucion al autor (AWADEME Ronaldo, Finanfa Tech). `syllabify.py` y `normalize.py` son herramientas de los organizadores del concurso «Frugal Tonal ASR for Fongbe».
- El repositorio solo contiene la version cuantizada para inferencia; no se ofrecen pesos en fp32 ni recetas de reentrenamiento.
- El modelo no admite audio de mas de 20 s; los registros largos deben segmentarse previamente.
- Riesgo de alucinacion en el sentido de que el modelo de lenguaje puede introducir palabras plausibles no presentes en el audio; conviene revisar la salida en contextos criticos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/finanfa-tech/fon-asr-tiny
- Corpus J'aime Ma Langue (JML-Hackathon-fon-asr-data): no se proporciona URL en la informacion disponible
- Concurso «Frugal Tonal ASR for Fongbe» (origen de `syllabify.py` y `normalize.py`): no se proporciona URL en la informacion disponible
- 229Langues y FonikaLearn (colaboradores de datos): no se proporciona URL en la informacion disponible
