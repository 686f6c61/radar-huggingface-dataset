# Ar5en1c/qwen3.5-2b-g32-d8-v64k-w8e

## Resumen

Este repositorio contiene un modelo derivado de Qwen/Qwen3.5-2B, publicado por el usuario Ar5en1c bajo el sello YouxAI Labs y marcado como archivado por su propio autor. Se trata de un fine-tune con un LoRA de "job-scoring" (denominado internamente Wave 8E) que se fusiono en el modelo base antes de aplicar cuantizacion GPTQ, por lo que no es un modelo base de proposito general sino una variante especializada y, segun la propia model card, superada por una version posterior. El autor recomienda explicitamente migrar a `Ar5en1c/YouxAI-Qwen3.5-2B-WebGPU` para trabajo nuevo.

El modelo esta orientado a inferencia en navegador mediante WebGPU (etiqueta `webgpu`), con pesos cuantizados a 4 bits (g32) en la mayoria de capas y `down_proj` en int8. El vocabulario fue recortado a 64K tokens, lo que reduce el tamano del embedding pero, segun reconoce el autor, elimina algunas fusiones de tokens comunes y provoca palabras rotas. El repositorio pesa aproximadamente 1.0 GB y el fichero `model.safetensors` ocupa 999.099.472 bytes.

