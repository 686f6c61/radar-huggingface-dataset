# Harsha001/humanizer-12b-ROCmFPX

## Resumen

humanizer-12b-ROCmFPX es una cuantización en formato ROCmFPX del modelo humanizer v2 de 12B parámetros, desarrollado originalmente por jialinyyzz y empaquetado por Harsha001 para GPUs AMD. El modelo base es un fine-tune de Gemma 4 12B orientado a reescribir borradores generados por IA en inglés y chino para que suenen a texto humano, preservando cifras, fechas, nombres y citas. Resuelve el problema de detectabilidad y uniformidad estilística del texto sintético en flujos editoriales y de publicación.

La relevancia de esta variante concreta es su enfoque en hardware AMD: emplea tipos de peso de baja precisión del fork ROCmFPX de llama.cpp (Vulkan y HIP/ROCm), con escalas por tensor que mejoran notablemente la fidelidad respecto a cuantizaciones ROCmFPX sin escalar. El repositorio incluye cuatro archivos GGUF de 8, 6 y 4 bits, con métricas de divergencia KL frente a BF16 medidas sobre wikitext-2.

El modelo tiene 11.907.350.904 parámetros, licencia Apache 2.0, soporte de inglés y chino, y un tamaño de repositorio de 35,2 GB. Es una opción específica para despliegue en GPUs AMD (incluida Strix Halo) con requisitos de fork concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (fine-tune de Gemma 4 12B; detalles internos no disponibles) |
| Parametros totales | 11.907.350.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa `-c 8192`) |
| Tipos de cuantizacion | ROCmFPX 8-bit, ROCmFPX 6-bit (`Q6_0_ROCMFPX`), ROCmFP4 4-bit (receta STRIX y FAST); matriz compartida en Q8_0, Q6_K o ROCmFP4 según archivo |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (ROCmFPX) |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de Gemma 4 12B, una arquitectura transformer decoder-only. La model card no detalla la composición del dataset de entrenamiento, el número de tokens ni si se emplearon técnicas de RLHF o DPO. La tarea objetivo es la reescritura de texto: transformar borradores escritos por IA en inglés y chino para que lean como escritos por una persona, manteniendo invariantes factuales (números, fechas, nombres y citas).

La innovación técnica de esta variante reside en la cuantización. ROCmFPX almacena una escala por bloque de pesos en float de 8 bits (UE4M3) con paso mínimo 2^-10. Como los pesos de este modelo son pequeños (el máximo típico en un bloque de 32 está entre 0,02 y 0,04), las escalas de 8 bits no permiten pasos suficientemente finos. La solución aplicada multiplica cada matriz de pesos por una potencia de dos (2^7 a 2^10) antes de cuantizar y guarda la inversa como `<nombre>.scale`, que el fork vuelve a aplicar tras el producto de matrices. La matriz de embedding/output compartida no admite esa escala y usa un tipo estándar de llama.cpp. Las cuantizaciones se generaron con `llama-quantize --imatrix` sobre una matriz de importancia derivada de `calibration_datav3`, partiendo del BF16 oficial.

## Capacidades

