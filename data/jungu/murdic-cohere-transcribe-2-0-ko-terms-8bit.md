# JUNGU/murdic-cohere-transcribe-2.0-ko-terms-8bit

## Resumen

murdic Cohere Transcribe 2.0 (8 bits, MLX) es un ajuste fino del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, desarrollado por el autor JUNGU para la aplicación de dictado para macOS murdic. El modelo está especializado en vocabulario técnico coreano de inteligencia artificial y desarrollo de software, un dominio donde los sistemas ASR genéricos suelen fallar al transcribir anglicismos, acrónimos y nombres de herramientas.

La adaptación se realizó ajustando los pesos del modelo base con frases que contienen terminología técnica coreana y fusionando después los pesos ajustados con el modelo original, para finalmente convertirlos a formato MLX con cuantización de 8 bits (afín, grupo 64), lo que reduce el artefacto a unos 2,4 GB. La arquitectura subyacente es la del modelo base Cohere Transcribe 2.0 (familia `cohere_asr_v2`), orientada a transcripción de voz.

Es relevante porque demuestra un patrón práctico de especialización de dominio sobre un ASR abierto con licencia Apache 2.0: el autor reporta una tasa de acierto del 98,27 % en un conjunto de evaluación propio de 463 términos técnicos coreanos, frente al 83,15 % del modelo base cuantizado a 8 bits, con un CER de 3,56 % en el conjunto de validación coreano de FLEURS. Su alcance es acotado: solo coreano y solo ejecución en Apple Silicon mediante mlx-audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | cohere_asr_v2 (modelo de reconocimiento automático del habla; detalles internos de la arquitectura no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, cuantizacion afín con grupo de 64 (formato MLX) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx-audio); tamano del repositorio 2,6 GB, pesos cuantizados aproximadamente 2,4 GB |

## Arquitectura y entrenamiento

El modelo parte de CohereLabs/cohere-transcribe-2.0 (revisión `48365bd`), un sistema de transcripción de voz de la familia `cohere_asr_v2`. Sobre ese modelo base se realizó un ajuste fino supervisado con frases en coreano que incorporan terminología de IA y desarrollo de software, y los pesos resultantes se fusionaron con los del modelo base antes de la conversión a MLX. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del conjunto de datos ni si se aplicaron técnicas de alineación como RLHF o DPO.

Los datos de voz públicos utilizados en el ajuste se citan con atribución CC BY 4.0: FLEURS (subconjunto ko_kr, Google Research, Conneau et al., 2022) y Zeroth-Korean (Zeroth Project). El autor indica que el material se seleccionó y depuró, y que el repositorio no contiene grabaciones. El conjunto de evaluación E3, formado por frases con 463 términos técnicos coreanos, se mantuvo fuera del entrenamiento. La cuantización final es de 8 bits con cuantización afín y tamaño de grupo 64, orientada a la ejecución en Apple Silicon con mlx-audio 0.6.10.

## Capacidades

- Transcripción de voz a texto en coreano a partir de audio de 16 kHz, mono, en coma flotante.
- Reconocimiento reforzado de terminología técnica coreana de IA y desarrollo de software (nombres de herramientas, acrónimos y anglicismos).
- Modos de transcripción configurables mediante el parámetro `transcript_mode` (por ejemplo, `clean`).
- Interfaz de inferencia mediante `mlx_audio.stt.load` y `model.generate(...)`.
- Salida de texto plano; el autor indica que los timestamps por palabra (`word_timestamps=True`) no se han probado y que el repositorio no incluye la carpeta `alignment_tokenizer/`.
- Sin capacidades de visión, audio generativo, tool calling, agentes ni razonamiento multimodal documentadas.
- Multilingüismo: no disponible; solo se ha medido coreano (`language="ko"`).

## Casos de uso

