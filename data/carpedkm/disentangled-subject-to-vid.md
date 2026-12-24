# carpedkm/disentangled-subject-to-vid

## Resumen

`carpedkm/disentangled-subject-to-vid` es un conjunto de adaptadores LoRA para generación de vídeo condicionada por un sujeto (subject-to-video) y por prompt textual, publicados como material complementario del proyecto ECCV 2026 "Learning Zero-Shot Subject-Driven Video Generation Using 1% Compute". El autor, carpedkm, distribuye pesos de adaptador para tres backbones distintos: CogVideoX-5B, Wan2.1-T2V-1.3B y Wan2.2-TI2V-5B, de modo que el mismo método se aplica sobre arquitecturas de difusión de vídeo de escalas y familias diferentes.

La propuesta técnica es un entrenamiento de bajo coste (el autor lo cifra en un 1 % del cómputo habitual) que permite, a partir de una única imagen de referencia del sujeto y un texto, generar vídeos donde ese sujeto aparece en escenas y movimientos nuevos sin reentrenar el modelo base. El repositorio contiene únicamente los pesos de adaptador (1,3 GB en total), no los modelos base, que deben obtenerse por separado bajo sus propias licencias.

Es relevante porque demuestra que la adaptación LoRA sobre modelos de difusión de vídeo abiertos puede lograr condicionamiento por sujeto con presupuestos de entrenamiento muy reducidos, y porque ofrece una receta reproducible (código de entrenamiento e inferencia en GitHub) para tres backbones con configuraciones de inferencia concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre modelos de difusión de vídeo transformer (CogVideoX-5B, Wan2.1-T2V-1.3B, Wan2.2-TI2V-5B) |
| Parametros totales | No disponible para los adaptadores de forma individual; el repo ocupa 1,3 GB. Backbones: 5B (CogVideoX-5B), 1,3B (Wan2.1-T2V-1.3B) y 5B (Wan2.2-TI2V-5B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de vídeo; la ventana relevante es el número de frames: 49 o 81 según backbone) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (condicionamiento textual vía prompt; no se documenta cobertura idiomática) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptadores LoRA: `pytorch_lora_weights_transformer.safetensors`, `adapter.safetensors`, `step-5200.safetensors`) |

Detalle de los adaptadores publicados:

| Backbone | Adaptador | Rank | Preset de inferencia |
|---|---|---|---|
| CogVideoX-5B | `cogvideox/checkpoint-4000/pytorch_lora_weights_transformer.safetensors` | 128 | 720 × 480, 49 frames, LoRA alpha 64 |
| Wan2.1-T2V-1.3B | `wan21/adapter.safetensors` | 32 | 832 × 480, 81 frames, image guidance 1.0 y text guidance 4.0 |
| Wan2.2-TI2V-5B | `wan22/step-5200.safetensors` | 32 | 1280 × 704, 81 frames, image guidance 2.5 y text guidance 5.0 |

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre backbones de difusión de vídeo con columna vertebral transformer. El método es específico por backbone: CogVideoX emplea una receta de entrenamiento conjunta con un tamaño de dataset fijo; Wan2.1 añade un latente de referencia a la entrada; y Wan2.2 utiliza el mecanismo nativo de guiado por primer frame de TI2V. En los tres casos el condicionamiento se construye con una imagen del sujeto más un prompt de texto, y el adaptador LoRA modula los pesos del transformer para que el sujeto de referencia se preserve en el vídeo generado.

