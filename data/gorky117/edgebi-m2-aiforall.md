# Gorky117/edgebi-m2-aiforall

## Resumen

EdgeBI M2 es un adaptador PEFT LoRA de tipo investigación ("research preview") construido sobre el modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario Gorky117 bajo la denominación "AI FOR ALL iECO". Su propósito es el prototipado de inteligencia de negocio (business intelligence) multilingüe en inglés, hindi y romanización hinglish, con capacidades de tool calling orientadas a operaciones de BI. No es un modelo fusionado ni un asistente certificado para producción: se distribuye como adaptador LoRA acompañado de un runtime híbrido en Python.

El componente de modelo corresponde a una continuación de entrenamiento (F3) de 525 pasos de optimizador sobre 4.200 registros sintéticos de BI, con QLoRA en precisión NF4, rango 8 y alpha 16. Sobre ese adaptador se añade una capa de integración de aplicación (F4) que implementa 57 operaciones nombradas repartidas en 44 capacidades de BI mediante un ejecutor determinista, sin entrenamiento adicional. El modelo base tiene 0,8B parámetros, un tamaño reducido que lo sitúa en el rango edge.

La relevancia de esta ficha radica en que documenta un caso atípico: un adaptador pequeño que delega el cálculo real en código determinista y usa el modelo únicamente como router de herramientas. Es útil para evaluar patrones de diseño de agentes ligeros con tool calling, pero sus cifras de evaluación son evidencia de desarrollo y no resultados ciegos, según reconoce la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-0.8B) con adaptador PEFT LoRA; runtime híbrido de ejecucion determinista |
| Parametros totales | 0,8B (modelo base); adaptador LoRA de rango 8, alpha 16 (tamano exacto de parametros del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Entrenamiento en NF4 QLoRA; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | Inglés (en), hindi (hi); romanización hinglish para instrucciones de BI |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT), mas codigo Python del runtime |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen3.5-0.8B, fijado a la revisión `2fc06364715b967f1860aea9cf38778875588b17`. El adaptador final tiene SHA-256 `1574220da2e92370654dfb5a1ce5a0a7dfa882c9840b409f5dde761ef53562e2`. La continuación F3 se entrenó con 4.200 registros candidatos, 525 pasos de optimizador, QLoRA NF4, rango 8 y alpha 16, partiendo de la iteración M2.18C. Los datos de entrenamiento son ejemplos sintéticos de BI, incluyendo casos de entrada faltante e instrucciones multilingües; no se redistribuyen corpus de entrenamiento, benchmarks privados, claves de respuesta ni checkpoints intermedios. No se menciona en la información disponible el uso de RLHF o DPO.

La innovación técnica es de capa de aplicación más que de arquitectura del modelo. El runtime híbrido expone 57 operaciones nombradas en 44 capacidades de BI mediante un ejecutor determinista (por ejemplo `gross_profit` con entradas `revenue` y `cogs`). El adaptador F3 puede proponer solo el nombre de la herramienta; el ejecutor valida la entrada estructurada original y realiza el cálculo determinista, sin ejecutar código ni SQL generado por el modelo. Las peticiones mal formadas o no soportadas devuelven revisión o aclaración. Se exige entrada estructurada y no se garantiza la extracción desde prosa arbitraria.

## Capacidades

- Generación de texto para instrucciones y resolución de tareas de BI en inglés, hindi y hinglish romanizado.
- Tool calling limitado a proponer el nombre de una operación: el enrutamiento se delega en el runtime Python incluido.
- Ejecución determinista de 57 operaciones nombradas en 44 capacidades de BI mediante el motor híbrido.
- Manejo de casos de entrada faltante, devolviendo solicitud de aclaración o revisión.
- Multilingüismo en tres variantes lingüísticas (en, hi, hinglish romanizado) para instrucciones de negocio.
- Modo de enrutamiento experimental (`F3Router`) que verifica el SHA-256 del adaptador y descarga el modelo base fijado.
- No se reclama soporte de visión, audio ni capacidades multimodales.

## Casos de uso

- Automatización de consultas financieras estructuradas: el runtime recibe entradas JSON como `revenue` y `cogs`, el enrutador sugiere la operación y el ejecutor calcula el margen bruto. Adecuado porque el cálculo es determinista y reproducible.
- Prototipado de asistentes de BI multilingües: permite validar instrucciones en inglés, hindi e hinglish romanizado antes de escalar a un modelo mayor.
- Enrutamiento de herramientas en agentes ligeros: el adaptador propone el nombre de la operación y un ejecutor valida y corre la lógica, útil en entornos edge con poca memoria.
- Pruebas de regresión de pipelines de BI: los 350 tests de integración F4 y los 352 tests unitarios del runtime sirven como base para validar cambios antes de desplegar.
- Evaluación de patrones híbridos modelo-código: útil como caso de estudio de cómo separar la capa lingüística de la lógica de negocio.
- Educación y experimentación en tool calling: el tamaño 0,8B y el runtime CPU permiten ejecutar demostraciones en portátiles sin GPU dedicada.
- Investigación sobre robustez ante entradas faltantes: el modelo está diseñado para devolver aclaraciones cuando faltan datos, lo que sirve para estudiar fallos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. La model card reporta evidencia de desarrollo y regresión:

| Evaluacion | Resultado | Nota |
|---|---|---|
| Runtime CPU histórico | 352 tests unitarios superados | No es un resultado en vivo de F3 |
| Integración F4 | 350 tests de regresión y mock-routing superados | No es certificación del modelo en vivo |
| Diagnóstico de 513 filas BI | 198/198 casos numéricos completos correctos cuando se suministra la operación | Resultado condicional del motor determinista; no es precisión end-to-end del modelo |
| Enrutamiento F3 en vivo sobre 513 filas | No verificado para F4 | Requiere aceptación independiente |
| Retención general (noninferiority) | No verificada para F4 | Pendiente |

## Requisitos de hardware

- VRAM estimada: por debajo de 2 GB para el modelo base 0,8B en cuantizaciones de 4 bits, más el adaptador LoRA mínimo. No se han publicado cifras oficiales de VRAM.
- GPUs recomendadas: el modelo cabe en GPUs de consumo (RTX 3060, RTX 4060, RTX 4090) e incluso puede ejecutarse en CPU, dado el tamaño 0,8B y que el runtime híbrido es CPU first.
- Entorno de ejecución documentado: Python 3.10+, `requirements.txt` para el runtime CPU y `live-requirements.txt` para el enrutador experimental con PyTorch (versiones registradas en Kaggle: torch 2.11.0+cu130, transformers 5.20.2, peft 0.21.2).
- Opciones de despliegue: runtime Python incluido (`edgebi.hybrid.execute`, `edgebi.f3.F3Router`). No se mencionan vLLM, TGI, llama.cpp ni Ollama en la información disponible.
- Latencia y throughput: no disponibles. Los 525 pasos de QLoRA y los test unitarios en CPU indican un coste de inferencia bajo, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EdgeBI M2 (este) | 0,8B base + LoRA rango 8 | No disponible | Tool calling BI + runtime determinista | Apache-2.0 | Hugging Face (adaptador) |
| Qwen3.5-0.8B | 0,8B | No disponible | Modelo base generalista | Apache-2.0 | Hugging Face |
| Phi-3-mini (referencia de tamano) | 3,8B | No disponible | Generalista | MIT | Hugging Face |
| Gemma 2 2B (referencia de tamano) | 2B | No disponible | Generalista | Gemma Terms | Hugging Face |

La comparativa directa con adaptadores LoRA especializados en BI no está disponible en la información proporcionada. Qwen3.5-0.8B es el único comparable verificable en la información, al ser el modelo base; el resto se incluye solo como referencia de tamaño y categoría.

## Limitaciones y advertencias

- Es un research preview: no es un asistente certificado para producción ni un modelo fusionado; requiere el runtime Python para el tool calling.
- La salida autónoma de F3 puede ser errónea, incompleta o alucinada; el enrutador basado en reglas también tiene limitaciones.
- Se exige entrada estructurada: la extracción desde prosa arbitraria no está garantizada.
- El enrutamiento F3 en vivo sobre 513 filas de BI, la evaluación semántica independiente, la fiabilidad con entradas faltantes y la no inferioridad en retención general no están verificadas para F4.
- El diagnóstico de 198/198 casos es una medida condicional del motor determinista cuando se proporciona la operación; no una precisión end-to-end del modelo.
- Los resultados de benchmark son evidencia de desarrollo/regresión, no resultados ciegos frescos; las variantes lingüísticas comparten escenarios de negocio.
- No apto para decisiones operativas sin supervisión, asesoramiento legal o fiscal, aprobaciones autónomas ni usos críticos de seguridad.
- No se reclaman características visuales de BI ni certificación de producción.
- La extracción de código/SQL generado no se ejecuta: no hay ejecución dinámica de código por diseño.
- Responsabilidad del operador sobre política de datos y despliegue.
- Idiomas: inglés, hindi e hinglish romanizado; no se documenta cobertura de otros idiomas ni de variedades regionales del hindi.
- Sesgos conocidos: no documentados explícitamente en la información disponible; el entrenamiento con datos sintéticos introduce riesgo de sobrerrepresentación de escenarios de plantilla.

## Enlaces

- Hugging Face: https://huggingface.co/Gorky117/edgebi-m2-aiforall
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio y runtime: incluidos en el propio repositorio de Hugging Face (carpeta `edgebi`, `requirements.txt`, `live-requirements.txt`)
- No se encontraron papers, blogs, demos ni repositorios externos adicionales en la información proporcionada.
