# AbstractPhil/unified-flow-dit-coco256-lucia-0.8b-scene-doc-v2

## Resumen

`unified-flow-dit-coco256-lucia-0.8b-scene-doc-v2` es un checkpoint de investigacion para generacion de imagen a texto (text-to-image) publicado por el usuario AbstractPhil dentro del ecosistema AbstractEyes / geofractal. Se trata de un modelo de difusion basado en transformer (DiT) entrenado con rectified flow sobre imagenes de 256x256 pixeles procedentes del dataset COCO, empaquetado con soporte nativo de Hugging Face `AutoModel` mediante `trust_remote_code=True`.

El modelo forma parte de una comparativa interna denominada "C003 Flagship Showdown", en la que se evaluan distintas variantes arquitectonicas. Esta version concreta, etiquetada como `coco256_lucia_08b_v12_scene_doc_v2`, incorpora innovaciones tecnicas poco habituales: RoPE axial 2D con frecuencias irracionales (GoldenIrrational), atencion hibrida alternando modos chordal y softmax, y una atencion cruzada rotatoria llamada FIND. Pese al sufijo "0.8b" del nombre, el checkpoint real contiene 84.451.364 parametros (unos 84 millones), lo que sugiere que el sufijo hace referencia a la configuracion del experimento y no al numero de parametros del modelo.

Es relevante ahora como material de investigacion reproducible: el autor publica la procedencia completa (VAE, text encoder, optimizador, sampler), lo que permite auditar el pipeline. No obstante, las metricas de evaluacion estan marcadas como no disponibles, por lo que no debe considerarse un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UnifiedFlowDiT (DiT de 12 capas, d=512, h=8) con RoPE axial 2D GoldenIrrational y atencion hibrida chordal/softmax |
| Parametros totales | 84.451.364 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de 256 tokens x 128 dimensiones en el espacio latente) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16/fp32) |
| Idiomas soportados | no disponible (el text encoder subyacente es Qwen3.5-0.8B, multilingue, pero no se documenta el soporte efectivo) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers con custom_code) |

## Arquitectura y entrenamiento

El tronco es un `UnifiedFlowDiT` de 12 capas con dimension 512 y 8 cabezas de atencion. Emplea RoPE axial 2D con frecuencias irracionales ("GoldenIrrational") y alterna capas de atencion chordal y softmax (configuracion `Golden_HybridChordal`). La atencion cruzada utiliza un mecanismo rotatorio denominado `FIND`, aplicado en las capas [1, 3, 5, 7, 9, 11]. El VAE es el de `black-forest-labs/FLUX.2-klein-4B` (latente 32x32x32, parches 2x2 que producen 256 tokens de 128 dimensiones), y el text encoder es `Qwen/Qwen3.5-0.8B` con un LoRA (`AbstractPhil/qwen3.5-0.8b-think-symbolic-image`) que proyecta a `cond_dim=1024`.

El entrenamiento se realizo con rectified flow sobre imagenes RGB de 256x256 de COCO, durante 4000 pasos y 730,8 segundos de tiempo de pared. El optimizador es un AdamW con alcance matricial auditado (`F12`), con weight decay 0.1 en transporte y readout y 0.0 en normas, sesgos y compuertas. Se aplica EMA parcial (`pHEMA`, g=8) y GEMMs en bf16 con logits de atencion forzados a fp32. El sampler documentado es un midpoint de 25 pasos con CFG=3.0. Destaca el uso de etiquetas think en el text encoder LoRA, segun la model card.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) a resolucion 256x256.
- Generacion condicionada por prompts textuales procesados mediante Qwen3.5-0.8B + LoRA.
- Muestreo con classifier-free guidance (CFG) configurable, con valores documentados de 1.0 y 3.0.
- Sampler midpoint de 25 pasos integrado en el ejemplo de inferencia.
- Decodificacion de latentes a PNG mediante `AutoencoderKLFlux2`.
- Capacidad de ablacion y sustitucion de facetas (documentada en las muestras de la model card), orientada a experimentacion.
- Soporte de `trust_remote_code` para cargar el modelo con `AutoModel`.
- No se documenta soporte de tool calling, agentes, vision de entrada ni audio.

## Casos de uso

