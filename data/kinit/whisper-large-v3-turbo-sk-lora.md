# kinit/whisper-large-v3-turbo-sk-lora

## Resumen

El modelo `kinit/whisper-large-v3-turbo-sk-lora` es un adaptador LoRA para el modelo base `openai/whisper-large-v3-turbo`, desarrollado por el equipo de KInIT (Kempelen Institute of Intelligent Technologies, Eslovaquia). Su proposito es mejorar el reconocimiento automatico del habla (ASR) en eslovaco manteniendo, al mismo tiempo, un rendimiento casi identico al del modelo original en el resto de idiomas que Whisper soporta. Resuelve el problema clasico del ajuste fino completo: especializar el modelo en un idioma sin degradar el resto del repertorio multilingue.

El adaptador se entrena con LoRA de rango 128 sobre las capas de atencion (q, k, v, out) y feed-forward (fc1, fc2) del encoder y del decoder de Whisper. El modelo base tiene aproximadamente 809 millones de parametros y una arquitectura encoder-decoder transformer con 4 capas de decoder (variante "turbo" de Whisper large-v3). El repositorio pesa 0,4 GB, lo que corresponde unicamente a los pesos del adaptador en formato safetensors.

Es relevante porque ofrece una alternativa ligera (frente al fine-tune completo `kinit/whisper-large-v3-turbo-sk`) para despliegues que necesitan eslovaco junto con otros idiomas en un unico modelo. Segun la model card, el adaptador reduce el WER en eslovaco un 60 % en Common Voice 24 y un 64 % en el conjunto interno de KInIT, mientras que los 31 idiomas FLEURS restantes se mantienen dentro de 5 puntos de WER del modelo base. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder (transformer), variante large-v3-turbo con 4 capas de decoder; adaptador LoRA de rango 128 sobre q, k, v, out, fc1 y fc2 |
| Parametros totales | ~809M (modelo base) + adaptador LoRA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | Eslovaco (objetivo); conserva los idiomas del modelo base Whisper large-v3-turbo (99 idiomas), con degradacion controlada en los 31 idiomas FLEURS no vistos en entrenamiento |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base se carga por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `openai/whisper-large-v3-turbo`, un transformer encoder-decoder con 4 capas de decoder (frente a las 32 de large-v3) y aproximadamente 809 millones de parametros. El ajuste se realiza mediante LoRA de rango 128 sobre las proyecciones de atencion (q, k, v, out) y las capas feed-forward (fc1, fc2) tanto del encoder como del decoder. No se modifican los pesos del modelo base, de ahi que el repositorio ocupe solo 0,4 GB.

El entrenamiento usa un corpus interno de habla eslovaca curado en KInIT, que combina SloPalSpeech, grabaciones de sesiones de consejos municipales, literatura leida, Mozilla Common Voice 24.0, el corpus TEDxSK/JumpSK, FLEURS (solo eslovaco) y grabaciones internas. Las muestras se filtraron por calidad mediante un umbral de CER validado con varios modelos ASR, y las grabaciones con datos personales se anonimizaron. Para conservar el multilingue, se mezclaron datos de "replay" con transcripciones humanas en seis idiomas (checo, ingles, polaco, ucraniano, hungaro y aleman). El 75 % de los lotes se aumento en tiempo real con ruido sintetico de fondo para mejorar la robustez en condiciones reales de grabacion. No se menciona uso de RLHF ni DPO.

## Capacidades

- Reconocimiento automatico del habla en eslovaco con WER de 11,73 % en Common Voice 24 y 6,62 % en el conjunto interno de KInIT.
- Transcripcion multilingue: mantiene el soporte del modelo base para el resto de idiomas, con degradacion acotada (dentro de 2 puntos de WER en checo, ingles, polaco, ucraniano, hungaro y aleman; dentro de 5 puntos en promedio en los otros 31 idiomas FLEURS).
- Robustez ante ruido de fondo gracias al aumento del 75 % de los lotes con ruido sintetico.
- Capacidad de manejar audio de dominio diverso: habla espontanea, lectura, sesiones municipales, conferencias TEDx.
- Compatible con el ecosistema PEFT/Hugging Face Transformers para carga y fusion del adaptador.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni audio mas alla de ASR.

