# ggufvault/LFM3-Omni-2B-i1-GGUF

## Resumen
LFM3-Omni-2B-i1-GGUF es una colección de cuantizaciones GGUF del modelo multimodal LiquidAI/LFM3-Omni-2B, publicada por el usuario ggufvault. El modelo base pertenece a la familia LFM3 Omni de Liquid AI y está diseñado para procesar y generar texto, visión y audio, incluyendo speech-to-speech, con un enfoque orientado a dispositivos edge. La cuantización se realiza con llama.cpp e incorpora perfiles IQ4_NL, IQ4_XS e IQ3_M generados mediante imatrix y una mezcla de calibración multi-dominio (chat, tool calling, code y chain-of-thought).

El paquete pesa aproximadamente 3,1 GB, cuenta con unos 1.728 millones de parámetros en los metadatos del Hub y se distribuye en formato GGUF listo para ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. Su relevancia actual radica en que ofrece un modelo omni (texto, visión y audio) en un tamaño de 2 B ejecutable localmente, con cuantizaciones compactas que reducen el coste de memoria frente a los pesos completos, y con plantilla ChatML compatible con razonamiento y tool calling.

La ficha describe la tarjeta de la cuantización; múltiples datos del modelo base (contexto, licencia detallada, benchmarks) no aparecen en la información disponible y se indican como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Lfm3OmniForConditionalGeneration (`lfm3_omni`), multimodal texto/visión/audio |
| Parámetros totales | 1.728.801.600 según metadatos del Hub (la tarjeta indica 2,17 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ4_NL, IQ4_XS, IQ3_M (protección de tensores output/embedding en Q8_0); K-Quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en repo separado |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp); repo de 3,1 GB |

## Arquitectura y entrenamiento
El modelo base sigue la arquitectura `Lfm3OmniForConditionalGeneration`, identificada como `lfm3_omni`, que integra modalidades de texto, imagen y audio (con marcadores de visión y audio en la plantilla de chat, además de `audio_out` para salida de audio). La tarjeta no detalla si se trata de un transformer puro, híbrido o MoE, ni la composición exacta del entrenamiento del modelo base; esos datos no están disponibles en la información proporcionada.

La cuantización se ha generado con llama.cpp usando imatrix y el corpus de calibración `bartowski_v6` (GGUFVault v6 Hybrid: chat, tool, code y CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se emplearon `--chunks 40` y `--chunk 512`, aproximadamente 20.480 tokens de calibración, con perfil `sota_protect` y referencia `bartowski_v6`. La plantilla de chat es ChatML (Qwen / thinking-ready), con soporte de `--jinja`, etiquetas think y tokens de parada `<|im_end|>` e `<|im_start|>`.

## Capacidades
- Generación de texto conversacional multi-turno con plantilla ChatML.
- Procesamiento multimodal de imagen y vídeo mediante marcadores `<|vision_start|>...<|vision_end|>`.
- Procesamiento de audio y speech-to-speech, con entrada de audio y salida mediante `<|audio_out|>`.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con argumentos JSON.
- Modo de razonamiento opcional controlado por `enable_thinking` y `preserve_thinking`, con etiquetas think.
- Capacidades multilingües en inglés, árabe, chino, francés, alemán, italiano, japonés y coreano.
- Orientado a despliegue edge por su tamaño de 2 B y cuantizaciones compactas.

## Casos de uso
- Asistente de voz local (speech-to-speech): el modelo acepta entrada de audio y puede emitir audio mediante `<|audio_out|>`, lo que permite construir asistentes conversacionales en dispositivos sin depender de la nube.
- Atención al cliente multimodal: con ChatML y tool calling, se integra en un backend que recibe texto, imágenes o audio del usuario y llama a APIs de consulta de pedidos o tickets.
- Descripción y análisis de imágenes en edge: los marcadores de visión permiten pasar imágenes a un agente local que genera descripciones o extrae información estructurada.
- Agentes con razonamiento paso a paso: el modo thinking (`enable_thinking`) y el formato de tool calls permiten cadenas multi-paso con llamadas a herramientas en entornos de automatización.
- Asistencia de programación en local: la calibración incluye código Python y CoT, y el modelo puede usarse en LM Studio u Open WebUI para autocompletado y explicación de código sin enviar datos a servicios externos.
- Traducción y atención multilingüe: con ocho idiomas soportados, es adecuado para clasificación, resumen o respuesta en inglés, árabe, chino, francés, alemán, italiano, japonés y coreano.
- Prototipado en portátiles y mini-PC: al ser GGUF cuantizado de ~3,1 GB, se puede ejecutar con Ollama o llama.cpp en equipos con poca VRAM para demos y pruebas de concepto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; por el tamaño del repo (3,1 GB) y las cuantizaciones IQ3_M/IQ4_XS/IQ4_NL, el modelo cabe holgadamente en GPUs consumer de 8 GB o más, y previsiblemente en configuraciones de 6 GB con IQ3_M.
- GPU recomendadas: no disponibles en la información; para inferencia local se esperan GPUs consumer (RTX 3060/4060 en adelante) y, para servidores, A100/H100 si se requiere concurrencia. No hay datos de throughput.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4090; no hay confirmación explícita en la tarjeta.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también es compatible con transformers vía la librería declarada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de rendimiento ni de especificaciones del modelo base suficientes para una comparativa cuantitativa fiable. Como referencias de la misma categoría (modelos omni pequeños), se pueden considerar Qwen2.5-Omni y modelos de audio/visión de 2-3 B, pero no hay tablas comparativas en la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-Omni-2B-i1-GGUF | 1,73 B (metadatos) / 2,17 B (tarjeta) | no disponible | other | GGUF en Hugging Face |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La licencia es `other`: es necesario revisar los términos del modelo base LiquidAI/LFM3-Omni-2B antes de uso comercial.
- La cuantización IQ3_M e IQ4_* introduce pérdida de precisión frente a los pesos originales; el impacto en tareas multimodales no está cuantificado.
- El modelo puede alucinar, especialmente en tareas de audio y visión; no hay benchmarks que acoten su fiabilidad.
- La longitud de contexto no está documentada, lo que limita planificar aplicaciones con conversaciones largas.
- Los idiomas soportados son ocho; no se garantiza calidad en otros.
- En la tarjeta aparecen metadatos contradictorios sobre el número de parámetros (1,73 B en el Hub frente a 2,17 B en la tarjeta); conviene verificar con los pesos reales.
- El tamaño de la cuantización IQ3_M puede degradar el soporte de tool calling y de razonamiento; se recomienda validar en producción.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/LFM3-Omni-2B-i1-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Cuantizaciones K-Quants estándar: https://huggingface.co/ggufvault/LFM3-Omni-2B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
