# cagataydev/whisper-large-v3-turkish-general-mlx-8bit

## Resumen

Whisper large v3 turkish general MLX 8-bit es una version cuantizada a 8 bits del modelo de reconocimiento automatico del habla turkmedstt/whisper-large-v3-turkish-general, un ajuste fino de Whisper large v3 especializado en turco. La conversion ha sido realizada por el usuario cagataydev y esta optimizada para el framework MLX de Apple, lo que permite ejecutar el modelo de forma eficiente en hardware Apple Silicon (chips M1, M2, M3, M4) y en dispositivos iOS.

El modelo resuelve el problema de la transcripcion de audio en turco con un tamano reducido (1645 MB en 8 bits, frente a los aproximadamente 3 GB del modelo original en FP16), manteniendo una tasa de error de palabra (WER) del 5,1% en el conjunto de evaluacion FLEURS turco. Esta pensado para aplicaciones de speech-to-text en entornos Apple, especialmente en movil, donde el espacio y el consumo energetico son criticos.

La relevancia actual radica en la creciente demanda de transcripcion local y privada en dispositivos, sin depender de servicios en la nube. Al estar basado en Whisper large v3 (arquitectura transformer encoder-decoder) y cuantizado para MLX, ofrece un equilibrio entre precision y eficiencia en el ecosistema Apple, aunque con la limitacion de estar afinado exclusivamente para turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large v3) |
| Parametros totales | no disponible (el recuento no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos en Whisper, no confirmada en la model card) |
| Tipos de cuantizacion | 8 bits (existe version 4 bits de 878 MB) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es Whisper large v3, un transformer encoder-decoder disenado para reconocimiento automatico del habla, que procesa audio en ventanas de 30 segundos y genera texto de forma autoregresiva. La version original fue entrenada por OpenAI con un gran corpus multilingue y posteriormente ajustada por turkmedstt para turco, incluyendo Common Voice entre sus datos de entrenamiento. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO en la model card proporcionada.

La contribucion de esta version es la conversion a MLX y la cuantizacion a 8 bits, que reduce el peso del modelo a 1645 MB y permite su ejecucion en hardware Apple. La cuantizacion se ha validado con mlx-audio 0.6.10, mostrando una degradacion minima en turco (WER 5,1% frente a 5,2% en 4 bits) pero un empeoramiento notable en ingles (6,0% frente a 5,7% en 4 bits), lo que sugiere que la cuantizacion afecta de forma distinta segun el idioma.

## Capacidades

- Transcripcion de voz a texto en turco con deteccion automatica del idioma.
- Manejo de audio limpio y de grabaciones con ruido moderado (WER 6,6% en YouTube, 32,3% en salas ruidosas simuladas).
- Reconocimiento de frases cortas con alta precision en turco (WER 3,4% en Common Voice 17).
- Capacidad multilingue limitada: el modelo base soporta varios idiomas, pero este ajuste esta especializado en turco y su rendimiento en ingles es claramente inferior (WER 41,8% en frases cortas y 30,6% en reuniones).
- No se menciona soporte de tool calling, function calling ni razonamiento multi-paso; es un modelo puramente de ASR.
- Integracion con mlx-audio para inferencia en Python y en dispositivos Apple.

## Casos de uso

- Transcripcion de reuniones en turco: el modelo puede procesar audio de reuniones (WER 30,6% en ingles, no hay dato para turco en AMI) y generar actas, aunque su rendimiento en audio de reunion no esta validado para turco en la model card.
- Subtitulado de videos de YouTube en turco: con un WER del 6,6% en MediaSpeech, es adecuado para generar subtitulos automaticos en contenido hablado de forma clara.
- Asistentes de voz en aplicaciones iOS: al estar cuantizado para MLX y ocupar 1645 MB, puede integrarse en apps moviles para dictado y comandos de voz sin conexion.
- Transcripcion de notas de voz en turco: su buen rendimiento en frases cortas (WER 3,4% en Common Voice 17) lo hace idoneo para mensajes de voz y dictado personal.
- Accesibilidad para personas con discapacidad auditiva: permite convertir speech en texto en tiempo real en dispositivos Apple, con privacidad al no requerir nube.
- Analisis de llamadas de atencion al cliente en turco: puede transcribir conversaciones grabadas para su posterior analisis, aunque la calidad en audio telefonico no esta evaluada.
- Investigacion en ASR turco: sirve como punto de partida para experimentos con cuantizacion y despliegue en Apple Silicon, gracias a su licencia Apache 2.0.

