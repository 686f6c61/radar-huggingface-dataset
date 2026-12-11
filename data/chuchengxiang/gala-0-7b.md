# ChuchengXiang/GALA-0.7B

## Resumen

GALA-0.7B (Geometry-Aware Language Model for Controllable Object Arrangement) es un modelo multimodal any-to-any desarrollado por ChuchengXiang y colaboradores, presentado en SIGGRAPH Asia 2026. Resuelve un problema muy concreto: predecir la pose 6-DoF `[x, y, z, roll, pitch, yaw]` de un objeto dentro de una escena interior 3D, a partir de nubes de puntos por objeto (suelo, objetos existentes y objeto objetivo) y de una instrucción en lenguaje natural. Frente a los enfoques que solo usan cajas orientadas (OBB), GALA percibe geometría explícita, lo que le permite razonar sobre relaciones finas de contención (`within`) y apoyo físico (`on`, `under`).

La arquitectura combina un codificador de nubes de puntos Utonia (PTv3 Mode3, congelado) con un proyector MLP de dos capas y el backbone de lenguaje Qwen3-0.6B, sumando 734.226.936 parámetros reales según los safetensors. Con solo 0,7B de parámetros, la model card reporta que supera a LLMs de 120B–397B en validez de contención fina y en seguimiento de instrucciones, ejecutándose en torno a 1 segundo por objeto en una única GPU.

