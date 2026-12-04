# Katega/soko-ai-tz-v2

## Resumen

SOKO AI Tanzania v2 es un ajuste fino del modelo Qwen2.5-7B-Instruct orientado al dominio de la economia digital y la inteligencia de mercado para pequenos negocios en Tanzania. Lo desarrolla el autor identificado como Katega y se distribuye bajo licencia Apache 2.0. El modelo esta disenado para operar de forma bilingue en kiswahili e ingles, cubriendo tareas de razonamiento sobre precios, evidencias de mercado y coaching a vendedores digitales.

El modelo parte de una arquitectura transformer densa de 7 mil millones de parametros (la de Qwen2.5-7B-Instruct) y se especializa mediante un pipeline de dos etapas: QLoRA SFT seguido de DPO. El corpus de entrenamiento declarado es de 6.702 pares de instrucciones verificados, presentados como no sinteticos y sin datos personales, extraidos del sistema DEOS (Digital Economy Oversight System) con listados comerciales reales en chelines tanzanos (TZS) de 31 regiones y 11 plataformas.

Su relevancia radica en ser un ejemplo de especializacion vertical sobre un modelo abierto: en lugar de competir en capacidades generales, se enfoca en un nicho concreto (comercio electronico y evidencia de mercado en Tanzania) con datos longitudinales de precios entre 2008 y 2026. La informacion publica disponible es escasa en cuanto a benchmarks, por lo que la evaluacion cuantitativa de su rendimiento no esta documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hereda la de Qwen2.5-7B-Instruct), ajustado con QLoRA SFT + DPO |
| Parametros totales | 7 mil millones (modelo base Qwen2.5-7B-Instruct) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-7B-Instruct soporta hasta 131.072 tokens, pero la model card no lo confirma para este ajuste) |
| Tipos de cuantizacion | Entrenamiento con QLoRA en 4-bit NF4 double-quantized; no se detallan formatos de cuantizacion de inferencia publicados |
| Idiomas soportados | Kiswahili (sw) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible en la informacion proporcionada (el repositorio no detalla safetensors, GGUF ni otros formatos) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer denso Qwen2.5-7B-Instruct. El entrenamiento se realizo en dos etapas. La primera, QLoRA SFT, aplico cuantizacion de 4 bits NF4 con doble cuantizacion sobre el modelo base, con rango LoRA r=32, alpha=64, sobre las siete proyecciones lineales, NEFTune con valor 5.0, learning rate coseno de 2e-4 y precision bf16. La segunda etapa, DPO, se entreno con seis tripletas de preferencia orientadas explicitamente a corregir modos de fallo reales de alucinacion y mezcla de unidades, ademas de retroalimentacion de usuarios en produccion (soko_user_feedback).

El corpus declarado consta de 6.702 pares de instrucciones verificados, compuestos por evidencias de listados comerciales reales en TZS de 31 regiones y 11 plataformas, observaciones de precios longitudinales entre 2008 y 2026 para razonamiento temporal (pasado, presente y futuro), comentarios de compradores tanzanos con datos personales eliminados, y datos de vendedores digitales de 2026 con planes de capital de negocio 70/30. El despliegue en produccion combina una pasarela multi-nivel de LLM, un reranker de kiswahili basado en BAAI/bge-m3 y un recolector de datos de cinco motores.

## Capacidades

- Generacion de texto y razonamiento en kiswahili e ingles.
- Razonamiento sobre precios y series temporales de mercado (comparacion pasado, presente y futuro) a partir de observaciones longitudinales de 2008 a 2026.
- Inteligencia de mercado y analisis de evidencias de listados comerciales en chelines tanzanos.
- Coaching a vendedores de comercio electronico y social commerce, basado en comentarios reales de compradores.
- Orientacion sobre planes de capital de negocio (esquema 70/30) para vendedores digitales.
- Integracion con un pipeline RAG en produccion mediante reranker de kiswahili (BAAI/bge-m3).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas de forma explicita; el razonamiento temporal sobre precios sugiere cierto encadenamiento, pero no se detalla.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento explicito (thinking mode): no disponible.

