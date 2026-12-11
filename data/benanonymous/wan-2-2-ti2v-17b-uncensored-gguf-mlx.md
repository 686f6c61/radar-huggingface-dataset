# benANONYMOUS/Wan-2.2-TI2V-17B-Uncensored-GGUF.MLX

## Resumen

Wan-2.2-TI2V-17B-Uncensored-GGUF.MLX es una cuantización GGUF del modelo de difusión de vídeo Wan2.2, publicada por el usuario benANONYMOUS. El modelo fusiona las variantes nativas de texto-a-vídeo (T2V) e imagen-a-vídeo (I2V) de Wan2.2 en un único checkpoint de aproximadamente 17.340 millones de parámetros, de modo que permite generar vídeo desde un prompt de texto o animar una imagen de referencia sin cambiar de fichero de pesos. El modelo base declarado es Wan-AI/Wan2.2-I2V-A14B, complementado con Wan-AI/Wan2.2-TI2V-5B, ambos de Alibaba (equipo Wan-AI).

La publicación se distribuye en un único fichero `Q3_K_XL` (cuantización dinámica de 3 bits con capas críticas en precisión Q5) generado con el pipeline de Unsloth. El autor ha eliminado aproximadamente el 99 % de los mecanismos de rechazo y filtros de seguridad (proceso de "abliteration"), de ahí la etiqueta "uncensored". El objetivo declarado es reducir el uso de VRAM para que el modelo quepa en GPUs de consumo manteniendo coherencia temporal y adherencia al prompt.

