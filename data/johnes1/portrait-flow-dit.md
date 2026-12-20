# johnes1/portrait-flow-dit

## Resumen

PortraitFlow-DiT es un modelo de difusion de tipo Diffusion Transformer (DiT) desarrollado por el usuario johnes1, entrenado desde cero para generacion de imagenes de retratos humanos a 512x512 píxeles a partir de descripciones textuales. Se trata de una implementacion custom de arquitectura DiT-B/2 con aproximadamente 162 millones de parametros, pensada como proyecto de investigacion o experimento tecnico mas que como un modelo de proposito general.

El modelo emplea un objetivo de Rectified Flow con prediccion de velocidad y muestreo de timesteps logit-normal, combinado con una etapa de REPA (Representation Alignment) basada en DINOv2 con annealing HASTE. La condicion textual se inyecta mediante cross-attention con embeddings de `google/flan-t5-large` y modulacion AdaLN-Zero con embeddings de `google/siglip2-base-patch16-256`, mientras que el espacio latente lo proporciona el VAE de 16 canales de FLUX.1.

Es relevante como ejemplo de pipeline DiT moderno de bajo coste (repo de 0.3 GB) entrenado sobre 110.000 retratos, pero su alcance esta deliberadamente acotado al dominio de retratos y su adopcion es practicamente nula (0 descargas y 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT-B/2 custom, `PortraitDiT`) |
| Parametros totales | ~162M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, sin contexto de texto propio; depende del encoder T5) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (condicionamiento textual via flan-t5-large, multilingue por herencia del encoder) |
| Licencia | MIT |
| Formato de pesos | PyTorch (repo de 0.3 GB; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El backbone es un `PortraitDiT` custom de 12 bloques con dimension 768, 12 cabezas de atencion, MLP SwiGLU de dimension 2048, modulacion AdaLN-Zero, QK-RMSNorm, RoPE axial 2D y cross-attention para la condicion textual. El objetivo de entrenamiento es prediccion de velocidad de Rectified Flow con muestreo de timesteps logit-normal, complementado por una etapa 1 de REPA con DINOv2 y annealing HASTE, que alinea las representaciones intermedias del DiT con caracteristicas visuales preentrenadas.

El espacio latente usa el VAE de 16 canales `diffusers/FLUX.1-vae` (factor de compresion f8). El condicionamiento textual se realiza por doble via: cross-attention con embeddings de `google/flan-t5-large` y modulacion AdaLN-Zero con embeddings de `google/siglip2-base-patch16-256`. El entrenamiento se realizo sobre 110.000 retratos: 68.000 provenientes de `Ryan-sjtu/ffhq512-caption` y 42.000 generados con FLUX.1 sobre SFHQ-T2I. No se documenta el numero total de tokens ni si hubo etapas de RLHF o DPO, algo esperable en un modelo de difusion.

## Capacidades

- Generacion text-to-image de retratos humanos a 512x512 píxeles.
- Condicionamiento textual mediante dos encoders (flan-t5-large y SigLIP-2) que permiten prompts descriptivos en lenguaje natural.
- Muestreo con Heun de 28 pasos y guiado APG con w=5.0, segun los ajustes reportados en la model card.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta soporte de vision, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles de forma explicita, aunque el encoder T5 subyacente es multilingue.

## Casos de uso

- Generacion de avatares para prototipos: el modelo produce retratos 512x512 a partir de prompts descriptivos, util para maquetas de producto o pruebas de interfaz donde no se requiere fotorrealismo de estado del arte.
- Investigacion en entrenamiento de DiT: al ser un modelo pequeno (162M) entrenado desde cero con Rectified Flow y REPA, sirve como banco de pruebas reproducible para estudiar tecnicas de alineacion de representaciones o schedules de timesteps.
- Experimentos de destilacion o fine-tuning: su tamano reducido y licencia MIT permiten adaptarlo a dominios cercanos (retratos estilizados, avatares de videojuego) con recursos modestos.
- Generacion de datasets sinteticos de caras: puede usarse para aumentar datasets de entrenamiento de tareas auxiliares (deteccion facial, estimacion de edad) aunque con caveats de sesgo.
- Demostraciones educativas: el stack (DiT + Rectified Flow + REPA + VAE FLUX + T5/SigLIP) es didactico para explicar pipelines modernos de difusion en cursos o talleres.
- Evaluacion comparativa de metodos de condicionamiento: la doble via cross-attention + AdaLN-Zero permite estudiar el impacto de cada mecanismo en la fidelidad al prompt.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 4.000 retratos held-out a 512px, con muestreo Heun de 28 pasos y APG w=5.0:

| Split | Muestras | FID | FD-DINOv2 | SigLIP-2 |
|---|---:|---:|---:|---:|
| `val_ffhq` | 2.000 | 19,00 | 204,53 | 0,143 |
| `val_sfhq` | 2.000 | 19,43 | 142,88 | 0,152 |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de esta tabla. No hay comparacion con modelos de referencia en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 162M de parametros en fp16 el modelo ocupa aproximadamente 0,3 GB, pero hay que sumar el VAE de FLUX.1 (16 canales) y los encoders flan-t5-large (~780M) y SigLIP-2 base, que dominan el consumo. Estimacion orientativa: 4-8 GB de VRAM en fp16 para el pipeline completo, aunque el autor no lo confirma.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB o superior) deberia ser suficiente; tambien A100/H100 para lotes grandes.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060/4060/4090, aunque no hay datos oficiales.
- Opciones de despliegue: el modelo es PyTorch puro y no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM, no a DiT). El despliegue esperado es via script PyTorch propio o integracion en `diffusers` si el autor la proporciona.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PortraitFlow-DiT (este) | ~162M | 512x512 | FID 19,00 en FFHQ val | MIT | Hugging Face |
| Stable Diffusion 1.5 | ~860M UNet | 512x512 | FID ~8-12 en COCO (referencia amplia) | CreativeML OpenRAIL-M | Amplia |
| PixArt-Sigma | ~600M DiT | 512-1024 | FID ~5-7 en COCO | OpenRAIL++ | Amplia |
| Sana (0.6B) | ~600M DiT lineal | 512-1024 | FID competitivo en COCO | Apache 2.0 / MIT | Amplia |

