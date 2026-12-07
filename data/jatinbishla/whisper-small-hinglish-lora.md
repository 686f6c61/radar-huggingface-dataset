# jatinbishla/whisper-small-hinglish-lora

## Resumen

whisper-small-hinglish-lora es un adaptador LoRA sobre openai/whisper-small (244 millones de parametros) desarrollado por jatinbishla para el reconocimiento automatico de habla code-mixed hindi-ingles, conocida como hinglish. El adaptador se entrena sobre el modelo base congelado y se distribuye junto con una exportacion CTranslate2 en int8 del modelo fusionado, pensada para su uso con faster-whisper en CPU. Forma parte de BoloBench, un banco de pruebas abierto centrado en habla code-mixed y de calidad telefonica.

El modelo resuelve un problema concreto: los reconocedores comerciales suelen degradarse cuando el hablante alterna hindi y ingles dentro de la misma frase, y especialmente cuando el audio procede de telefonia (mu-law 8 kHz) o presenta perdida de tramas. El adaptador entrena solo los proyectores de atencion q_proj y v_proj con LoRA (rango 32, alpha 64, dropout 0.05) sobre 21,8 horas de habla hindi procedente de cuatro fuentes publicas, con aumento de datos telefonico y de ruido aplicado al vuelo.

La relevancia practica esta en su tamano y coste: 14 MB de adaptador y 245 MB en int8 permiten ejecutar transcripcion hinglish en CPU, lo que lo convierte en una linea base barata para prototipado y evaluacion. El autor advierte explicitamente de que no sustituye a un reconocedor comercial en habla cotidiana ni en ruido intenso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), adaptador LoRA sobre q_proj y v_proj |
| Parametros totales | 244 millones (modelo base congelado); adaptador LoRA de 14 MB |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por fragmento; clips mas largos requieren chunking |
| Tipos de cuantizacion | int8 (exportacion CTranslate2); adaptador PEFT en precision original |
| Idiomas soportados | Hindi e ingles (code-mixed); la decodificacion fuerza el idioma hi |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (adaptador PEFT en la raiz del repo) y CTranslate2 int8 en ct2-int8/ |

## Arquitectura y entrenamiento

El modelo base es Whisper small, un transformer encoder-decoder de 244 millones de parametros especializado en reconocimiento de voz. El ajuste se realiza mediante LoRA con rango 32, alpha 64 y dropout 0.05 unicamente sobre las proyecciones q_proj y v_proj, manteniendo el resto del modelo congelado. El entrenamiento empleo 21.8 horas de habla hindi (11.097 enunciados) procedentes de ai4bharat/IndicVoices, ai4bharat/Kathbath y google/fleurs, con aumento de datos telefonico y de ruido generado al vuelo.

La ejecucion de entrenamiento consistio en 3 epocas, 1.041 pasos, batch 16 con acumulacion 2, tasa de aprendizaje 1e-3 y una duracion total de 5.260 segundos en una T4 gratuita de Colab. La decodificacion usada en la evaluacion es greedy (num_beams=1 o beam_size=1, sin muestreo), con idioma forzado a hi, tarea transcribe, sin modelo de lenguaje y sin prompt. El repositorio incluye tambien una exportacion del modelo fusionado a CTranslate2 con cuantizacion int8 para faster-whisper.

## Capacidades

- Transcripcion de voz a texto para habla code-mixed hindi-ingles (hinglish) en audio de 16 kHz.
- Robustez especifica ante condiciones de telefonia: audio G.711 mu-law a 8 kHz, perdida de tramas del 5% y ruido blanco a 10 dB de SNR.
- Ejecucion en CPU mediante faster-whisper con el modelo CTranslate2 int8, sin necesidad de GPU.
- Integracion con el ecosistema transformers y PEFT: carga del adaptador, fusion con merge_and_unload y decodificacion estandar de Whisper.
- Procesamiento por fragmentos de 30 segundos; audio mas largo requiere chunking explicito.
- No soporta tool calling, agentes, vision ni audio mas alla de la transcripcion; es un modelo puramente ASR.

## Casos de uso

