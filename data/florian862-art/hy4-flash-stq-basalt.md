# florian862-art/Hy4-flash-STQ-Basalt

## Resumen

Hy4-flash-STQ-Basalt es un pack experimental de cuantización del modelo multimodal `tencent/Hy4-flash`, publicado por el usuario comunitario `florian862-art`. No se trata de un modelo entrenado desde cero, sino de una reempaquetadura en formato `.basalt` que comprime los pesos del modelo base mediante la técnica STQ-Trellis `PAIR1` a 4.000 bits por peso (bpw). El objetivo es reducir el espacio en disco y la huella de memoria de un modelo MoE de gran tamaño para hacerlo ejecutable en configuraciones de doble GPU de consumo.

El modelo base es un transformer MoE multimodal (image-text-to-text) con 41 capas MoE y 512 expertos enrutados por capa, cada uno con matrices de 1536×1536 en una arquitectura Latent-MoE. Incluye un codificador visual SigLIP2, un drafter especulativo DFly2 y una tabla Engram de 4 capas en formato F8_E4M3_RAW. El pack cuantiza únicamente los expertos enrutados (69,55 GiB) y preserva bit a bit el resto de componentes.

La relevancia de este pack es doble: por un lado, demuestra que es posible ejecutar un MoE de estas dimensiones en hardware de consumo (2× RTX 5070 Ti de 16 GB) con decodificación especulativa; por otro, advierte de que el formato STQ `PAIR1` v8 aún no está soportado por la rama upstream del motor Basalt, por lo que requiere una rama experimental no fusionada. El autor lo clasifica explícitamente como build de pruebas, sin validación completa en dominios múltiples, contexto largo ni visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Latent-MoE, 41 capas, 512 expertos enrutados, Top-16) con encoder visual SigLIP2, drafter especulativo DFly2 y tabla Engram de 4 capas |
| Parametros totales | No disponible (el autor indica 148,5B en pesos MoE activos/totales) |
| Parametros activos | No disponible (Top-16 expertos por token; el autor no desglosa el total activo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | STQ-Trellis `PAIR1` a 4.000 bpw (n=64/64) para expertos enrutados; Q8_0/BF16 para el tronco denso; F8_E4M3_RAW para la tabla Engram; KV cache en fp8 |
| Idiomas soportados | Inglés, chino, alemán y multilingüe (según tags y model card) |
| Licencia | Tencent Hy License, Version 1.0 (con cláusula adicional de términos comerciales para MaaS en la sección 10) |
| Formato de pesos | `.basalt` (contenedor propio del motor Basalt); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base `tencent/Hy4-flash` es un transformer MoE multimodal con 41 capas MoE, cada una con 512 expertos enrutados de geometría 1536×1536 en una disposición Latent-MoE y enrutamiento Top-16. Incorpora un acoplamiento residual multi-cabeza de 4 flujos (mHC) y un codificador visual SigLIP2 con proyector. El pack añade un drafter especulativo DFly2 para decodificación especulativa y una tabla Engram de 4 capas en F8_E4M3_RAW de 59,01 GiB que se transmite directamente desde SSD.

La cuantización se realiza directamente desde BF16 puro mediante Full-LDLQ con compensación secuencial SwiGLU Ridge-centered-at-`W` (clamp=10,0) y shrinkage bayesiano de expertos fríos (τ=2048), usando calibración Hessiana de 65K tokens. El autor justifica el uso de 4.000 bpw porque el cuello de botella Latent-MoE de Hy4-flash es aproximadamente 6 veces más sensible por unidad de NMSE que DeepSeek-V4.1; por debajo de 3,25 bpw la degradación de KLD es rápida. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text, gracias al encoder SigLIP2 preservado.
- Procesamiento de imágenes y texto combinados en una sola entrada.
- Capacidades multilingües en inglés, chino y alemán, con soporte multilingüe adicional según los tags.
- Decodificación especulativa mediante el drafter DFly2, con tasas de aceptación medidas del 69,9% en conversación, 98,7% en estructuras y 60,6% en prosa.
- Razonamiento matemático y generación de código Python: el autor reporta smoke tests en vivo con 0 bucles de repetición.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local de un MoE multimodal en hardware de consumo: el pack permite ejecutar Hy4-flash en 2× RTX 5070 Ti de 16 GB con 192 GB de RAM, colocando el 28,3% de los slots de expertos en VRAM y el 71,2% en RAM de host, sin spill a disco.
- Prototipado de pipelines image-text-to-text: al preservar el encoder SigLIP2 y el proyector bit a bit, se puede usar para tareas de descripción de imágenes, VQA o extracción de información de documentos en entornos de pruebas.
- Evaluación de técnicas de cuantización: sirve como banco de pruebas para comparar STQ-Trellis `PAIR1` frente a otras cuantizaciones, con métricas reproducibles de KLD (0,1741), Top-1 (87,05%) y perplejidad WikiText-2 (19,66 frente a 18,42 en BF16).
- Generación de código en Python en local: los smoke tests del autor reportan funcionamiento correcto con 0 bucles de repetición, adecuado para asistentes de código en entornos sin conexión.
- Procesamiento multilingüe EN/DE/ZH: útil para traducción o atención al cliente en estos idiomas, aunque sin validación completa según el propio autor.
- Investigación en decodificación especulativa: el drafter DFly2 con aceptación del 98,7% en estructuras y 6,25 tokens por pasada en modo struct lo convierte en un caso de estudio para técnicas de speculative decoding.
- Servicio de inferencia con throughput medido: prefill de 1.265,5 tok/s en pp8192 y decode de 58,4 tok/s en conversación, 102,5 tok/s en estructuras y 61,9 tok/s en prosa, sobre la configuración de doble GPU indicada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| BF16 KLD-100 (mediana) | 0,1741 (desviación 0,0241) |
| BF16 Top-1 | 87,05% |
| WikiText-2 PPL (BF16 referencia 18,42) | 19,66 |
| Prefill pp8192 | 1.265,5 tok/s |
| Decode conv (DFly2) | 58,4 tok/s |
| Decode struct (DFly2) | 102,5 tok/s |
| Decode prose (DFly2) | 61,9 tok/s |
| Aceptación DFly2 conv | 69,9% (2,05 tok/pass) |
| Aceptación DFly2 struct | 98,7% (6,25 tok/pass) |
| Aceptación DFly2 prose | 60,6% (1,76 tok/pass) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores corresponden a la validación del pack de cuantización, no a evaluaciones de capacidades del modelo.

## Requisitos de hardware

- VRAM estimada: el pack completo ocupa 138,59 GiB en disco; en la configuración medida se usan 5.945 de 20.992 slots de expertos en VRAM (28,3%) y 71,2 GiB de arena de expertos en RAM de host.
- GPU recomendadas: 2× RTX 5070 Ti de 16 GB es la configuración validada por el autor; para el modelo completo sin cuantizar se requeriría hardware muy superior (no especificado).
- Cabe en GPU de consumo: sí, en la configuración de doble RTX 5070 Ti de 16 GB con 192 GB de RAM de sistema y Linux.
- Opciones de despliegue: motor Basalt (rama experimental no fusionada para STQ `PAIR1` v8); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 1.265,5 tok/s en pp8192; decode de 58,4 tok/s (conv), 102,5 tok/s (struct) y 61,9 tok/s (prose) con DFly2.
- Almacenamiento: se recomienda SSD para el streaming directo de la tabla Engram (`--engram-io direct`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Hy4-flash-STQ-Basalt (este pack) | 148,5B MoE (41 capas × 512 expertos) | No disponible | STQ-Trellis 4.000 bpw | Tencent Hy License 1.0 | `.basalt` |
| tencent/Hy4-flash (base) | 148,5B MoE | No disponible | BF16 | Tencent Hy License 1.0 | No disponible |
| DeepSeek-V4.1 (referencia del autor) | No disponible | No disponible | No disponible | No disponible | No disponible |

El autor cita DeepSeek-V4.1 únicamente como referencia de sensibilidad a la cuantización (Hy4-flash sería ~6× más sensible por unidad de NMSE), sin ofrecer una comparativa de rendimiento. No se dispone de datos suficientes para comparar con alternativas de la misma categoría en parámetros, contexto o benchmarks.

## Limitaciones y advertencias

- Build experimental sin validación completa: el autor indica explícitamente que no ha pasado validación multi-dominio, contexto largo, visión ni benchmarks de producción; solo superó el gate KLD-100 y smoke tests EN/DE/Python.
- No soportado por la rama upstream de Basalt: requiere una rama experimental no fusionada del motor, lo que implica riesgo de inestabilidad y falta de soporte.
- Sensibilidad a la cuantización: por debajo de 3,25 bpw la degradación de KLD es rápida en este modelo, lo que limita opciones de compresión adicional.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo base sin validación completa, no se recomienda su uso en producción sin pruebas propias.
- Sesgos conocidos: no documentados en la información proporcionada.
- Limitaciones de idioma: solo se validaron smoke tests en inglés, alemán y Python; el chino y otros idiomas multilingües no tienen verificación reportada.
- Restricciones de licencia: Tencent Hy License 1.0 incluye términos comerciales adicionales en la sección 10 para grandes negocios de Model-as-a-Service (MaaS); es necesario revisar el LICENSE y el NOTICE antes de un uso comercial.
- Huella de memoria elevada: 138,59 GiB en disco y 71,2 GiB en RAM de host, lo que exige una máquina con al menos 192 GB de RAM para la configuración validada.
- Dependencia de SSD para la tabla Engram: el streaming directo desde disco condiciona el rendimiento y requiere almacenamiento rápido.
- No afiliado a Tencent, Basalt ni al autor del formato STQ; es una reempaquetadura comunitaria sin endorsement.

## Enlaces

- Hugging Face del pack: https://huggingface.co/florian862-art/Hy4-flash-STQ-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Licencia del pack: https://huggingface.co/florian862-art/Hy4-flash-STQ-Basalt/blob/main/LICENSE
- NOTICE del pack: https://huggingface.co/florian862-art/Hy4-flash-STQ-Basalt/blob/main/NOTICE
- Motor Basalt: https://github.com/jesdga95/basalt
- Formato STQ y codebook trellis: https://huggingface.co/beamster
- Framework EXL3 Hadamard-128 LDLQ: https://github.com/turboderp-org/exllamav3
