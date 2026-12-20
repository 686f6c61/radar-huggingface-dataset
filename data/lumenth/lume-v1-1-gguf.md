# Lumenth/lume-v1.1-GGUF

## Resumen

Lume v1.1 GGUF es una especialización del modelo francés Olala-v1.0-mini-7A1B de OVHcloud, desarrollada por Lumenth para la lectura y clasificación de documentos administrativos y profesionales en francés. Se trata de un modelo de tipo "System 1": en lugar de generar texto libre, calcula directamente la probabilidad de cada respuesta candidata propuesta en una sola pasada, lo que permite obtener decisiones estructuradas (selección entre opciones, puntuaciones de urgencia, respuestas sí/no) sin decodificación autoregresiva.

El modelo se distribuye en formato GGUF con un motor propio (lume.cpp) para Linux x86-64 (CPU y CUDA 12.8) y Windows x64, pensado para despliegue local y offline. Con 6.789.146.340 parámetros totales según los metadatos del Hub y una arquitectura MoE heredada del modelo base (7A1B), está orientado a entornos donde los documentos no deben salir de la infraestructura del usuario, con licencia Apache 2.0.

Su relevancia radica en que ofrece una alternativa de pesos abiertos y ejecución local para tareas de extracción y clasificación documental en francés, con resultados medidos frente al modelo base sin adaptar y frente a Jev 1.13 en un conjunto de validación interno de 449 preguntas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (derivada de Olala-v1.0-mini-7A1B; detalles de capas no disponibles) |
| Parametros totales | 6.789.146.340 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M, BF16 |
| Idiomas soportados | frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Lume v1.1 es un fine-tuning de OVHaiLLM/Olala-v1.0-mini-7A1B, un modelo de fundación francés de OVHcloud con arquitectura Mixture of Experts (la nomenclatura 7A1B del modelo base sugiere aproximadamente 7.000 millones de parámetros totales y 1.000 millones activos, aunque el dato exacto de parámetros activos no está disponible en la información proporcionada). El modelo resultante conserva los 6.789.146.340 parámetros de pesos completos.

La innovación principal no está en la arquitectura sino en el paradigma de inferencia: Lume no genera texto, sino que evalúa en una única pasada la probabilidad de cada opción candidata proporcionada por el usuario. Esto elimina la variabilidad de la decodificación autoregresiva y permite obtener simultáneamente decisiones de tipo `choice` (selección entre opciones), `score` (media ponderada de niveles propuestos) y `noul` (probabilidad de respuesta positiva). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de fine-tuning ni el uso de RLHF o DPO.

## Capacidades

- Clasificación de documentos administrativos y profesionales en francés mediante selección probabilística entre opciones candidatas.
- Extracción de decisiones estructuradas: identificación de responsable, verificación de plazos, evaluación de urgencia de una acción.
- Salida de tres tipos: elección entre opciones (`choice`), puntuación numérica ponderada (`score`) y probabilidad de respuesta positiva (`noul`).
- Procesamiento en una sola pasada sin generación autoregresiva, lo que reduce latencia y variabilidad.
- Ejecución local y offline en Linux x86-64 (CPU o GPU NVIDIA CUDA 12.8) y Windows x64.
- Capacidad multilingüe limitada al francés según la model card.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- **Clasificación de facturas y documentos contables**: el modelo permite identificar en una sola llamada el servicio responsable de un pago, verificar si un documento ha sido transmitido y evaluar la urgencia de una relance, usando las salidas `choice`, `noul` y `score` sobre opciones predefinidas.
- **Gestión de plazos y alertas**: comparar fechas y plazos de un documento frente a umbrales definidos (por ejemplo, "pagar en menos de cinco días laborables") mediante preguntas de tipo "comparar una valeur à un seuil", tarea en la que el modelo alcanza un 97,5 % de acierto top-1 en el conjunto de validación interno.
- **Enrutamiento de documentos a departamentos**: clasificar un documento entrante y asignarlo al servicio correspondiente (contabilidad, legal, recursos humanos) usando la tarea "identifier le responsable", con un 94,5 % de acierto top-1 en validación.
- **Verificación de cumplimiento documental**: comprobar la presencia o ausencia de cláusulas, firmas o menciones obligatorias en contratos y documentos profesionales ("vérifier la présence d'un élément", 86,0 % top-1 en validación).
- **Procesamiento de documentos sensibles con soberanía de datos**: al ejecutarse en local con lume.cpp y no requerir conexión externa, es adecuado para administraciones públicas o empresas francesas que no pueden enviar documentos a APIs en la nube.
- **Detección de urgencia en bandejas de entrada**: puntuar correos y documentos recibidos con un score de urgencia (0 a 2) para priorizar su tratamiento en flujos de trabajo internos.
- **Recorte y cruce de información entre secciones**: localizar y contrastar datos presentes en dos pasajes distintos de un mismo documento ("recouper deux passages", 82,7 % top-1 en validación), aunque esta es la tarea con mayor margen de mejora del modelo.

## Benchmarks y rendimiento

Resultados top-1 sobre el conjunto de validación interno en francés de 449 preguntas de opción múltiple (modelo v1.1 antes de cuantización):