- Prototipado de transcripcion hinglish en CPU: el modelo CTranslate2 int8 (245 MB) permite montar un servicio de transcripcion en un portatil o en un contenedor sin GPU, adecuado para validar producto antes de invertir en infraestructura.
- Evaluacion comparativa de reconocedores: sirve como linea base reproducible frente a APIs comerciales como Gemini Flash o Chirp, con resultados publicados en BoloBench y codigo de reproduccion disponible.
- Analisis de grabaciones telefonicas en hindi-ingles: el entrenamiento con aumento mu-law y perdida de tramas lo hace util para auditar llamadas de centros de contacto en ese idioma, con la cautela de que no sustituye a un reconocedor comercial.
- Investigacion academica sobre code-switching: el adaptador y el banco de pruebas permiten estudiar el efecto de LoRA sobre un modelo Whisper congelado en condiciones controladas de ruido y canal.
- Transcripcion de material docente o tutoriales en hinglish: el autor lo orienta a audio de estilo tutorial, donde el habla suele ser mas pausada y cercana al dominio de entrenamiento.
- Pipeline de subtitulado por lotes: al ser ligero y ejecutable en CPU, puede procesar colas de audio corto en segundo plano sin competir por recursos de GPU.
- Generacion de conjuntos de datos etiquetados: transcripcion masiva de audio hindi para construir corpus de entrenamiento o evaluacion de otros sistemas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (metrica MER, definicion BoloBench insensible al sistema de escritura, no WER estandar; no verificados). Todos sobre el subconjunto personalizado de 500 enunciados de MUCS 2021 Hindi-English:

| Condicion | MER (%) |
|---|---|
| Limpio, 16 kHz | 32.5 |
| G.711 mu-law, 8 kHz | 33.6 |
| Perdida de tramas del 5% | 34.7 |
| Ruido blanco, 10 dB SNR | 44.5 |

Segun el autor, el adaptador obtiene menor tasa de error que Gemini Flash y Chirp 2 y 3 en tres de las cuatro condiciones (limpio, mu-law y perdida de tramas) y mayor en ruido intenso. En un conjunto separado de frases leidas cotidianas de un unico hablante, Gemini Flash y Chirp son claramente mas precisos. No se han publicado en la informacion disponible los valores numericos de esos modelos comparados ni resultados en MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: el adaptador PEFT con el modelo base en float32 no requiere GPU; en GPU con float16 el modelo completo ocupa aproximadamente 0.5 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090); el entrenamiento se realizo en una T4 de Colab.
- Cabe en GPU consumer: si, con amplio margen, al tratarse de un modelo de 244 millones de parametros.
- Despliegue en CPU: ruta recomendada por el autor mediante faster-whisper con CTranslate2 int8 (245 MB), sin GPU.
- Otras opciones de despliegue: transformers con PEFT, y por herencia del formato CTranslate2, servidores compatibles con faster-whisper.
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento completo tardo 5.260 segundos en una T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-hinglish-lora | 244 M (base) + adaptador LoRA | 30 s por fragmento | hi, en (code-mixed) | CC BY-SA 4.0 | Hugging Face, 0 descargas |
| openai/whisper-small (base) | 244 M | 30 s por fragmento | Multilingue | MIT (modelo original de OpenAI) | Hugging Face |
| Gemini Flash (API) | no disponible | no disponible | Multilingue | Propietaria | API de Google |
| Chirp 2 / Chirp 3 (API) | no disponible | no disponible | Multilingue | Propietaria | API de Google |

Frente al Whisper small original, este adaptador anade especializacion en hinglish y robustez telefonica a cambio de una licencia mas restrictiva (CC BY-SA 4.0 frente a MIT) y de un rendimiento inferior en habla cotidiana segun el propio autor. Frente a Gemini Flash y Chirp, pierde en frases leidas cotidianas y en ruido intenso, pero gana en tres de las cuatro condiciones del subconjunto MUCS 2021 y ofrece ejecucion local en CPU sin coste por peticion.

## Limitaciones y advertencias

- No es un sustituto de un reconocedor comercial en habla hinglish cotidiana: en el conjunto de frases leidas de un unico hablante, Gemini Flash y Chirp son claramente mas precisos segun el autor.
- Degradacion acusada en ruido intenso: el MER sube al 44.5% con ruido blanco a 10 dB de SNR.
- Solo evaluado para hindi e ingles; no debe usarse con otros idiomas. La decodificacion fuerza el idioma hi.
- No evaluado para uso medico, legal o de seguridad critica, ni para identificacion de hablante, ni para transcribir grabaciones sin consentimiento.
- Los resultados de benchmarks son declarados por el autor y no estan verificados; la metrica MER de BoloBench no es WER estandar, por lo que no es directamente comparable con cifras publicadas de otros sistemas.
- El modelo base esta congelado y el adaptador es pequeno (14 MB), lo que limita la magnitud del ajuste frente a un fine-tuning completo.
- Clips de mas de 30 segundos requieren chunking manual; el modelo no gestiona audio largo de forma nativa.
- Licencia CC BY-SA 4.0: impone compartir bajo la misma licencia las obras derivadas, lo que condiciona el uso comercial de adaptaciones.
- Riesgo de alucinacion tipico de Whisper en segmentos con silencio o ruido, no cuantificado en la informacion disponible.
- Modelo con 0 descargas y 0 likes en Hugging Face en el momento de la consulta: no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jatinbishla/whisper-small-hinglish-lora
- Repositorio BoloBench (codigo, resultados y metrica): https://github.com/jatinbishla/bolobench
- Modelo base: https://huggingface.co/openai/whisper-small
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