## Casos de uso

- Asistencia a vendedores de marketplaces tanzanos: el modelo puede generar recomendaciones de fijacion de precios a partir de observaciones historicas de precios en TZS, comparando el precio actual con tendencias pasadas y proyecciones.
- Analisis de inteligencia de mercado regional: dado que el corpus cubre 31 regiones y 11 plataformas, el modelo puede resumir patrones de oferta y demanda por region para equipos comerciales.
- Coaching de social commerce en kiswahili: puede redactar respuestas y guias para vendedores que interactuan con compradores en redes sociales, apoyandose en comentarios reales de compradores incluidos en el entrenamiento.
- Atencion al cliente bilingue: al manejar kiswahili e ingles, puede gestionar consultas de compradores en ambos idiomas dentro de un flujo de comercio electronico.
- Planificacion financiera para pequenos negocios: puede ayudar a estructurar planes de capital con el esquema 70/30 documentado en el corpus para vendedores digitales.
- Sistemas RAG de documentacion comercial: integrado con el reranker bge-m3, puede servir como generador en pipelines de recuperacion aumentada sobre catalogos y evidencias de mercado.
- Formacion y capacitacion de emprendedores digitales: puede generar material didactico y ejemplos contextualizados en el mercado tanzano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia orientativa para un modelo denso de 7B, en bf16 requeriria aproximadamente 14-16 GB y en cuantizacion de 4 bits alrededor de 4-6 GB, aunque no se confirma el formato de pesos publicado.
- GPU recomendadas: no especificadas por el autor; para un modelo de 7B en bf16 son adecuadas A100, H100, L40S o RTX 4090 (24 GB).
- Compatibilidad con GPU de consumo: probable en tarjetas con 8-24 GB segun cuantizacion, pero no confirmado por falta de pesos en formatos GGUF publicados.
- Opciones de despliegue: no se detallan en la model card; el autor menciona una pasarela multi-nivel de LLM y un reranker bge-m3 en su servicio en produccion, sin especificar vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| SOKO AI Tanzania v2 | 7B (denso) | no disponible | Apache 2.0 | Especializado en economia digital y mercado tanzano (sw/en) |
| Qwen2.5-7B-Instruct (base) | 7B (denso) | hasta 131.072 tokens | Apache 2.0 | Proposito general, multilingue |
| Modelos de dominio financiero/comercial de 7B | variable | variable | variable | Especializacion sectorial; no disponible un comparable directo en kiswahili |

No se dispone de un modelo comparable publicado especificamente para inteligencia de mercado en kiswahili con el que contrastar rendimiento cuantitativo.

## Limitaciones y advertencias

- Ausencia de benchmarks publicados: no hay evaluacion cuantitativa de calidad, lo que dificulta validar su rendimiento frente al modelo base.
- Dominio muy acotado: el ajuste se centra en comercio electronico y economia digital tanzana; su comportamiento fuera de ese ambito puede degradarse respecto al Qwen2.5-7B-Instruct original.
- Riesgo de alucinacion: aunque la etapa DPO se entreno contra modos de fallo de alucinacion, persiste el riesgo, especialmente en cifras de precios y datos de mercado.
- Mezcla de unidades: el autor identifica explicitamente la mezcla de unidades como modo de fallo tratado en DPO, lo que indica que es un riesgo conocido en el dominio.
- Cobertura linguistica limitada a kiswahili e ingles; no se documenta soporte para otros idiomas.
- Contexto no documentado: la model card no confirma la ventana de contexto efectiva del ajuste.
- Datos de entrenamiento de origen no independiente: el corpus proviene del propio sistema DEOS del autor, sin validacion externa publicada.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la exactitud de las recomendaciones de negocio o precios.
- Repositorio con cero descargas y cero likes en el momento de la consulta, lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Katega/soko-ai-tz-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/Katega/deos-tanzania-seller-evidence-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Servicio en produccion mencionado en la model card: https://16-192-91-172.sslip.io/soko-ai
- Reranker citado: https://huggingface.co/BAAI/bge-m3