- Investigacion en arquitecturas DiT: el checkpoint permite reproducir y auditar variantes de atencion hibrida (chordal/softmax) y RoPE GoldenIrrational en un entorno controlado de 256x256.
- Estudio de mecanismos de atencion cruzada: el esquema FIND en capas alternas se puede aislar para comparar su efecto frente a atencion cruzada estandar.
- Experimentos de ablacion de facetas: las muestras de sustitucion de facetas de la model card indican que el modelo esta pensado para probar intervenciones sobre el espacio latente.
- Generacion de imagenes de baja resolucion para prototipado rapido: 256x256 es suficiente para maquetas y pruebas de concepto donde no se requiere calidad final.
- Benchmarking interno de text encoders: al usar Qwen3.5-0.8B + LoRA, sirve para comparar el efecto de distintos encoders en un mismo tronco DiT.
- Docencia y divulgacion: un modelo de 84 millones de parametros con procedencia documentada es adecuado para explicar pipelines de difusion en cursos y talleres.
- Reproduccion de experimentos: el ledger `AbstractEyes/gemini-mind` (C003) permite replicar la configuracion exacta de entrenamiento.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion, pero todos los valores estan marcados como no disponibles:

| Metrica | Valor |
|---|---|
| Held-out validation velocity MSE (menor es mejor) | no disponible |
| FID (CFG=1.0 / CFG=3.0) | no disponible / no disponible |
| KID (CFG=3.0) | no disponible |
| CLIP Score (CFG=1.0 / CFG=3.0) | no disponible / no disponible |
| Caption grounding (own - shuffled, CFG=3.0) | no disponible |
| Pasos de entrenamiento / tiempo de pared | 4000 pasos / 730,8 s |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 84,4 millones de parametros en bf16, el tronco ocupa aproximadamente 0,17 GB; sumando el VAE FLUX.2-klein-4B y el text encoder Qwen3.5-0.8B, el total puede situarse en el rango de 3 a 6 GB, aunque no se documenta una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM deberia bastar para el pipeline completo; una RTX 3060 o superior es suficiente.
- Cabe en GPU de consumo: si, previsiblemente en modelos con 8 GB o mas, aunque no se confirma en la documentacion.
- Opciones de despliegue: `transformers` con `AutoModel` y `trust_remote_code=True`; el ejemplo `example_inference.py` del repositorio es el punto de entrada documentado. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el tiempo de entrenamiento (730,8 s para 4000 pasos) no es extrapolable a inferencia.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este checkpoint, por lo que la comparacion se limita a caracteristicas estructurales. Los modelos alternativos citados son referencias del ecosistema, no necesariamente equivalentes:

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| unified-flow-dit-coco256-lucia-0.8b-scene-doc-v2 | 84,4 M | 256x256 | MIT | Hugging Face (0 descargas) |
| FLUX.2-klein-4B (VAE usado) | 4 B (VAE) | no disponible | no disponible | Hugging Face |
| Qwen3.5-0.8B (text encoder usado) | 0,8 B | no disponible | no disponible | Hugging Face |

No se conocen modelos directamente comparables de la misma familia geofractal con metricas publicadas. La comparacion de rendimiento con alternativas como Stable Diffusion o FLUX no es posible sin datos de FID, KID o CLIP.

## Limitaciones y advertencias

- Ausencia total de metricas: FID, KID, CLIP y caption grounding estan marcados como no disponibles, lo que impide evaluar la calidad real de las imagenes generadas.
- Resolucion limitada: solo genera imagenes de 256x256, insuficiente para la mayoria de aplicaciones de produccion.
- Modelo de investigacion: forma parte de una comparativa interna ("Flagship Showdown") y no esta pensado como producto final.
- Requiere `trust_remote_code=True`: la carga ejecuta codigo personalizado del autor, lo que implica un riesgo de seguridad que debe evaluarse antes de usarlo en entornos sensibles.
- Dependencias pesadas: necesita el VAE de FLUX.2-klein-4B y el text encoder Qwen3.5-0.8B con un LoRA especifico, lo que complica el despliegue.
- Idiomas no documentados: aunque el text encoder es multilingue, no se especifica el soporte efectivo de prompts en castellano ni en otros idiomas.
- Riesgo de alucinacion visual: como todo modelo generativo, puede producir imagenes que no se correspondan fielmente con el prompt; sin metricas de grounding no es posible cuantificarlo.
- Sesgos: el entrenamiento sobre COCO puede heredar sesgos de representacion del dataset, aunque no se documentan analisis al respecto.
- Licencia MIT: permite uso comercial, pero al depender de componentes de terceros (FLUX.2-klein-4B, Qwen3.5-0.8B) deben revisarse las licencias de esos componentes por separado.
- Sin adopcion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/AbstractPhil/unified-flow-dit-coco256-lucia-0.8b-scene-doc-v2
- Repositorio fuente: https://github.com/AbstractEyes/geofractal (ruta `src/geofractal/model/unified_flow_dit/`)
- Ledger de investigacion: `AbstractEyes/gemini-mind` (C003)
- VAE: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Text encoder: https://huggingface.co/Qwen/Qwen3.5-0.8B
- LoRA del text encoder: https://huggingface.co/AbstractPhil/qwen3.5-0.8b-think-symbolic-image
- Script de inferencia: `example_inference.py` en el repositorio del modelo