El autor indica que el entrenamiento se realizó con aproximadamente un 1 % del cómputo de referencia (de ahí el título del proyecto), lo que sitúa el interés del trabajo en la eficiencia del procedimiento más que en el volumen de datos. No se proporcionan en la información disponible el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO (en modelos de difusión de vídeo no es el mecanismo habitual). Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de vídeo condicionada por sujeto: a partir de una imagen de referencia y un prompt textual, produce un vídeo donde el sujeto aparece en una escena o acción nueva (subject-to-video zero-shot).
- Generación image-to-video: el pipeline declarado es `image-to-video`, con guiado por imagen de referencia o primer frame según el backbone.
- Control mediante prompt textual: el texto dirige la acción y el escenario (por ejemplo, "A toy car driving along the coast" o "A fox walking in the moonlight").
- Resoluciones y duraciones configurables por preset: hasta 1280 × 704 con 81 frames en Wan2.2-TI2V-5B, 832 × 480 con 81 frames en Wan2.1-T2V-1.3B y 720 × 480 con 49 frames en CogVideoX-5B.
- Guiado dual (image guidance y text guidance) con valores recomendados por backbone.
- Verificación de integridad de los adaptadores mediante SHA-256 (`SHA256SUMS`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento.

## Casos de uso

- Publicidad y marketing de producto: introducir una imagen de un producto concreto y generar clips donde ese producto aparece en distintos entornos y movimientos, manteniendo su identidad visual gracias al condicionamiento por sujeto del adaptador.
- Prototipado de vídeo para preproducción: generar planos de prueba con un personaje o vehículo concreto a partir de una sola imagen de referencia, útil para previsualizar secuencias antes de rodar o animar.
- Contenido para redes sociales a partir de una foto: convertir una imagen de un objeto o mascota en un vídeo corto animado con una acción descrita por prompt, con resoluciones de hasta 1280 × 704 en el preset de Wan2.2.
- Animación de personajes en proyectos creativos: usar el adaptador de Wan2.1-T2V-1.3B, el backbone más ligero (1,3B), para iterar rápido en máquinas con menos VRAM antes de pasar a los presets de mayor resolución.
- Investigación en generación de vídeo condicionada: servir como referencia reproducible para comparar recetas de condicionamiento (latente de referencia en Wan2.1 frente a guiado por primer frame en Wan2.2) con el código de entrenamiento e inferencia publicado.
- Demostraciones y aplicaciones interactivas: integrar el pipeline `s2v.py infer` en una herramienta que reciba una imagen y un prompt y devuelva un MP4, verificando el digest SHA-256 del adaptador en la descarga automática.
- Evaluación comparativa de backbones: ejecutar el mismo prompt y la misma imagen sobre CogVideoX-5B, Wan2.1-T2V-1.3B y Wan2.2-TI2V-5B para medir fidelidad al sujeto y calidad temporal entre familias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de orden de magnitud, los backbones son de 1,3B (Wan2.1-T2V-1.3B) y 5B (CogVideoX-5B y Wan2.2-TI2V-5B), y la generación de vídeo a 81 frames y 1280 × 704 exige bastante más memoria que la inferencia de texto de esos mismos tamaños; no se dan cifras oficiales.
- GPU recomendadas: no disponible. No se especifican modelos de GPU en la documentación.
- Cabe en GPU de consumo: no disponible. El backbone Wan2.1-T2V-1.3B es el candidato más plausible por tamaño, pero no hay confirmación en la información disponible.
- Opciones de despliegue: el proyecto proporciona su propio script `s2v.py` (comandos `infer --model cogvideox|wan21|wan22 --image ... --prompt ... --output ...`) y descarga automática del adaptador con verificación SHA-256. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusión de vídeo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este adaptador ni de alternativas comparables en la información proporcionada. La comparación posible se limita a los tres backbones que el propio repositorio soporta:

| Backbone | Parametros | Resolucion / frames del preset | Rank LoRA | Guiado |
|---|---|---|---|---|
| CogVideoX-5B | 5B | 720 × 480, 49 frames | 128 (alpha 64) | No especificado |
| Wan2.1-T2V-1.3B | 1,3B | 832 × 480, 81 frames | 32 | image 1.0 / text 4.0 |
| Wan2.2-TI2V-5B | 5B | 1280 × 704, 81 frames | 32 | image 2.5 / text 5.0 |

No hay datos de benchmarks, licencia ni calidad comparada para establecer una comparativa con otros métodos de subject-to-video.

## Limitaciones y advertencias

- El repositorio contiene solo pesos de adaptador: es imprescindible descargar los modelos base (THUDM/CogVideoX-5b, Wan-AI/Wan2.1-T2V-1.3B, Wan-AI/Wan2.2-TI2V-5B) bajo sus propios términos, que no se detallan aquí.
- La licencia de este repositorio figura como no disponible, por lo que no puede asumirse uso comercial sin consultar al autor y a las licencias de los backbones.
- Requiere el código del proyecto (GitHub `carpedkm/disentangled-subject-to-vid`) para el condicionamiento por imagen de referencia y las implementaciones del transformer; no es un modelo autónomo de un solo archivo.
- El método es específico por backbone: cada adaptador solo funciona con su modelo base correspondiente y con el preset de inferencia indicado (resolución, frames, guiado y alpha).
- No se documentan sesgos, cobertura idiomática ni tasas de alucinación; al ser un modelo de generación de vídeo, los riesgos habituales son de fidelidad al sujeto, artefactos temporales y contenido no deseado según el prompt.
- El proyecto se presenta como material de investigación (ECCV 2026), con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- No se proporcionan requisitos de hardware ni cifras de latencia, lo que dificulta planificar despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/carpedkm/disentangled-subject-to-vid
- Paper (arXiv:2504.17816): https://arxiv.org/abs/2504.17816
- Código y recetas de entrenamiento: https://github.com/carpedkm/disentangled-subject-to-vid
- Página del proyecto: https://carpedkm.github.io/projects/disentangled_sub/
- Modelo base CogVideoX-5B: https://huggingface.co/THUDM/CogVideoX-5b
- Modelo base Wan2.1-T2V-1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Modelo base Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
