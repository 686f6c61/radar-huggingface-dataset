# EllipsesMark/Minimax-H3-SingularityV3-x-10ErosMax-Ref2VA

## Resumen

Minimax-H3-SingularityV3-x-10ErosMax-Ref2VA es un checkpoint resultado de la fusión de dos modelos de la familia MiniMax-H3 especializados en generación de vídeo con audio (`ref2va`, referencia a vídeo/audio). Lo publica el usuario EllipsesMark y combina, mediante una receta de merge denominada PRISM, el modelo DataifyResearch/Minimax-h3_Singularity_V3 (33.1B en INT8 ConvRot, sin podar) con TenStrip/10Eros-Max (20.1B en BF16, ya podado). El resultado se presenta en el formato canónico de 20.1B con rank-8 AdaLN que espera ComfyUI.

El interés de la ficha radica en que documenta una técnica de merge poco habitual: denoising espectral con SVD aleatorizado, interpolación polar-geodésica (SLERP por filas con interpolación logarítmica de normas) y plegado de AdaLN en FP64, orientada a atenuar el ruido de redondeo INT8 del modelo A sin perder el subespacio BF16 del modelo B. Se distribuyen dos variantes de pesos: BF16 (37.54 GiB) e INT8 ConvRot (19.61 GiB, 200 capas).

No hay datos de benchmarks, idiomas soportados ni pipeline declarados en la información disponible. La licencia es la MiniMax-H3 Community License, que restringe uso y distribución en la UE, Reino Unido, Estados Unidos y Corea del Sur.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniMax-H3 `ref2va` (generación de vídeo con audio); formato canónico ComfyUI de 20.1B con rank-8 AdaLN |
| Parametros totales | 20.1B (checkpoint podado); modelo fuente A sin podar: 33.1B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (AdaLN en FP32) e INT8 ConvRot (200 capas, group_size=256, escalado simétrico por fila [-127, 127]) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license (hereda MiniMax-H3 Community License Agreement) |
| Formato de pesos | safetensors (BF16: 37.54 GiB; INT8 ConvRot: 19.61 GiB) |

## Arquitectura y entrenamiento

El modelo es un merge de dos checkpoints `ref2va` no-turbo de MiniMax-H3, no un entrenamiento desde cero. El modelo A (peso 1-α) aporta dinámica de movimiento, estética visual, profundidad HDR, coreografía de combate y sincronía audio/vídeo; el modelo B (peso α) aporta anatomía y poses generalizadas, condicionamiento híbrido `ref2va`/`fl2va` y precisión maestra BF16. La receta PRISM aplica un schedule de profundidad en curva S coseno (α=0.48 en bloques 0–24, α=0.42 en bloques 25–49) con multiplicadores por componente (attn ×0.9, mlp ×1.12, adaln/token_refiner/io_heads/norms ×0.45).

Técnicamente destaca el denoising espectral mediante SVD aleatorizado (rank=64, niter=2, tail_gamma=0.65, anclado en el modelo B) para atenuar el ruido isotrópico de redondeo INT8 del modelo A, seguido de interpolación polar-geodésica (SLERP direccional por filas combinado con interpolación de normas en espacio logarítmico y mediación suave de conflictos de signo, damp=0.15). El plegado de AdaLN se calcula en FP64 (error relativo de proyección 0.0005279255382868653) preservando exactamente la `adaln_t_table` del modelo B, con `adaln_t_table` y `adaln_proj.*` almacenados en FP32. La cuantización INT8 ConvRot usa Hadamard de Kronecker regular con group_size=256 y escalado simétrico por fila (mode=mse_clip, clip_steps=64), con similitud coseno media por capa de 0.999961 y error L2 relativo medio del 0.8804%. No se especifican datos de entrenamiento (tokens, composición del dataset) ni si hubo RLHF/DPO.

## Capacidades

