# Menghak14/whisper-small-khmer-fleurs

## Resumen

whisper-small-khmer-fleurs es un ajuste fino (fine-tuning) del modelo openai/whisper-small para reconocimiento automatico del habla (ASR) en jemer (khmer). Lo desarrolla el usuario Menghak14 y se entrena sobre la particion jemer (`km_kh`) del corpus Google FLEURS. El modelo resuelve el problema de la transcripcion de audio en jemer, un idioma con escritura sin espacios entre palabras y con relativamente pocos recursos ASR de calidad, lo que lo hace util para la comunidad de investigacion y para aplicaciones de transcripcion en camboyano.

Arquitectura transformer encoder-decoder propia de la familia Whisper, con 241,7 millones de parametros totales y pesos en formato safetensors. El ajuste parte de los pesos preentrenados de Whisper small y se especializa en una unica lengua, con lo que reduce drasticamente el error respecto al modelo base en modo zero-shot (de un CER del 167,49 % a un CER de corpus del 27,23 % en el conjunto de test).

Es relevante ahora porque demuestra que un ajuste fino acotado (1000 pasos, learning rate 1e-5) sobre un corpus publico como FLEURS puede convertir un modelo multilingue generico en un transductor razonable para un idioma de bajos recursos, con licencia Apache 2.0 y despliegue directo mediante transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper small procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | jemer (km) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de openai/whisper-small, un transformer encoder-decoder que convierte espectrogramas de mel en secuencias de tokens de texto. El ajuste se realiza sobre la particion `km_kh` de Google FLEURS, con audio a 16 kHz mono y texto normalizado en Unicode NFC. La configuracion de entrenamiento es: learning rate 1e-5 con schedule coseno, 100 pasos de warmup, batch efectivo de 16, 1000 pasos maximos y longitud maxima de generacion de 440 tokens.

No se documentan en la informacion disponible detalles sobre el numero total de tokens de audio vistos, la composicion exacta del dataset mas alla de FLEURS km_kh, ni si hubo etapas de RLHF o DPO (no aplica habitualmente en ASR). La innovacion principal es el propio ajuste especializado: se pasa de un CER zero-shot del 167,49 % en 50 clips de validacion a un CER de corpus del 27,23 % en test con beam search de 5. El desglose de errores en test muestra 71.033 caracteres correctos, 13.054 sustituciones (52,6 % de los errores), 7.078 borrados (28,5 %) y 4.694 inserciones (18,9 %).

## Capacidades

- Reconocimiento automatico del habla en jemer a partir de audio de 16 kHz.
- Transcripcion con beam search configurable (el autor usa `num_beams=5`).
- Generacion de texto con `max_new_tokens` ajustable (por defecto en el ejemplo, 440).
- Soporte de la pipeline `automatic-speech-recognition` de transformers.
- Capacidad multilingue limitada: solo se ha ajustado y evaluado para jemer.
- No se documentan capacidades de tool calling, agentes, vision, audio adicional ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion de reuniones y entrevistas en jemer: el modelo convierte audio de 16 kHz en texto Unicode NFC, adecuado para actas y subtitulado interno con revision humana dado su CER del 27,23 %.
- Subtitulado automatico de videos en camboyano: integrable en pipelines de postproduccion mediante la pipeline de transformers, con beam search para mejorar la calidad.
- Digitalizacion de archivos orales: transcripcion de grabaciones historicas o entrevistas de campo en jemer para su indexacion y busqueda.
- Asistencia a la accesibilidad: generacion de subtitulos para contenido audiovisual dirigido a personas sordas en Camboya.
- Preprocesado para NLP en jemer: convertir audio en corpus de texto para entrenar o evaluar otros modelos de lenguaje y traduccion en khmer.
- Investigacion en ASR de bajos recursos: servir como punto de partida o baseline reproducible para experimentos con FLEURS km_kh y para comparar estrategias de ajuste fino.
- Prototipos de asistentes de voz: transcripcion de comandos o consultas habladas en jemer antes de pasarlas a un modulo de comprension.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Modelo / etapa | Metrica | Valor |
|---|---|---|
| Pretrained zero-shot (50 clips de validacion) | CER | 167,49 % |
| Fine-tuned, test (beam search = 5) | CER de corpus | 27,23 % |
| Fine-tuned, test (beam search = 5) | CER mediano por frase | 25,51 % |
| Fine-tuned, test (beam search = 5) | WER | 102,22 % |

El CER es la metrica principal porque la escritura jemer no separa palabras con espacios. No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos alternativos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 241,7 millones de parametros, la inferencia en fp32 ronda los 1 GB de pesos y en fp16 aproximadamente 0,5 GB, mas overhead de activaciones.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en fp16; tarjetas consumer como RTX 3060, RTX 4060 o superiores son suficientes.
- Cabe en GPU consumer: si, en la mayoria de GPU modernas con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), y en principio formatos derivados como GGUF/llama.cpp u Ollama si se convierten los pesos (no documentado por el autor); vLLM y TGI no estan orientados a Whisper de forma estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | CER en jemer | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-khmer-fleurs | 241,7 M | ventanas de 30 s (Whisper) | 27,23 % (test FLEURS km_kh) | apache-2.0 | Hugging Face |
| openai/whisper-small (zero-shot) | 241,7 M | ventanas de 30 s | 167,49 % (50 clips validacion) | apache-2.0 | Hugging Face |
| openai/whisper-large-v3 | no disponible | ventanas de 30 s | no disponible | apache-2.0 | Hugging Face |

La comparacion directa con whisper-large-v3 u otros modelos ASR en jemer no esta disponible en la informacion proporcionada; los datos de whisper-small zero-shot proceden de la propia model card del autor.

## Limitaciones y advertencias

- El CER del 27,23 % y el WER del 102,22 % indican que la transcripcion aun requiere revision humana en produccion; el WER superior al 100 % refleja la dificultad de segmentar palabras en jemer.
- El modelo solo se ha ajustado y evaluado para jemer; su uso en otros idiomas no esta soportado.
- Riesgo de alucinacion y de sustituciones, borrados e inserciones de caracteres, especialmente en audio ruidoso o con acentos no representados en FLEURS.
- El ajuste es corto (1000 pasos) y sobre un unico corpus; puede no generalizar bien fuera del dominio de FLEURS.
- No se documentan sesgos especificos, pero al entrenar sobre FLEURS puede heredar los sesgos de ese corpus (hablantes, dominios y condiciones de grabacion).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del corpus FLEURS y de los pesos base de OpenAI Whisper.
- No se han publicado datos de cuantizacion, latencia ni throughput, por lo que el rendimiento en produccion debe medirse in situ.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Menghak14/whisper-small-khmer-fleurs
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset Google FLEURS: https://huggingface.co/datasets/google/fleurs
- Paper de Whisper (Radford et al.): https://arxiv.org/abs/2212.04356
- Repositorio transformers: https://github.com/huggingface/transformers
