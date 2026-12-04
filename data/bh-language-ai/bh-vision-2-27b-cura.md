# BH-Language-AI/bh-vision-2-27b-cura

## Resumen

BH-Vision-2-27B-CURA es un adaptador LoRA para el modelo base Qwen3.5-27B, desarrollado por BH-Language-AI, especializado en grounding de interfaz gráfica para agentes de uso de computadora (computer-use). Su función concreta es localizar un elemento de interfaz solicitado en una captura de pantalla y devolver sus coordenadas normalizadas en el rango 0-1000, lo que permite a un agente automatizar clics sobre aplicaciones de escritorio.

El modelo no es un modelo completo, sino un adaptador PEFT (LoRA r64 / α128, bf16) que se monta sobre los pesos de Qwen3.5-27B, una arquitectura densa de 27,8B parámetros con licencia Apache-2.0. El adaptador añade capacidades de grounding visual específicas para escritorio sin modificar el conocimiento general del modelo base, lo que reduce el coste de entrenamiento y distribución (el repositorio ocupa 1,3 GB).

Es relevante porque aborda uno de los cuellos de botella de los agentes de computer-use: la precisión de localización de elementos en pantallas de alta resolución con interfaces profesionales densas. El modelo se evalúa con el protocolo oficial de ScreenSpot-Pro (1.581 anotaciones) y reporta 78,05 % de precisión media con una estrategia de dos pasadas con zoom al 50 %, con un rendimiento notablemente superior en texto (87,1 %) que en iconos (63,4 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-27B) con adaptador LoRA (PEFT) para vision-language |
| Parametros totales | 27,8B (modelo base) + adaptador LoRA r64 / α128 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en bf16; el modelo base admite las cuantizaciones habituales de Qwen3.5-27B) |
| Idiomas soportados | bs, hr, sr, en |
| Licencia | Apache-2.0 (base y adaptador) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen3.5-27B, un transformer denso de 27,8B parámetros, mediante LoRA con rango 64 y alpha 128 en precisión bf16. El entrenamiento se ejecutó en 8 GPUs MI250X del clúster LUMI-G con paralelismo de datos distribuido (DDP), con acumulación 2, durante 320 pasos de optimización (~5.100 muestras), learning rate 1e-6 y resolución de imagen de 2 MP.

Los datos de entrenamiento combinan 408.000 pares de escritorio profesionales de GroundCUA más un 15 % de pares de accesibilidad de Windows propios del autor. El modelo no fue entrenado con ScreenSpot-Pro, por lo que no hay contaminación del conjunto de evaluación. La innovación operativa destacable no está en la arquitectura sino en el procedimiento de inferencia: una segunda pasada con recorte al 50 % de la imagen reescalado al tamaño original (resize BICUBIC obligatorio), que aporta +6,3 pp frente a los +2,5 pp que se obtienen sin reescalar.

## Capacidades

- Grounding de elementos de interfaz en capturas de pantalla de escritorio, devolviendo coordenadas normalizadas 0-1000.
- Tool calling mediante la herramienta `computer_use` con acción `left_click` y coordenada, en formato JSON dentro de etiquetas tool_call.
- Comprensión de imágenes de alta resolución (hasta 10^8 píxeles con `max_pixels` nativo y `smart_resize` factor 32).
- Procesamiento multilingüe de instrucciones en bosnio, croata, serbio e inglés.
- Razonamiento de dos pasadas con zoom para refinar la localización de elementos pequeños.
- Integración con el ecosistema Transformers y PEFT (AutoProcessor, AutoModelForImageTextToText, PeftModel).

## Casos de uso

- Automatización de tareas de escritorio: un agente recibe una instrucción en lenguaje natural ("pulsa Guardar como") y el modelo localiza el botón correspondiente en la captura para ejecutar el clic, adecuado por su entrenamiento específico en interfaces profesionales.
- Testing de regresión de UI: integrado en pipelines de CI/CD, el modelo verifica que los elementos de interfaz siguen siendo localizables tras cambios de diseño, comparando las coordenadas predichas con las esperadas.
- Asistentes de accesibilidad: traduce instrucciones verbales a coordenadas de clic para usuarios con dificultades motoras, aprovechando el soporte multilingüe bs/hr/sr/en.
- Automatización de flujos RPA: sustituye selectores frágiles basados en DOM o coordenadas fijas por localización visual robusta en aplicaciones de escritorio nativas.
- Soporte remoto asistido: un sistema identifica el control que el usuario debe pulsar para resolver un problema y lo señala sobre la pantalla compartida.
- Evaluación de agentes computer-use: sirve como componente de grounding dentro de cascadas de modelos, donde un modelo mayor planifica y este localiza el elemento, como en la cascada gama-cascade-sspro del mismo autor.
- Procesamiento de documentación de software: localiza menús y botones en capturas de manuales para generar guías paso a paso automatizadas.