| Tarea | Preguntas | Olala mini¹ | Lume v1.1 | Jev 1.13 |
|---|---:|---:|---:|---:|
| Comparar un valor con un umbral | 80 | 78,8 % | 97,5 % | 98,8 % |
| Identificar el responsable | 55 | 69,1 % | 94,5 % | 100 % |
| Clasificar un elemento | 74 | 81,1 % | 93,2 % | 100 % |
| Verificar la presencia de un elemento | 86 | 77,9 % | 86,0 % | 100 % |
| Recortar dos pasajes | 81 | 54,3 % | 82,7 % | 98,8 % |
| Reconocer la forma o el registro | 73 | 61,6 % | 80,8 % | 90,4 % |
| **Conjunto** | **449** | **70,6 %** | **88,9 %** | **98,0 %** |

¹ Olala mini sin adaptación y con razonamiento medio. Los resultados de Lume corresponden al modelo v1.1 antes de cuantización. El protocolo compara las cuatro configuraciones sobre las mismas preguntas; Olala mini responde por generación sin ejemplos en la instrucción, Lume calcula directamente las probabilidades de las opciones en una pasada y Jev 1.13 se consulta vía API. La adaptación de Olala aporta 18,3 puntos sobre el conjunto de validación; la diferencia con Jev 1.13 es de 9,1 puntos.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: Q5_K_M ocupa 6,00 GB en disco; BF16 ocupa 13,61 GB. La VRAM necesaria en GPU será aproximadamente equivalente al tamaño del fichero más el overhead del runtime (no cuantificado en la información disponible).
- **GPU recomendadas**: el binario CUDA 12.8 está compilado para arquitectura SM 8.6 (por ejemplo, RTX 30xx y A10). Para otras arquitecturas es necesario compilar lume.cpp desde las fuentes. No se especifican modelos concretos como A100 o H100.
- **Consumer GPU**: con Q5_K_M (6,00 GB) cabe en GPUs de 8 GB o más; en BF16 (13,61 GB) requiere 16 GB o más. La versión CPU permite ejecución sin GPU.
- **Opciones de despliegue**: lume.cpp con servidor propio (`lume-server`) para Linux x86-64 (CPU y CUDA) y Windows x64. No se documenta compatibilidad con vLLM, llama.cpp estándar, Ollama o TGI.
- **Requisitos de CPU**: Ubuntu 24.04 x86-64 con AVX2, FMA, F16C, BMI2, `libgomp1` y `libstdc++6`.
- **Latencia y throughput**: no disponibles. La model card indica que las dos configuraciones (CPU con Q5_K_M y CUDA con BF16) fueron verificadas, pero no publica cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (validación 449 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lume v1.1 | 6.789.146.340 totales (activos no disponibles) | no disponible | 88,9 % top-1 | Apache 2.0 | GGUF, motor lume.cpp |
| Olala-v1.0-mini-7A1B | ~7A1B (nomenclatura del modelo base) | no disponible | 70,6 % top-1 con razonamiento medio | no disponible | Hugging Face (OVHaiLLM) |
| Jev 1.13 | no disponible | no disponible | 98,0 % top-1 | no disponible | API |

La comparación se limita al conjunto de validación interno del autor, no a benchmarks públicos, y Jev 1.13 se evalúa vía API sin acceso a pesos. No se dispone de información sobre otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en francés; no se documenta soporte para otros idiomas.
- El paradigma "System 1" requiere que el usuario proporcione las opciones candidatas: no genera texto libre ni respuestas abiertas.
- La tarea de recortar dos pasajes del mismo documento es la más débil (82,7 % top-1), con un margen de 9,1 puntos respecto a Jev 1.13.
- Los resultados provienen de un conjunto de validación interno utilizado durante el desarrollo del modelo; el rendimiento sobre documentos reales del usuario puede diferir.
- Las cifras de benchmark corresponden al modelo v1.1 antes de cuantización; no se publican resultados específicos de la versión Q5_K_M.
- En GPU se recomienda BF16 para evitar inestabilidades del cálculo cuantificado, lo que duplica los requisitos de memoria frente a Q5_K_M.
- El binario CUDA está compilado para SM 8.6; otras arquitecturas de GPU requieren compilación desde fuentes.
- No se documentan sesgos conocidos, tasas de alucinación ni restricciones adicionales de la licencia Apache 2.0 para uso comercial.
- No se dispone de información sobre la longitud de contexto máxima ni sobre el comportamiento con documentos muy extensos.

## Enlaces

- Hugging Face: https://huggingface.co/Lumenth/lume-v1.1-GGUF
- Modelo base: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Sitio del autor: https://lumenth.fr
- Motor CPU Linux: https://huggingface.co/Lumenth/lume-v1.1-GGUF/resolve/main/lume-linux-x64-cpu.tar.gz
- Motor CUDA Linux: https://huggingface.co/Lumenth/lume-v1.1-GGUF/resolve/main/lume-linux-x64-cuda.tar.gz
- Pesos Q5_K_M: https://huggingface.co/Lumenth/lume-v1.1-GGUF/resolve/main/Lume-v1.1-Q5_K_M.gguf
- Pesos BF16: https://huggingface.co/Lumenth/lume-v1.1-GGUF/resolve/main/Lume-v1.1-BF16.gguf
- Paquete Windows: https://huggingface.co/Lumenth/lume-v1.1-GGUF/resolve/main/Lume-v1.1-Windows-x64.zip
- Código fuente de lume.cpp y Dockerfile: https://huggingface.co/Lumenth/lume-v1.1-GGUF/resolve/main/lume.cpp-v1.1-source.tar.gz
- Sumas SHA-256: https://huggingface.co/Lumenth/lume-v1.1-GGUF/raw/main/SHA256SUMS.txt