Es relevante ahora principalmente como caso de estudio de cuantizacion agresiva para WebGPU y como ejemplo de gestion de versiones: el autor documenta publicamente los fallos conocidos, corrige afirmaciones erroneas de una version anterior de la model card y conserva los ficheros con sus hashes SHA-256 para no romper enlaces existentes. No obstante, al estar archivado y superado, no es una opcion recomendada para nuevos desarrollos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B); detalles completos no disponibles |
| Parametros totales | 273.264.448 (segun safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 4 bits g32 en la mayoria de capas; `down_proj` en int8; embedding atado y LM head en 4 bits g32 (`embed.qweight` es `U32 [64000, 256]`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer del que la informacion disponible no detalla la arquitectura interna (numero de capas, dimension oculta, mecanismo de atencion). Sobre esa base se fusiono un LoRA de job-scoring identificado como Wave 8E (`w8e` en el nombre del repositorio) y, posteriormente, se aplico cuantizacion GPTQ. El vocabulario se recorto a 64.000 tokens mediante una "keep list" de 64K, lo que reduce el tamano del embedding y de la LM head atada pero introduce perdida de cobertura lexica.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, ni sobre si hubo RLHF, DPO u otras fases de alineamiento posteriores al fine-tune. La innovacion tecnica destacable es el pipeline de cuantizacion mixta (4 bits g32 + int8 en `down_proj`) disenado para ejecucion en WebGPU, junto con el recorte de vocabulario para minimizar el uso de memoria en el navegador.

## Capacidades

- Generacion de texto derivada de Qwen3.5-2B, aunque condicionada por el fine-tune de job-scoring.
- Puntuacion de ofertas de empleo o candidatos (job scoring), proposito original del LoRA fusionado.
- Extraccion de JSON a partir de prompts estructurados: la model card menciona un "JSON extraction prompt" en el que el modelo falla en esta version (inserta una cadena de nombre suelta antes de cada objeto), aunque la version de reemplazo lo resuelve correctamente (4 de 4 personas).
- Inferencia en navegador mediante WebGPU, con motor propio de codigo abierto.
- Soporte de tool calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion.

## Casos de uso

- Evaluacion de la cadena de cuantizacion GPTQ para WebGPU: util como referencia para comparar tecnicas de cuantizacion mixta (4 bits g32 + int8) en modelos pequenos que deben ejecutarse en el navegador con memoria limitada.
- Reproduccion de experimentos con hashes verificables: el repositorio conserva `model.safetensors` con SHA-256 documentado (`95359260b3f2aa6c3d2e639953fdbad5d3a9b689c1535b9c1f374e6ad67f794c`), lo que permite reproducir resultados de forma determinista en entornos de investigacion.
- Estudio de los efectos del recorte de vocabulario: el fallo documentado de palabras rotas (por ejemplo `counctl`) sirve para analizar el impacto de las keep lists de 64K en la calidad de la tokenizacion y la generacion.
- Prototipado de scoring de ofertas de empleo en local: el fine-tune de job-scoring puede probarse en un entorno offline para validar la viabilidad de modelos de 2B cuantizados en tareas de clasificacion/puntuacion, siempre asumiendo los fallos conocidos.
- Docencia y formacion en despliegue WebGPU: el motor `youxai-webgpu` (Apache-2.0) y la demo publica permiten ilustrar el ciclo completo de entrenamiento, cuantizacion y despliegue en navegador.
- Comparacion de builds archivados frente a reemplazos: util para equipos que mantienen artefactos historicos y necesitan evaluar la mejora entre la version Wave 8E y la version posterior con vocabulario de 140.189 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las cifras de velocidad que aparecian en una version anterior de la tarjeta se midieron sobre este build y no aplican al modelo de reemplazo, pero no se incluyen los valores numericos en la informacion proporcionada. El autor remite a las "benchmark receipts" en `https://ar5en1c.github.io/ai-receipts/` para datos con trazabilidad.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 999.099.472 bytes (aproximadamente 1 GB), por lo que la inferencia completa en GPU requiere alrededor de 1 GB de memoria para los pesos, mas el overhead del runtime y del contexto.
- GPU recomendadas: el modelo esta disenado para WebGPU, es decir, para GPUs integradas o dedicadas accesibles desde el navegador. La model card reporta problemas conocidos en Apple M1 con Chrome.
- Cabe en GPU de consumo: si, al tratarse de un modelo de aproximadamente 1 GB cuantizado a 4 bits; deberia caber en GPUs de consumo con 4 GB o mas de VRAM, aunque no se dispone de una lista verificada de modelos compatibles.
- Opciones de despliegue: motor propio `youxai-webgpu` (Apache-2.0) para navegador; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card indica que las cifras antiguas no son aplicables al reemplazo y no se incluyen valores concretos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| Ar5en1c/qwen3.5-2b-g32-d8-v64k-w8e (este) | 273.264.448 | no disponible | Apache-2.0 | Archivado, superado | LoRA de job-scoring fusionado, vocabulario 64K, fallos conocidos en JSON y tokenizacion |
| Ar5en1c/YouxAI-Qwen3.5-2B-WebGPU | no disponible | no disponible | no disponible | Activo (recomendado por el autor) | Modelo base sin LoRA, calibrado con corpus publico amplio, vocabulario de 140.189 tokens, resuelve el prompt JSON 4 de 4 |
| Qwen/Qwen3.5-2B | no disponible | no disponible | Apache-2.0 (segun la model card) | Activo | Modelo base original del que deriva este repositorio |

## Limitaciones y advertencias

- Modelo archivado: el propio autor indica que esta superado por `Ar5en1c/YouxAI-Qwen3.5-2B-WebGPU` y recomienda no usarlo para trabajo nuevo.
- Fallo conocido en extraccion JSON: inserta una cadena de nombre suelta antes de cada objeto en el prompt de extraccion JSON de la demo, segun diagnostico atribuido al LoRA fusionado.
- Tokenizacion degradada: la keep list de 64K elimina fusiones comunes y produce palabras rotas como `counctl`.
- Problemas de compatibilidad en Apple M1 con Chrome, documentados por el autor.
- No es un modelo de proposito general: el fine-tune de job-scoring condiciona su comportamiento y lo aleja del modelo base.
- Sesgos conocidos: no disponible en la informacion.
- Riesgo de alucinacion: no cuantificado en la informacion; aplicable el riesgo generico de modelos de 2B cuantizados.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache-2.0, la misma que Qwen/Qwen3.5-2B; se permite uso comercial segun los terminos de dicha licencia, aunque conviene verificar el fichero `LICENSE` del repositorio.
- Caveat de produccion: al ser un artefacto archivado con fallos conocidos y sin benchmarks publicados en la informacion disponible, no deberia desplegarse en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ar5en1c/qwen3.5-2b-g32-d8-v64k-w8e
- Modelo de reemplazo recomendado: https://huggingface.co/Ar5en1c/YouxAI-Qwen3.5-2B-WebGPU
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Codigo del motor (Apache-2.0): https://github.com/Ar5en1c/youxai-webgpu
- Demo en vivo (usa el reemplazo): https://ar5en1c.github.io/youxai-webgpu/demo/
- Benchmark receipts: https://ar5en1c.github.io/ai-receipts/
