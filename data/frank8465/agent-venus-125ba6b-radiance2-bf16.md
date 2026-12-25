# frank8465/Agent-Venus-125BA6B-radiance2-bf16

## Resumen

Agent-Venus-125BA6B-radiance2-bf16 es un contenedor en formato radiance 2.x, publicado por el usuario frank8465, de los pesos BF16 de inclusionAI/Agent-Venus-125BA6B, un modelo MoE multimodal de tipo image-text-to-text. No se trata de un entrenamiento nuevo ni de un fine-tuning adicional: el tensor BF16 se conserva tal cual (51.488 tensores, sin cuantización, sin expertos protegidos) y el checkpoint se reempaqueta para el motor radiance 2.12.0, orientado a hardware AMD ROCm (gfx1201).

El interés de esta publicación es puramente operativo: ofrece los pesos originales de un modelo de 360 GB en un único fichero `.rad` que solo carga radiance, con el tokenizador y la plantilla de chat del checkpoint incrustados. Es relevante para quienes despliegan el modelo base en GPUs AMD con ROCm y necesitan una ruta de carga verificable (SHA256 publicado) sin pasar por llama.cpp o safetensors.

No incluye receta de conversión ("no-recipe"): no se documenta proceso de cuantización, calibración ni ajuste. El identificador "125BA6B" sugiere una familia MoE de aproximadamente 125.000 millones de parámetros totales con expertos activos, pero el número exacto de parámetros activos no se detalla en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts); detalles internos no disponibles |
| Parametros totales | aprox. 125.000 millones (inferido del identificador 125BA6B; cifra oficial no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ninguno; todos los pesos en BF16 (sin cuantización) |
| Idiomas soportados | en (ingles) |
| Licencia | other — qwen-community-1.0 |
| Formato de pesos | `.rad` (radiance 2.12.0); no GGUF, no safetensors |

## Arquitectura y entrenamiento

El checkpoint base es inclusionAI/Agent-Venus-125BA6B (revisión `bd86ac0f7238102bee291d7cc6e6057868b6cf92`), etiquetado como MoE y con pipeline image-text-to-text, lo que indica capacidad de entrada multimodal (imagen y texto). Esta publicación no aporta información sobre el número de capas, dimensión oculta, número de expertos, routing, ventana de contexto ni innovaciones técnicas como decodificación especulativa o atención lineal.

Tampoco documenta datos de entrenamiento, volumen de tokens, composición del dataset ni fases de RLHF/DPO. La única información técnica concreta es de empaquetado: 360.020.058.112 bytes (335,28 GiB), 51.488 pesos, todos BF16, la tabla PLE n-gram (probablemente un lookup table de n-gramas para predicción de tokens) sin modificar y la plantilla de chat y tokenizador del checkpoint incrustados en el contenedor.

## Capacidades

- Generación de texto en inglés.
- Entrada multimodal image-text-to-text (según pipeline_tag).
- El modelo base se denomina "Agent", lo que en la familia Venus suele asociarse a flujos de agente, pero no hay documentación que confirme tool calling, function calling ni razonamiento multi-paso.
- Capacidad de razonamiento, matemáticas o código: no disponible.
- Modo "thinking" o etiquetas think: no mencionado.
- Capacidades de audio: no disponible.

## Casos de uso

- Despliegue multimodal en infraestructura AMD: el contenedor permite servir el modelo en GPUs AMD con ROCm (gfx1201) usando radiance 2.12.0, y su SHA256 permite verificar la integridad del fichero en pipelines de despliegue.
- Investigación con pesos sin cuantizar: el BF16 íntegro y la tabla PLE sin tocar permiten medir el impacto real de cuantizaciones frente al baseline, útil para evaluar formatos alternativos.
- Punto de partida para fine-tuning o destilación: al mantener el checkpoint completo en un solo fichero y con tokenizador y chat template embebidos, se simplifica la carga para estudios de adaptación.
- Generación de descripciones a partir de imágenes (image-text-to-text): escenarios de etiquetado automático de imagen con texto en inglés.
- Evaluación comparativa de motores de inferencia: sirve como referencia para comparar radiance frente a safetensors en AMD.
- Archivo y reproducibilidad: el hash publicado permite fijar la versión exacta del modelo en informes técnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del fichero: 360.020.058.112 bytes (335,28 GiB) en BF16; para inferencia en RAM/VRAM hace falta, como mínimo, ese volumen más memoria para activaciones y KV cache, muy por encima de una RTX 4090 (24 GB).
- GPU recomendadas: GPUs AMD con ROCm, con gfx1201 explícitamente soportado en las etiquetas; el número y modelo concreto no se especifica.
- Consumer GPU: no cabe en ninguna GPU de consumo actual (24 GB o menos) en BF16; no se documenta versión cuantizada que lo permita.
- Motor de inferencia: exclusivamente radiance 2.12.0; no es cargable en vLLM, llama.cpp, Ollama ni TGI (la model card indica que no es GGUF ni safetensors).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-125BA6B-radiance2-bf16 | aprox. 125 B (MoE) | no disponible | .rad (radiance) | other — qwen-community-1.0 | HF, 0 descargas |
| inclusionAI/Agent-Venus-125BA6B (base) | aprox. 125 B (MoE) | no disponible | safetensors / otros del checkpoint original | other — qwen-community-1.0 | HF |
| Otros MoE multimodales de ~100 B+ | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos de rendimiento para comparar frente a alternativas concretas.

## Limitaciones y advertencias

- Formato propietario: `.rad` solo lo carga radiance 2.12.0 (hash de motor publicado), lo que elimina las opciones habituales de despliegue.
- Ausencia de cuantización: 335 GiB en BF16 exige hardware de gran memoria; no es viable en GPUs de consumo.
- Idiomas: únicamente inglés.
- Licencia qwen-community-1.0: conviene revisar las restricciones del texto completo antes de uso comercial.
- Sin benchmarks ni información de sesgos, alucinación o límites de contexto; el modelo hereda las limitaciones desconocidas del checkpoint base.
- Es un repackaging sin receta de conversión: no hay garantía documentada de equivalencia funcional más allá de la conservación de los tensores BF16 y de la tabla PLE.
- Repositorio con 0 descargas y 0 likes: no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/frank8465/Agent-Venus-125BA6B-radiance2-bf16
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Licencia del modelo base: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B/blob/main/LICENSE
