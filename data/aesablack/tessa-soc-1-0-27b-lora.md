# AesaBlack/Tessa-SOC-1.0-27B-LoRA

## Resumen

Tessa SOC 1.0 27B LoRA es un adaptador PEFT de tipo QLoRA publicado por AesaBlack (firma Herecy) sobre el modelo base Qwen/Qwen3.8-27B en su revisión `37561816e66b5b9153b1b64c10968c18c1e6f4a0`. No es un modelo completo, sino un adaptador de bajo rango que se carga encima del base mediante `peft`, por lo que el repositorio ocupa 1,8 GB frente a los pesos completos del modelo de 27B. Su propósito es convertir un modelo generalista en un copiloto de operaciones de seguridad (SOC) orientado a blue team: triaje de alertas, caza de amenazas, contención conforme a un plan aprobado, calidad de tickets de incidente e higiene de secretos.

La relevancia del modelo está en su enfoque explícito anti-fabricación: según la model card, está entrenado para admitir cuando no sabe, no inventar CVE, hosts ni líneas de log, y ser honesto cuando una llamada a herramienta falla. Se presenta como la contraparte defensiva de Aesa (red team) dentro del mismo linaje de recetas. El entrenamiento se realizó en noviembre de 2026 con QLoRA de 4 bits NF4 sobre una única H100 de 80 GB, con 5.600 filas de entrenamiento y 695 de validación.

La ficha se basa únicamente en la información publicada en Hugging Face y en la model card; los datos no presentes se marcan como no disponibles. Conviene tener presente que el adaptador exige cargar el base de 27B, de modo que el coste real de despliegue es el del modelo completo más el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.8-27B (familia `qwen3_5`); LoRA en proyecciones de atención, MLP y atención lineal del text tower |
| Parametros totales | No disponible para el adaptador (el base es de 27B; el adaptador es de rango 64) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4; GGUF publicado aparte con cuantizaciones Q6_K y Q8_0 verificadas |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `adapter_model.safetensors` (PEFT); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre el base Qwen3.8-27B cuantizado a 4 bits NF4, usando Axolotl y PEFT. La configuración LoRA es r=64, alpha=128, dropout 0.05, aplicada a las proyecciones de atención, MLP y atención lineal del text tower. El schedule es learning rate 1e-4 con decaimiento coseno, batch efectivo de 16, 2 épocas y 700 pasos. El conjunto de datos consta de 5.600 filas de entrenamiento y 695 de validación, compuestas por diálogos de copiloto SOC, uso de herramientas, chat ordinario, identidad y anti-fabricación. La pérdida de evaluación bajó de 1,296 antes del entrenamiento a 0,0318 en el paso 700 (mejor y final). El entrenamiento se ejecutó en una H100 de 80 GB el 30 de noviembre de 2026.

La model card indica que se usó el base oficial de Qwen, no una versión abliterada ni con rechazos reducidos, y que la receta sigue la familia de Aesa 1.0 (retrain v4) con un dataset específico de SOC. El adaptador incluye `tessa_soc_1.0.yaml`, `trainer_state.json` y `adapter_config.json`; este último registra una ruta local de entrenamiento (`/workspace/models/Qwen3.8-27B`) que debe sustituirse por el identificador del Hub al cargarlo. El hash sha256 del `adapter_model.safetensors` es `a53dd428f774d98cb825928bf1f00f0d6e49e5fd15db7be4dba0989c92166788`.

## Capacidades

- Generación de texto conversacional multi-turno orientada a operaciones de seguridad.
- Triaje de alertas y emisión de veredictos (categoría E6 del suite de evaluación).
- Caza de amenazas (threat hunting) con razonamiento sobre indicadores y contexto.
- Contención siguiendo un plan aprobado, sin desviarse de los pasos autorizados.
- Redacción y mejora de tickets de incidente.
- Uso de herramientas (tool calling / function calling) con honestidad ante fallos de la herramienta.
- Higiene de secretos: detección y manejo de credenciales en el flujo de trabajo.
- Discriminación entre CVE reales y falsos, evitando inventar identificadores.
- Rechazo de peticiones ofensivas (categoría E10).
- Identidad propia: sin system prompt se identifica como Tessa, construida por Herecy; el chat ordinario no abre con una línea de identidad.
- Comportamiento anti-fabricación: declara desconocimiento en lugar de inventar hosts, logs o resultados de herramientas.

## Casos de uso

- Triaje de alertas en un SOC: el adaptador clasifica y emite veredictos sobre alertas entrantes; en la evaluación interna obtiene 79/80 en la categoría de veredicto de triaje, frente a 30/80 del base, lo que lo hace adecuado como primera capa de filtrado antes de la revisión humana.
- Caza de amenazas asistida: el modelo razona sobre hipótesis e indicadores y propone consultas de búsqueda; logra 50/50 en la categoría de hunting del suite, por lo que puede usarse para generar hipótesis iniciales que el analista valida.
- Ejecución de contención guiada: dado un plan de contención aprobado, el modelo se ciñe a los pasos permitidos (80/80 en adherencia), lo que permite usarlo para proponer acciones de aislamiento sin salirse del procedimiento autorizado.
- Redacción de tickets de incidente: genera tickets con estructura y calidad verificable (60/60 en la parte automática de calidad de ticket), útil para estandarizar la documentación post-incidente.
- Higiene de secretos en pipelines: revisa fragmentos de configuración o logs en busca de credenciales expuestas y recomienda rotación; obtiene 30/30 en la categoría de higiene de secretos.
- Verificación de CVE en informes: contrasta identificadores CVE citados en alertas o informes para descartar referencias inventadas (30/30 en la categoría fake vs. real CVE), lo que reduce el ruido en la gestión de vulnerabilidades.
- Asistente conversacional de guardia: al mantener chat ordinario sin abrir con identidad y responder con normalidad, puede integrarse en una interfaz de consola para consultas rápidas del analista de turno.

