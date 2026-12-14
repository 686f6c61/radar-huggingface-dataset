# ggufvault/gemma-4-E2B-i1-GGUF

## Resumen

gemma-4-E2B es un modelo multimodal de la familia Gemma 4 desarrollado por Google, publicado bajo licencia Apache 2.0. La variante aquí descrita es una cuantización GGUF del repositorio `ggufvault/gemma-4-E2B-i1-GGUF`, que ofrece pesos comprimidos con la técnica iMatrix (cuantización no lineal de importancia) para su ejecución local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo base apunta a un uso eficiente en hardware de consumo, con 5.120 millones de parámetros según la model card (4.647 millones según los metadatos del Hub) y arquitectura `Gemma4ForConditionalGeneration`.

La relevancia de esta ficha radica en que permite desplegar un modelo multimodal (etiquetas `image-text-to-text` y `any-to-any`) en equipos con tan solo ~4,6-4,9 GB de VRAM/RAM, algo impensable en modelos multimodales de mayor tamaño. Las cuantizaciones incluidas (IQ4_NL, IQ4_XS e IQ3_M) priorizan la retención de calidad en tensores críticos mediante protección de embeddings y salidas en Q8_0.

No se dispone de información sobre la longitud de contexto nativa, los idiomas soportados ni los datos de entrenamiento en la documentación proporcionada; estos aspectos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 5.120 millones (model card) / 4.647.450.147 (metadatos Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ejemplos de uso con `-c 8192`) |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M (~3,66 bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E2B` emplea la arquitectura `Gemma4ForConditionalGeneration`, orientada a generación condicional multimodal (etiquetas `image-text-to-text` y `any-to-any`). La variante cuantizada conserva esta arquitectura y aplica cuantización GGUF con llama.cpp, usando un perfil de protección de tensores (`sota_protect`, corpus de referencia `bartowski_v6`) que mantiene en Q8_0 los tensores de salida y de embeddings para preservar la calidad.

El proceso de cuantización iMatrix (i1-GGUF) emplea calibración por importancia: los tensores se ponderan según su relevancia para la perplejidad, lo que permite que IQ3_M (~3,66 bpw) supere a Q3_K_M y que IQ4_NL (~4,50 bpw) supere a Q4_K_S con tamaños similares. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto condicionada por prompt en formato Gemma (`<start_of_turn>` / `<end_of_turn>`).
- Procesamiento multimodal de imagen y texto (etiquetas `image-text-to-text`, `any-to-any`).
- Soporte de tool calling nativo mediante `--jinja` en llama-server, según la model card.
- Compatibilidad con endpoints OpenAI (`/v1`) a través de llama-server.
- Ejecución en Ollama, llama.cpp, LM Studio, Jan, KoboldCpp y Open WebUI.
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Asistente local en portátil: con IQ4_XS (3,98 GB) el modelo cabe en GPUs de consumo con 6-8 GB de VRAM, permitiendo un asistente conversacional sin conexión con contexto de 8.192 tokens configurable.
- Procesamiento de imágenes en el borde: al ser multimodal y ocupar menos de 5 GB, puede desplegarse en estaciones de trabajo modestas para describir imágenes, extraer texto de capturas o responder preguntas sobre diagramas.
- Integración en pipelines de CI/CD: mediante `llama-server` con endpoint compatible con OpenAI, se puede invocar el modelo desde scripts para generar documentación, resúmenes de commits o revisión de código sin depender de APIs externas.
- Agentes con tool calling: la opción `--jinja` habilita el formato nativo de herramientas, permitiendo construir agentes que consulten APIs o bases de datos locales.
- Prototipado rápido con Ollama: el comando `ollama run hf.co/ggufvault/gemma-4-E2B-i1-GGUF:IQ4_XS` permite tener el modelo operativo en minutos para pruebas de concepto.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse íntegramente en local y con licencia Apache 2.0, es apto para procesar datos sensibles sin salir del perímetro de la organización.
- Servicio multi-modelo con llama-swap: la configuración YAML incluida permite alternar entre modelos cuantizados según la carga, útil en estaciones de trabajo compartidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM mínima estimada: ~4,6 GB para IQ3_M (3,80 GB), ~4,9 GB para IQ4_XS (3,98 GB) e IQ4_NL (4,03 GB), incluyendo margen para caché KV.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4070, A100, H100); el modelo cabe holgadamente en GPUs de consumo.
- Despliegue híbrido: si la VRAM es insuficiente, se puede repartir carga entre GPU y RAM del sistema con offload parcial (`-ngl` ajustado).
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gemma-4-E2B (i1-GGUF) | 5,12 B | no disponible | Apache 2.0 | GGUF en HF |
| gemma-4-E2B-GGUF (K-Quants) | 5,12 B | no disponible | Apache 2.0 | GGUF en HF (repo separado del mismo autor) |
| Modelos comparables de 3-7 B | no disponible | no disponible | no disponible | no disponible |

La única alternativa documentada en la información disponible es el repositorio `ggufvault/gemma-4-E2B-GGUF`, que ofrece cuantizaciones K-Quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) del mismo modelo base. No se dispone de datos de benchmarks para comparar rendimiento entre ambas variantes.

## Limitaciones y advertencias

- Los metadatos del Hub indican 4.647.450.147 parámetros, mientras que la model card afirma 5,12 B; existe una discrepancia no resuelta.
- No se dispone de información sobre sesgos, idiomas soportados ni evaluación de alucinación del modelo base.
- La longitud de contexto nativa no está documentada; los ejemplos usan 8.192 tokens, pero no se confirma que sea el máximo.
- Las cuantizaciones de 3 y 4 bits pueden degradar la calidad en tareas de razonamiento complejo o matemáticas; IQ3_M es la opción más agresiva y debería validarse antes de usarla en producción.
- El soporte multimodal en llama.cpp puede requerir versiones recientes y configuración adicional (proyector de visión); no se detalla en la model card.
- Aunque la licencia es Apache 2.0, conviene verificar los términos del modelo base `google/gemma-4-E2B` para uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del rendimiento real de estas cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-E2B-i1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Cuantizaciones K-Quants del mismo autor: https://huggingface.co/ggufvault/gemma-4-E2B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
