# Lumenth/lume-v1.2-GGUF

## Resumen

Lume v1.2 es un modelo de lenguaje especializado en comprensión de documentos administrativos y profesionales en francés, desarrollado por Lumenth como un finetune de Olala v1.0 mini (7A1B) de OVHcloud. Se distribuye en formato GGUF y sigue un paradigma que el autor denomina "System 1": en lugar de generar texto libre, el modelo lee un documento una sola vez y devuelve una probabilidad calibrada para cada respuesta candidata propuesta en la consulta.

El modelo resuelve tareas de clasificación y verificación documental: identificar el servicio responsable de un pago, comprobar una fecha límite, evaluar la urgencia de un recordatorio o verificar la presencia de un dato. Su relevancia radica en que permite desplegar un sistema de decisión documental completamente offline sobre infraestructura propia (Linux x86-64 CPU/CUDA o Windows x64), manteniendo los documentos dentro de la organización, algo crítico en el tratamiento de documentación administrativa sensible.

Con 6.789.146.340 parámetros totales (aproximadamente 6,79 mil millones), el modelo se ofrece en dos cuantizaciones GGUF (BF16 y Q5_K_M) junto con un motor de inferencia propio, `lume.cpp`, y binarios precompilados para CPU y GPU NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Olala v1.0 mini 7A1B); arquitectura interna no detallada |
| Parametros totales | 6.789.146.340 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (13,61 GB) y Q5_K_M (6,00 GB) |
| Idiomas soportados | Francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Lume v1.2 es un fine-tune de Olala v1.0 mini 7A1B de OVHcloud, un modelo de fundación francés de aproximadamente 6,79 mil millones de parámetros. La model card no detalla la arquitectura interna del modelo base (número de capas, dimensiones, mecanismo de atención) ni el volumen de tokens de entrenamiento o la composición del dataset utilizado en el fine-tune.

La innovación principal es el paradigma de inferencia "System 1": el modelo no genera texto, sino que procesa el documento una única vez y emite una probabilidad para cada opción de respuesta suministrada en la consulta. Esto permite tres tipos de salida: selección de opción (`choice`), puntuación numérica (`score`, como media ponderada de niveles) y verificación booleana (`noul`). La versión v1.2 mejora el recortejo de información entre dos pasajes de un mismo documento (de 39/53 a 44/53 aciertos antes de exportar) manteniendo el formato de consulta idéntico a v1.1. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Clasificación de documentos administrativos y profesionales en francés con salida probabilística calibrada.
- Selección de opción entre candidatos (`choice`): identificar la parte o servicio responsable de una acción.
- Verificación de umbrales y condiciones (`score`): evaluar la urgencia de un recordatorio en una escala numérica.
- Verificación de presencia (`noul`): confirmar si un dato o acción aparece en el documento.
- Recortejo de información entre dos pasajes de un mismo documento (capacidad reforzada en v1.2).
- Reconocimiento de forma o registro del documento.
- Inferencia offline sin llamadas a servicios externos.
- Ejecución en CPU y GPU (CUDA) mediante el motor propio `lume.cpp`.
- No se documentan capacidades de generación de texto libre, tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Gestión de cuentas por pagar: el modelo identifica qué servicio o departamento debe abonar una factura y verifica si el documento fue transmitido, con probabilidades calibradas (por ejemplo, 99,26 % para el servicio responsable) que permiten fijar umbrales de automatización.
- Evaluación de urgencia de recordatorios: dado un documento con plazos, el modelo devuelve una puntuación numérica (por ejemplo, 0,25 sobre 2) que puede alimentar un sistema de priorización de cobros o reclamaciones.
- Verificación documental en auditoría: comprobar la presencia o ausencia de cláusulas, fechas o menciones obligatorias en contratos y expedientes, con salida booleana probabilística.
- Clasificación de expedientes administrativos: asignar documentos entrantes a la categoría o servicio correspondiente mediante preguntas de opción única.
- Despliegue en infraestructura soberana: al ejecutarse offline con `lume.cpp` en Linux CPU/CUDA o Windows, encaja en entornos con requisitos de residencia de datos en Francia o la UE.
- Procesamiento por lotes de archivos: el modelo procesa cada documento en una sola pasada y responde múltiples preguntas anexas sobre el mismo documento, lo que reduce el coste frente a enfoques generativos multi-turno.
- Validación de formularios y solicitudes: verificar que un documento cumple umbrales o contiene los campos requeridos antes de su tramitación.

