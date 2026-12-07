# mlx-community/Ming-Image-0.2-Design-Layer-8bit

## Resumen

Ming-Image-0.2-Design-Layer es un modelo de descomposicion de capas para diseno grafico desarrollado por inclusionAI (equipo asociado a Ant Group). Dada una imagen plana de diseno o una ilustracion de personaje, el modelo la separa en capas RGBA editables con canal alfa recto, ordenadas de la capa mas frontal a la mas trasera, y genera ademas su propio composite. Resuelve un problema clasico de los flujos de produccion grafica: recuperar estructura editable a partir de arte aplanado.

Esta ficha describe la variante `mlx-community/Ming-Image-0.2-Design-Layer-8bit`, una conversion pre-cuantizada a 8 bits en formato MLX para Apple Silicon, publicada por la comunidad mlx-community. No es un modelo nuevo: es el mismo modelo base de inclusionAI con pesos cuantizados, cargable mediante el port Swift/MLX `ming-image-swift`. El modelo combina un MLLM con torre de vision, un conector, cabezas de proyeccion y un DiT de difusion (arquitectura S3-DiT), con un VAE para la decodificacion de imagen.

La version 0.2 mantiene arquitectura y configuraciones de 0.1, con MLLM y VAE identicos byte a byte, y reentrena el conector, los query tokens, las cabezas de proyeccion y el DiT. Las novedades son la descomposicion guiada por bounding boxes y la descomposicion para rigging de personajes, ambas solicitadas en el texto del plan. El repo ocupa 28,3 GB frente a los 49,8 GB de la version bf16, lo que permite usar el modelo en un Mac sin mantener los pesos completos en precision nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLLM con torre de vision + conector + DiT de difusion (S3-DiT) + VAE |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el tag indica variante MoE, sin cifras publicadas) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (esta variante); existen tiers bf16 y 4 bits en la coleccion |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un pipeline de dos etapas. Un MLLM con torre de vision interpreta la imagen de entrada y el plan en texto que describe las capas deseadas; un conector y cabezas de proyeccion transforman esa representacion en el condicionamiento que consume el DiT de difusion, encargado de generar cada capa RGBA. Un VAE cierra el pipeline para la decodificacion de imagen. El tag del repositorio identifica la variante `bailingmm_moe_v2_lite`, lo que sugiere un MLLM de tipo mixture-of-experts, aunque no se publican cifras de parametros.

En cuanto a entrenamiento, la model card indica que en 0.2 se reentrenan el conector, los query tokens, las cabezas de proyeccion y el DiT, mientras que el MLLM (con su torre de vision) y el VAE son identicos a 0.1. No se especifican volumen de tokens, composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable es la descomposicion guiada por bounding boxes en coordenadas normalizadas 0-999 `xyxy` y la descomposicion por partes para rigging de personajes, con un maximo de 12 capas por plan.

La cuantizacion de esta variante es weight-only affine con group size 64: MLLM a 8 bits, conector y atencion y feed-forward del DiT a 8 bits. Se mantienen en precision completa los routers MoE, embeddings, norms, la torre de vision, las cabezas de proyeccion, el VAE y las capas de condicionamiento del DiT. El DiT nunca baja de 8 bits. Segun la model card, cargar este repo produce parametros bit-identicos a cuantizar el snapshot bf16 en tiempo de carga, verificado para cada parametro.

## Capacidades

- Descomposicion de imagenes planas de diseno en capas RGBA editables con canal alfa recto, ordenadas de frontal a trasera.
- Generacion de un composite propio a partir de las capas producidas.
- Descomposicion guiada por bounding boxes: cada objeto descrito con una caja en coordenadas normalizadas 0-999 `xyxy` sale en su propia capa, con el fondo rellenado detras.
- Descomposicion para rigging de personajes: separacion por partes (pelo, ojos, cejas, boca, cabeza, torso, brazos, falda, piernas, pelo trasero, fondo).
- Interpretacion de planes en texto plano que describen cada capa en palabras o mediante cajas, con hasta 12 capas.
- Procesamiento de imagenes en buckets de 512 y 1024.
- Soporte de los idiomas ingles y chino en el texto del plan.
- No se documentan capacidades de tool calling, agentes ni modos de razonamiento explicito.

## Casos de uso

- Recuperacion de arte editable en estudios de diseno: a partir de un poster o pieza aplanada exportada como PNG, el modelo separa titulares, elementos graficos y fondo en capas RGBA que el disenador puede retocar en su herramienta habitual, evitando reconstruir la pieza a mano.
- Preparacion de assets para animacion de personajes: la descomposicion por rigging entrega las partes del personaje en capas independientes, listas para un pipeline de rigging 2D o para animacion por huesos en herramientas tipo Spine o After Effects.
- Segmentacion dirigida por especificacion: cuando el equipo sabe que objetos quiere aislar, un plan con bounding boxes normalizadas permite extraer cada objeto en su capa con el fondo rellenado detras, util para catalogos de producto o material de marketing.
- Localizacion de creatividades: al separar el texto del fondo y de los elementos graficos, el equipo puede sustituir titulares por sus traducciones sin rehacer la pieza, lo que encaja con los idiomas ingles y chino soportados.
- Automatizacion en macOS para equipos creativos: con el port Swift/MLX, el modelo se integra en herramientas nativas de Apple Silicon y procesa lotes de imagenes en local, sin depender de servicios en la nube ni enviar material confidencial fuera del equipo.
- Prototipado e investigacion en descomposicion de imagenes: el modelo sirve como referencia para experimentos de layer decomposition y para comparar tiers de cuantizacion (bf16, 8 bits, 4 bits) sobre el mismo pipeline.
- Generacion de maquetas editables a partir de capturas o fotos de carteleria: la model card documenta descomposiciones de carteles reales, lo que respalda su uso para digitalizar material fisico en capas.

