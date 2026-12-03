# mlx-community/Ming-Image-0.2-Design-Layer-8bit

## Resumen

Ming-Image-0.2-Design-Layer-8bit es una version cuantizada a 8 bits en formato MLX del modelo inclusionAI/Ming-Image-0.2-Design-Layer, desarrollado originalmente por InclusionAI y convertido por la comunidad mlx-community para su ejecucion en Apple Silicon. Se trata de un modelo de difusion de imagen a imagen especializado en descomposicion por capas: recibe un diseno plano o una ilustracion de personaje y lo separa en capas RGBA editables con canal alfa recto, ordenadas de la mas frontal a la mas trasera, junto con su propio compuesto.

La relevancia de esta version radica en que reduce el peso del repositorio de 49,8 GB (bf16) a 28,3 GB, permitiendo que un Mac nunca tenga que cargar los pesos en precision completa. La cuantizacion es solo de pesos (weight-only affine, group size 64) y afecta al MLLM, al conector y a la atencion y feed-forward del DiT, manteniendo en precision completa los routers del MoE, embeddings, normas, el vision tower, las cabezas de proyeccion, el VAE y las capas de condicionamiento del DiT.

La version 0.2 mantiene la arquitectura y configuracion de 0.1 (MLLM y VAE identicos byte a byte) pero reentrena el conector, los query tokens, las cabezas de proyeccion y el DiT. Anade descomposicion guiada por bounding boxes y rigging de personajes, ambas solicitadas en el texto del plan. La licencia es MIT, igual que los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion con DiT (S3-DiT) + MLLM con vision tower + VAE; MoE en el MLLM (bailingmm_moe_v2_lite) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (planes de texto de hasta 12 capas) |
| Tipos de cuantizacion | 8 bits (weight-only affine, group size 64); existe tier bf16 y tier 4 bits en la coleccion |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo combina un MLLM con vision tower que interpreta la imagen de entrada y el plan de texto, un conector que traduce esa representacion, y un DiT (S3-DiT) que genera las capas. El VAE y el MLLM son byte-identicos a la version 0.1; lo que se reentrena en 0.2 es el conector, los query tokens, las cabezas de proyeccion y el DiT. El MLLM emplea una arquitectura MoE (bailingmm_moe_v2_lite).

La cuantizacion se aplica solo a pesos: el MLLM a 8 bits, el conector y la atencion y feed-forward del DiT a 8 bits. Se mantienen en precision completa los routers del MoE, embeddings, normas, el vision tower, las cabezas de proyeccion, el VAE y las capas de condicionamiento del DiT. El DiT nunca baja de 8 bits. Cargar este repositorio produce parametros identicos bit a bit a cuantizar el snapshot bf16 en tiempo de carga, verificado para cada parametro. La conversion se hizo desde la revision upstream `8cee63bf`.

## Capacidades

- Descomposicion de disenos planos en capas RGBA editables con canal alfa recto, ordenadas de la mas frontal a la mas trasera.
- Generacion de un compuesto propio a partir de las capas descompuestas.
- Descomposicion guiada por bounding boxes: cada objeto descrito por una caja en coordenadas normalizadas 0-999 xyxy sale en su propia capa, con el fondo rellenado detras.
- Rigging de personajes: separacion de partes como pelo, ojos, cejas, boca, cabeza, torso, brazos, falda, piernas, pelo trasero y fondo, una por capa.
- Soporte de planes en texto plano con hasta 12 capas, descritas en palabras o mediante cajas.
- Procesamiento de imagen a imagen (pipeline image-to-image).
- Idiomas de trabajo: ingles y chino.

## Casos de uso

- Edicion de material de marketing: separar un cartel o pieza grafica en capas para retocar solo el texto o el fondo sin rehacer el diseno completo, gracias a la descomposicion con alfa recto.
- Preparacion de assets para animacion: usar el rigging de personajes para obtener cada parte del personaje en una capa independiente, lista para montar en un pipeline de animacion 2D.
- Extraccion de objetos concretos: indicar mediante bounding boxes los objetos de interes (por ejemplo, un producto y un jarrón) para aislarlos en capas limpias sobre fondo rellenado.
- Flujos de trabajo en Apple Silicon: integrar el modelo en aplicaciones Swift mediante MLXEngine y ming-image-swift, aprovechando que el tier de 8 bits evita cargar los 49,8 GB del bf16 en un Mac.
- Prototipado de herramientas de diseno grafico: construir un editor que reciba una imagen plana y devuelva una pila de capas RGBA editables con su compuesto, usando el plan de texto para controlar el numero y contenido de capas.
- Automatizacion de descomposicion de rotulacion y senaletica: procesar imagenes reales de carteles y obtener capas separadas por elemento, como demuestran los trabajos de evaluacion sobre imagenes de senaletica reales.

