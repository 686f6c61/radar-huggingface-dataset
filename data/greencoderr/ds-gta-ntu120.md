# greenCodeRr/DS-GTA-NTU120

## Resumen

DS-GTA (Dual-Stream Graph Token Alignment) es un modelo de representación de esqueletos humanos para reconocimiento de acciones, desarrollado por MD Nurul Islam, Hirokazu Madokoro y Stephanie Nix en la Graduate School of Software and Information Science de la Iwate Prefectural University. Se publica como Fase 1 del proyecto PGMT y se describe en el articulo "Render-Free Kinematic Grounding: Label-Free Dual-Stream Alignment for Zero-Shot and Self-Supervised Skeleton Representation" (AROB 2027).

El modelo resuelve el problema de obtener representaciones utiles de esqueletos 3D sin necesidad de etiquetas de accion ni renderizado de imagenes: alinea un codificador hipergrafo espacio-temporal de 4 canales (MS-HyperTR-ST) con los codificadores visuales congelados DINOv2-ViT-L/14 y SigLIP-L-384. En inferencia solo se conserva el codificador de esqueletos (28,47 M de parametros en checkpoints EMA), que opera directamente sobre coordenadas de articulaciones 3D y produce 24 tokens con anclaje en partes del cuerpo, ademas de embeddings geometricos y semanticos desacoplados.

Su relevancia practica es la eficiencia: en una RTX 4070 alcanza 145,0 Hz (6,90 ms) con 183,2 MB de VRAM, frente a los 191,6 ms y 15,5 GB de SkeletonLLM en una RTX 4090. Esta pensado para escenarios de zero-shot learning, self-supervised learning y embodied AI sobre el dataset NTU RGB+D 120.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hipergrafo espacio-temporal factorizado de 4 canales (MS-HyperTR-ST), alineado offline con DINOv2-ViT-L/14 y SigLIP-L-384 congelados |
| Parametros totales | 28.471.838 (28,47 M) en los checkpoints de inferencia |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana temporal de T=6 pasos, 20 ventanas (W=20), 2 sujetos (M=2) y 25 articulaciones (V=25); no es un contexto de texto |
| Tipos de cuantizacion | No disponible (checkpoints en float32 y ejecucion BF16 reportada) |
| Idiomas soportados | No aplica (modelo de esqueletos, sin entrada ni salida de texto); el texto solo se usa offline para los prototipos SigLIP |
| Licencia | other (Copyright 2026 MD Nurul Islam, todos los derechos reservados; requiere licencia academica de NTU RGB+D 120) |
| Formato de pesos | PyTorch `.pth` (float32, EMA) y `.pt` para los prototipos de texto; no hay GGUF ni safetensors |

## Arquitectura y entrenamiento

El codificador MS-HyperTR-ST procesa una entrada cinematica de 4 canales con forma `(B, T=6, C_streams=4, W=20, M=2, V=25, 3)`, es decir, secuencias de coordenadas 3D de 25 articulaciones para hasta dos sujetos. La factorizacion espacio-temporal y el uso de hipergrafos permiten modelar relaciones de orden superior entre articulaciones y entre ventanas temporales, en lugar de las aristas por pares de un grafo convencional.

El entrenamiento es self-supervised y zero-shot respecto a etiquetas de accion: durante la pre-fase se alinea la salida del codificador de esqueletos con los embeddings de los codificadores visuales congelados DINOv2-ViT-L/14 (304,37 M) y SigLIP-L-384 (316,28 M). En inferencia se descartan todas las entradas RGB, los codificadores visuales y los modulos auxiliares de preentrenamiento (10,55 M). La salida son 24 tokens con forma `(B, 6, 4, 1024)` mas dos embeddings de 1024 dimensiones: `z_geo` (geometrico) y `z_sem` (semantico). Para la evaluacion zero-shot se emplean prototipos de texto de SigLIP-L-384 cacheados offline (`siglip_ntu120_text_emb.pt`, 0,5 MB). No se informa de RLHF, DPO ni del numero exacto de tokens o muestras de entrenamiento.

## Capacidades

- Representacion de esqueletos 3D para reconocimiento de acciones sin etiquetas de accion durante el preentrenamiento.
- Generacion de 24 tokens con anclaje en partes del cuerpo `(B, 6, 4, 1024)` para tareas downstream.
- Emisiones desacopladas `z_geo` y `z_sem`, utiles para recuperacion multimodal entre esqueleto y texto.
- Zero-shot learning sobre NTU RGB+D 120, tanto en protocolos SynSE (110/10 y 96/24) como en vocabulario abierto de 120 clases.
- Recuperacion inductiva esqueleto-a-render y render-a-esqueleto sobre el corpus completo (N=51.108).
- Evaluacion mediante sonda lineal congelada (frozen linear probe) sobre las representaciones.
- Inferencia en tiempo real en GPU de consumo (145,0 Hz en RTX 4070, BF16, batch 1).
- No dispone de generacion de texto, tool calling, capacidades de agente, vision directa en inferencia ni soporte multilingue.

## Casos de uso