## Benchmarks y rendimiento

Los unicos datos disponibles son las tasas de error de palabra (WER) proporcionadas en la model card, medidas con mlx-audio 0.6.10 sobre los primeros 100 clips de FLEURS y otros conjuntos. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, ya que no aplican a un modelo ASR.

| Conjunto | Idioma | WER 8-bit | WER 4-bit |
|---|---|---|---|
| FLEURS (100 clips) | Turco | 5,1% | 5,2% |
| FLEURS (100 clips) | Ingles | 6,0% | 5,7% |
| Common Voice 17 (200/150 clips) | Turco | 3,4% | no disponible |
| Common Voice 17 (200/150 clips) | Ingles | 41,8% | no disponible |
| MediaSpeech (150 clips) | Turco | 6,6% | no disponible |
| AMI (150 clips) | Ingles | 30,6% | no disponible |
| FLEURS con ruido simulado (100 clips) | Turco | 32,3% | no disponible |
| FLEURS con ruido simulado (100 clips) | Ingles | 32,2% | no disponible |

## Requisitos de hardware

- VRAM estimada: al ser un modelo MLX para Apple Silicon, utiliza memoria unificada. El tamano del repo es de 1,6 GB, por lo que requiere al menos 2 GB de memoria disponible para la inferencia en 8 bits.
- GPU recomendadas: chips Apple M1, M2, M3 y M4 (con memoria unificada). No esta pensado para GPUs NVIDIA o AMD.
- Cabe en consumer GPU: si, en cualquier Mac con Apple Silicon y al menos 8 GB de RAM unificada; tambien en dispositivos iOS compatibles con MLX.
- Opciones de despliegue: mlx-audio (Python), integracion en apps iOS mediante MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que el formato es MLX y no es compatible directamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER turco (FLEURS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (8-bit MLX) | no disponible | no disponible | 5,1% | Apache 2.0 | Hugging Face |
| whisper-large-v3-turkish-general (original) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Whisper large v3 (OpenAI) | 1550 M | 30 s audio | no disponible (multilingue) | MIT | Hugging Face, OpenAI |
| Version 4-bit MLX | no disponible | no disponible | 5,2% | Apache 2.0 | Hugging Face |

No se dispone de datos de WER para el modelo original ni para Whisper large v3 en turco en la informacion proporcionada, por lo que la comparativa cuantitativa es limitada.

## Limitaciones y advertencias

- El modelo esta afinado exclusivamente para turco; su rendimiento en ingles es muy inferior (WER 41,8% en frases cortas), por lo que no debe usarse para otros idiomas.
- La cuantizacion a 8 bits introduce una degradacion minima en turco, pero puede afectar a la precision en condiciones de ruido (WER 32,3% en salas ruidosas simuladas).
- Riesgo de alucinacion en transcripciones de audio ambiguo o con mucho ruido, comun en modelos Whisper.
- No se han evaluado sesgos especificos; al estar entrenado con Common Voice, puede heredar sesgos de ese corpus.
- Licencia Apache 2.0 permite uso comercial, pero se debe mantener la atribucion y las condiciones de la licencia original.
- Requiere hardware Apple Silicon para su uso optimizado; no es compatible con GPUs NVIDIA sin conversion adicional.
- La model card advierte que las diferencias de aproximadamente un punto en WER con 100 clips pueden ser casualidad, por lo que la comparacion entre 4 y 8 bits no es concluyente.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/whisper-large-v3-turkish-general-mlx-8bit
- Version 4-bit: https://huggingface.co/cagataydev/whisper-large-v3-turkish-general-mlx-4bit
- Modelo base: https://huggingface.co/turkmedstt/whisper-large-v3-turkish-general
- Repositorio mlx-audio: no disponible en la informacion proporcionada
- Paper de Whisper: no disponible en la informacion proporcionada
