# BH-Language-AI/lumi-vl-8b-cua-dpo

## Resumen

Lumi-VL-8B-CUA-DPO es un adaptador LoRA de tipo DPO (Direct Preference Optimization) sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por BH-Language-AI. Su propósito es el entrenamiento de un agente de uso de ordenador (computer-use agent, CUA) orientado a la localización de elementos de interfaz gráfica (GUI grounding): dado un objetivo en lenguaje natural y una captura de pantalla, el modelo debe identificar las coordenadas del elemento relevante. El adaptador se entrenó sobre 274 pares de casos difíciles, donde la respuesta elegida era la anotación de referencia y la rechazada un fallo del modelo.

El modelo es explícitamente experimental y su propio autor lo desaconseja para producción. El resultado medido es de 60,0 % (72/120 muestras a 4 MP) en el benchmark interno de ScreenSpot-Pro, por debajo del 64,5 % que alcanza el checkpoint de producción de la misma línea (Stage-2, `BH-Language-AI/lumi-vl-8b-cua`). La model card concluye que aplicar DPO sobre un conjunto pequeño de etiquetas de benchmark no mejora el rendimiento, por lo que este repositorio se conserva principalmente para reproducibilidad de resultados anteriores.

El interés técnico reside en la cadena de entrenamiento documentada (base 2,5 % → Stage-1 39 % → Stage-2 a 2 MP 51,25 % → Stage-2 a 4 MP 64,5 %) y en la publicación de predicciones por ítem y un scorer reproducible, algo poco habitual en la línea de modelos CUA. El adaptador ocupa 0,5 GB y se distribuye bajo licencia Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision + texto) sobre Qwen3.5-9B; adaptador LoRA con DPO |
| Parametros totales | 9,41 B (modelo base); el adaptador LoRA ocupa 0,5 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262 144 tokens (262k) |
| Tipos de cuantizacion | No disponible (repo en safetensors, bf16 ≈ 18,8 GB para el base) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Capas del modelo base | 32 |
| Dimension oculta | 4096 |
| Precisión de referencia | bf16 (≈ 18,8 GB) |
| Librería | peft (transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer multimodal de 9,41 B parámetros con 32 capas, dimensión oculta de 4096 y una ventana de contexto de 262k tokens, capaz de procesar entradas de visión y texto. Sobre él se aplica un adaptador LoRA entrenado con DPO (beta 0,1, learning rate 5e-6, 137 pasos) usando 274 pares de casos difíciles: la respuesta elegida corresponde a la anotación de referencia (ground truth) y la rechazada a un fallo del modelo previo. El objetivo es refinar la localización de elementos GUI en pantallas de alta resolución (4 MP).

La cadena de entrenamiento documentada es incremental: el modelo base parte de un 2,5 % de acierto, Stage-1 lo eleva al 39 %, Stage-2 a 2 MP alcanza el 51,25 % y Stage-2 a 4 MP llega al 64,5 % en ScreenSpot-Pro (400 muestras). Este adaptador DPO se sitúa en 60,0 % (72/120 muestras a 4 MP), por lo que el ajuste por preferencias no supera al checkpoint de Stage-2. La model card señala además una corrección del tokenizer con fecha de 2026-12-05, y advierte de que los espejos automáticos del repositorio en GitCode, AtomGit y CSDN pueden no reflejar dicha corrección.

## Capacidades

- Localización de elementos de interfaz gráfica (GUI grounding): devuelve coordenadas de un elemento a partir de una instrucción en lenguaje natural y una captura de pantalla.
- Comprensión multimodal de imágenes y texto, heredada del modelo base Qwen3.5-9B.
- Razonamiento sobre objetivos de interacción de varios pasos en el contexto de un agente de uso de ordenador.
- Procesamiento de capturas de alta resolución (hasta 4 MP en la evaluación reportada).
- Generación de texto y diálogo multi-turno mediante plantilla de chat (`apply_chat_template`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Automatización de pruebas de interfaz: el adaptador puede localizar botones, campos y menús en capturas de pantalla para generar o validar scripts de test end-to-end, aprovechando su entrenamiento específico en grounding de GUI.
- Asistentes de accesibilidad: dado un objetivo en lenguaje natural, el modelo identifica el control de la pantalla sobre el que actuar, lo que permite construir interfaces por voz o por instrucción para usuarios con dificultades motoras.
- Agentes RPA (automatización robótica de procesos): integrado en un bucle de percepción-acción, localiza el elemento objetivo en cada captura antes de ejecutar el clic o la escritura.
- Reproducción de resultados de investigación: al ser un checkpoint experimental con predicciones por ítem y scorer público, sirve para replicar y auditar la comparativa de la línea CUA de BH-Language-AI.
- Extracción de información de aplicaciones legacy: el modelo puede señalar campos concretos en pantallas de software antiguo sin API, facilitando la lectura automatizada de datos.
- Docencia y prototipado de agentes CUA: su tamaño (9,41 B) y su licencia Apache-2.0 permiten experimentar en entornos académicos sin restricciones de uso comercial, siempre fuera de producción.

## Benchmarks y rendimiento

| Benchmark | Muestras | Resultado |
|---|---|---|
| ScreenSpot-Pro (interno, 4 MP) | 120 | 60,0 % (72/120) |
| ScreenSpot-Pro (Stage-2, producción, 4 MP) | 400 | 64,5 % |
| ScreenSpot-Pro (Stage-2, 2 MP) | No disponible | 51,25 % |
| ScreenSpot-Pro (Stage-1) | No disponible | 39 % |
| ScreenSpot-Pro (modelo base) | No disponible | 2,5 % |
| Cascada GAMA (27B + Indeed-UI-32B + KV-Ground-8B) | 1581 | 85,71 % (1355/1581) |

La cifra del 85,71 % corresponde a una cascada de tres modelos distintos y no a este adaptador; la model card lo aclara explícitamente. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en bf16 requiere aproximadamente 18,8 GB; el adaptador LoRA añade 0,5 GB. En cuantización de 8 bits se estiman unos 10 GB y en 4 bits unos 6 GB (estimaciones, no confirmadas en la información disponible).
- GPU recomendadas: A100 40/80 GB, H100 o L40S para inferencia en bf16 sin cuantizar; RTX 4090 (24 GB) es suficiente para bf16 del modelo completo.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 en bf16; en GPUs de 8-12 GB sería necesario cuantizar, aunque no se documentan pesos GGUF en el repositorio.
- Opciones de despliegue: transformers con PEFT (procedimiento indicado en la model card); vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ScreenSpot-Pro | Licencia | Estado |
|---|---|---|---|---|---|
| lumi-vl-8b-cua-dpo (este) | 9,41 B | 262k | 60,0 % (120 muestras) | Apache-2.0 | Experimental |
| lumi-vl-8b-cua (Stage-2) | 9,41 B | 262k | 64,5 % (400 muestras) | Apache-2.0 | Producción |
| Cascada GAMA (3 modelos) | 27B + 32B + 8B | No disponible | 85,71 % (1581 muestras) | No disponible | Publicada |
| Qwen3.5-9B (base) | 9,41 B | 262k | 2,5 % | Apache-2.0 | Base |

La comparación se limita a la propia familia de modelos del autor, ya que la información proporcionada no incluye resultados de alternativas externas de grounding de GUI.

## Limitaciones y advertencias

- Modelo experimental: el autor indica explícitamente que no se recomienda para producción.
- Rendimiento inferior al checkpoint de Stage-2 (60,0 % frente a 64,5 %), por lo que no aporta mejora sobre la alternativa de producción de la misma línea.
- El propio autor concluye que DPO sobre un conjunto pequeño de etiquetas de benchmark no ayuda; el ajuste por preferencias no generaliza en este caso.
- Riesgo de alucinación de coordenadas: el modelo puede devolver posiciones plausibles pero incorrectas en pantallas no vistas.
- Idiomas soportados no documentados; el ejemplo de uso de la model card está en serbio, pero no se especifica cobertura lingüística.
- Posible desactualización de los espejos del repositorio (GitCode, AtomGit, CSDN), incluida la corrección del tokenizer del 2026-12-05.
- Licencia Apache-2.0: permite uso comercial, pero el estado experimental y la falta de garantías desaconsejan su empleo en producción.
- No se documentan pesos cuantizados ni integración con servidores de inferencia de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-dpo
- Modelo de producción Stage-2: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua
- Cascada GAMA: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Repositorio del benchmark y scorer: https://github.com/gamai-io/cua
- DOI del benchmark CUA: https://doi.org/10.5281/zenodo.24732632
- DOI de evidencia de acciones firmadas (gama-mandate): https://doi.org/10.5281/zenodo.24732646
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