Nota: los valores de FID de los modelos comparados son orientativos y provienen de sus respectivas model cards; no son directamente comparables con el FID sobre FFHQ de PortraitFlow-DiT. No hay comparativa oficial en la model card.

## Limitaciones y advertencias

- Dominio muy acotado: solo genera retratos humanos; no es un modelo text-to-image general.
- Riesgo de alucinacion visual y artefactos faciales, especialmente en poses, iluminacion o atributos poco representados en el dataset.
- Sesgos demograficos probables: el dataset FFHQ y SFHQ tienen sesgos conocidos de edad, etnia y genero; el modelo puede reproducirlos y amplificarlos.
- Resolucion fija 512x512; no se documenta soporte para otras resoluciones.
- Sin datos de seguridad, filtros NSFW ni moderacion documentados.
- Licencia MIT permisiva para uso comercial, pero al integrar el VAE de FLUX.1 y los encoders T5/SigLIP-2 hay que verificar las licencias de esos componentes (FLUX.1 VAE bajo licencia propia de Black Forest Labs, no MIT).
- Adopcion nula (0 descargas, 0 likes) y modelo muy reciente (creado en diciembre de 2026): sin validacion comunitaria ni mantenimiento garantizado.
- No se documenta cuantizacion ni formatos alternativos, lo que limita el despliegue en entornos sin PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/johnes1/portrait-flow-dit
- Dataset de entrenamiento: https://huggingface.co/datasets/Ryan-sjtu/ffhq512-caption
- VAE utilizado: https://huggingface.co/diffusers/FLUX.1-vae
- Encoder textual: https://huggingface.co/google/flan-t5-large
- Encoder SigLIP-2: https://huggingface.co/google/siglip2-base-patch16-256
