# EmericLaberge/ornith-1.5-35b-a3b-w4a8

## Resumen

Ornith-1.5-35B-A3B en formato W4A8 es una conversión cuantizada del modelo multimodal `ornith-ai/Ornith-1.5-35B-A3B` (bfloat16, licencia MIT) a un contenedor de fichero único `.rad`, el formato propietario del motor de inferencia Radiance, escrito en C++ sobre HIP para GPUs AMD. El trabajo lo publica el usuario EmericLaberge y está pensado exclusivamente para ejecutarse en Radiance sobre hardware AMD (arquitecturas RDNA3 y RDNA4), no para llama.cpp, vLLM ni otros runners convencionales.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35 000 millones de parámetros totales y aproximadamente 3 000 millones activos por token, según la nomenclatura A3B. Incorpora una torre de visión de 27 bloques en bf16, lo que habilita entradas de imagen y vídeo en peticiones de chat, y una cabeza MTP (multi-token prediction) de borrador en 4 bits que activa decodificación especulativa por defecto. El contexto entrenado es de 262 144 tokens, aunque esta conversión solo valida 131 072.

La relevancia de esta ficha es doble: por un lado, documenta una receta de cuantización W4A8 poco habitual (expertos en 4 bits con rotación Hadamard de 128 puntos y escalas E4M3, tronco en int8 rotado) orientada a exprimir GPUs de consumo AMD como la RX 7900 XTX; por otro, sirve de referencia para quienes quieran replicar el pipeline de conversión con `rad-convert`. El repositorio ocupa 21,2 GB y, en el momento de la consulta, no registra descargas ni interacciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de visión y cabeza MTP; formato de despliegue Radiance (`.rad`) |
| Parámetros totales | 35 000 millones (aproximado, según nomenclatura del modelo base) |
| Parámetros activos | 3 000 millones (aproximado, según nomenclatura A3B) |
| Longitud de contexto | 262 144 entrenados; 131 072 validados en esta conversión |
| Tipos de cuantización | Expertos W4A8 (`w4nl64a8i8h`, 4,125 bits/peso, codebook de 16 entradas, escala E4M3 por 64 columnas, rotación Hadamard `fwht128`); tronco int8 rotado (`i8a8h`); embeddings bf16; `lm_head` int8; KV cache i8 |
| Idiomas soportados | Inglés (en), francés (fr) |
| Licencia | MIT |
| Formato de pesos | Contenedor `.rad` de fichero único (19,75 GiB, 21 205 135 360 bytes); no compatible con safetensors, GGUF ni otros formatos estándar |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos con enrutamiento disperso, en la que solo una fracción reducida de los 35 000 millones de parámetros se activa por token (aproximadamente 3 000 millones). A ello se suma una torre de visión de 27 bloques en bf16 que procesa imágenes y vídeo, y una cabeza MTP que actúa como modelo borrador para decodificación especulativa. Esta conversión mantiene la torre de visión y la cabeza MTP fusionadas en el contenedor `.rad`, de modo que ambas capacidades quedan disponibles en el motor Radiance.

La cuantización aplicada no es GPTQ: los expertos se obtienen por redondeo al más cercano (round-to-nearest) ponderado con la imatrix de bartowski para el mismo modelo, ajustada con `rule=search`. El tronco se cuantiza a int8 con rotación, lo que según el autor ofrece mayor calidad que el tronco de 4 bits de un GGUF de tamaño equivalente. El vocabulario es de 248 320 entradas y el proceso de conversión completo tarda 39 minutos en una máquina de 16 núcleos. No se publican detalles sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto largo (hasta 131 072 tokens validados en esta conversión).
- Procesamiento de imagen y vídeo en peticiones de chat gracias a la torre de visión de 27 bloques en bf16.
- Decodificación especulativa activada por defecto mediante la cabeza MTP en 4 bits.
- Soporte multilingüe limitado a inglés y francés.
- Servidor compatible con la API de OpenAI en la ruta `/v1` con el identificador de modelo `ornith`.
- No se documenta soporte explícito de tool calling, function calling ni modos de razonamiento extendido en la información disponible.

## Casos de uso

