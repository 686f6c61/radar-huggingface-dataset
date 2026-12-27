# litert-community/North-Micro-Vision-Instruct

## Resumen
North-Micro-Vision-Instruct es un modelo de vision-lenguaje (VLM) desarrollado por Cohere Labs, de 2.48B parametros, que combina un codificador visual SigLIP2-SO400M-scale de 400M con un decodificador Cohere de 2B. Esta ficha corresponde a la conversion comunitaria a formato LiteRT-LM (`.litertlm`) publicada por litert-community, pensada para inferencia on-device de imagen y texto en moviles, Macs y CPUs mediante el runtime LiteRT-LM de Google. Es el primer modelo de la familia Cohere en este formato, lo que permite ejecutar un VLM completo sin conexion en un telefono.

La relevancia ahora radica en que demuestra que un VLM multimodal de 2.48B cabe en un dispositivo movil con 2-3 GB de pesos cuantizados y velocidades de decodificacion de 10-23 tokens/s. La conversion se ofrece en dos variantes principales: `wi8` (3.07 GB, pesos int8) y `int4` (2.19 GB), ademas de un archivo especifico para GPU de Mac.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decodificador Cohere) + ViT de 27 bloques para vision con mergers DeepStack |
| Parametros totales | 2.48B (400M torre de vision + 2B decodificador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (wi8), int4 |
| Idiomas soportados | 11 idiomas segun el modelo base (no se listan individualmente) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento
El modelo base es CohereLabs/North-Micro-Vision-Instruct, un VLM de 2.48B parametros. Su torre visual es un ViT de 27 bloques (hidden 1152, 16 cabezas, patch 16), a escala SigLIP2-SO400M y con arquitectura de codificador estilo Qwen3-VL, que procesa imagenes estaticas de 512x512 divididas en 1024 parches que se reducen mediante un merger 2x2 a 256 tokens de imagen. Incorpora DeepStack (tres embeddings de vision adicionales) que en la conversion se pliegan dentro del embedding de imagen unico. El decodificador es un transformer de 2B de Cohere. Segun la model card, fue entrenado para 11 idiomas.

En la conversion a LiteRT-LM los pesos del ViT y del adaptador (patch merger y los tres mergers DeepStack sumados) se almacenan en int8. El archivo para Mac (`_mac_gpu_v0200`) reproduce las matrices del decodificador en un grafo con menos pasos por token; segun la model card, en un Apple M5 Max genera respuestas 1.88 veces mas rapido y procesa un prompt de 1024 tokens 1.40 veces mas rapido que el archivo `wi8` original (contexto de 2048 tokens, solo texto, LiteRT-LM 0.21.0). No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF/DPO del modelo base.

## Capacidades
- Generacion de texto condicionada por imagen (image-text-to-text).
- Preguntas y respuestas sobre imagenes ("grounded" segun la model card: adjuntar imagen, preguntar y obtener respuesta en el propio dispositivo).
- Razonamiento visual basico y descripcion de contenido fotografico.
- Procesamiento multimodal integrado en un unico flujo `fast_vlm` de LiteRT-LM.
- Soporte multilingue limitado a los 11 idiomas del modelo base (no se detallan).
- Ejecucion completamente on-device sin conexion.
- No se documentan capacidades de tool calling, function calling, agentes, audio o modo de razonamiento extendido.

## Casos de uso
- Asistencia visual en movil sin conexion: el modelo procesa una foto con la camara del telefono y responde preguntas sobre ella en local; adecuado por el tamano de 2.19-3.07 GB y las velocidades medidas en Galaxy S26 e iPhone 17 Pro.
- Accesibilidad para personas con discapacidad visual: lectura y descripcion de imagenes en tiempo real en un dispositivo portatil, sin enviar datos a la nube.
- Analisis de documentos o etiquetas en campo: tecnicos que fotografian etiquetas, placas o manuales en entornos sin conectividad y necesitan una interpretacion en dispositivo.
- Clasificacion y filtrado de imagenes en el borde: preprocesado visual en aplicaciones de galeria o mensajeria antes de subir contenido, reduciendo consumo de red y preservando privacidad.
- Prototipado rapido de aplicaciones VLM con LiteRT-LM: desarrolladores que necesitan probar interacciones imagen-texto en Mac (GPU) o Android/iOS con el runtime oficial de Google.
- Educacion interactiva offline: aplicaciones de estudio que permiten fotografiar un diagrama o problema y obtener explicaciones, funcionando en dispositivos sin red.
- Inferencia en CPU de PC o portatil: uso del archivo `wi8` como opcion sin GPU dedicada para demos y pruebas de integracion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card si reporta mediciones de rendimiento en dispositivo, resumidas a continuacion:

| Dispositivo | Runtime | Precision | Decode | Prefill | TTFT | Notas |
|---|---|---|---|---|---|---|
| Galaxy S26 (GPU) | LiteRT-LM 0.16.0 | wi8 (archivo temprano) | 10.4 tok/s | 280 tok/s | 810 ms | Prompt de 199 tokens; 1380 ops delegadas |
| iPhone 17 Pro (GPU) | LiteRT-LM 0.16.0 | wi8 (archivo temprano) | 13.6 tok/s | 244 tok/s | 685 ms | 1380 ops delegadas |
| Pixel 8a (GPU) | LiteRT-LM 0.16.1 | wi8 (archivo temprano) | No disponible | No disponible | No disponible | 1380 ops delegadas |
| Galaxy S26 (GPU) | LiteRT-LM 0.19.0 | int4 (16-11-2026) | 23.3 tok/s | 241 tok/s (1024 tokens) | No disponible | Mediana iteraciones 2-3, dos ejecuciones |
| Apple M5 Max | LiteRT-LM 0.21.0 | archivo Mac v0200 | 1.88x vs wi8 | 1.40x vs wi8 | No disponible | Solo texto, contexto 2048 tokens |

El archivo int4 decodifica 1.7-1.9 veces mas rapido que la version int4 anterior en Galaxy S26, con un incremento de 5-15 % en prefill. En el demo de cuatro preguntas sobre fotos, el archivo Mac respondio las cuatro mientras que el int4 respondio tres.

## Requisitos de hardware
- VRAM/almacenamiento de pesos: 2.19 GB (int4) o 3.04-3.07 GB (wi8 / archivo Mac).
- GPU moviles: Galaxy S26 (Snapdragon SM8850), Pixel 8a/9 Pro e iPhone 17 Pro con todos los operadores delegados en GPU.
- Mac con GPU Apple: archivo `_mac_gpu_v0200` optimizado; requiere LiteRT-LM 0.20.0 o superior. Con versiones 0.19 usar el archivo `wi8`.
- CPU de PC: usar `North-Micro-Vision-Instruct_wi8.litertlm`; no hay pruebas publicadas de GPU de PC.
- No cabe en GPUs consumer de sobremesa con proposito general de inferencia estandar porque el formato `.litertlm` esta disenado para el runtime LiteRT-LM, no para vLLM o llama.cpp.
- Opciones de despliegue: LiteRT-LM (unica libreria soportada, segun la libreria declarada).
- Latencia/throughput estimados: 10.4-13.6 tok/s decode con wi8 en moviles (versiones 0.16.x) y 23.3 tok/s con int4 en Galaxy S26 (0.19.0); TTFT 685-810 ms en iPhone 17 Pro y Galaxy S26.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| North-Micro-Vision-Instruct (LiteRT-LM) | 2.48B (400M vision + 2B decoder) | No disponible | `.litertlm` / LiteRT-LM | Apache-2.0 | Hugging Face (litert-community) |
| CohereLabs/North-Micro-Vision-Instruct (modelo base) | 2.48B | No disponible | Pesos originales Cohere | Apache-2.0 (segun base_model) | Hugging Face |
| Otros VLM on-device en LiteRT-LM | No disponible | No disponible | `.litertlm` | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos frente a alternativas como Gemma 3n, Phi-3.5-Vision o Qwen2-VL en la informacion proporcionada.

## Limitaciones y advertencias
- Riesgo de alucinacion en descripciones visuales, especialmente con imagenes de baja resolucion (entrada fija a 512x512 y solo 256 tokens de imagen).
- No se documentan sesgos especificos del modelo base; al proceder de Cohere Labs conviene asumir los sesgos habituales de datos web.
- Contexto maximo no documentado; las mediciones usan contexto de 2048 tokens, lo que limita conversaciones largas o imagenes multiples.
- Idiomas soportados listados como 11 pero sin identificacion; el rendimiento fuera de esos idiomas no esta verificado.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base.
- ElRepo es de 28.5 GB por incluir multiples cuantizaciones; descargar solo el archivo necesario.
- El archivo int4 puede responder peor que wi8 en tareas visuales (3 de 4 preguntas en el demo).
- El archivo Mac depende de LiteRT-LM 0.20.0 o posterior; con 0.19 no es compatible.
- Estas conversiones son comunitarias: no hay garantia de soporte oficial de Cohere ni de Google.
- No se ha medido el rendimiento en GPU de PC.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/litert-community/North-Micro-Vision-Instruct
- Modelo base: https://huggingface.co/CohereLabs/North-Micro-Vision-Instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Registro edge-compat (mediciones): https://github.com/john-rocky/edge-compat/blob/main/cards/north-micro-vision-instruct-wi8/CARD.md
