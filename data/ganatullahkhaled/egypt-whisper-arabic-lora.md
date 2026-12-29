# GanatullahKhaled/egypt-whisper-arabic-lora

## Resumen

Egypt Whisper Arabic LoRA es un adaptador LoRA entrenado sobre el modelo base `openai/whisper-small` para reconocimiento automático del habla (ASR) en arabe, desarrollado por la usuaria de Hugging Face GanatullahKhaled. Su proposito concreto es transcribir preguntas habladas en arabe sobre patrimonio del antiguo Egipto dentro del proyecto Egypt RAG Chatbot, un pipeline de generacion aumentada por recuperacion documentado en GitHub.

El adaptador se distribuye como repo PEFT con pesos en safetensors (el repo ocupa 0.0 GB, coherente con un adaptador de rango bajo) y requiere cargar `openai/whisper-small` como base y acoplar el adaptador mediante PEFT. La configuracion LoRA usa r=32, lora_alpha=64, lora_dropout=0.05 y modulos objetivo q_proj, k_proj, v_proj y out_proj, con dependencia de `peft>=0.19.1`.

Es relevante como ejemplo de adaptacion de bajo coste de un modelo ASR multilingue a un dominio vertical muy especifico (preguntas sobre patrimonio egipcio) con datos sinteticos generados por TTS. La mejora reportada sobre el base es notable en ese dominio cerrado: WER normalizado de 11.33% frente a 27.53% del whisper-small sin ajustar, sobre un conjunto de evaluacion de 150 frases sinteticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer encoder-decoder Whisper (base: openai/whisper-small) |
| Parametros totales | No disponible (adaptador de rango bajo; tamano de repo 0.0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (ventana de audio de whisper-small, no detallada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (`ar`) |
| Licencia | other (se aplican los terminos del modelo base Whisper) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA acoplado a `openai/whisper-small`, un transformer encoder-decoder de reconocimiento de voz de OpenAI. El adaptador modifica las proyecciones de atencion `q_proj`, `k_proj`, `v_proj` y `out_proj` con rango r=32, alpha=64 y dropout 0.05. La decodificacion fuerza el idioma arabe.

El entrenamiento se realizo sobre 2.829 frases en arabe generadas sobre patrimonio del antiguo Egipto, convertidas a voz con Google TTS a 16 kHz mono, y aumentadas con cambios de velocidad y ruido de fondo hasta 7.872 muestras. La particion se hizo a nivel de frase: 5.508 de entrenamiento, 1.180 de validacion y 296 de test (originales, sin aumento). No se mencionan en la informacion disponible etapas de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Transcripcion de voz a texto en arabe (`automatic-speech-recognition`) forzando decodificacion en arabe.
- Reconocimiento de preguntas habladas sobre patrimonio del antiguo Egipto, orientado al flujo de entrada de voz de un chatbot RAG.
- Integracion con PEFT para cargar el adaptador sobre `openai/whisper-small`.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio generativo ni modo de pensamiento en la informacion disponible.
- Soporte multilingue limitado al arabe segun la etiqueta de idioma de la model card.

## Casos de uso

- Entrada de voz para un chatbot RAG sobre patrimonio egipcio: el adaptador transcribe preguntas habladas en arabe y el pipeline RAG las responde usando la base documental. Es el caso de uso para el que fue entrenado y el que la model card declara verificado.
- Asistentes turisticos en arabe: transcripcion de consultas de visitantes sobre monumentos y periodos historicos, integrada como capa ASR previa a un motor de recuperacion.
- Demo de bajo coste de adaptacion de ASR a un dominio cerrado: sirve como referencia metodologica para afinar whisper-small con LoRA sobre datos sinteticos generados con TTS.
- Prototipado de interfaces voice-first en arabe: entrada de voz en aplicaciones web o moviles de caracter educativo o cultural, siempre que el dominio se acerque al de entrenamiento.
- Evaluacion comparativa de adaptadores LoRA frente al modelo base: util para medir el impacto del ajuste fino en WER/CER sobre conjuntos sinteticos respecto a whisper-small.
- Investigacion sobre sesgo de dominio con datos TTS: permite analizar hasta que punto un adaptador entrenado con voz sintetica transfiere a habla real, dado que esa transferencia es una limitacion declarada.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 150 frases de test con voz sintetica (gTTS), cuyas plantillas comparten estructura con los datos de entrenamiento:

| Modelo | Evaluacion | WER | CER | Coincidencias exactas |
|---|---|---|---|---|
| whisper-small | raw | 31.66% | 7.77% | 4/150 |
| whisper-small | normalizada | 27.53% | 6.48% | 12/150 |
| Fine-tuned (LoRA) | raw | 12.08% | 4.04% | 77/150 |
| Fine-tuned (LoRA) | normalizada | 11.33% | 3.75% | 79/150 |

La evaluacion normalizada ignora diacriticos, puntuacion y variantes de alef/hamza sobre alef.

Sobre un conjunto independiente de 296 frases sinteticas originales, el modelo ajustado obtuvo WER 11.09%, CER 3.11% y 157/296 coincidencias exactas. La mayoria de errores restantes son nombres propios historicos. No hay otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por tamano del base (whisper-small) y del adaptador LoRA cabe previsiblemente en GPU consumer, aunque no se detalla.
- GPU recomendadas: no especificadas por el autor.
- Cabe en consumer GPU: no confirmado en la informacion disponible; el modelo base whisper-small y un adaptador de rango 32 son ligeros en comparacion con modelos de miles de millones de parametros.
- Opciones de despliegue: carga via PEFT sobre `openai/whisper-small` siguiendo `src/speech.py` del repositorio GitHub. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Egypt Whisper Arabic LoRA (este) | Adaptador LoRA sobre whisper-small (repo 0.0 GB) | No disponible | WER normalizado 11.33% (test sintetico, dominio egipcio) | other | Hugging Face, 36 descargas, 0 likes |
| openai/whisper-small (base) | No disponible en la informacion | No disponible | WER normalizado 27.53% en el mismo test | Terminos de Whisper | Hugging Face |
| Otros modelos ASR en arabe | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay comparativas externas documentadas en la informacion proporcionada. La unica comparacion disponible es frente al propio modelo base.

## Limitaciones y advertencias

- Evaluado exclusivamente sobre voz sintetica (gTTS); no hay evaluacion con hablantes reales.
- Ajustado para el contexto de preguntas y respuestas del chatbot; el rendimiento en otros dominios del habla arabe no esta verificado.
- Las plantillas de las frases de test comparten estructura con las de entrenamiento, lo que puede sobreestimar la calidad en uso abierto.
- Los errores residuales son mayoritariamente nombres propios historicos, lo que afecta a consultas sobre entidades concretas.
- La licencia es `other` y se aplican los terminos del modelo base Whisper; deben revisarse antes de uso comercial.
- No hay datos de cuantizacion, latencia ni requisitos de hardware documentados.
- Las etiquetas incluyen `ancient-egypt`, lo que refleja un dominio muy estrecho; el modelo puede degradar fuera de ese ambito.

## Enlaces

- Hugging Face: https://huggingface.co/GanatullahKhaled/egypt-whisper-arabic-lora
- Repositorio GitHub del chatbot RAG: https://github.com/ganatullahkhaled/egypt-rag-chatbot
- Modelo base: https://huggingface.co/openai/whisper-small