Es relevante ahora porque los modelos de difusión de vídeo de alta calidad (Wan2.2, entre ellos) son muy sensibles a la cuantización agresiva, y esta ficha documenta una aproximación práctica de cuantización híbrida para despliegue en hardware asequible. La licencia declarada es Apache 2.0, aunque hereda las condiciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión de vídeo (transformer de difusión) unificado T2V + I2V, basado en Wan2.2 |
| Parametros totales | 17.337.592.896 (~17,3 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | Q3_K_XL (base de 3 bits con capas críticas en Q5); único fichero publicado |
| Idiomas soportados | en, zh, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (un solo fichero `Wan2.2-Uncensored-Q3_K_XL.gguf`) |
| Tamano del repo | 34,5 GB |
| Modelo base | Wan-AI/Wan2.2-I2V-A14B y Wan-AI/Wan2.2-TI2V-5B |
| Fecha de creacion | 2026-12-01 |
| Ultima actualizacion | 2026-12-11 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Wan2.2, un modelo de difusión de vídeo basado en transformer con atención espaciotemporal. Esta publicación no entrena un modelo nuevo: parte de los pesos FP16 de las variantes T2V e I2V de Wan2.2 y los fusiona en un único conjunto de pesos que conserva las dos capacidades. Posteriormente se aplica una cuantización dinámica `Q3_K_XL` mediante el pipeline de Unsloth, en la que los tensores de atención espaciotemporal y proyección más sensibles se mantienen en precisión Q5 para preservar la coherencia entre fotogramas, mientras que el grueso de los pesos se comprime a 3 bits.

El autor declara además un proceso de abliteration que elimina aproximadamente el 99 % de los mecanismos de rechazo y filtros de seguridad del modelo original. No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni detalles de RLHF/DPO del modelo base. La innovación destacable de esta publicación es la cuantización híbrida de profundidad de bits orientada a mantener la fluidez del movimiento, junto con la fusión T2V + I2V en un solo checkpoint.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con prompts descriptivos.
- Generación de vídeo a partir de imagen (image-to-video), animando una imagen de referencia.
- Modo dual unificado: cambio entre T2V e I2V sin intercambiar ficheros de modelo.
- Generación con "máxima libertad creativa" tras la eliminación de guardarraíles (contenido estilizado, cinematográfico o conceptual sin bloqueos por falsos positivos).
- Soporte multilingüe de prompts en inglés, chino y japonés.
- Integración con ComfyUI mediante nodos GGUF (Unet Loader GGUF) y nodos nativos de Wan2.2.
- No dispone de tool calling, function calling ni razonamiento multi-paso: es un modelo generativo de vídeo, no un LLM conversacional.

## Casos de uso

- Previsualización de vídeo generativo en estación de trabajo local: con el fichero Q3_K_XL se puede generar vídeo desde texto en una GPU de consumo, útil para prototipar ideas antes de renderizar en un modelo de mayor precisión.
- Animación de storyboards: a partir de una imagen fija (boceto o frame clave) se genera movimiento con el modo I2V, lo que agiliza la iteración en preproducción audiovisual.
- Creación de contenido para redes y publicidad: el modo T2V permite generar clips cortos a partir de descripciones, con CFG bajo (3,5-5,5) para evitar sobresaturación.
- Investigación en cuantización de modelos de difusión de vídeo: el checkpoint sirve para evaluar el impacto de una cuantización híbrida Q3/Q5 en la coherencia temporal frente a los pesos FP16 de Wan2.2.
- Pruebas de estrés y análisis de sesgos: al haber eliminado los filtros, permite estudiar el comportamiento del modelo sin guardarraíles en entornos controlados de investigación.
- Integración en pipelines de ComfyUI: se puede encadenar con el text encoder UMT5 y el VAE de Wan2.2 en flujos automatizados de generación por lotes.
- Prototipado de efectos visuales conceptuales: prompts estilizados que serían rechazados por los filtros del modelo original se pueden generar para exploración artística.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el autor indica que el fichero está "diseñado para caber en GPUs de consumo" gracias a la cuantización Q3_K_XL, pero no publica cifras concretas de VRAM.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del repo (34,5 GB) y la naturaleza del modelo, se requiere una GPU con suficiente VRAM para cargar el UNet cuantizado junto con el text encoder UMT5 y el VAE de Wan2.2; las cifras exactas no están documentadas.
- ¿Cabe en GPU de consumo? El autor afirma que sí (objetivo declarado de la cuantización), sin especificar modelos concretos.
- Opciones de despliegue: ComfyUI con `ComfyUI-GGUF` (nodo Unet Loader GGUF) y nodos nativos de Wan2.2; el tag del repo menciona LM Studio, aunque el flujo documentado es ComfyUI.
- Ajustes recomendados: sampler UniPC / Euler / DPM++ 2M, scheduler Simple / Normal / Beta, CFG 3,5-5,5, 20-30 pasos, shift 5,0-8,0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Wan-2.2-TI2V-17B-Uncensored (esta ficha) | ~17,3 mil millones | GGUF Q3_K_XL | apache-2.0 | T2V + I2V fusionado, sin filtros | Hugging Face (benANONYMOUS) |
| Wan-AI/Wan2.2-I2V-A14B (base) | no disponible | safetensors FP16 | apache-2.0 (según modelo base) | I2V nativo con filtros | Hugging Face (Wan-AI) |
| Wan-AI/Wan2.2-TI2V-5B (base) | no disponible | safetensors FP16 | apache-2.0 (según modelo base) | T2V nativo con filtros | Hugging Face (Wan-AI) |

Los datos de rendimiento comparado no están disponibles en la información proporcionada; la comparativa se limita a parámetros declarados, formato, licencia y enfoque.

## Limitaciones y advertencias

- Los filtros de seguridad y los mecanismos de rechazo han sido eliminados en aproximadamente un 99 %: el modelo puede generar contenido no apto, y el autor declina toda responsabilidad sobre los resultados.
- Riesgo de alucinación visual y de artefactos: la cuantización a 3 bits puede introducir parpadeo temporal o degradación del movimiento, aunque el autor afirma mitigarlo con capas en Q5.
- El CFG recomendado es bajo (3,5-5,5) precisamente porque, tras eliminar los guardarraíles, valores altos provocan sobresaturación y artefactos.
- Idiomas limitados a inglés, chino y japonés; no se documenta soporte de castellano.
- Restricciones de licencia: se declara Apache 2.0, pero al derivar de modelos Wan2.2 conviene verificar las condiciones del modelo base para uso comercial.
- Es un modelo de generación de vídeo, no un LLM: no soporta tool calling, agentes ni razonamiento textual.
- El repositorio incluye un único fichero de cuantización; no hay alternativas de mayor precisión publicadas por este autor.
- La fecha de creación (2026-12-01) y la información disponible son limitadas; no hay benchmarks ni cifras de VRAM publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/benANONYMOUS/Wan-2.2-TI2V-17B-Uncensored-GGUF.MLX
- Modelo base I2V: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Modelo base T2V: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Canal del autor (YouTube): https://www.youtube.com/@frozennorthproductions