- Generación de texto y reescritura estilística en inglés y chino.
- Preservación de hechos en la reescritura: la model card reporta que un borrador de prueba con cinco hechos (fecha, recuento, nombre, año e importe) conservó los cinco en todos los archivos con decodificación greedy.
- Conversación multi-turno (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints (`endpoints_compatible`).
- Plantilla de chat y valores de muestreo por defecto heredados del GGUF de los autores.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Reescritura editorial de borradores asistidos por IA: el modelo transforma texto sintético en prosa con variación estilística humana manteniendo cifras y citas, adecuado para redacciones que publican contenido revisado por humanos.
- Localización de contenido entre inglés y chino: al soportar ambos idiomas y conservar invariantes factuales, sirve para adaptar comunicados o artículos manteniendo datos verificables.
- Despliegue en estaciones de trabajo AMD: los archivos ROCmFPX con escalas por tensor permiten ejecutar el modelo en GPUs AMD vía Vulkan o HIP/ROCm, incluida Strix Halo, donde las cuantizaciones estándar pueden no aprovechar el hardware.
- Generación de variantes de texto para pruebas A/B: producir múltiples reformulaciones de un mismo borrador para evaluar preferencia de lectores sin alterar los datos del original.
- Enmascarado de estilo en pipelines de contenido: integrar el modelo como paso de post-procesado tras un generador para reducir marcadores estilísticos típicos de texto IA antes de la publicación.
- Prototipado con memoria limitada: el archivo Q4_0 ROCmFP4 FAST (6,3 GB) permite ejecutar el modelo en GPUs con poca VRAM priorizando velocidad sobre fidelidad.

## Benchmarks y rendimiento

Métricas de fidelidad frente al BF16 de los autores (divergencia KL sobre 40 fragmentos de 512 tokens de wikitext-2, y porcentaje de mismo token top):

| Archivo | Tamano | KL a BF16 | Mismo token top |
|---|---:|---:|---:|
| humanizer-12b-Q8_0_ROCMFPX | 12,3 GB | 0,00024 | 99,3% |
| humanizer-12b-Q6_K_ROCMFPX | 9,8 GB | 0,0023 | 97,8% |
| humanizer-12b-Q4_0_ROCMFP4_STRIX | 6,7 GB | 0,040 | 91,9% |
| humanizer-12b-Q4_0_ROCMFP4_FAST | 6,3 GB | 0,047 | 90,8% |

Comparación con cuantizaciones estándar de llama.cpp medidas del mismo modo:

| Archivo stock | Tamano | KL a BF16 | Mismo token top |
|---|---:|---:|---:|
| Q8_0 | 12,7 GB | 0,00064 | 98,8% |
| Q6_K | 10,0 GB | 0,0026 | 97,8% |
| Q4_K_M | 7,4 GB | 0,0186 | 94,1% |

Efecto de las escalas por tensor en ROCmFPX (KL a BF16):

| Precision | ROCmFPX sin escalas | ROCmFPX con escalas |
|---|---:|---:|
| 8-bit | 0,0112 | 0,00024 |
| 6-bit | 0,0080 | 0,0023 |
| 4-bit STRIX | 0,053 | 0,040 |
| 4-bit FAST | 0,064 | 0,047 |

A 4 bits, un Q4_K_M estándar (KL 0,0186) permanece más cerca del BF16 que los archivos ROCmFP4, que priorizan tamaño y velocidad en AMD. No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 6,3 GB (Q4 FAST) y 12,3 GB (Q8_0) solo para pesos; hay que añadir overhead de contexto y caché KV.
- GPUs objetivo: AMD con soporte Vulkan o HIP/ROCm; la receta STRIX apunta a Strix Halo (gfx1151) y la model card menciona RX 7900 (gfx1100).
- Cabe en GPUs de consumo con 8-12 GB o más según el archivo elegido; el Q4 FAST es el más ligero.
- Despliegue: exclusivamente mediante el fork HV3002/ROCmFPX de llama.cpp (compilación con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON`); llama.cpp estándar, LM Studio, Ollama y otras builds de ROCmFPX pueden no cargar estos archivos.
- Latencia y throughput: no disponibles; la model card no publica mediciones y advierte de que los archivos no se han probado aún en hardware AMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| humanizer-12b-ROCmFPX (esta ficha) | 11,9B | no disponible | Apache 2.0 | GGUF ROCmFPX, requiere fork HV3002 |
| jialinyyzz/humanizer (base) | ~12B (Gemma 4 12B fine-tune) | no disponible | Apache 2.0 | Pesos originales y GGUF estándar; incluye QAT de 2, 3 y 4 bits |
| jialinyyzz/humanizer-GGUF | ~12B | no disponible | Apache 2.0 | GGUF estándar de llama.cpp, BF16 y cuantizaciones QAT |

La ventaja de la variante ROCmFPX es el soporte nativo de tipos de baja precisión en AMD y la fidelidad superior del 8 y 6 bits frente a Q8_0 y Q6_K estándar; su desventaja es la dependencia de un fork concreto y la falta de validación en hardware AMD. No se dispone de modelos comparables de reescritura de texto en la información proporcionada más allá de las propias variantes del modelo base.

## Limitaciones y advertencias

- Archivos no probados en hardware AMD según la propia model card; el funcionamiento en GPUs reales está pendiente de validación.
- Requieren HV3002/ROCmFPX compilado a partir del 23 de octubre de 2026 o posterior; otras builds pueden no cargarlos.
- A 4 bits, las cuantizaciones ROCmFP4 son menos fieles al BF16 que un Q4_K_M estándar, por lo que conviene usar el 8 o 6 bits si la memoria lo permite.
- Solo inglés y chino; no hay soporte documentado de otros idiomas.
- El nombre `Q6_K_ROCMFPX` corresponde a pesos `Q6_0_ROCMFPX`, no a un Q6_K estándar.
- Las métricas KL se midieron sobre texto general (wikitext-2), no sobre datos de reescritura; el rendimiento en la tarea objetivo puede diferir.
- No es una release oficial del modelo; el crédito y los pesos originales pertenecen a jialinyyzz.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base Gemma 4 12B.
- No se documentan salvaguardas específicas frente a alucinaciones en la reescritura; la preservación de hechos se validó solo en un borrador de prueba con cinco hechos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/humanizer-12b-ROCmFPX
- Modelo base: https://huggingface.co/jialinyyzz/humanizer
- GGUF oficiales de los autores: https://huggingface.co/jialinyyzz/humanizer-GGUF
- Fork ROCmFPX (HV3002): https://github.com/HV3002/ROCmFPX
- ROCmFPX (repositorio referenciado en la model card): https://github.com/charlie12345/ROCmFPX