## Benchmarks y rendimiento

Evaluación interna sobre 442 documentos franceses (363 preguntas de opción única con respuesta de referencia ≥ 80 % de probabilidad media según dos modelos evaluadores):

| Tarea | Preguntas | v1.1 antes de export | v1.2 antes de export | v1.2 BF16 | v1.2 Q5_K_M |
|---|---:|---:|---:|---:|---:|
| Recortar dos pasajes | 53 | 39/53 (73,6 %) | 44/53 (83,0 %) | 44/53 (83,0 %) | 42/53 (79,2 %) |
| Identificar una parte | 69 | 65/69 (94,2 %) | 66/69 (95,7 %) | 66/69 (95,7 %) | 66/69 (95,7 %) |
| Verificar un umbral | 67 | 64/67 (95,5 %) | 64/67 (95,5 %) | 64/67 (95,5 %) | 64/67 (95,5 %) |
| Clasificar un elemento | 62 | 59/62 (95,2 %) | 59/62 (95,2 %) | 59/62 (95,2 %) | 58/62 (93,5 %) |
| Verificar una presencia | 51 | 49/51 (96,1 %) | 49/51 (96,1 %) | 49/51 (96,1 %) | 50/51 (98,0 %) |
| Reconocer forma o registro | 61 | 55/61 (90,2 %) | 55/61 (90,2 %) | 54/61 (88,5 %) | 54/61 (88,5 %) |
| **Conjunto** | 363 | 331/363 (91,2 %) | 337/363 (92,8 %) | 336/363 (92,6 %) | 334/363 (92,0 %) |

Incluyendo las preguntas ambiguas, la tasa de acuerdo sobre los 442 documentos es del 86,4 % tanto en BF16 como en Q5_K_M. Ambos GGUF se evaluaron con `lume.cpp` en CPU.

Comparación sobre un conjunto de validación de 449 preguntas (medido antes de exportar, primer acierto, mismo umbral de referencia del 80 %):

| Modelo | Aciertos | Tasa |
|---|---:|---:|
| Olala mini | 317/449 | 70,6 % |
| Lume v1.1 | 399/449 | 88,9 % |
| Lume v1.2 | 408/449 | 90,9 % |
| Jev 1.13 | 440/449 | 98,0 % |

Nota: el conjunto de 449 preguntas se utilizó durante el desarrollo de Lume; Olala mini se evaluó por generación con nivel de razonamiento medio y sin ejemplos en la instrucción, y Jev 1.13 vía su API.

## Requisitos de hardware