- Dictado técnico en macOS: integrado en la aplicación murdic, el modelo transcribe dictado por voz de desarrolladores que hablan de APIs, frameworks y términos de IA, donde el modelo base falla con más frecuencia; su formato MLX de 8 bits permite ejecución local en Apple Silicon.
- Documentación y notas de reuniones de ingeniería en coreano: transcripción de sesiones técnicas con vocabulario especializado, con un CER de 3,56 % en FLEURS ko val y una tasa de acierto de términos del 98,27 % en el conjunto E3.
- Accesibilidad y entrada por voz para equipos coreanos: sustitución de teclado en entornos donde se dictan identificadores y nombres de herramientas, aprovechando el ajuste sobre terminología técnica.
- Prototipado local sin nube: al ser un modelo Apache 2.0 ejecutable con mlx-audio en Apple Silicon, permite construir pipelines de transcripción on-device sin enviar audio a servicios externos.
- Evaluación de especialización de dominio: el conjunto E3 y la comparación frente al modelo base sirven como referencia para medir el efecto del ajuste fino en terminología técnica.
- Preprocesado de corpus de voz coreana: transcripción por lotes de audio de 16 kHz mono para construir conjuntos de datos etiquetados en dominios de software.

## Benchmarks y rendimiento

Condiciones de medida indicadas por el autor: MLX 8 bits, `transcript_mode="clean"`, sin sugerencias de términos, salida previa al postprocesado de la aplicación, Apple M5, 2026-12-10.

| Metrica | Este modelo | Cohere 2.0 8 bits (base) |
|---|---|---|
| Tasa de acierto de terminos (E3, 463 terminos) | 98,27 % (455/463) | 83,15 % |
| Terminos en voz real (54 terminos) | 50/54 | No publicado en la model card |
| CER en FLEURS ko val | 3,56 % | No publicado en la model card |
| Tiempo medio de procesamiento por frase | 309,52 ms | 289,40 ms (medido con otra carga en el dispositivo) |
| Repeticiones en la salida | 0 en 1.318 frases | No disponible |

## Requisitos de hardware

- VRAM estimada: no disponible como cifra oficial; el autor indica que los pesos cuantizados a 8 bits ocupan aproximadamente 2,4 GB (repositorio de 2,6 GB). El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponibles; el modelo está orientado a Apple Silicon (medido en Apple M5).
- GPU de consumo: no se documenta compatibilidad con GPU NVIDIA; el formato MLX está pensado para Apple Silicon.
- Opciones de despliegue: mlx-audio 0.6.10 sobre Apple Silicon; integración directa en la aplicación murdic para macOS. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 309,52 ms de media por frase en Apple M5 con MLX 8 bits y `transcript_mode="clean"`.
- Entrada de audio: 16 kHz, mono, coma flotante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JUNGU/murdic-cohere-transcribe-2.0-ko-terms-8bit | No disponible | No disponible | 98,27 % de acierto en E3; CER 3,56 % en FLEURS ko val | Apache 2.0 | Hugging Face, formato MLX 8 bits, 141 descargas, 3 likes |
| CohereLabs/cohere-transcribe-2.0 (base) | No disponible | No disponible | 83,15 % de acierto en E3 (8 bits) | Apache 2.0 | Hugging Face, modelo base |
| Otras alternativas de ASR coreano | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo se ha medido coreano (`language="ko"`); el rendimiento en otros idiomas no está verificado.
- Formato de números distinto del original: de 21 frases en las que el modelo base escribe números arábigos o el símbolo `%`, en 11 este modelo produce numerales en hangul.
- Los timestamps por palabra (`word_timestamps=True`) no se han probado y el repositorio carece de la carpeta `alignment_tokenizer/`.
- Evaluación acotada: los resultados proceden de conjuntos propios del autor (E3) y de FLEURS ko val; no hay benchmarks públicos independientes ni comparaciones con otros sistemas ASR coreanos.
- Riesgo de alucinación y de inserciones o repeticiones en audio de baja calidad no cuantificado más allá de las 1.318 frases medidas (0 repeticiones).
- Restricción de plataforma: requiere Apple Silicon y mlx-audio; no hay soporte documentado para CUDA ni para otros runtimes.
- Los datos de voz públicos usados en el ajuste (FLEURS y Zeroth-Korean) tienen atribución CC BY 4.0; conviene conservar la atribución si se redistribuyen derivados.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de aviso de licencia y atribución.
- El recuento de parámetros del repositorio no está verificado; no debe usarse para estimar VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JUNGU/murdic-cohere-transcribe-2.0-ko-terms-8bit
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Librería de ejecución mlx-audio: https://github.com/Blaizzy/mlx-audio
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Zeroth-Korean: https://www.openslr.org/40/
- Licencia CC BY 4.0 (atribución de datos de voz): https://creativecommons.org/licenses/by/4.0/