## Casos de uso

- Transcripcion de reuniones y actas municipales en eslovaco: el adaptador esta entrenado con grabaciones de sesiones de consejos municipales y ofrece un WER interno del 6,62 %, adecuado para generar borradores de actas que luego revisa un humano.
- Subtitulado de contenido audiovisual eslovaco: con WER del 11,73 % en Common Voice 24, es util para generar subtitulos automaticos en plataformas de video, con revision posterior.
- Despliegue multilingue unico en Europa central: al conservar checo, polaco, ucraniano, hungaro y aleman cerca del modelo base, permite un solo endpoint ASR para varios paises sin sacrificar eslovaco.
- Atencion al cliente por voz en eslovaco: la robustez ante ruido (75 % de lotes aumentados) lo hace apto para transcribir llamadas en entornos reales antes de pasarlas a un sistema de comprension.
- Investigacion en ASR eslavo: sirve como punto de partida (adaptador LoRA ligero de 0,4 GB) para experimentos de ajuste fino sobre Whisper sin necesidad de reentrenar el modelo completo.
- Archivado y busqueda de fondos audiovisuales: transcripcion de archivos de lecture y TEDx para indexacion y busqueda por texto en bibliotecas digitales eslovacas.
- Sistemas de accesibilidad: transcripcion en vivo (con chunking adecuado) para personas con discapacidad auditiva en eventos en eslovaco.

## Benchmarks y rendimiento

WER y CER en eslovaco (menor es mejor):

| Modelo | CV24 WER | CV24 CER | Interno WER | Interno CER |
|---|---:|---:|---:|---:|
| `kinit/whisper-large-v3-turbo-sk-lora` | 11,73 % | 3,24 % | 6,62 % | 3,04 % |
| `kinit/whisper-large-v3-turbo-sk` (fine-tune completo) | 9,21 % | 2,37 % | 5,46 % | 2,66 % |
| `openai/whisper-large-v3-turbo` (base) | 29,23 % | 9,41 % | 18,35 % | 9,11 % |

WER en FLEURS test por idioma (idioma indicado al modelo):

| Idioma | Base | LoRA | Fine-tune completo |
|---|---:|---:|---:|
| Checo | 11,9 % | 12,1 % | 12,2 % |
| Ingles | 5,3 % | 5,8 % | 6,4 % |
| Polaco | 6,4 % | 8,1 % | 9,2 % |
| Ucraniano | 7,6 % | 9,1 % | 10,2 % |
| Hungaro | 16,8 % | 17,1 % | 16,9 % |
| Aleman | 5,0 % | 6,0 % | 6,5 % |

WER medio por grupo de idiomas:

| Grupo | Base | LoRA | Fine-tune completo |
|---|---:|---:|---:|
| Los seis idiomas anteriores | 8,8 % | 9,7 % | 10,2 % |
| Otros 31 idiomas FLEURS | 17,5 % | 22,4 % | 79,5 % |
| Media macro (50/50) | 13,2 % | 16,0 % | 44,9 % |
| Cercanos al eslovaco (9 eslavos) | 12,3 % | 19,2 % | 46,9 % |
| Medios (16 indoeuropeos) | 14,6 % | 18,8 % | 58,7 % |
| Distantes (12 no indoeuropeos) | 21,1 % | 23,0 % | 97,1 % |
| Europeos (27) | 14,8 % | 18,8 % | 50,2 % |
| No europeos (10) | 19,8 % | 24,4 % | 117,2 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA es minimo (0,4 GB), pero requiere cargar el modelo base Whisper large-v3-turbo (~809M parametros). En fp16 el modelo base ocupa aproximadamente 1,6 GB; en fp32, unos 3,2 GB. Con cuantizacion int8 se reduce a menos de 1 GB, aunque no se documentan cuantizaciones especificas en la informacion disponible.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; A100, H100 o RTX 4090 para mayor throughput en produccion.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060, RTX 4090 y similares con 4 GB o mas.
- Opciones de despliegue: Hugging Face Transformers con PEFT (carga del adaptador), vLLM (con soporte de adaptadores), TGI, o fusion del adaptador en el modelo base para usar con llama.cpp/Ollama (requiere conversion a GGUF, no documentada en la informacion disponible).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER eslovaco (CV24) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kinit/whisper-large-v3-turbo-sk-lora` | ~809M + LoRA | ventana de 30 s | 11,73 % | MIT | Hugging Face |
| `kinit/whisper-large-v3-turbo-sk` | ~809M | ventana de 30 s | 9,21 % | no disponible | Hugging Face |
| `openai/whisper-large-v3-turbo` | ~809M | ventana de 30 s | 29,23 % | MIT | Hugging Face |

El fine-tune completo es mas preciso en eslovaco (9,21 % frente a 11,73 %) pero degrada gravemente los 31 idiomas FLEURS no vistos (79,5 % de WER medio frente a 22,4 % del LoRA). El adaptador LoRA es la opcion preferible cuando se necesita un unico despliegue multilingue; el fine-tune completo, cuando solo importan el eslovaco y los seis idiomas de replay. El modelo base es claramente inferior en eslovaco. No se dispone de comparacion con otros adaptadores ASR eslovacos en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador es menos preciso en eslovaco que el fine-tune completo (11,73 % frente a 9,21 % de WER en CV24); si solo se necesita eslovaco, conviene usar el fine-tune completo.
- Degradacion en los 31 idiomas FLEURS no vistos: el WER medio sube de 17,5 % a 22,4 %, con especial impacto en idiomas eslavos cercanos (19,2 % frente a 12,3 %).
- No apto para streaming en tiempo real sin un chunking adecuado, segun la propia model card.
- No apto para transcripcion en entornos criticos de seguridad sin revision humana.
- Riesgo de alucinacion inherente a los modelos Whisper en segmentos con silencio o ruido extremo; no se documenta mitigacion especifica.
- Sesgos: el corpus de entrenamiento es interno de KInIT y esta sesgado hacia dominios concretos (consejos municipales, lectura, TEDx); el rendimiento puede variar en otros dominios o acentos.
- El conjunto de evaluacion interno no es publico, lo que limita la reproducibilidad de los resultados.
- Licencia MIT: permite uso comercial, pero el modelo base Whisper large-v3-turbo tiene su propia licencia MIT, que debe respetarse por separado.
- No se documentan cuantizaciones oficiales ni conversiones a GGUF; el despliegue en llama.cpp/Ollama requeriria trabajo adicional no cubierto por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kinit/whisper-large-v3-turbo-sk-lora
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Fine-tune completo eslovaco: https://huggingface.co/kinit/whisper-large-v3-turbo-sk
- Coleccion ASR de KInIT: https://huggingface.co/collections/kinit/automatic-speech-recognition
- Organizacion KInIT en Hugging Face: https://huggingface.co/kinit
- Web de KInIT: https://kinit.sk/
- Dataset SloPalSpeech: https://huggingface.co/datasets/NaiveNeuron/SloPalSpeech
- Mozilla Common Voice 24.0: https://github.com/common-voice/cv-dataset/blob/main/datasets/scripted-speech/CHANGELOG.md#corpus-240
- Corpus TEDxSK y JumpSK: https://nlp.kemt.fei.tuke.sk/speech/tedx
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset ParCzech4Speech: https://huggingface.co/datasets/ufal/parczech4speech-segmented