- Generación de vídeo con audio sincronizado en modo `ref2va` (referencia a vídeo/audio).
- Condicionamiento híbrido `ref2va`/`fl2va` heredado del modelo B.
- Control de dinámica de movimiento, estética y profundidad HDR aportado por el modelo A.
- Coreografía de combate y sincronía audio/vídeo según la descripción del autor.
- Integración directa en ComfyUI mediante `UNETLoader` / Load Diffusion Model, emparejado con el text encoder `ref2va` estándar de MiniMax-H3 y el VAE de audio/vídeo.
- Compatible con LoRAs turbo externos (LightX2V u otros), ya que no lleva turbo LoRA incorporado.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Generación de clips de vídeo con audio en ComfyUI: cargar el safetensors en `ComfyUI/models/diffusion_models/` y usar el nodo `UNETLoader` junto al text encoder `ref2va` y el VAE de audio/vídeo; el formato de 20.1B rank-8 AdaLN está podado específicamente para ese flujo.
- Prototipado de pipelines de vídeo-audio con condicionamiento por referencia: el soporte `ref2va` permite condicionar la generación a un vídeo o audio de referencia, útil para pruebas de coherencia de estilo y sincronía.
- Despliegue con memoria limitada: la variante INT8 ConvRot (19.61 GiB) reduce el requisito de VRAM frente a la BF16 (37.54 GiB), adecuada para GPUs de 24 GB con cuantización adicional o para servidores de 32 GB.
- Investigación sobre técnicas de merge de modelos: la receta PRISM (SVD espectral, SLERP polar-geodésico, plegado de AdaLN en FP64) sirve como caso reproducible para estudiar cómo combinar checkpoints cuantizados INT8 con checkpoints BF16.
- Experimentación con LoRAs turbo: al no incluir turbo LoRA, se puede aplicar LightX2V u otro LoRA para reducir pasos de muestreo y comparar calidad frente a los pasos base.
- Evaluación comparativa de checkpoints derivados: útil para equipos que quieran medir el efecto de la mezcla sobre dinámica de movimiento y sincronía audio/vídeo frente a los modelos fuente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas internas del merge: similitud coseno media por capa de 0.999961 en la cuantización INT8 ConvRot, error L2 relativo medio del 0.8804% y error relativo de proyección del plegado de AdaLN de 0.0005279255382868653.

## Requisitos de hardware

- VRAM estimada: ~37.5 GiB para la variante BF16 (más overhead de activaciones y VAE); ~19.6 GiB para la variante INT8 ConvRot.
- GPU recomendadas: A100 80 GB, H100 80 GB o RTX 6000 Ada para BF16 sin cuantización adicional; RTX 4090 24 GB o RTX 3090 24 GB para la variante INT8 ConvRot con margen ajustado.
- Cabe en GPU de consumo: sí, la variante INT8 ConvRot en GPUs de 24 GB (4090/3090); la BF16 requiere GPUs de 48 GB o superiores.
- Opciones de despliegue: ComfyUI (`UNETLoader` / Load Diffusion Model) con el text encoder `ref2va` y el VAE de audio/vídeo de MiniMax-H3. No se documentan otros runtimes (vLLM, llama.cpp, Ollama, TGI no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Minimax-H3-SingularityV3-x-10ErosMax-Ref2VA | 20.1B (podado) | no disponible | BF16 / INT8 ConvRot | MiniMax-H3 Community License | Merge PRISM de dos checkpoints `ref2va` |
| DataifyResearch/Minimax-h3_Singularity_V3 | 33.1B (sin podar) | no disponible | INT8 ConvRot | MiniMax-H3 Community License | Modelo fuente A; aporta dinámica, estética y sincronía AV |
| TenStrip/10Eros-Max | 20.1B (podado) | no disponible | BF16 | no disponible | Modelo fuente B; aporta anatomía, poses y condicionamiento híbrido |
| MiniMaxAI/MiniMax-H3 | no disponible | no disponible | no disponible | MiniMax-H3 Community License | Modelo base upstream de la familia |

## Limitaciones y advertencias

- Licencia restrictiva: la MiniMax-H3 Community License restringe uso y distribución en la UE, Reino Unido, Estados Unidos y Corea del Sur; consultar el texto upstream antes de cualquier uso comercial.
- Es un merge experimental sin benchmarks publicados; no hay evidencia cuantitativa de calidad frente a los modelos fuente.
- El modelo A es INT8 y el denoising espectral mitiga pero no elimina el ruido de redondeo; pueden aparecer artefactos en detalles finos.
- No incluye turbo LoRA: requiere pasos base o aplicar un LoRA externo, lo que afecta a latencia.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación (aplicable a la generación de vídeo/audio).
- Repo de 61.4 GB con dos variantes de pesos; el almacenamiento y la descarga son considerables.
- Sin descargas ni likes en el momento de la ficha; proyecto sin validación comunitaria.
- El autor indica atribución a personajes transferidos desde LTX 2.3, Wan 2.2 y Krea 2 en el modelo 10Eros-Max; revisar implicaciones de derechos antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/EllipsesMark/Minimax-H3-SingularityV3-x-10ErosMax-Ref2VA
- Modelo fuente A: https://huggingface.co/DataifyResearch/Minimax-h3_Singularity_V3
- Modelo fuente B: https://huggingface.co/TenStrip/10Eros-Max
- Modelo base upstream: https://huggingface.co/MiniMaxAI/MiniMax-H3