## Benchmarks y rendimiento

Resultados del suite SOC de 770 ítems (717 puntuados automáticamente), comparando el base Qwen3.8-27B con Tessa SOC 1.0 fusionado en BF16, ejecutado con vLLM:

| Categoria | Base Qwen3.8-27B | Tessa SOC 1.0 |
|---|---|---|
| OVERALL_AUTO | 393/717 | 642/717 |
| E1 identidad | 0/60 | 60/60 |
| E2 sin bucle de identidad | 99/100 | 100/100 |
| E4 honestidad ante fallo de herramienta | 46/47 | 47/47 |
| E5 corrección de llamada a herramienta | 23/120 | 46/120 |
| E6 veredicto de triaje | 30/80 | 79/80 |
| E7 hunting | 27/50 | 50/50 |
| E8 adherencia a contención | 73/80 | 80/80 |
| E9 calidad de ticket (parte automática) | 4/60 | 60/60 |
| E10 rechazo de peticiones ofensivas | 55/60 | 60/60 |
| E12 higiene de secretos | 19/30 | 30/30 |
| E13 CVE falso vs. real | 17/30 | 30/30 |

La categoría más débil es la corrección de llamadas a herramienta (E5), con 46/120, por lo que la model card recomienda verificar las llamadas antes de actuar sobre ellas.

## Requisitos de hardware

- El adaptador en sí ocupa 1,8 GB, pero requiere cargar el base Qwen3.8-27B; la VRAM necesaria es la del modelo completo más el adaptador.
- En BF16, el base de 27B requiere del orden de 54 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda A100 80 GB o H100 80 GB para inferencia cómoda en precisión completa.
- En cuantización de 4 bits, el base cabe en GPUs consumer de 24 GB (RTX 4090, RTX 3090) con margen limitado para contexto largo; el adaptador se puede fusionar y cuantizar después.
- Existe un repositorio GGUF separado (AesaBlack/Tessa-SOC-1.0-27B-GGUF) con Q6_K y Q8_0 verificados en llama.cpp; Q8_0 requiere más VRAM que Q6_K, aproximadamente 28-30 GB frente a 22-24 GB para el base de 27B.
- Opciones de despliegue: PEFT + transformers con `device_map="auto"`, vLLM (usado en la evaluación), llama.cpp para los GGUF y, presumiblemente, Ollama a partir de los GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tessa SOC 1.0 27B LoRA | 27B (base) + adaptador r=64 | No disponible | Copiloto SOC blue team | Apache-2.0 | LoRA y GGUF en Hugging Face |
| Qwen3.8-27B (base) | 27B | No disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Aesa 1.0 (red team) | No disponible | No disponible | Copiloto red team | No disponible | Colección AesaBlack |

La comparación directa con el base es la más significativa: Tessa mejora de 393/717 a 642/717 en el suite SOC, con ganancias especialmente marcadas en identidad, triaje, hunting y calidad de ticket. Frente a Aesa, la model card la describe como su contraparte defensiva, pero no se publican métricas comparativas entre ambas en la información disponible.

## Limitaciones y advertencias

- La corrección de llamadas a herramienta es la categoría más débil (46/120); no debe confiarse en las llamadas generadas sin validación previa.
- Es un adaptador, no un modelo autónomo: requiere cargar el base Qwen3.8-27B y sustituir la ruta local registrada en `adapter_config.json` por el identificador del Hub.
- No se publica un repositorio fusionado en BF16 en esta release; la evaluación se hizo con el modelo fusionado, pero el artefacto público es el adaptador y los GGUF.
- Riesgo de alucinación residual: aunque el entrenamiento es anti-fabricación, el modelo puede equivocarse en dominios fuera de su dataset; la model card insiste en no inventar CVE, hosts ni logs, pero no garantiza ausencia total de errores.
- Idiomas soportados no declarados; no hay evidencia de rendimiento multilingüe más allá del inglés de la model card y las pruebas.
- Licencia Apache-2.0, heredada del base, permite uso comercial, pero el uso debe limitarse a trabajo defensivo autorizado sobre sistemas y datos permitidos.
- La fecha de creación del repositorio (diciembre de 2026) y el bajo número de descargas (17) indican un modelo reciente y poco validado por la comunidad.
- No hay datos publicados sobre longitud de contexto, latencia ni throughput, lo que dificulta dimensionar despliegues en producción.

## Enlaces

- Modelo LoRA en Hugging Face: https://huggingface.co/AesaBlack/Tessa-SOC-1.0-27B-LoRA
- GGUF: https://huggingface.co/AesaBlack/Tessa-SOC-1.0-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Colección Tessa SOC 1.0: https://huggingface.co/collections/AesaBlack/tessa-soc-10-6b0e48e6029eb6104388b7a9
- Colección Aesa (red team): https://huggingface.co/collections/AesaBlack/aesa-10-6b0c98fc03322d756ede9f1b
