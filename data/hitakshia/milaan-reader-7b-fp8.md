# hitakshiA/Milaan-Reader-7B-FP8

## Resumen
Milaan-Reader-7B-FP8 es una versión cuantizada a 8 bits (FP8) de Milaan-Reader-7B, un modelo de visión y lenguaje de 7,76 mil millones de parámetros especializado en lectura de tablas y números manuscritos sobre documentación india (registros de obra, facturas municipales y libros de obra). Lo desarrolla el autor independiente hitakshiA y parte de un ajuste fino de BharatGen Patram 1.5 7B; no se trata de un modelo nuevo, sino de una copia comprimida con idénticas instrucciones y formato de salida (HTML de filas y celdas, o el número tal cual).

La relevancia práctica del modelo está en la compresión: el original en 16 bits ocupa 15,5 GB (14,5 GiB de pesos), mientras que esta copia FP8 ocupa 9,0 GB (8,4 GiB de pesos) manteniendo los mismos resultados en lectura de números (93,4% de acierto global) y mejorando la latencia (13,7 s de mediana por página frente a 20,5 s). Está pensada para GPU con capacidad de cómputo FP8 (Ada, Hopper, Blackwell: RTX 40 y 50, L4, H100 y posteriores) con 32 GB o más de VRAM.

El modelo se publica bajo licencia Apache 2.0, con soporte declarado de inglés, hindi y maratí, y se sirve mediante vLLM 0.30.0 con un parche de BharatGen incluido en el repositorio.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal imagen-texto basado en Patram 1.5 7B (arquitectura exacta no disponible) |
| Parametros totales | 7.760.786.896 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (compressed-tensors); existe copia W4A16 de 4 bits y versión original en 16 bits |
| Idiomas soportados | en, hi, mr |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), con custom_code |

## Arquitectura y entrenamiento
No hay descripción detallada de la arquitectura en la información proporcionada. La model card indica que Milaan-Reader-7B es un ajuste fino de BharatGen Patram 1.5 7B orientado a lectura de tablas manuscritas y documentación india, con capacidades de imagen-texto a texto y conversación. Esta copia concreta de 7,76 mil millones de parámetros se ha cuantizado a FP8 con el formato compressed-tensors, manteniendo las mismas instrucciones y el mismo comportamiento de salida (tablas en HTML o el número manuscrito transcrito).

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada; la model card remite a la ficha del modelo completo para esos datos. Requiere custom_code, lo que implica ejecutar código personalizado del repositorio al cargar el modelo.

## Capacidades
- Lectura de tablas manuscritas: convierte fragmentos de tabla de tres a diez filas (o una celda suelta) en HTML estructurado.
- Reconocimiento de números manuscritos: devuelve el número tal como está escrito, con un 93,4% de acierto en número completo sobre el conjunto de prueba abierto.
- Comprensión de documentos indios: entrenado y evaluado sobre registros de obra, facturas municipales y libros de obra de la India.
- Conversación imagen-texto: pipeline image-text-to-text con modo conversacional.
- Multilingüe limitado a inglés, hindi y maratí.
- Orientado a instrucciones específicas de extracción (una instrucción por página), no a diálogo abierto general.
- No se declara soporte de tool calling, agentes ni modo de razonamiento ampliado.

## Casos de uso
- Digitalización de registros de obra municipales: el modelo convierte páginas escaneadas de libros de obra (como las 75 páginas de 40 expedientes de Bengaluru usadas en la evaluación) en tablas HTML procesables, con 81,7% de acierto en 2.263 cifras en páginas completas.
- Procesamiento masivo de facturas de servicios: en la propia demo Milaan, con el modelo como componente, un archivo de 43 páginas se procesa en 50 minutos sobre una L4 de 24 GB usando la copia de 4 bits; la copia FP8 es adecuada si hay VRAM suficiente para los modelos auxiliares.
- Extracción de celdas concretas para flujos de validación: la consulta de una celda tarda 0,06 s de mediana, lo que permite extraer campos individuales (importes, fechas, referencias) en pipelines de comprobación.
- Ingesta documental en administración pública y auditoría: la salida en HTML facilita el volcado a bases de datos y sistemas de gestión, y el licenciamiento Apache 2.0 no restringe el uso comercial.
- Automatización de reintentos y control de calidad: al mantener 93,4% de acierto y 260/260 tablas devueltas como tablas en la prueba de fragmentos, es utilizable en producción como extractor de primera pasada con revisión humana en los casos de confianza baja.
- Despliegue en servidor con API compatible con vLLM: el repositorio incluye un script de lanzamiento (launch_vllm.sh) que arranca un servidor HTTP en localhost:8000, apto para integración mediante peticiones HTTP.

## Benchmarks y rendimiento
Datos declarados por el autor (verificados: false), sobre el conjunto UoS Data Rescue (Zenodo) y páginas retenidas de expedientes públicos, comparando las tres copias del modelo en la misma GPU (NVIDIA RTX PRO 6000) y el mismo servidor:

| Métrica | 16 bits | FP8 | 4 bits |
|---|---:|---:|---:|
| Test abierto, 575 números sueltos, número completo correcto | 93,4% (91,1-95,1) | 93,4% (91,1-95,1) | 93,4% (91,1-95,1) |
| De estos, 132 de dos colecciones retenidas íntegras | 94,7% | 94,7% | 94,7% |
| 260 fragmentos de tabla devueltos como tabla | 260 | 260 | 260 |
| Páginas completas de facturas y libros de obra reales, 2.263 cifras | 81,1% (79,4-82,6) | 81,7% (80,0-83,2) | 80,4% (78,7-82,0) |
| Segundos por página completa (mediana de 40) | 20,5 | 13,7 | 9,4 |
| 95 de 100 páginas completas terminadas en | 104 s | 73 s | 18 s |
| Segundos por pregunta corta | 0,09 | 0,07 | 0,06 |
| Segundos por celda | 0,08 | 0,06 | 0,06 |
| Tamaño en disco | 15,5 GB | 9,0 GB | 5,9 GB |
| Memoria para pesos | 14,5 GiB | 8,4 GiB | 5,6 GiB |

En la demo Milaan (40 expedientes públicos con 2.263 cifras, código idéntico), la copia FP8 leyó correctamente el 73,1% de las cifras y la de 16 bits el 73,5%; la de 4 bits alcanzó 67,6% en un ajuste más simple. Según el autor, los rangos de confianza se solapan en páginas completas, por lo que no puede afirmarse que una copia lea mejor que otra.

## Requisitos de hardware
- VRAM estimada: 8,4 GiB para los pesos en FP8, más memoria de trabajo del servidor; el autor recomienda una GPU con capacidad de cómputo FP8 y 32 GB o más.
- GPU recomendadas: NVIDIA Ada, Hopper y Blackwell (RTX 40 y 50, L4, H100 y posteriores). La memoria exacta para contexto y procesamiento de imagen no está disponible.
- En GPU de 24 GB: la copia FP8 no arranca junto con los modelos auxiliares de Milaan porque falta memoria para procesar una página; en ese caso el autor indica usar la copia de 4 bits (con max 21,8 GB usados en una L4).
- Opciones de despliegue: vLLM 0.30.0 con el parche de BharatGen incluido en el repositorio (script launch_vllm.sh), Linux, Docker con NVIDIA Container Toolkit y Python 3.10 o superior. No se mencionan llama.cpp ni Ollama.
- Rendimiento: 13,7 s de mediana por página completa (≈1.740 tokens de salida), 73 s para el percentil 95, 0,07 s por pregunta corta y 0,06 s por celda, en una RTX PRO 6000 en reposo con una petición a la vez. En la demo con L4 el archivo de 43 páginas costó 0,81 dólares a 0,98 dólares por hora, con la copia de 4 bits.
- El modelo requiere custom_code para cargarse.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Acierto declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Milaan-Reader-7B-FP8 | 7,76 mil M | no disponible | 93,4% (números sueltos, 575 casos) | Apache 2.0 | HF, este repo (106 descargas) |
| Milaan-Reader-7B (16 bits) | 7,76 mil M | no disponible | 93,4% números; 81,1% páginas | Apache 2.0 | HF, repositorio hermano |
| Milaan-Reader-7B-W4A16 (4 bits) | 7,76 mil M | no disponible | 93,4% números; 80,4% páginas | Apache 2.0 | HF, repositorio hermano |
| BharatGen Patram 1.5 7B (base) | no disponible | no disponible | no disponible | no disponible en esta ficha | HF (bharatgenai/Patram1.5-7B) |

No se dispone de modelos competidores de la misma categoría con datos en la información proporcionada.

## Limitaciones y advertencias
- Los resultados de benchmarks están marcados como no verificados (verified: false) y los ha declarado el autor.
- Las diferencias entre 16 bits, FP8 y 4 bits no son estadísticamente significativas en páginas completas y los rangos se solapan; en la demo real la precisión sobre cifras bajó al 73,1%.
- La cola larga de latencias: dos páginas alcanzaron el límite de 8.192 tokens en 16 bits y FP8, y una en 4 bits, lo que provoca tiempos muy superiores a la mediana.
- El modelo está especializado en tablas y números manuscritos sobre documentación india; su comportamiento fuera de ese dominio no está documentado.
- Debe usarse sobre GPU con soporte FP8; en tarjetas de 24 GB no coexiste con los modelos auxiliares de Milaan y el autor recomienda la copia de 4 bits.
- Licencia Apache 2.0: permite uso comercial sin restricciones declaradas, pero el modelo base y el código personalizado (custom_code) deben auditarse antes de producción.
- Capacidad de idiomas limitada a en, hi y mr; no se documenta cobertura de otros idiomas ni de escrituras no latinas más allá de las citadas.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible; al ser un modelo de extracción, la salida debe validarse frente a la imagen fuente.
- El despliegue depende de vLLM 0.30.0 y del parche de BharatGen incluido en el repositorio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hitakshiA/Milaan-Reader-7B-FP8
- Modelo base completo (16 bits): https://huggingface.co/hitakshiA/Milaan-Reader-7B
- Copia de 4 bits: https://huggingface.co/hitakshiA/Milaan-Reader-7B-W4A16
- Milaan Finder: https://huggingface.co/hitakshiA/Milaan-Finder
- Modelo original Patram 1.5 7B: https://huggingface.co/bharatgenai/Patram1.5-7B
- Demo Milaan: https://milanpatram.vercel.app/
- Conjunto de prueba UoS Data Rescue: https://zenodo.org/records/15730546
- NVIDIA Container Toolkit: https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html
