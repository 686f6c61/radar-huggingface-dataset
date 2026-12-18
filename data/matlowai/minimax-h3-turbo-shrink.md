# MATLOWAI/minimax-h3-turbo-shrink

## Resumen

`MATLOWAI/minimax-h3-turbo-shrink` es un repositorio de adaptadores LoRA (no un modelo base) publicado por MATLOWAI para la familia MiniMax-H3, un modelo de generación de vídeo e imagen de 22B parámetros. El repositorio recopila deltas LoRA podados y destilados que se aplican sobre los checkpoints upstream de MiniMax-H3 (vídeo 22B, Pika Flex y HyperFlow 14B) para acelerar la inferencia, reducir el tamaño de los adaptadores y mejorar la nitidez del resultado.

La propuesta técnica del autor es el "pruning" de bloques tardíos: según la model card, seis de ocho LoRA Turbo de 1,87 GB presentan colapso a rango 1 (`PR = 1.00`) más allá del bloque 26, lo que permite recortar adaptadores de ~1,9 GB a unos pocos megabytes (por ejemplo, `ref2v_4s` de 1.866 MB a 3,94 MiB, una reducción de 477×) manteniendo el comportamiento. El repo ocupa 0,1 GB e incluye además utilidades de decodificación (`H3AntiBrickVAEDecode`) y guías de inferencia en ComfyUI.

Es relevante porque aborda dos cuellos de botella prácticos de los modelos de vídeo de 22B: el coste de almacenamiento y carga de LoRA de gran tamaño y los artefactos de decodificación del `ViT3DDecoder` de MiniMax-H3. No obstante, la documentación es una model card promocional con métricas autoinformadas y sin benchmarks estándar publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre el modelo base MiniMax-H3; no se especifica la arquitectura del base (DiT/vídeo generativo según el pipeline `text-to-video`) |
| Parametros totales | No disponible para el adaptador; el modelo base MiniMax-H3 se cita con 22B parámetros |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible de forma explícita; se menciona ejecución en modo `int8_convrot` con hooks dinámicos y pesos `bf16` en el checkpoint Pika |
| Idiomas soportados | No disponible |
| Licencia | `other` — `inherits-upstream-base-and-adapter-license` (hereda la licencia del modelo base y del adaptador upstream) |
| Formato de pesos | No disponible de forma explícita; se citan ficheros LoRA en `bf16` y modo `int8` |
| Tamano del repositorio | 0,1 GB |
| Pipeline | `text-to-video` |
| Libreria | `minimax-h3` |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado desde cero, sino un conjunto de adaptadores LoRA destilados y podados para MiniMax-H3. La model card describe un análisis de rango de los LoRA Turbo upstream: seis de ocho adaptadores de 1,87 GB alcanzan rango efectivo 1 (`PR = 1.00`) a partir del bloque 26, con un pico de "AdaLN kick" sin muestreo en los bloques 43–44. Sobre esa observación, el autor poda los bloques tardíos (por ejemplo, `B28–49` en `ref2v_4s`) y reduce el tamaño del adaptador en dos órdenes de magnitud.

El repo incluye varias familias de adaptadores: `MiniJerkGuide v2` (4,0 MiB, bloques 30+38+44, `strength=0.85`), el LoRA R1 `B28–49` (3,91 MiB), el adaptador Pika Flex R4 (21,4 MiB, frente a 1.956 MB del checkpoint completo) y un trío "Zero-Hook DeTangle" de 463 KiB que, según el autor, transfiere zero-shot entre cuatro paradigmas de destilación (LightX2V, FastVideo VSA, FastH3 8s v2 y HyperFlow 14B remapeado a 47 bloques). También se describe un decodificador VAE corregido (`H3AntiBrickVAEDecode`, ~15 ms en GPU float32) que corrige la rejilla de unpatchify `16×16` disjunta del `ViT3DDecoder` (`s16: 1.52 → 1.00`). No se detallan datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de vídeo texto-a-vídeo sobre MiniMax-H3 (22B), con etapas de muestreo reducidas (5 pasos en los experimentos citados).
- Aceleración de inferencia mediante LoRA destilados tipo Turbo y etapas LCM de 158 frames (`17×9+5`, `K=3`).
- Generación de vídeo en HD nativa 1280×704 (768p) con `hold=4` a 12 fps para anime y `hold=2` a 24 fps para fantasía live-action.
- Generación de imagen con MiniMax-H3 Image, con resultados citados a 4 MP y 9,44 MP (recortes 1:1).
- Aplicación de "DeRoPE" temporal para desenfocar/des-smear en HD nativa (se cita +30,9% de mejora en burst un-smearing con Pika Flex).
- Reparación de extremidades mediante máscara binaria `H3AutoBurstInpaintMask` (86–91 s, sin intervención humana).
- Integración con ComfyUI a través del nodo/paquete `ComfyUI-Dials`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo de texto.

## Casos de uso

- Prototipado rápido de vídeo texto-a-vídeo en ComfyUI: aplicar los LoRA podados sobre MiniMax-H3 permite iterar en 55–70 s por clip en HD 1280×704, frente a los tiempos de un checkpoint Turbo completo de 1,87 GB.
- Producción de anime a 12 fps: la combinación de `MiniJerkGuide v2` con la etapa LCM `hold=4` está orientada a clips de animación con contornos nítidos y sin "bricking" en la decodificación.
- Vídeo live-action de fantasía a 24 fps: la configuración `hold=2` y los sigmas manuales `0.65, 0.571429, 0.333333, 0.0` buscan clips de 70 s con mayor nitidez.
- Despliegue con restricciones de almacenamiento: al reducir adaptadores de ~1,9 GB a 3,9–21,4 MiB, el repo es adecuado para entornos donde el espacio en disco o el ancho de banda de carga de LoRA es limitado.
- Reparación de artefactos en vídeo generado: `H3AntiBrickVAEDecode` y `H3AutoBurstInpaintMask` permiten corregir rejillas de decodificación y extremidades defectuosas en postproceso.
- Generación de imagen de alta resolución: los adaptadores de MiniMax-H3 Image se citan para 4 MP y 9,44 MP, útil para flujos de imagen fija dentro del mismo pipeline.
- Investigación sobre poda de LoRA: el análisis de colapso a rango 1 y la transferencia zero-shot del trío DeTangle entre paradigmas de destilación son material de estudio para quien investigue compresión de adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, FVD, VBench, etc.) en la información disponible. La model card solo aporta métricas internas autoinformadas:

