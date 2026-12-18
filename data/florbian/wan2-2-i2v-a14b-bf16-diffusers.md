# Florbian/Wan2.2-I2V-A14B-bf16-Diffusers

## Resumen

Wan2.2-I2V-A14B-bf16-Diffusers es una conversión a bfloat16 del modelo Wan2.2-I2V-A14B-Diffusers, un sistema de generación de vídeo a partir de imagen (image-to-video) de 14.288.901.184 parámetros (~14,3 mil millones) desarrollado originalmente por Wan-AI y redistribuido por el usuario Florbian. La modificación se limita a redondear de fp32 a bf16 los dos submodelos transformer y transformer_2; los módulos rope, time_embedder, scale_shift_table, norm1, norm2 y norm3 permanecen en fp32, tal como diffusers los procesa por defecto. El texto, el VAE y la configuración quedan sin cambios respecto al original.

La relevancia práctica de esta versión es doble: el repositorio ocupa 69,2 GB (aproximadamente la mitad que la versión fp32) y, cargando con `torch_dtype=torch.bfloat16`, los pesos son bit a bit idénticos al modelo base. Esto reduce tiempos de descarga y de carga sin alterar la salida. Se publica bajo licencia Apache-2.0 y se distribuye en formato safetensors para la librería diffusers, con el pipeline `WanImageToVideoPipeline`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para vídeo (transformer doble: transformer y transformer_2) |
| Parametros totales | 14.288.901.184 (~14,3 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (pesos de transformer y transformer_2); módulos rope, time_embedder, scale_shift_table y norm en fp32 |
| Idiomas soportados | No disponible (modelo de imagen a vídeo; no tiene interfaz de texto libre documentada) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (diffusers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de difusión de Wan2.2 para generación de vídeo condicionada por imagen. El checkpoint contiene dos submodelos transformer (`transformer` y `transformer_2`) que en esta versión bf16 se han redondeado desde fp32; el resto de componentes (texto, VAE y configuración) se mantienen sin alterar. Los módulos rope, time_embedder, scale_shift_table y las capas de normalización (norm1, norm2, norm3) permanecen en fp32 porque así los evalúa diffusers, lo que permite que los pesos cargados con `torch_dtype=torch.bfloat16` sean bit a bit equivalentes al original.

No se dispone de información sobre el número de tokens o de muestras de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; la model card de esta conversión no documenta el proceso de entrenamiento del modelo base. La innovación técnica destacable de este repositorio es la reducción a la mitad del tamaño de descarga y de carga sin pérdida de fidelidad numérica respecto al original en fp32.

## Capacidades

- Generación de vídeo a partir de una imagen de entrada (image-to-video) mediante el pipeline `WanImageToVideoPipeline` de diffusers.
- Inferencia en bfloat16 con pesos bit a bit equivalentes al modelo base fp32 cuando se carga con `torch_dtype=torch.bfloat16`.
- Integración directa con la librería diffusers y el ecosistema safetensors.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No se documentan capacidades multilingües ni de audio.
- No se documenta soporte de visión más allá de la imagen de condicionamiento propia de la tarea image-to-video.

## Casos de uso

- Generación de clips de vídeo a partir de una imagen fija: el pipeline `WanImageToVideoPipeline` recibe una imagen y produce una secuencia animada, útil para prototipado de storyboards o animación de fotografías.
- Previsualización de producto en comercio electrónico: a partir de una foto de catálogo se generan vídeos cortos de demostración, reduciendo el coste de producción frente a rodaje real.
- Creación de contenido para redes sociales: animación de ilustraciones o renders estáticos para publicaciones, aprovechando la reducción de peso bf16 para iterar más rápido en estaciones de trabajo.
- Prototipado de efectos visuales en cine y publicidad: generación de planos preliminares (previz) a partir de concept art antes de pasar a producción.
- Investigación en modelos de difusión de vídeo: el checkpoint bf16 sirve como base para fine-tuning o evaluación con menor huella de almacenamiento y carga más rápida.
- Pipelines de generación automatizada en lote: al ocupar la mitad de disco que la versión fp32, encaja mejor en entornos con almacenamiento limitado o en despliegues que descargan el modelo repetidamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de difusión de ~14,3 mil millones de parámetros en bf16 requiere del orden de 28 GB solo para pesos, más el VAE, el codificador de texto y las activaciones, por lo que no cabe en GPUs de consumo de 24 GB sin técnicas de offload o cuantización adicional.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño de pesos, el rango esperable son GPUs de centro de datos con 40-80 GB (A100, H100) o configuraciones con offload a CPU.
- ¿Cabe en consumer GPU?: no disponible en la información proporcionada; el tamaño de pesos en bf16 (~28 GB) supera la VRAM de las GPUs de consumo habituales (RTX 4090 con 24 GB).
- Opciones de despliegue: diffusers (librería declarada en la model card) con `WanImageToVideoPipeline`; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de difusión de vídeo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Florbian/Wan2.2-I2V-A14B-bf16-Diffusers | ~14,3 mil millones | No disponible | Apache-2.0 | safetensors (diffusers) | Conversión bf16 del original; repo de 69,2 GB |
| Wan-AI/Wan2.2-I2V-A14B-Diffusers | ~14,3 mil millones | No disponible | Apache-2.0 | safetensors (diffusers) | Modelo base en fp32; repo aproximadamente el doble de grande |
| Otros modelos image-to-video | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo de generación de vídeo, puede heredar los sesgos del dataset de entrenamiento del modelo base, no documentado aquí.
- Riesgo de alucinación: no aplica en el sentido de texto, pero la generación de vídeo puede producir artefactos, incoherencias temporales o contenido no fiel a la imagen de entrada; no se documentan métricas de fidelidad.
- Limitaciones de contexto o idioma: no se documenta ventana de contexto ni soporte multilingüe; el condicionamiento textual depende del codificador de texto del pipeline, no descrito en esta model card.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; el modelo base es también Apache-2.0.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria de esta conversión concreta; la equivalencia bit a bit solo se garantiza si se carga con `torch_dtype=torch.bfloat16`; los módulos rope, time_embedder, scale_shift_table y norm deben permanecer en fp32 para reproducir el comportamiento de diffusers.

## Enlaces

- Hugging Face: https://huggingface.co/Florbian/Wan2.2-I2V-A14B-bf16-Diffusers
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