- Reconocimiento de acciones en tiempo real para vigilancia o analisis deportivo: el modelo procesa coordenadas 3D de articulaciones a 145,0 Hz en una RTX 4070, lo que permite clasificar acciones en streaming sin pipeline de vision por computador.
- Clasificacion zero-shot de acciones nuevas: usando los prototipos de texto de SigLIP-L-384 cacheados, se pueden anadir clases no vistas durante el preentrenamiento sin reentrenar el codificador.
- Recuperacion multimodal esqueleto-texto: con `z_geo` y `z_sem` se implementa busqueda de secuencias de movimiento por descripcion textual (recuperacion inductiva con 63,72% S→R y 63,99% R→S en X-Sub).
- Preentrenamiento de modelos downstream en embodied AI: las representaciones congeladas sirven como backbone para politicas de robot o agentes que necesitan entender el movimiento humano con pocos datos etiquetados.
- Analisis de rehabilitacion y biomecanica: la factorizacion espacio-temporal y el anclaje por partes del cuerpo permiten extraer rasgos interpretables de la cinematica de un paciente a partir de captura de movimiento.
- Deteccion de anomalias en entornos industriales: al no depender de RGB, el modelo funciona con sensores de profundidad o trajes de captura en condiciones de iluminacion adversas, y la sonda lineal congelada se entrena con muy pocas muestras.
- Investigacion en self-supervised learning: los checkpoints EMA de distintas epocas y splits (xsub, xset, zsl10, zsl24, all) permiten reproducir los protocolos de evaluacion publicados.

## Benchmarks y rendimiento

| Tarea | Protocolo / split | DS-GTA (28,47 M) | Referencia |
|---|---|---|---|
| Sonda lineal congelada | X-Sub / X-Set (BN6144) | 79,81% / 81,29% | SKEYES 79,1% / 80,1%; MAMP 78,6% / 79,1% |
| Zero-shot SynSE | 110/10 / 96/24 (cal. Ens14x) | 68,47% / 43,80% | InternVL3-8B 67,03% (110/10); SynSE 62,69% / 38,70% |
| Zero-shot de vocabulario abierto 120 clases | X-Sub (N=51.108, cal.) | 25,41% Top-1 / 60,42% Top-5 | SigLIP-L congelado (316,28 M): 23,18% / 53,95% |
| Recuperacion inductiva | X-Sub (N=51.108, Geo QB-Norm) | 63,72% S→R / 63,99% R→S; Top-10: 90,89% / 92,23% | No disponible |
| Eficiencia en GPU de consumo | RTX 4070 (B=1, BF16) | 6,90 ms (145,0 Hz, 0,18 GB) | SkeletonLLM (RTX 4090): 191,6 ms (5,2 Hz, 15,5 GB) |
| Recuperacion en corpus completo | all_zsl0 (Ep 200 EMA) | 97,33% fusionado / 96,20% geometrico | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: 183,2 MB (0,18 GB) en RTX 4070 con batch 1 y BF16, segun la model card.
- GPU recomendadas: cualquier GPU NVIDIA con soporte de BF16 o FP16; el benchmark de latencia se publico en una RTX 4070.
- Cabe holgadamente en GPU de consumo: RTX 4070, y por tamano de modelo (28,47 M de parametros y 108,7 MB por checkpoint) tambien en GPUs de gama media y en CPU para inferencia no critica en latencia.
- Opciones de despliegue: PyTorch con el codigo del repositorio `theGreenCodeRr/pgmt` (clase `DSGTAInferenceModel`); no se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 6,90 ms por inferencia (145,0 Hz) en RTX 4070, batch 1, BF16; coste de 85,64 GFLOPs por pasada.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DS-GTA | 28,47 M | Hipergrafo espacio-temporal alineado con DINOv2 y SigLIP | Sonda lineal 79,81% / 81,29%; SynSE 68,47% / 43,80% | other (todos los derechos reservados) | Hugging Face y GitHub |
| SKEYES | No disponible | Representacion de esqueletos self-supervised | Sonda lineal 79,1% / 80,1% | No disponible | No disponible |
| MAMP | No disponible | Preentrenamiento de esqueletos | Sonda lineal 78,6% / 79,1% | No disponible | No disponible |
| SynSE | No disponible | Zero-shot de esqueletos | 62,69% / 38,70% | No disponible | No disponible |
| InternVL3-8B | 8 B (aprox.) | Modelo multimodal generativo | 67,03% en 110/10 | No disponible | No disponible |
| SkeletonLLM | No disponible | LLM sobre esqueletos | 191,6 ms (5,2 Hz) y 15,5 GB en RTX 4090 | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia restrictiva: el checkpoint indica "other" con copyright de MD Nurul Islam y "All Rights Reserved"; no se concede uso comercial explicito.
- Dependencia del dataset: los pesos se preentrenaron con NTU RGB+D 120, cuyo uso exige obtener una licencia academica independiente del ROSE Lab de la NTU. La redistribucion o el uso comercial de los datos no esta cubierto por el modelo.
- Entrada muy especifica: requiere coordenadas 3D de 25 articulaciones y hasta 2 sujetos; no acepta video RGB ni texto en inferencia. Cualquier dominio con otro esqueleto o numero de articulaciones necesita adaptacion.
- Rendimiento zero-shot limitado: en vocabulario abierto de 120 clases el Top-1 es del 25,41%, insuficiente para clasificacion abierta fiable en produccion.
- El protocolo SynSE 96/24 cae al 43,80%, lo que indica degradacion notable con menos clases vistas durante la calibracion.
- No se han publicado resultados en dominios distintos de NTU RGB+D 120, por lo que la generalizacion a otros datasets de esqueletos no esta verificada.
- El repositorio no declara idiomas ni pipeline de Hugging Face estandar, lo que complica la integracion con herramientas automaticas del Hub.
- El codigo de inferencia depende del paquete `phase1.architecture` del repositorio de GitHub, no de `transformers`.
- Riesgo de sobreajuste al protocolo de evaluacion: los resultados se reportan con calibracion (Ens14x, Geo QB-Norm) que debe replicarse para obtener cifras comparables.

## Enlaces

- Hugging Face: https://huggingface.co/greenCodeRr/DS-GTA-NTU120
- Codigo (PGMT): https://github.com/theGreenCodeRr/pgmt
- Dataset NTU RGB+D 120 (ROSE Lab, NTU): https://rose1.ntu.edu.sg/dataset/actionRecognition/
