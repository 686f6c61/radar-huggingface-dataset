# By-Eureka/DeepSeek-V4.1-Flash-Eureka-v1-Mixed

## Resumen

DeepSeek-V4.1-Flash-Eureka-v1-Mixed es un ajuste fino (fine-tune) de solo texto del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario By-Eureka. El modelo está especializado en demostración de teoremas con Lean 4, según las etiquetas declaradas en su model card (lean4, theorem-proving), y se distribuye empaquetado específicamente para su despliegue con vLLM.

El repositorio contiene pesos en formato safetensors con cuantización mixta a 8 bits: expertos enrutados en MXFP4, capas lineales y tablas Engram en FP8, y cabeza de salida en BF16. El autor advierte de que la cuantización puede borrar actualizaciones pequeñas procedentes del entrenamiento, y que esta variante no incluye cabezas de visión ni de decodificación especulativa (draft heads).

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo muy reciente (creado en diciembre de 2026), con apenas 25 descargas y sin métricas publicadas, orientado a un nicho muy específico (prueba formal de teoremas) y con un tamaño de repositorio de 501,4 GB que condiciona fuertemente su despliegue. La licencia MIT facilita su uso comercial, pero la ausencia de benchmarks y de documentación detallada obliga a evaluarlo empíricamente antes de adoptarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | deepseek_v41 (transformer, presumiblemente MoE por la mención a "expertos enrutados") |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: MXFP4 (expertos enrutados), FP8 (capas lineales y tablas Engram), BF16 (cabeza de salida); etiquetada como 8-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica que el modelo deriva de deepseek-ai/DeepSeek-V4.1-Flash-1214 mediante un ajuste fino de solo texto orientado a Lean 4 y demostración de teoremas. La arquitectura declarada en las etiquetas es deepseek_v41, y la presencia de "expertos enrutados" (routed experts) en la descripción de la cuantización confirma que se trata de una arquitectura de mezcla de expertos (MoE). No se dispone de datos sobre el número de parámetros totales o activos, el número de tokens de entrenamiento, la composición del dataset de ajuste fino ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica destacable de esta variante es el esquema de cuantización mixta diseñado para vLLM: los expertos enrutados se almacenan en MXFP4, las capas lineales y las tablas Engram en FP8, y la cabeza de salida se mantiene en BF16. El autor señala explícitamente que la cuantización puede eliminar actualizaciones pequeñas introducidas durante el entrenamiento, lo que sugiere que el ajuste fino fue ligero y que la precisión numérica es un factor crítico para preservar la especialización en Lean 4. Tampoco se incluyen cabezas de visión ni cabezas draft para decodificación especulativa.

## Capacidades

- Generación de texto en el dominio del ajuste fino: demostración de teoremas y razonamiento formal en Lean 4.
- Razonamiento matemático y simbólico orientado a prueba formal, según las etiquetas lean4 y theorem-proving.
- Compatibilidad con vLLM para inferencia de alto rendimiento, ya que el repositorio está empaquetado específicamente para ese motor.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión: ausentes explícitamente ("No vision").
- Decodificación especulativa: ausente explícitamente ("No draft heads").
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso

- Demostración automática de teoremas en Lean 4: el modelo está ajustado específicamente para generar pruebas formales verificables por el comprobador de Lean, lo que permite integrarlo en pipelines de verificación formal de software o matemáticas.
- Asistencia a matemáticos en formalización: dado un enunciado informal, el modelo puede proponer una formalización y una prueba en Lean 4 que el investigador revisa y refina dentro de su entorno de desarrollo.
- Verificación de corrección de código crítico: en proyectos con requisitos de seguridad, el modelo puede generar especificaciones formales y pruebas de propiedades en Lean 4 para funciones críticas, complementando tests tradicionales.
- Generación de lemas auxiliares en bibliotecas formales: el modelo puede proponer lemas intermedios y sus pruebas para contribuir a proyectos como Mathlib, acelerando la construcción de bibliotecas verificadas.
- Evaluación comparativa de modelos de prueba formal: al estar empaquetado para vLLM, sirve como candidato en bancos de prueba internos de theorem proving frente a otros modelos ajustados para Lean 4.
- Investigación sobre cuantización de modelos MoE especializados: el esquema mixto MXFP4/FP8/BF16 documentado por el autor lo convierte en un caso de estudio útil para medir el impacto de la cuantización en tareas de razonamiento formal.
- Despliegue en entornos con licencia permisiva: la licencia MIT permite integrarlo en productos comerciales de verificación formal sin las restricciones de licencias más restrictivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 501,4 GB, lo que da una cota inferior del almacenamiento necesario para descargar los pesos completos en el esquema de cuantización mixta publicado.
- VRAM estimada para inferencia: no disponible de forma fiable; el recuento de parámetros no está verificado y el autor advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir de él. Como referencia orientativa, cargar 501,4 GB de pesos requiere del orden de 500 GB de VRAM o memoria agregada, lo que excluye GPUs consumer individuales.
- GPUs recomendadas: no disponibles en la información proporcionada; por el volumen de pesos, el despliegue requeriría configuraciones multi-GPU de gama数据中心 (A100, H100 o similares) o descarga en CPU/RAM.
- Cabe en GPU consumer: no, dado el tamaño del repositorio (501,4 GB).
- Opciones de despliegue: vLLM es el motor para el que está empaquetado el modelo (etiqueta vllm y mención explícita en la model card). Otras opciones (llama.cpp, Ollama, TGI) no están documentadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la información proporcionada. La siguiente tabla recoge únicamente los datos disponibles del modelo y marca como "no disponible" los campos de comparación:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-Eureka-v1-Mixed | no disponible | no disponible | MIT | Hugging Face, 25 descargas |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantización mixta (MXFP4/FP8/BF16) puede borrar actualizaciones pequeñas del ajuste fino, según advierte el propio autor; el rendimiento en Lean 4 puede degradarse respecto al fine-tune original sin cuantizar.
- No incluye cabezas de visión ni draft heads, por lo que no admite entrada multimodal ni decodificación especulativa.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de la calidad de las pruebas generadas.
- El modelo es un ajuste fino de nicho: fuera del dominio de Lean 4 y prueba formal, su comportamiento no está documentado y no se garantiza que conserve las capacidades generales del modelo base.
- No se declaran idiomas soportados; se desconoce el rendimiento multilingüe.
- No hay información sobre sesgos, tasas de alucinación ni restricciones de uso más allá de la licencia MIT.
- El tamaño del repositorio (501,4 GB) y la ausencia de recuento verificado de parámetros dificultan la planificación de recursos; no debe inferirse VRAM a partir del recuento de parámetros.
- El modelo es muy reciente (diciembre de 2026) y tiene un historial mínimo (25 descargas, 0 likes), lo que reduce la confianza en su madurez para producción.
- La licencia MIT permite uso comercial, pero el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 puede tener condiciones propias que conviene verificar antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/By-Eureka/DeepSeek-V4.1-Flash-Eureka-v1-Mixed
- Fine-tune original de solo texto: https://huggingface.co/By-Eureka/DeepSeek-V4.1-Flash-Eureka-v1
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214 (referenciado en la model card; no se proporciona URL directa en la información disponible)
