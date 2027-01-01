# ggufvault/Voxtral-Mini-4B-Realtime-2602-i1-GGUF

## Resumen

Voxtral-Mini-4B-Realtime-2602 es un modelo de Mistral AI, distribuido en formato GGUF por el repositorio comunitario ggufvault, orientado a generación de texto y reconocimiento automático del habla en tiempo real. Su arquitectura se identifica como `VoxtralRealtimeForConditionalGeneration` (tipo `voxtral_realtime`), con 4,43 mil millones de parámetros según la model card y 3.434.118.144 parámetros en los pesos completos registrados en los metadatos del Hub. Deriva de la línea Ministral-3-3B-Base-2512.

La aportación principal de este repositorio no es el modelo original, sino la cuantización IQ4_XS con calibración iMatrix mediante llama.cpp, pensada para ejecutar el modelo en local con Ollama, llama.cpp, LM Studio, Jan o Open WebUI. El archivo principal ocupa 2,07 GB y requiere aproximadamente 2,7 GB de RAM o VRAM, lo que lo sitúa al alcance de GPU de consumo y equipos con poca memoria.

Es relevante por combinar licencia Apache 2.0, soporte multilingüe en ocho idiomas y una huella de memoria reducida, lo que facilita prototipos de transcripción y conversación en tiempo real sin depender de servicios en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `VoxtralRealtimeForConditionalGeneration` (`voxtral_realtime`) |
| Parámetros totales | 4,43B (3.434.118.144 según metadatos del Hub) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los ejemplos de uso emplean `-c 8192` en llama.cpp) |
| Tipos de cuantización | IQ4_XS (iMatrix, ~4,25 bpw); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en repositorio separado |
| Idiomas soportados | en, fr, es, de, ru, zh, ja, it |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `voxtral_realtime`, orientada a tareas de reconocimiento automático del habla y generación condicional, según las etiquetas del repositorio (`automatic-speech-recognition`, `text-generation`). Los metadatos del Hub indican 3.434.118.144 parámetros en los pesos completos, aunque la model card declara 4,43B; no se detalla en la información disponible la razón de esa diferencia. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