| Metrica (autoinformada) | Valor |
|---|---|
| Reduccion de tamano `ref2v_4s` `B28–49` R1 | 1.866 MB → 3,94 MiB (477×) |
| Reduccion Pika Flex R4 | 1.956 MB → 21,4 MiB (91×) |
| Aceleracion en modo `int8_convrot` con hooks dinamicos | 1,66× (`ref2v_4s`), 1,44× (Pika) |
| Mejora de nitidez en 10 escenas HD no vistas | +15% a +47% |
| Tiempo por clip HD 1280×704 | 55–58 s (rapido) / 70 s (ultra-crisp) |
| Reparacion de extremidades con mascara binaria | 86–91 s |
| Correccion de rejilla VAE (`s16`) | 1,52 → 1,00 |
| Mejora burst un-smearing con Pika Flex en 768p | +30,9% |

Estos números proceden exclusivamente del autor y no están verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El modelo base MiniMax-H3 tiene 22B parámetros, lo que sitúa la inferencia en `bf16` por encima de 40 GB de VRAM; no se detallan requisitos por cuantización.
- GPU recomendadas: no disponible. Por el tamaño del base, cabría esperar A100/H100 de 80 GB o GPUs de 48 GB, pero la información no lo confirma.
- ¿Cabe en GPU consumer? No disponible. El repo menciona ejecución en GPU float32 para el decodificador VAE (~15 ms), pero no especifica modelos de GPU.
- Opciones de despliegue: ComfyUI (paquete `ComfyUI-Dials`), modo `int8_convrot` con hooks dinámicos, y compatibilidad citada con LightX2V, FastVideo VSA, FastH3 8s v2 y HyperFlow 14B. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 55–70 s por clip HD 1280×704 según el autor; no se indica el hardware empleado para medir esos tiempos.

## Comparativa con modelos similares

No hay datos suficientes para comparar este repositorio con alternativas equivalentes, ya que se trata de adaptadores LoRA y no de un modelo base. La model card menciona otros repositorios de la misma colección Turbo Shrink para distintas familias (Ideogram 4.6, MOSS-Image, Krea 2, Z-Image, LTX-2.5, Qwen-Image 2.1, FLUX.2-Klein), pero no ofrece comparativas de rendimiento entre ellos.

| Modelo / repo | Parametros base | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `MATLOWAI/minimax-h3-turbo-shrink` | 22B (base MiniMax-H3) | No disponible | `other` (hereda upstream) | LoRA podados 0,46–21,4 MiB |
| `MATLOWAI/ltx-2.5-turbo-shrink` | 22B (LTX-2.5 audio-visual) | No disponible | No disponible | Misma colección, otro base |
| `MATLOWAI/qwen-image-2.1-turbo-shrink` | 32 bloques (Qwen-Image 2.1) | No disponible | No disponible | Misma colección, imagen |

## Limitaciones y advertencias

- La model card es promocional y contiene métricas autoinformadas sin verificación independiente ni benchmarks estándar.
- No se documentan datos de entrenamiento, composición del dataset ni proceso de destilación más allá de referencias a experimentos internos.
- La licencia `other` con `inherits-upstream-base-and-adapter-license` implica que el uso comercial depende de las condiciones del modelo base MiniMax-H3 y del adaptador upstream, que no se detallan en el repo; es necesario consultarlas antes de cualquier despliegue comercial.
- El repositorio no contiene pesos del modelo base: sin el checkpoint MiniMax-H3 correspondiente, los LoRA no son utilizables.
- No se especifican requisitos de hardware, cuantizaciones soportadas ni latencias por GPU, lo que dificulta planificar el despliegue.
- Las mejoras de nitidez y velocidad se miden sobre conjuntos internos ("10 escenas HD no vistas"), no sobre benchmarks públicos.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible.
- Idiomas soportados: no disponibles; el pipeline es texto-a-vídeo y no se detalla el soporte multilingüe de los prompts.
- El tamaño del repo (0,1 GB) y las descargas (855) indican un proyecto de investigación con adopción limitada; conviene validar su reproducibilidad antes de integrarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MATLOWAI/minimax-h3-turbo-shrink
- Space interactivo Turbo Shrink: https://huggingface.co/spaces/MATLOWAI/turbo-shrink
- Metodologia: https://huggingface.co/spaces/MATLOWAI/turbo-shrink#tab=t-method
- ComfyUI-Dials: https://github.com/matlowai/ComfyUI-Dials
- Codigo de investigacion DeTangle: https://github.com/matlowai/DeTangle
- Repositorios de la coleccion: `ideogram-4.6-turbo-shrink`, `moss-image-turbo-shrink`, `krea-2-turbo-shrink`, `z-image-turbo-shrink`, `ltx-2.5-turbo-shrink`, `qwen-image-2.1-turbo-shrink`, `flux2-klein-9b-turbo-shrink` (bajo https://huggingface.co/MATLOWAI/)
