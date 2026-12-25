# hitakshiA/Milaan-Reader-7B-LoRA

## Resumen

Milaan Reader 7B LoRA es un adaptador PEFT (LoRA) de 341 MB que se aplica sobre el modelo base BharatGen Patram 1.5 7B, un modelo multimodal de tipo image-text-to-text orientado a comprensión de documentos. El adaptador lo publica el usuario hitakshiA y esta especializado en la lectura de tablas manuscritas de números en documentos indios, tarea en la que mejora de forma notable al modelo base: en su conjunto de prueba abierto pasa del 70,4 % al 93,4 % de aciertos en números de antiguos libros meteorológicos.

La propuesta resulta relevante porque demuestra que un ajuste fino ligero (rango 32, sin dropout, aplicado al modelo de lenguaje, al adaptador y a la torre de visión) puede corregir el sesgo de un VLM generalista sobre un dominio muy concreto, como son los registros manuscritos de campo. El adaptador se distribuye bajo licencia Apache 2.0 y requiere descargar y aceptar los términos del modelo base para su uso.

Al ser un adaptador y no un modelo completo, su utilidad depende de Patram 1.5 7B: no es un checkpoint autónomo y su tamaño en disco es de 0,3 GB en el repositorio.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adapter PEFT (LoRA) sobre el modelo multimodal BharatGen Patram 1.5 7B (image-text-to-text) |
| Parametros totales | No disponible el total del modelo fusionado; el adaptador declarado tiene 85.140.480 parámetros en 285 capas |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card (el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | Inglés (en), hindi (hi) y maratí (mr) |
| Licencia | Apache 2.0 (se incluyen LICENSE y el NOTICE de BharatGen; los datos de ejemplo son CC BY 4.0 de UoS Data Rescue) |
| Formato de pesos | Safetensors con PEFT/LoRA; librería `peft`, pipeline `image-text-to-text` |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango 32, alfa 32 y sin dropout sobre tres componentes del modelo base: el modelo de lenguaje, el adaptador (proyector) y la torre de visión. Según la model card, el ajuste abarca 85.140.480 parámetros repartidos en 285 capas. El entrenamiento se realizó en una única ejecución de 3.000 pasos, con validación cada 500 pasos, cuyo registro por línea se incluye en la carpeta `training/` del repositorio.

El modelo base BharatGen Patram 1.5 7B es un VLM de la familia Patram (BharatGen) pensado para comprensión de documentos indios, con procesador y modelo cargados mediante `trust_remote_code` y `AutoModelForImageTextToText`. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF, DPO u otro post-entrenamiento; tampoco se detalla si el modelo base usa decodificación especulativa u otras innovaciones de atención.

Los datos de evaluación declarados en la model card son:

| Conjunto de evaluación | Patram 1.5 (base) | Con Milaan Reader LoRA |
|---|---:|---:|
| Números en antiguos libros meteorológicos, test abierto, 575 | 70,4 % | 93,4 % |
| Longitudes en libros de obra reales, test privado, 1.040 | 74,8 % | 86,9 % |
| Cantidades en libros de obra reales, test privado, 1.040 | 66,3 % | 80,8 % |
| Números en columnas con separador (pipe), libros de obra reales, test privado, 1.040 | 89,0 % | 87,5 % |

## Capacidades

- Extracción de texto (OCR) a partir de imágenes de páginas manuscritas, con foco en cifras y contenido tabular.
- Reconocimiento de tablas: convierte tablas numéricas manuscritas en filas y columnas limpias.
- Comprensión de documentos indios, en particular registros de campo y libros de obra.
- Entrada multimodal image-text-to-text: el prompt puede combinar imagen y texto, con instrucciones como "Extract all text from this page".
- Soporte multilingüe limitado a inglés, hindi y maratí según las etiquetas del modelo.
- Generación de hasta 2.048 tokens nuevos, ajustado en el ejemplo oficial con `max_new_tokens=2048` y decodificación determinista.
- No se documentan tool calling, capacidad de agentes, modo de razonamiento explícito, entrada de audio ni otros modos especiales.

## Casos de uso

- Digitalización de libros meteorológicos antiguos: se pasa cada página escaneada como imagen y el modelo devuelve las tablas de números transcritas, tarea para la que el adaptador eleva la precisión del 70,4 % al 93,4 % en el test abierto.
- Extracción de longitudes y cantidades de libros de obra: en documentos de campo reales el adaptador alcanza el 86,9 % y el 80,8 % respectivamente, útil para convertir registros manuscritos en hojas de cálculo.
- Conservación y archivo histórico en India: al soportar inglés, hindi y maratí, encaja en proyectos de rescate documental de bibliotecas y archivos con material en esa combinación de idiomas.
- Integración en pipelines de OCR de producción: puede desplegarse con la API de `transformers` + `peft` que muestra la model card, encadenando carga del modelo base, aplicación del adaptador y generación para procesar lotes de páginas.
- Punto de partida para un ajuste adicional: al ser un adaptador de 341 MB sobre Patram 1.5 7B, permite continuar el entrenamiento o adaptarlo a un corpus propio sin redistribuir el modelo completo.
- Prototipado de asistentes documentales sobre normativa o formularios indios: al aceptar instrucciones en lenguaje natural junto a la imagen, sirve para prototipar flujos de lectura de formularios y su posterior validación humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos resultados reportados son las tasas de acierto de lectura ("Read right") frente al modelo base, ya recogidas en la tabla de la sección de arquitectura y entrenamiento.

## Requisitos de hardware

- El ejemplo oficial indica un consumo de 16,7 GB de memoria gráfica para cargar el modelo base en bfloat16 más el adaptador LoRA.
- GPU recomendadas: no disponible en la model card; por la VRAM requerida, encaja en tarjetas de 24 GB o superiores como la RTX 4090, y en alternativas de centro de datos como A100 o H100.
- No cabe en GPUs de consumo con menos de 24 GB si se usa bfloat16 sin cuantizar; no se ofrecen guías de cuantización en la model card.
- Opciones de despliegue: `transformers` (4.57.6 probado) con `AutoModelForImageTextToText` y `AutoProcessor`, más `peft` (0.22.0 probado) sobre torch 2.10.0. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo oficial usa decodificación codiciosa (`do_sample=False`) y 2.048 tokens nuevos como límite.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Patram 1.5 7B (BharatGen) | Modelo base de 7B (no se detalla reparto) | No disponible | 70,4 %–89,0 % según conjunto | No disponible en esta ficha; requiere aceptar términos en Hugging Face | Hugging Face |
| Milaan Reader 7B LoRA | Adaptador LoRA de 341 MB / 85.140.480 parámetros sobre Patram 1.5 7B | No disponible | 80,8 %–93,4 % excepto en el conjunto de columnas pipe (87,5 %) | Apache 2.0 | Hugging Face |
| Milaan Reader 7B (fusión completa) | Modelo fusionado de 7B | No disponible | Mismo rendimiento declarado que el adaptador | Apache 2.0 | Hugging Face |

No se dispone de datos sobre otros modelos comparables de OCR manuscrito en documentos indios en la información proporcionada.

## Limitaciones y advertencias

- Requiere aceptar los términos de uso de `bharatgenai/Patram1.5-7B` en Hugging Face antes de poder descargarlo.
- En el conjunto de números en columnas con separador (pipe) el adaptador rinde ligeramente peor que el modelo base: 87,5 % frente a 89,0 %, por lo que no hay mejora universal.
- Los test "privados" de longitudes y cantidades no permiten verificaciones independientes externas; los números deben tomarse con cautela hasta su replicación.
- BharatGen no ha producido, revisado ni respaldado el adaptador; ante problemas de calidad o seguridad la responsabilidad recae en el autor del ajuste.
- El uso requiere `trust_remote_code=True`, lo que implica ejecutar código remoto del modelo base.
- No se documentan sesgos, tasas de alucinación, límites de contexto ni orientaciones de cuantización; al ser un adaptador, hereda cualquier sesgo del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero deben conservarse LICENSE y el NOTICE de BharatGen; los datos de la demo son CC BY 4.0 y exigen atribución a UoS Data Rescue.
- Idiomas limitados a inglés, hindi y maratí; no hay declaración de cobertura para otros idiomas ni para escrituras mixtas más allá de esa lista.
- No se publican benchmarks generales, únicamente métricas de lectura de cifras sobre conjuntos propios.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/hitakshiA/Milaan-Reader-7B-LoRA
- Modelo fusionado: https://huggingface.co/hitakshiA/Milaan-Reader-7B
- Modelo base: https://huggingface.co/bharatgenai/Patram1.5-7B
- Dataset de las imágenes de ejemplo (UoS Data Rescue, CC BY 4.0): https://zenodo.org/records/15730546
- Activos del repositorio: https://huggingface.co/hitakshiA/Milaan-Reader-7B/resolve/main/assets/reader-banner.jpg