La cuantización se realizó con llama.cpp mediante quants no lineales compactos IQ, con protección de tensores de salida y embeddings en Q8_0. El corpus de calibración es `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con mezcla estratificada de chat multiturno, llamadas a funciones, razonamiento matemático y código.

## Capacidades

- Generación de texto conversacional y reconocimiento automático del habla (etiquetas `text-generation` y `automatic-speech-recognition`).
- Soporte multilingüe en inglés, francés, español, alemán, ruso, chino, japonés e italiano.
- Compatibilidad con motores de inferencia que consumen GGUF: llama.cpp, Ollama, LM Studio, Jan y KoboldCpp.
- Compatibilidad con `mistral-common` y con el formato de prompt Mistral (`[SYSTEM_PROMPT]...[/SYSTEM_PROMPT][INST]...[/INST]`, tokens de parada `[/INST]` y `</s>`).
- La model card menciona que el corpus de calibración incluye llamadas a herramientas y razonamiento tipo cadena de pensamiento, pero no se documentan explícitamente funcionalidades de tool calling, agentes o modo de razonamiento avanzado del modelo base.
- No se documentan capacidades de visión ni de audio más allá del reconocimiento del habla indicado en las etiquetas.

## Casos de uso

- Transcripción de voz en tiempo real: el modelo está etiquetado como `voxtral_realtime` y `automatic-speech-recognition`, por lo que puede usarse en pipelines de captura de audio convertida a texto, con la cuantización IQ4_XS en 2,07 GB de disco y ~2,7 GB de memoria.
- Asistente conversacional local en escritorio: con Ollama (`ollama run hf.co/ggufvault/Voxtral-Mini-4B-Realtime-2602-i1-GGUF:IQ4_XS`) puede integrarse en aplicaciones de escritorio o extensiones de navegador sin conexión a servicios externos.
- Atención al cliente multilingüe: soporta ocho idiomas, lo que permite atender consultas en español, inglés, francés, alemán, italiano, ruso, chino y japonés con un único modelo y despliegue local.
- Prototipado de pipelines ASR con llama.cpp: `llama-server` expone una API compatible con OpenAI en el puerto 8080, útil para probar integraciones de transcripción antes de pasar a infraestructura mayor.
- Aplicaciones de borde o con requisitos de privacidad: al caber en ~2,7 GB de VRAM, pueda desplegarse en mini-PC, portátiles con GPU de gama media o en máquinas sin GPU mediante offload híbrido y sistema RAM.
- Interfaces de voz para automatizaciones internas: combinando la salida de texto del modelo con sistemas de comandos, puede cerrar un bucle voz-a-texto en herramientas de productividad o scripting.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una referencia a figuras del modelo base (`mistralai/Voxtral-Mini-4B-Realtime-2602`) pero no muestra tablas con valores numéricos.

## Requisitos de hardware

- VRAM/RAM mínima con IQ4_XS: ~2,7 GB según la tabla de archivos del repositorio.
- Tamaño del archivo principal IQ4_XS: 2,07 GB (~4,25 bpw).
- GPU recomendadas: no se indican modelos concretos en la información disponible; por el tamaño, cabe en GPU de consumo con 4 GB de VRAM o más (por ejemplo, RTX 3050, RTX 3060, RTX 4060, RTX 4090) usando offload completo con `-ngl 99`.
- Cabe en GPU de consumo con 4–8 GB de VRAM al usar IQ4_XS; para quants K superiores (Q6_K, Q8_0) disponibles en otro repositorio sería necesario más margen.
- Opciones de despliegue documentadas: llama.cpp (`llama serve`, `llama-cli`, `llama-server`), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI. También se menciona compatibilidad con vLLM hasta donde el GGUF lo permita.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | formato |
|---|---|---|---|---|---|
| ggufvault/Voxtral-Mini-4B-Realtime-2602-i1-GGUF | 4,43B (metadatos: 3.434M) | no disponible | 8 (en, fr, es, de, ru, zh, ja, it) | Apache 2.0 | GGUF IQ4_XS |
| mistralai/Voxtral-Mini-4B-Realtime-2602 | 4,43B (metadatos: 3.434M) | no disponible | 8 | Apache 2.0 | safetensors (base sin cuantizar) |
| ggufvault/Voxtral-Mini-4B-Realtime-2602-GGUF | 4,43B | no disponible | 8 | Apache 2.0 | GGUF K-quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |

No se han identificado en la información proporcionada otros modelos comparables de la misma categoría con los que contrastar numéricamente.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks en la información disponible, por lo que el impacto de la cuantización IQ4_XS sobre la precisión del modelo base no está cuantificado.
- La model card indica 4,43B de parámetros mientras que los metadatos del Hub registran 3.434.118.144; la causa de la discrepancia no se explica.
- La longitud de contexto máxima no está especificada; los ejemplos usan `-c 8192` en llama.cpp sin indicar si es el límite del modelo.
- Riesgo de alucinación no evaluado en la información disponible.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- En el repositorio solo hay publicado el quant IQ4_XS en la información disponible; el resto de quants parece residir en el repositorio hermano `Voxtral-Mini-4B-Realtime-2602-GGUF`.
- Al ser una cuantización de un modelo de terceros, la calidad depende del procedimiento de calibración de ggufvault; conviene validar la salida frente al modelo original antes de llevarlo a producción.
- No se detalla el estado de publicación ni si la etiqueta `text-generation` es la tarea principal real del modelo, ya que también figura `automatic-speech-recognition`.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Voxtral-Mini-4B-Realtime-2602-i1-GGUF
- Archivo IQ4_XS: https://huggingface.co/ggufvault/Voxtral-Mini-4B-Realtime-2602-i1-GGUF/blob/main/Voxtral-Mini-4B-Realtime-2602.i1-IQ4_XS.gguf
- Modelo base: https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602
- Línea base upstream (Ministral-3-3B-Base-2512): https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Repositorio de quants K: https://huggingface.co/ggufvault/Voxtral-Mini-4B-Realtime-2602-GGUF
- Perfil de ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
