# attention-is-all-i-want/Kimodo-SOMA-RP-v1.2-Lite-KO

## Resumen
Kimodo-SOMA-RP-v1.2-Lite-KO es un modelo de generacion de movimiento humano 3D en formato SOMA de 77 articulaciones, destilado a partir de nvidia/Kimodo-SOMA-RP-v1.2 por el usuario attention-is-all-i-want. Genera secuencias de movimiento a partir de texto en ingles y coreano, reduciendo el coste de inferencia del modelo original de 300 NFE a 8 NFE. Es relevante porque el Kimodo original exige un codificador de texto LLM2Vec-Llama-3-8B de 15,2 GB y entre 3 y 3,3 segundos por clip; esta version Lite sustituye ese codificador por Qwen3-Embedding-0.6B (1,37 GB) y alcanza unos 88-107 ms por clip a 4 segundos en BF16 con un pico de VRAM de 2,27-2,52 GB. El repo ocupa 4,8 GB y usa exclusivamente safetensors. La licencia es la NVIDIA Open Model License, con idiomas ingles y coreano y 0 descargas publicadas en el momento de la consulta.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion destilado (DMD2) con codificador de texto Qwen3-Embedding-0.6B; denoiser de movimiento segun Kimodo base |
| Parametros totales | No disponible (alcance de parametros sin verificar; tamano del repo 4,8 GB) |
| Parametros activos | No aplica (no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; soporta denoiser_dtype bfloat16 y float32 |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | NVIDIA Open Model License (other) |
| Formato de pesos | safetensors (100% safetensors, 0,00% test_content leak) |

## Arquitectura y entrenamiento
Modelo de generacion de movimiento 3D para esqueleto humano SOMA de 77 articulaciones, derivado por finetune y destilacion de nvidia/Kimodo-SOMA-RP-v1.2. La destilacion emplea DMD2 combinado con Multi-Scale Temporal Motion GAN, un esquema de 8-Step Secant sobre un rango temporal completo (T = 14-300) y un post-procesado de restricciones (Constrained/Foot-Skate Polish). El codificador de texto original LLM2Vec-Llama-3-8B se reemplaza por Qwen3-Embedding-0.6B, lo que permite prompts bilingues en ingles y coreano y reduce de forma drastica el consumo. Se reportan 0% de solapamiento de prompt y 0% de uso de movimiento ground truth con el split de benchmark oficial; los tres parametros de restriccion espacial de Kimodo (FullBody, Root2D, EndEffector) funcionan tal cual.

## Capacidades
- Generacion de movimiento humano 3D en texto a movimiento (text-to-motion) sobre esqueleto SOMA de 77 articulaciones.
- Salida como joints posados (posed_joints, forma (1, T, 77, 3)) con retorno en numpy.
- Prompts bilingues en ingles y coreano.
- Restricciones espaciales de Kimodo: FullBody, Root2D y EndEffector via constraint_lst.
- Sampling en 8 pasos con cfg_type nocfg.
- Post-procesado de suelo y reduccion de patinado de pies (post_processing=True).
- Integracion con la demo 3D interactiva de NVIDIA Kimodo (UI Viser, multi-prompt timeline, restricciones arrastrables).

## Casos de uso
- Animacion procedural de personajes en videojuegos: convertir prompts en coreano o ingles en clips de 3 segundos a 30 fps con 8 pasos de denoising y 88-107 ms por generacion.
- Previsualizacion en livestream de avatares virtuales: baja latencia y VRAM reducida (2,27-2,52 GB) permiten generar clips casi en tiempo real en una estacion de trabajo con una sola GPU.
- Investigacion comparativa de destilacion de modelos de difusion: el modelo sirve como referencia reproducible con codigo fuente en github.com/ptj0225/kimodo-distill.
- Generacion en local sin servidor de codificador de texto de 8B: la demo 3D web funciona directamente en localhost sin un backend separado, lo que simplifica prototipos en portatiles.
- Segmentos multi-accion en television o motion capture sintetizado: soporte de prompts multi-accion con precision de 80,4% en Multi R@3 y restricciones EndEffector/Root.
- Evaluacion academica con el Kimodo-Motion-Gen-Benchmark oficial: el modelo se evalua con el mismo dataset y metricas (R@3, FID, foot grounding) que el Kimodo original.
- Produccion de escenas con requisitos de suelo y contacto: la metrica de Contact 97,2% y Skate 4,09 cm/s es adecuada para caminatas, carreras y descansos en suelo.

## Benchmarks y rendimiento
Evaluado con el Kimodo-Motion-Gen-Benchmark oficial (22.474 casos, 3.383 prompts eliminados por solapamiento, 0,00% leakage, post_processing=False).

| Metrica (split oficial de contenido) | Kimodo-SOMA-RP-v1.2 (300 NFE, 8B) | Lite-KO (8 NFE, 0.6B) |
|---|---:|---:|
| Text-Following Accuracy (Overview R@3, mayor es mejor) | 79,8% | 80,6% |
| Single-Action (Single R@3) | 72,2% | 73,4% |
| Multi-Action (Multi R@3) | 81,8% | 80,4% |
| Motion Realism (FID, menor es mejor) | 0,037 | 0,043 |
| Foot Grounding Contact / Skate | 98,2% / 3,33 cm/s | 97,2% / 4,09 cm/s |
| Restricciones espaciales con texto (FB / EE / Root, menor es mejor) | 2,97 / 3,22 / 4,66 cm | 4,29 / 4,34 / 5,32 cm |
| Velocidad de generacion (clip de 4 s) | ~3.280 ms | ~88-107 ms (BF16) / ~120 ms (FP32) |
| Peak VRAM | ~17,2 GB | ~2,27-2,52 GB |

Split de repeticion (detalle publicado):

| Modelo | NFE | Overview R@3 / FID | Single R@3 / FID | Multi R@3 / FID |
|---|---:|---:|---:|---:|
| Kimodo-SOMA-RP-v1.2 oficial | 300 | 86,0% / 0,010 | 74,3% / 0,013 | 87,0% / 0,012 |
| Lite-KO (0% leak) | 8 | 81,1% / 0,021 | 71,3% / 0,020 | 81,2% / 0,021 |

## Requisitos de hardware
- VRAM pico reportado: ~2,27-2,52 GB en el modelo destilado, frente a ~17,2 GB del Kimodo original.
- Compatible con GPUs consumer de gama media y alta (RTX 3060 12 GB, RTX 4070, RTX 4090), ya que el pico de VRAM por generacion esta en torno a 2,5 GB; el repo completo ocupa 4,8 GB en disco.
- GPU de datacenter (A100, H100) no necesarias para el modelo Lite; el modelo base oficial si exige del orden de 17 GB.
- Opciones de despliegue: kimodo (install via pip git+https://github.com/nv-tlabs/kimodo.git), con load_kimodo_lite, y demo web local Viser en http://localhost:7860. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~88-107 ms por clip de 4 s en BF16, ~120 ms en FP32; en el base oficial ~3.280 ms.
- Denoiser: seleccion de dtype mediante denoiser_dtype bfloat16 o float32.

## Comparativa con modelos similares
| Modelo | Tamano aprox. | Pasos / cfg | Text encoder | Latencia (4 s) | VRAM pico | Licencia |
|---|---|---|---|---|---:|---|
| Kimodo-SOMA-RP-v1.2 (oficial) | 8B encoder + denoiser | 100 / CFG (300 NFE) | LLM2Vec-Llama-3-8B, 15,2 GB, solo EN | ~3.280 ms | ~17,2 GB | NVIDIA Open Model License |
| Kimodo-SOMA-RP-v1.2-Lite-KO | Qwen3-Embedding-0.6B + denoiser | 8 / nocfg (8 NFE) | Qwen3-Embedding-0.6B, 1,37 GB, EN+KO | ~88-107 ms | ~2,27-2,52 GB | NVIDIA Open Model License |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- El split de repeticion muestra caida de precision (Overview R@3 81,1% frente a 86,0%) y peor FID (0,021 frente a 0,010) respecto al modelo oficial.
- Restricciones espaciales con texto ligeramente peores: FB 4,29 frente a 2,97 cm, EE 4,34 frente a 3,22 cm, Root 5,32 frente a 4,66 cm.
- Foot grounding algo inferior: skate 4,09 cm/s frente a 3,33 cm/s.
- Solo ingles y coreano; no se ha entrenado para otros idiomas.
- Destilado a 8 pasos y nocfg: la trayectoria de denoising no es compatible con CFG; no se documenta si los pasos mayores a 8 mejoran la calidad.
- Licencia NVIDIA Open Model License con condiciones propias, no es Apache 2.0 ni MIT; revisar el archivo LICENSE antes de uso comercial.
- No se dispone de informacion sobre sesgos, contextos largos ni comportamientos fuera de distribucion.
- Requiere instalar el paquete kimodo y sus dependencias; el alcance de parametros no esta verificado y no se debe inferir tamano de pesos ni VRAM a partir de el.
- No se documenta soporte de herramientas como vLLM, llama.cpp, Ollama o TGI; el despliegue documentado es via kimodo y la demo Viser.

## Enlaces
- Hugging Face: https://huggingface.co/attention-is-all-i-want/Kimodo-SOMA-RP-v1.2-Lite-KO
- Modelo base: https://huggingface.co/nvidia/Kimodo-SOMA-RP-v1.2
- Codigo de entrenamiento, evaluacion y demo 3D: https://github.com/ptj0225/kimodo-distill
- Repo officiel Kimodo: https://github.com/nv-tlabs/kimodo
- Dataset de benchmark: https://huggingface.co/datasets/nvidia/Kimodo-Motion-Gen-Benchmark
- Licencia (NVIDIA Open Model License): archivo LICENSE del repo
- Demo web local: demo_lite.py dentro del snapshot del repo, en http://localhost:7860