- Inferencia local en GPUs AMD de consumo: el contenedor de 19,75 GiB permite ejecutar un MoE de 35 000 millones en una única RX 7900 XTX (24 GB) con el motor Radiance, algo imposible con pesos bf16.
- Análisis de documentos con imágenes: la torre de visión integrada permite enviar capturas, gráficos o páginas escaneadas junto con preguntas de texto en una misma petición de chat.
- Procesamiento de vídeo en pipelines de inspección: la entrada de vídeo en chat habilita tareas de descripción y extracción de información sobre clips cortos, con la latencia de prefill medida (8 400–10 300 tok/s).
- Edición de ficheros y generación de código asistida: el autor reporta 191 tok/s en la categoría code y 235 tok/s en file_edit, lo que lo hace viable para asistentes de edición interactiva en IDE.
- Razonamiento con contexto largo: con 131 072 tokens validados y KV cache en i8, se pueden mantener conversaciones o análisis sobre repositorios o informes extensos sin reentrenamiento.
- Despliegue multi-GPU en entornos AMD: el autor menciona una variante TP2 (tensor parallelism de 2) en el INSTALL.md, útil para servir el modelo con mayor throughput en dos GPUs RDNA3/RDNA4.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la pérdida de calidad de W4A8 con rotación frente a GGUF Q4 en el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica explícitamente que no reclama ninguna cifra KL para los expertos cuantizados. Los únicos datos de rendimiento publicados son de velocidad de inferencia en una RX 7900 XTX (gfx1100, kernels genéricos, versión 2.4.1):

| Métrica | Valor medido |
|---|---|
| Decodificación (código) | 191 tok/s |
| Decodificación (razonamiento) | 217 tok/s |
| Decodificación (edición de ficheros) | 235 tok/s |
| Decodificación a 64k de profundidad | 147–169 tok/s |
| Prefill | 8 400–10 300 tok/s |
| TTFT (time to first token) | 38–157 ms |

## Requisitos de hardware

- VRAM estimada: el contenedor pesa 19,75 GiB, por lo que se necesita una GPU con al menos 24 GB para cargarlo completo con overhead del motor y KV cache en i8 a 128k.
- GPU recomendadas: RX 7900 XTX (gfx1100, RDNA3) es la plataforma medida; el autor etiqueta el modelo para RDNA3 y RDNA4 en general. No se documenta soporte para CDNA (MI200/MI300) en la información disponible.
- Cabe en GPU de consumo: sí, en RX 7900 XTX y previsiblemente en RX 9070 XT (RDNA4, 16 GB) solo con contexto reducido, aunque esto no está confirmado por el autor.
- Opciones de despliegue: exclusivamente el motor Radiance, distribuido como imagen Docker `stilldeadcode/radiance:latest`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; 180–235 tok/s de decodificación y TTFT de 38–157 ms en la configuración medida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B W4A8 (esta ficha) | 35B totales / 3B activos | 131 072 validados | `.rad` / Radiance (AMD) | MIT | Hugging Face, 0 descargas |
| Ornith-1.5-35B-A3B bf16 (base) | 35B totales / 3B activos | 262 144 | safetensors / múltiples motores | MIT | Hugging Face |
| Cuantización GGUF Q4 del mismo modelo | 35B totales / 3B activos | según receta | GGUF / llama.cpp | MIT | no disponible en la información proporcionada |

No se dispone de datos de benchmarks que permitan comparar la calidad de esta conversión con alternativas de la misma categoría. La comparación se limita a parámetros, contexto, formato y licencia.

## Limitaciones y advertencias

- El formato `.rad` es propietario del motor Radiance: no se puede cargar en llama.cpp, vLLM, Ollama, TGI ni transformers, lo que limita la portabilidad y ata el despliegue a una única herramienta.
- Solo funciona en GPUs AMD con arquitecturas RDNA3 o RDNA4; no hay soporte documentado para NVIDIA ni para CDNA.
- El contexto validado es de 131 072 tokens, la mitad del entrenado (262 144), por lo que no se garantiza calidad a máxima longitud.
- El autor no aporta métricas de calidad (KL, perplejidad, benchmarks): la pérdida frente al bf16 es desconocida y debe evaluarse por caso de uso.
- La cuantización de expertos es round-to-nearest con imatrix, no GPTQ; en tareas sensibles a precisión puede degradar más que esquemas calibrados.
- Idiomas limitados a inglés y francés; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente al modelo base, no mitigado por la cuantización.
- El repositorio no registra descargas ni interacciones, por lo que no hay validación comunitaria independiente del artefacto.
- La licencia MIT del contenedor no exime de verificar la licencia y condiciones del modelo base `ornith-ai/Ornith-1.5-35B-A3B` antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EmericLaberge/ornith-1.5-35b-a3b-w4a8
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Motor Radiance (C++/HIP para AMD): https://codeberg.org/StillDeadcode/radiance
- Imagen Docker de Radiance: `stilldeadcode/radiance:latest`