## Benchmarks y rendimiento

La model card publica el PSNR de recomposicion (capas reensambladas frente a la entrada) sobre seis descomposiciones de carteles reales, con el mismo ruido semillado y el mismo scorer, comparando 0.1 con los tiers de 0.2:

| Trabajo | 0.1 | 0.2 bf16 | 0.2 8 bits | 0.2 4 bits |
|---|---|---|---|---|
| Customer spotlight, 512 | 28,1 dB | 29,3 | 29,3 | 29,4 |
| Keynote, 512 | 30,0 | 30,8 | 30,8 | 30,8 |
| Keynote, 1024 | 33,7 | 34,3 | 34,3 | 34,3 |
| Public sector, 512 | 29,8 | 30,9 | 30,8 | 30,9 |
| RBC photo, 512 (5 capas) | 24,4 | 25,8 | 26,7 | 26,4 |
| SNS, 512 | 31,3 | 32,2 | 32,0 | 32,0 |

0.2 recompone mejor que 0.1 en todos los trabajos y en todos los tiers. En el poster de seis capas de los ejemplos upstream, el 8 bits alcanza 25,1 dB frente a 24,2 de 0.1. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, lo cual es esperable en un modelo de imagen.

## Requisitos de hardware

- Repo de 28,3 GB en disco para el tier de 8 bits; el tier bf16 ocupa 49,8 GB.
- Memoria residente tras la carga: 7,6 GB medidos en el tier 0.1 (formas de tensor identicas) en un M5 Max, con `phys_footprint` y cache MLX limitada a 2 GB.
- Pico de memoria: 28,4 GB procesando 12 capas en el bucket de 1024. MLXEngine declara 7,9 GB residentes mas 25,1 GB de activacion, admitido en un Mac de 48 GB.
- Hardware objetivo: Apple Silicon. El port de referencia es `ming-image-swift` (Swift/MLX), version 0.5.0 o posterior, que usa este release por defecto.
- No se documenta soporte para GPU NVIDIA ni para vLLM, llama.cpp, Ollama o TGI; el pipeline es `image-to-image` con `diffusers` y libreria `mlx`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ming-Image-0.2-Design-Layer (8 bits, MLX) | Descomposicion en capas RGBA, MLLM + DiT | no disponible | no disponible | MIT | Hugging Face, MLX para Apple Silicon |
| Ming-Image-0.2-Design-Layer (bf16) | Igual, sin cuantizar | no disponible | no disponible | MIT | Hugging Face, 49,8 GB |
| Ming-Image-0.2-Design (text-to-image) | Generacion de imagen | no disponible | no disponible | MIT | Hugging Face, MLX |
| Ming-Image-0.2-Design-Layer 0.1 | Version anterior | no disponible | no disponible | MIT | Hugging Face |

Las alternativas mas cercanas son las otras variantes del mismo modelo y su version anterior. No se dispone de datos publicados de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- En uno de los seis trabajos de la model card (la foto RBC), el plan no se sigue en bf16 y 8 bits: el titular cae en la capa del logo y el texto pequeno ocupa la capa del titular. El tier de 4 bits y la version 0.1 si siguen el plan en ese caso.
- En el bucket de 1024, el modelo devuelve ocasionalmente la capa mas trasera parcialmente transparente (uno de cada cuatro seeds en un poster con un plan escueto de tres capas); no ocurre a 512 ni en 0.1. Cambiar de seed, bajar a 512 o usar el composite del modelo evita el problema.
- Maximo de 12 capas por plan; los planes se interpretan en texto plano y la calidad depende de lo bien especificadas que esten las capas.
- Idiomas soportados limitados a ingles y chino para el texto del plan.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones publicadas de fidelidad semantica de las capas mas alla del PSNR de recomposicion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia MIT, que permite uso comercial; el repo incluye la LICENSE upstream. Conviene verificar los terminos del modelo base inclusionAI por si hubiera condiciones adicionales no reflejadas en el tag.
- Dependencia del ecosistema Apple Silicon y del port Swift/MLX; no hay rutas de despliegue documentadas para GPU NVIDIA ni servidores Linux.
- El modelo es de imagen: no debe evaluarse con criterios de modelos de lenguaje (razonamiento, codigo, matematicas).

## Enlaces

- Repo de esta variante: https://huggingface.co/mlx-community/Ming-Image-0.2-Design-Layer-8bit
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer
- Licencia upstream: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer/blob/main/LICENSE
- Tier bf16: https://huggingface.co/mlx-community/Ming-Image-0.2-Design-Layer-bf16
- Variante text-to-image: https://huggingface.co/mlx-community/Ming-Image-0.2-Design-bf16
- Coleccion Ming-Image (MLX): https://huggingface.co/collections/mlx-community/ming-image-mlx-6ab8008988cbe1b217f90c61
- Port Swift/MLX: https://github.com/xocialize/ming-image-swift