## Benchmarks y rendimiento

Resultados de PSNR de recomposicion (capas recompuestas frente a la entrada) publicados en la model card, comparando 0.1 con 0.2 en bf16, 8 bits y 4 bits:

| Trabajo | 0.1 | 0.2 bf16 | 0.2 8-bit | 0.2 4-bit |
|---|---|---|---|---|
| Customer spotlight, 512 | 28,1 dB | 29,3 | 29,3 | 29,4 |
| Keynote, 512 | 30,0 | 30,8 | 30,8 | 30,8 |
| Keynote, 1024 | 33,7 | 34,3 | 34,3 | 34,3 |
| Public sector, 512 | 29,8 | 30,9 | 30,8 | 30,9 |
| RBC photo, 512 (5 capas) | 24,4 | 25,8 | 26,7 | 26,4 |
| SNS, 512 | 31,3 | 32,2 | 32,0 | 32,0 |

En las tres muestras de 0.2 del upstream a 8 bits y bucket 512: las bounding boxes (5 objetos + fondo) colocan cada objeto solo en su capa con el fondo rellenado detras (0.1 ponia dos objetos en una capa y dejaba tres vacias); el rigging de personajes (11 partes) respeta el orden del plan (0.1 repite la figura completa en cada capa); el poster de 6 capas obtiene 25,1 dB de recomposicion (0.1: 24,2). En el trabajo RBC, a bf16 y 8 bits el titular cae en la capa del logo y el texto pequeno toma la capa del titular; el tier de 4 bits y 0.1 siguen el plan.

## Requisitos de hardware

- VRAM/memoria: medido en el tier 0.1 con formas de tensor identicas (M5 Max, `phys_footprint`, cache MLX limitada a 2 GB): 7,6 GB residentes tras la carga; pico de 28,4 GB a traves de 12 capas en el bucket 1024. MLXEngine declara 7,9 GB residentes mas 25,1 GB de activacion, admitido en un Mac de 48 GB.
- GPU: disenado para Apple Silicon (MLX); no se documentan GPU NVIDIA en la informacion disponible.
- Cabe en consumer: si, en Mac con memoria unificada suficiente (el ejemplo de 48 GB admite la declaracion de MLXEngine).
- Despliegue: MLXEngine y el paquete Swift ming-image-swift (0.5.0 y posteriores usan esta release por defecto); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ming-Image-0.2-Design-Layer-8bit (esta ficha) | no disponible | no disponible | PSNR de recomposicion 25,8-34,3 dB segun trabajo | MIT | MLX, 28,3 GB |
| Ming-Image-0.2-Design-Layer-bf16 | no disponible | no disponible | mismos PSNR de referencia en bf16 | MIT | MLX, 49,8 GB |
| Ming-Image-0.2-Design-Layer (upstream) | no disponible | no disponible | base de los tiers anteriores | MIT | Hugging Face |
| Ming-Image-0.2-Design (texto a imagen) | no disponible | no disponible | no disponible | MIT | MLX, bf16 |

No se dispone de datos de otros modelos de descomposicion por capas en la informacion proporcionada.

## Limitaciones y advertencias

- En el trabajo RBC a bf16 y 8 bits el modelo no sigue el plan: el titular cae en la capa del logo y el texto pequeno toma la capa del titular.
- Maximo de 12 capas por plan.
- Idiomas limitados a ingles y chino; los planes de texto deben redactarse en esos idiomas.
- La cuantizacion a 8 bits no degrada el PSNR de recomposicion frente a bf16 en los trabajos medidos, pero el tier de 4 bits muestra diferencias menores (por ejemplo, 26,4 frente a 26,7 dB en RBC).
- Los datos de memoria se midieron en el tier 0.1, no directamente en 0.2, aunque las formas de tensor son identicas.
- Requiere infraestructura Apple Silicon y MLX; no hay soporte documentado para CUDA.
- Licencia MIT permite uso comercial, pero se incluye la LICENSE del upstream y conviene revisarla.
- Riesgo de alucinacion en la interpretacion del plan: objetos o textos pueden asignarse a capas no previstas, como muestra el caso RBC.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/Ming-Image-0.2-Design-Layer-8bit
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer
- Licencia upstream: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer/blob/main/LICENSE
- Port Swift/MLX: https://github.com/xocialize/ming-image-swift
- Coleccion Ming-Image (MLX): https://huggingface.co/collections/mlx-community/ming-image-mlx-6ab8008988cbe1b217f90c61
- Tier bf16: https://huggingface.co/mlx-community/Ming-Image-0.2-Design-Layer-bf16
- Variante texto a imagen: https://huggingface.co/mlx-community/Ming-Image-0.2-Design-bf16