Su relevancia actual es doble: por un lado, demuestra que un modelo pequeño con grounding geométrico explícito puede batir a modelos de frontera en una tarea espacial especializada; por otro, publica dataset, código, checkpoint exacto (step 6240) y pesos en abierto bajo Apache 2.0, lo que facilita la reproducibilidad en investigación de síntesis de escenas interiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal: codificador de nubes de puntos Utonia (PTv3 Mode3) + proyector MLP + LLM Qwen3-0.6B (transformer decoder) |
| Parametros totales | 734.226.936 (0,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16/float32; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de tres piezas: un codificador de nubes de puntos Utonia en modo PTv3 Mode3 que procesa 9 canales (`xyz+rgb+normal`) con rejilla de 0,02 m y salida de 576 dimensiones en `float32`, mantenido congelado; un proyector multimodal de dos capas MLP con activación GELU que mapea 576 a 1024 dimensiones en `bfloat16`; y el backbone Qwen3-0.6B (28 capas, `hidden_size=1024`, `bfloat16`). La entrada de texto usa marcadores de posición `<floor_pointcloud>`, `` y `<new_object_pointcloud>`, y el tokenizador incorpora los tokens especiales `<|point_start|>` (151669), `<|point_end|>` (151670) y `<|point_pad|>` (151671) para delimitar las secuencias de puntos.

El entrenamiento se divide en dos etapas. La primera es de alineación: 3 épocas sobre 500.000 tareas de comprensión de nubes de puntos (`3dish_alignment_500k_train`), entrenando solo el proyector con `lr=1e-3` y batch global de 256. La segunda es de colocación: ajuste fino sobre 331.000 pasos autorregresivos de colocación (`3dish_separate_pointcloud_331k_train`) con `llm_lr=2e-5`, `projector_lr=5e-4` y batch global de 128. El checkpoint publicado es el step 6240 (época 2,67), el mismo reportado en el artículo. No se documenta uso de RLHF ni DPO en la información disponible.

## Capacidades

- Predicción de pose 6-DoF (`x, y, z, roll, pitch, yaw`) de un objeto dentro de una escena interior 3D.
- Percepción directa de nubes de puntos por objeto, incluidos suelo, objetos existentes y objeto objetivo.
- Razonamiento sobre relaciones espaciales finas: contención (`within` en estanterías o armarios abiertos) y apoyo físico (`on`, `under`).
- Seguimiento de instrucciones de colocación en lenguaje natural.
- Generación autorregresiva de pasos de colocación sucesivos (síntesis de disposición de escenas).
- Capacidad multimodal any-to-any (pipeline declarado `any-to-any`): texto y nube de puntos como entrada, pose como salida.
- No se documentan tool calling, function calling, modo thinking, visión RGB 2D, audio ni capacidades de agente multi-paso en la información disponible.

## Casos de uso

- Síntesis automática de escenas interiores para videojuegos y simulación: el modelo recibe la nube de puntos del suelo y de los objetos ya colocados y genera poses sucesivas, permitiendo poblar habitaciones de forma coherente con las restricciones físicas.
- Planificación de colocación en robótica doméstica: dado un objeto objetivo y una instrucción como "coloca la taza dentro del armario", el modelo devuelve una pose 6-DoF con validez de contención del 65,62%, útil como módulo de alto nivel antes de la planificación de agarre y movimiento.
- Diseño de interiores asistido: un planificador puede consultar al modelo para validar o proponer posiciones de muebles y decoración respetando relaciones de apoyo y contención, con una tasa de flotación reportada del 4,63%.
- Generación de datos sintéticos etiquetados: al producir poses válidas de forma rápida (en torno a 1 s por objeto en una GPU), sirve para aumentar datasets de escenas interiores con anotaciones 6-DoF.
- Evaluación de modelos de lenguaje grandes en razonamiento espacial: el checkpoint y el split de test de 15.991 muestras permiten comparar LLMs de frontera con grounding geométrico frente a LLMs sin él.
- Preprocesado en pipelines de e-commerce o realidad aumentada: estimar dónde encaja un objeto (por ejemplo, un electrodoméstico) dentro de una escena capturada con escáner 3D antes de renderizar una previsualización.
- Investigación en integración punto-nube/lenguaje: el diseño con proyector ligero y encoder congelado es una base reproducible para experimentos de alineación multimodal con presupuesto de cómputo reducido.

## Benchmarks y rendimiento

Evaluación sobre el split de test retenido (`3dish_separate_pointcloud_331k_test.json`, 15.991 pasos de colocación, incluidos 3.165 de contención `within`), según la model card:

| Metodo | Parametros | Entrada | Within valid (↑) | Instruction valid (↑) | Floating rate (↓) | Support ratio (↑) |
|---|---|---|---|---|---|---|
| ATISS | ~15M | OBB + categoria | no disponible | no disponible | 0,93% | 99,20% |
| ReSpace | ~8B | OBB + categoria | no disponible | no disponible | 5,79% | 94,20% |
| PlaceIt3D | no disponible | Nube de puntos + instr. | 0,32% | 1,39% | 67,53% | 35,96% |
| LayoutVLM | ~8B | OBB + instruccion | 10,96% | 37,71% | 17,05% | 82,91% |
| DeepSeek-V4-Flash (zero-shot) | no disponible | OBB + instruccion | 11,53% | 30,02% | 17,89% | 84,75% |
| Qwen3.5-397B-A17B (zero-shot) | 397B | OBB + instruccion | 17,35% | 37,28% | 12,87% | 89,11% |
| GPT-OSS-120B (zero-shot) | 120B | OBB + instruccion | 22,53% | 42,29% | 7,64% | 93,54% |
| GALA-0.7B (step 6240) | 0,7B | Nube de puntos + instr. | 65,62% | 78,59% | 4,63% | 96,03% |

## Requisitos de hardware

- VRAM estimada para inferencia: con 734M parámetros, en bfloat16 los pesos ocupan aproximadamente 1,5 GB; en float32, unos 2,9 GB. Sumando activaciones y el encoder Utonia, se puede asumir un rango práctico de 3–6 GB según resolución de nube de puntos y batch.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para uso individual; A100 o H100 para evaluación por lotes y para reproducir el split completo de test.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090.
- Opciones de despliegue: transformers (librería declarada, con `endpoints_compatible`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF publicados, llama.cpp/Ollama no son una vía directa.
- Latencia y throughput: la model card indica en torno a 1 segundo por objeto en una única GPU; no se detalla el modelo de GPU empleado ni el throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Enfoque | Within valid | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GALA-0.7B | 0,7B | Nube de puntos + instruccion | Grounding geometrico explicito | 65,62% | Apache 2.0 | Pesos abiertos en HF |
| LayoutVLM | ~8B | OBB + instruccion | LLM sobre cajas orientadas | 10,96% | no disponible | no disponible |
| PlaceIt3D | no disponible | Nube de puntos + instruccion | Colocacion 3D guiada por instruccion | 0,32% | no disponible | no disponible |
| ReSpace | ~8B | OBB + categoria | Sintesis de escena con LLM | no disponible | no disponible | no disponible |
| ATISS | ~15M | OBB + categoria | Transformer autorregresivo de layout | no disponible | no disponible | no disponible |

La ventaja diferencial de GALA es la combinación de tamaño reducido, entrada geométrica explícita y licencia permisiva; los modelos comparables o no publican pesos abiertos o dependen de representaciones OBB con menor precisión en relaciones de contención.

## Limitaciones y advertencias

- El modelo solo está entrenado y evaluado en inglés; no se documenta soporte multilingüe.
- Especializado exclusivamente en colocación de objetos en escenas interiores 3D; no es un modelo de propósito general y su uso fuera de esa tarea no está validado.
- La validez de contención `within` es del 65,62%, de modo que aproximadamente un tercio de los casos de contención fina pueden ser incorrectos en el split de test.
- La tasa de flotación del 4,63% implica que una parte de las poses generadas puede violar el apoyo físico; en producción conviene añadir comprobaciones geométricas posteriores.
- Depende de la calidad de las nubes de puntos de entrada (9 canales `xyz+rgb+normal`, rejilla de 0,02 m); capturas ruidosas o incompletas pueden degradar los resultados.
- No se han publicado datos sobre sesgos sociales, y al estar centrado en escenas interiores, la distribución de objetos y layouts refleja la composición del dataset GALA-Dataset.
- Riesgo de alucinación de poses plausibles pero físicamente inválidas en instrucciones ambiguas o fuera de distribución.
- La licencia Apache 2.0 permite uso comercial, pero el checkpoint deriva de Qwen3-0.6B y Utonia; conviene revisar las condiciones de esos modelos base antes de un despliegue comercial.
- No se documentan cuantizaciones ni soporte en runtimes de inferencia de alto rendimiento, lo que limita el despliegue a gran escala sin trabajo de integración adicional.
- La longitud de contexto no está publicada, por lo que no se puede garantizar el comportamiento con secuencias de puntos o instrucciones muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChuchengXiang/GALA-0.7B
- Dataset: https://huggingface.co/datasets/ChuchengXiang/GALA-Dataset
- Pagina del proyecto: https://xccelephant.github.io/paper/gala/
- arXiv: https://arxiv.org/abs/2610.28280
- HF Paper: https://huggingface.co/papers/2610.28280
- DOI: https://doi.org/10.1145/3829340.3842289
- Codigo en GitHub: https://github.com/xccElephant/GALA
- Publicacion en X: https://x.com/ChuchengXiang/status/2127842439142789268
- Modelo base LLM: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo base codificador de puntos: https://huggingface.co/Pointcept/Utonia
