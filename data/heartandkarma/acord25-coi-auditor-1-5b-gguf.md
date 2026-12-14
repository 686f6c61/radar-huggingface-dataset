# heartandkarma/acord25-coi-auditor-1.5b-GGUF

## Resumen

acord25-coi-auditor-1.5b es un modelo de lenguaje de 1.500 millones de parámetros, desarrollado por el usuario heartandkarma, obtenido mediante ajuste fino supervisado (LoRA) sobre Qwen/Qwen2.5-1.5B-Instruct. Su tarea es auditar certificados de seguro ACORD 25 contra un requisito de cobertura escrito: emitir un veredicto de cumplimiento, extraer 12 campos del certificado en JSON y listar las deficiencias detectadas (huecos de límite, endosos ausentes, discrepancia de tomador o póliza caducada).

El modelo resuelve un problema de automatización documental en el sector asegurador: convertir texto libre de certificados en salidas estructuradas y verificables sin depender de reglas escritas a mano. Se distribuye en formato GGUF (Q4_K_M y Q8_0), lo que permite ejecución en CPU con aproximadamente 1 GB de RAM, y su licencia Apache-2.0 no impone restricciones de acceso.

Es relevante por su enfoque en la métrica de falsos aprobados (certificados no conformes aprobados como verificados), que es el error costoso en cumplimiento. Sobre un conjunto de evaluación sintético de 200 filas, el modelo ajustado alcanza un 82,5 % de precisión exacta de veredicto frente al 20,0 % del modelo base, aunque queda por debajo de una línea base determinista de reglas (86,5 %) en entradas limpias y legibles por máquina.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino con LoRA sobre el modelo base |
| Parámetros totales | 1,5B (según nombre del modelo; recuento no verificado) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens en el ejemplo de uso publicado; contexto nativo del modelo base no confirmado en la información disponible |
| Tipos de cuantización | Q4_K_M y Q8_0 (GGUF); además se menciona un GGUF f16 intermedio usado para cuantizar |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el ajuste se generó a partir de un merge en bf16 convertido a GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only, y se ajusta mediante LoRA sobre un corpus de 1308 filas de entrenamiento de certificados ACORD 25 y requisitos de seguro sintéticos y ficticios (sin PII). El conjunto de evaluación publicado contiene 200 filas con 0 case_id compartidos y 0 hashes SHA-256 de texto canónico compartidos con el conjunto de entrenamiento, según el archivo de procedencia del autor.

La salida se contrata mediante un prompt de sistema que exige un único objeto JSON con las claves id, verdict, extracted y deficiencies. El modelo se entrena con una prioridad de veredicto definida: expired_or_policy_gap > coverage_limit_shortfall > missing_endorsement_or_holder > compliant_verified. Los campos extraídos se normalizan a enteros en USD y fechas ISO, en coincidencia byte a byte con el scorer de evaluación. No se documentan en la información disponible detalles sobre volumen de tokens, composición exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de veredictos de cumplimiento sobre certificados ACORD 25 con cuatro etiquetas posibles.
- Extracción estructurada de 12 campos del certificado en JSON: límites de CGL, umbrella, auto y workers' compensation, fechas de vigencia, endosos (additional insured, waiver of subrogation, primary noncontributory), tomador y asegurado nombrado.
- Detección de deficiencias: huecos de límite, endosos ausentes, discrepancia de tomador y caducidad.
- Salida JSON con esquema validado (100 % de JSON válido en el conjunto de evaluación).
- Comparación numérica de límites y razonamiento sobre fechas de vigencia.
- Soporte de conversación mediante plantilla de chat estilo ChatML (etiquetas im_start/im_end).
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Triaje de certificados en corredurías: procesar lotes de certificados ACORD 25 recibidos de asegurados y clasificarlos automáticamente en conformes o con deficiencias antes de la revisión manual, reduciendo el volumen de documentos que llegan a un técnico.
- Validación de requisitos contractuales: comparar los límites declarados en el certificado con los mínimos exigidos en un contrato de obra o arrendamiento y generar un informe JSON de huecos de cobertura.
- Integración en pipelines de cumplimiento: consumir la salida JSON directamente en un sistema de gestión documental o ERP, ya que el contrato de salida es estable y validable contra el scorer publicado.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con aproximadamente 1 GB de RAM en Q4_K_M, es adecuado para servidores modestos, portátiles o contenedores ligeros en oficinas de seguros.
- Preprocesado para revisión humana: usar las deficiencias detectadas como borrador que un broker o suscriptor revisa y confirma, dado que el modelo no sustituye una opinión de cobertura.
- Prototipado y pruebas de concepto: servir como base para evaluar la viabilidad de la automatización documental en una aseguradora antes de invertir en un motor de reglas o un modelo mayor.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre las 200 filas de evaluación retenidas, decodificación greedy y scorer oficial:

| Modelo | Precisión exacta de veredicto | Macro-F1 | JSON válido según esquema | Tasa de falsos aprobados | Precisión de extracción |
|---|---|---|---|---|---|
| Base Qwen2.5-1.5B-Instruct | 20,0 % | 0,092593 | 83,0 % | 84,0 % | 95,6 % |
| acord25-coi-auditor-1.5b (bf16 fusionado) | 82,5 % | 0,808374 | 100,0 % | 23,3 % | 100,0 % |
| Línea base determinista de reglas | 86,5 % | 0,849891 | 100,0 % | 6,7 % | 100,0 % |

Comportamiento por clase sobre las mismas 200 filas:

| Clase | F1 base | F1 ajustado | Recall ajustado | Soporte |
|---|---|---|---|---|
| compliant_verified | 37,0 % | 74,1 % | 100,0 % | 50 |
| coverage_limit_shortfall | 0,0 % | 100,0 % | 100,0 % | 45 |
| missing_endorsement_or_holder | 0,0 % | 100,0 % | 100,0 % | 53 |
| expired_or_policy_gap | 0,0 % | 49,3 % | 32,7 % | 52 |

Fidelidad de cuantización con inferencia real en llama.cpp sobre CPU, 12 filas estratificadas (3 por clase de veredicto): JSON parseable en 12/12, veredicto Q4_K_M igual al gold en 9/12 y veredicto Q4_K_M igual al veredicto bf16 fusionado en 12/12.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1 GB de RAM en CPU con Q4_K_M (986 MB de pesos); Q8_0 ocupa 1647 MB.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU. Cualquier GPU con al menos 2 GB de memoria libre puede alojar Q4_K_M.
- Cabe en GPU de consumo: sí, en tarjetas con 2 GB o más de VRAM; también en CPU sin GPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-completion), Ollama (se menciona en los tags y en el quickstart), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; las pruebas publicadas se ejecutaron en CPU con llama.cpp compilado desde fuente (commit 0f8f3d7b9).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| acord25-coi-auditor-1.5b | 1,5B | 2048 en ejemplo | Auditoría ACORD 25 | Apache-2.0 | GGUF en Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | contexto nativo del base | Instrucciones generales | Apache-2.0 | Hugging Face |
| Línea base determinista de reglas (incluida por el autor) | no aplica | no aplica | Reglas escritas a mano | no disponible | Incluida en el repositorio de evaluación |

No se dispone de información sobre otros modelos especializados en auditoría de certificados de seguro comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El corpus de entrenamiento y evaluación es sintético y ficticio; no se ha validado sobre certificados escaneados, con OCR, editados a mano o específicos de una aseguradora.
- La clase más débil es expired_or_policy_gap (recall 32,7 %, precisión 100,0 %): rara vez marca como caducado un certificado vigente, pero a menudo asigna una etiqueta no conforme incorrecta.
- En entradas limpias y legibles por máquina, una línea base determinista de reglas supera al modelo (86,5 % frente a 82,5 % de precisión exacta), por lo que su valor está en el parseo de texto libre sin reglas manuales.
- Tasa de falsos aprobados del 23,3 %: aproximadamente uno de cada cuatro certificados no conformes podría aprobarse como verificado, lo que exige revisión humana antes de cualquier decisión de cobertura.
- El modelo no constituye asesoramiento legal ni opinión de cobertura; su salida debe revisarse por un broker, suscriptor o abogado con licencia.
- Solo soporta inglés; no se documentan capacidades multilingües.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Riesgo de alucinación en campos extraídos no presentes en el texto del certificado, aunque la precisión de extracción publicada es del 100 % en el conjunto sintético.
- No se documentan sesgos específicos más allá de los derivados de un corpus sintético.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heartandkarma/acord25-coi-auditor-1.5b-GGUF
- Dataset de evaluación: https://huggingface.co/datasets/heartandkarma/acord25-coi-eval-200-sample
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de llama.cpp (runtime recomendado): https://github.com/ggml-org/llama.cpp
- Ollama (runtime alternativo): https://ollama.com