- VRAM estimada: el GGUF Q5_K_M ocupa 6,00 GB y el BF16 13,61 GB; la inferencia puede ejecutarse íntegramente en CPU con `-ngl 0`.
- GPU recomendadas: el binario CUDA está compilado para CUDA 12.8 y compute capability SM 8.6 (por ejemplo, RTX 30xx y superiores, A100, H100). No se documentan otras compilaciones GPU.
- Cabe en GPU de consumo: sí, la cuantización Q5_K_M (6 GB) cabe en tarjetas con 8 GB o más de VRAM; la BF16 (13,61 GB) requiere 16 GB o más.
- Opciones de despliegue: motor propio `lume.cpp` con servidor HTTP (`lume-server`), binarios para Linux x86-64 CPU, Linux x86-64 CUDA 12.8 y un ZIP completo para Windows x64. Requisitos del binario Linux: Ubuntu 24.04 x86-64 con AVX2, FMA, F16C, BMI2, `libgomp1` y `libstdc++6`. Se incluye Dockerfile y código fuente de `lume.cpp`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (449 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lume v1.2 | 6,79 mil M | no disponible | 90,9 % (408/449) | Apache 2.0 | GGUF + motor propio |
| Lume v1.1 | no disponible | no disponible | 88,9 % (399/449) | Apache 2.0 | GGUF |
| Olala v1.0 mini (base) | 7A1B (etiqueta del modelo) | no disponible | 70,6 % (317/449) | no disponible | Hugging Face |
| Jev 1.13 | no disponible | no disponible | 98,0 % (440/449) | no disponible | API |

Jev 1.13 supera a Lume v1.2 en el conjunto de validación (98,0 % frente a 90,9 %), pero se evalúa vía API, lo que implica dependencia de un servicio externo, mientras que Lume se ejecuta offline. Olala mini, el modelo base, queda claramente por debajo (70,6 %), lo que indica que el fine-tune aporta una mejora sustancial en la tarea específica.

## Limitaciones y advertencias

- El modelo solo soporta francés; no se documenta rendimiento en otros idiomas.
- Está especializado en comprensión documental con salida probabilística; no es un modelo generativo y no debe usarse para tareas de generación libre, código o razonamiento general.
- La evaluación se realizó sobre conjuntos internos del autor; la propia model card advierte de que no sustituye una evaluación sobre los documentos propios del usuario.
- El conjunto de 449 preguntas se usó durante el desarrollo, por lo que los resultados pueden estar optimizados respecto a ese conjunto.
- No se documentan sesgos conocidos, longitud de contexto máxima ni comportamiento ante documentos muy largos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Olala v1.0 mini debe verificarse por separado en cuanto a sus términos.
- El binario Linux exige Ubuntu 24.04 x86-64 con instrucciones AVX2, FMA, F16C y BMI2; no funcionará en CPUs más antiguas.
- La compilación CUDA está limitada a SM 8.6 y CUDA 12.8; otras arquitecturas GPU requieren recompilación.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las probabilidades de salida pueden ser poco calibradas en documentos atípicos o ambiguos (la tasa de acuerdo baja al 86,4 % al incluir preguntas ambiguas).

## Enlaces

- Hugging Face: https://huggingface.co/Lumenth/lume-v1.2-GGUF
- Modelo base (Olala v1.0 mini 7A1B): https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Versión anterior (Lume v1.1 GGUF): https://huggingface.co/Lumenth/lume-v1.1-GGUF
- Web del autor: https://lumenth.fr
- Motor CPU Linux: https://huggingface.co/Lumenth/lume-v1.2-GGUF/resolve/main/lume-linux-x64-cpu.tar.gz
- Motor CUDA Linux: https://huggingface.co/Lumenth/lume-v1.2-GGUF/resolve/main/lume-linux-x64-cuda.tar.gz
- Paquete Windows: https://huggingface.co/Lumenth/lume-v1.2-GGUF/resolve/main/Lume-v1.2-Windows-x64.zip
- GGUF Q5_K_M: https://huggingface.co/Lumenth/lume-v1.2-GGUF/resolve/main/Lume-v1.2-Q5_K_M.gguf
- GGUF BF16: https://huggingface.co/Lumenth/lume-v1.2-GGUF/resolve/main/Lume-v1.2-BF16.gguf
- Código fuente de lume.cpp y Dockerfile: https://huggingface.co/Lumenth/lume-v1.2-GGUF/resolve/main/lume.cpp-v1.2-source.tar.gz
- Sumas SHA-256: https://huggingface.co/Lumenth/lume-v1.2-GGUF/raw/main/SHA256SUMS.txt