## Benchmarks y rendimiento

Resultados con el protocolo oficial de ScreenSpot-Pro (1.581 anotaciones, harness `likaixin2000/ScreenSpot-Pro-GUI-Grounding`, métrica point-in-bbox sin tolerancia):

| Modo | Avg | Text (977) | Icon (604) | Fallos de parseo |
|---|---|---|---|---|
| Sin zoom | 71,73 % | 83,0 % | 53,5 % | 0 |
| Con zoom 50 % (2 pasadas, resize al original) | 78,05 % | 87,1 % | 63,4 % | 0 |

Comparativa con el mismo harness y valores publicados:

| Modelo | Avg | Text | Icon |
|---|---|---|---|
| Cascada Indeed-UI-32B + KV-Ground-8B | 85,1 | 92,1 | 73,8 |
| Indeed-UI-32B + zoom-in | 82,73 | 90,4 | 70,4 |
| Indeed-UI-8B + zoom-in | 80,96 | 89,9 | 66,6 |
| KV-Ground-8B + zoom | 80,5 | 90,0 | 65,2 |
| BH-Vision-2-27B-CURA + zoom 50 % | 78,05 | 87,1 | 63,4 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 27,8B en bf16 requiere aproximadamente 56 GB solo para pesos, más overhead de activaciones y procesador de imagen; en cuantización 4-bit se reduce a unos 16-18 GB, aunque no se han publicado cifras oficiales para este adaptador.
- GPU recomendadas: A100 80 GB, H100 80 GB o MI250X (usadas en el entrenamiento) para bf16 sin cuantizar; configuraciones multi-GPU con `device_map="auto"`.
- GPU de consumo: no cabe en GPU de consumo en bf16; en cuantización 4-bit podría caber en RTX 4090 (24 GB) o RTX 3090, sujeto a verificación empírica no publicada.
- Opciones de despliegue: Transformers + PEFT (procedimiento oficial documentado); vLLM, llama.cpp, Ollama y TGI no están documentados para este adaptador en la información disponible.
- Latencia y throughput: no disponibles; el modo de dos pasadas duplica el coste de inferencia respecto a una sola pasada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ScreenSpot-Pro avg | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-Vision-2-27B-CURA | 27,8B (base) + LoRA | no disponible | 78,05 % | Apache-2.0 | Hugging Face (adaptador) |
| Indeed-UI-8B | 8B | no disponible | 80,96 % (con zoom) | no disponible | Hugging Face |
| KV-Ground-8B | 8B | no disponible | 80,5 % (con zoom) | no disponible | Hugging Face |
| Indeed-UI-32B | 32B | no disponible | 82,73 % (con zoom) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Los iconos son la principal fuente de error: 63,4 % frente a 87,1 % en texto; la brecha con el mejor modelo de 8B es de 2,9 pp y casi toda se concentra en iconos.
- Dos etapas de zoom empeoran el resultado (73,86 % sobre 528 muestras): demasiado zoom destruye el contexto.
- El zoom al 35 % en una sola pasada rinde peor (75,55 % sobre 683) que el zoom al 50 %.
- La selección de K candidatos con verificador YES/NO no aporta ganancia cuando la predicción base es buena (las puntuaciones se saturan); oracle@8 = 84,5 % pero el selector no captura esa mejora.
- El resize BICUBIC del recorte al tamaño original es obligatorio: sin él el zoom solo aporta +2,5 pp en lugar de +6,3 pp.
- Solo se declaran cuatro idiomas (bs, hr, sr, en); el rendimiento en otros idiomas no está evaluado.
- No se han publicado datos sobre sesgos, tasas de alucinación en instrucciones ambiguas ni comportamiento fuera del dominio de escritorio.
- El adaptador depende del modelo base Qwen3.5-27B; los requisitos de VRAM en bf16 son elevados y no aptos para GPU de consumo sin cuantización.
- La model card advierte de que los resultados de la cascada completa (85,71 %) pertenecen a otro repositorio y no deben atribuirse a este modelo individual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-vision-2-27b-cura
- Colección BH-Vision: https://huggingface.co/collections/BH-Language-AI/bh-vision
- Cascada del mismo autor: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Repositorio de evaluación y scorer: https://github.com/gamai-io/cua
- DOI del benchmark de grounding: https://doi.org/10.5281/zenodo.24732632
- DOI de evidencia de acciones firmadas: https://doi.org/10.5281/zenodo.24732646
- Harness de ScreenSpot-Pro: https://huggingface.co/datasets/likaixin2000/ScreenSpot-Pro-GUI-Grounding
