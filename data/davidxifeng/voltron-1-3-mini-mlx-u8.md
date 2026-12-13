# davidxifeng/voltron-1.3-mini-mlx-u8

## Resumen

Voltron-1.3 Mini MLX U8 es una conversión cuantizada a 8 bits del modelo Voltron-1.3 Mini, publicado por el usuario davidxifeng para su ejecución en Apple Silicon mediante Kikyo, una herramienta de inferencia propia. El modelo original, desarrollado por Akahsizrr, deriva a su vez de LiquidAI/LFM3-1.7B, por lo que hereda la arquitectura y el linaje de la familia LFM3 de Liquid AI. Cuenta con 2.053.139.200 parámetros totales y una ventana de contexto de 128.000 tokens, según se desprende de la evaluación de cuantización incluida en la model card.

El interés de esta publicación es fundamentalmente práctico: reduce el peso de los safetensors de 3,71 GiB en BF16 a 1,97 GiB en formato `mlx_u8` con cuantización afín por grupos de 64, manteniendo intactos configuración, tokenizer, plantilla de chat y ajustes de generación respecto a la revisión de origen. No se trata de un modelo nuevo ni de un fine-tuning, sino de un artefacto de despliegue optimizado para hardware Apple.

La relevancia es limitada fuera del ecosistema Kikyo: el layout de pesos es específico de esa herramienta y no es compatible con Transformers o vLLM estándar, por lo que para esos entornos debe usarse el checkpoint BF16 original. La licencia LFM Open License v1.0 impone condiciones adicionales para uso comercial que conviene revisar antes de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de LFM3-1.7B (detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 2.053.139.200 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128.000 tokens (segun la evaluacion de cuantizacion de la model card) |
| Tipos de cuantizacion | 8 bits (`mlx_u8`, afín por grupos de 64 con escala y sesgo en BF16); 144 matrices cuantizadas, 143 tensores en BF16 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (etiquetada como `other` / `lfm1.0`) |
| Formato de pesos | safetensors (layout especifico de Kikyo, no compatible con Transformers/vLLM) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo original más allá de su filiación con LiquidAI/LFM3-1.7B y la etiqueta `lfm3`. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detalla si Voltron-1.3 Mini introduce modificaciones sobre el modelo base de Liquid AI o si es una redistribución con ajustes de plantilla y tokenizer.

La innovación técnica documentada en esta publicación es exclusivamente la cuantización: Kikyo cuantiza 144 matrices (incluyendo embeddings de tokens y cabeza de salida) mediante un esquema afín por grupos de 64 pesos, con escala y sesgo almacenados en BF16 en orden row-major. Los 143 tensores restantes conservan sus valores BF16. El resultado es un fichero autocontenido de 1,97 GiB. La model card indica además que Voltron 1.3 no requiere tablas N-gram externas, un detalle relevante para el despliegue autónomo.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Ventana de contexto de 128.000 tokens, adecuada para documentos largos y diálogos extensos.
- Plantilla de chat incluida, idéntica a la de la revisión de origen.
- No se documentan capacidades de tool calling, function calling ni razonamiento agéntico multi-paso.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think).
- Cobertura multilingüe: no disponible.
- Compatibilidad de inferencia limitada a Kikyo con soporte para Voltron 1.3; el propio autor remite al checkpoint original para otros entornos.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con `kikyo chat -m voltron-1.3-mini-q8` en Apple Silicon, aprovechando el peso reducido de 1,97 GiB para mantener el modelo residente en memoria unificada sin presión excesiva.
- Servicio HTTP local de generación de texto: mediante `kikyo serve --model voltron-1.3-mini-q8` se puede exponer el modelo como endpoint para prototipos y herramientas internas en una estación de trabajo Mac.
- Procesamiento de documentos largos: la ventana de 128.000 tokens permite resumir, extraer información o responder preguntas sobre contratos, informes o transcripciones extensas en una sola pasada.
- Desarrollo y pruebas offline: al ser un artefacto autocontenido sin dependencia de tablas N-gram, resulta adecuado para entornos sin conectividad o con requisitos de privacidad estrictos.
- Evaluación de cuantización: útil como referencia para medir la degradación de un esquema `mlx_u8` frente al BF16 original en tareas propias, usando la metodología de coincidencia top-1 y top-5 descrita por el autor.
- Chat de soporte en prototipos: para validar flujos conversacionales antes de migrar a un despliegue en servidor con el checkpoint BF16 y vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente incluye una verificación local de cuantización realizada en un Apple M3:

| Metrica | Valor |
|---|---|
| Muestra evaluada | 512 tokens, vocabulario completo de 128.000 |
| Coincidencia top-1 (Q8 + KV cache Q8 vs BF16 + KV cache BF16) | 94,91% de posiciones |
| Coincidencia top-5 | 99,22% de posiciones |

El propio autor advierte que esta prueba mide conjuntamente la cuantización de pesos y de caché KV en una sola muestra, y que las puntuaciones de benchmark a nivel de tarea del modelo original no se transfieren automáticamente a esta versión.

## Requisitos de hardware

- VRAM/memoria unificada estimada: en torno a 2 GiB solo para pesos en Q8; añadir la caché KV, que crece con el contexto y puede ser sustancial a 128.000 tokens.
- Hardware objetivo: Apple Silicon (la model card cita explícitamente un Apple M3 para la verificación).
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este artefacto, ya que el layout de pesos es específico de Kikyo; para esos entornos debe usarse el checkpoint BF16 original.
- Cabe en equipos consumer Apple con memoria unificada de 8 GB o superior para contextos moderados; contextos muy largos requieren más memoria por la caché KV.
- Opciones de despliegue: Kikyo (`kikyo chat`, `kikyo serve`, `kikyo models verify`). No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Voltron-1.3 Mini MLX U8 (esta ficha) | 2.053.139.200 | 128.000 | safetensors `mlx_u8` (Kikyo) | LFM Open License v1.0 | Solo Kikyo en Apple Silicon |
| Akahsizrr/voltron-1.3-mini (BF16) | 2.053.139.200 | 128.000 | safetensors BF16 | LFM Open License v1.0 | Transformers, vLLM y otros |
| LiquidAI/LFM3-1.7B | no disponible en la informacion proporcionada | no disponible | safetensors | LFM Open License v1.0 | Ecosistema estandar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de cuantización, no un modelo nuevo: las capacidades reales dependen de Voltron-1.3 Mini y, en última instancia, de LFM3-1.7B.
- Compatibilidad restringida: el layout de pesos solo funciona con Kikyo; el `config.json` incluido describe la arquitectura BF16 original y no debe usarse para inferencia con Transformers o vLLM.
- Degradación por cuantización: la verificación top-1 del 94,91% implica que aproximadamente 1 de cada 20 predicciones difiere de la referencia BF16 en la muestra evaluada; en tareas sensibles conviene validar con el checkpoint original.
- Riesgo de alucinación: no cuantificado en la información disponible, pero inherente a los modelos generativos de este tamaño.
- Idiomas y sesgos: no documentados; se desconoce la cobertura lingüística real y los sesgos del modelo base.
- Licencia: LFM Open License v1.0 con condiciones específicas para uso comercial en la Sección 5; es obligatorio revisarlas antes de cualquier despliegue productivo. Se incluye aviso de modificación (NOTICE) que debe conservarse.
- Sin benchmarks de tarea: no hay datos publicados de MMLU, HumanEval, GSM8K ni similares para esta versión.
- Madurez: 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidxifeng/voltron-1.3-mini-mlx-u8
- Modelo base (BF16): https://huggingface.co/Akahsizrr/voltron-1.3-mini
- Revisión de origen citada: https://huggingface.co/Akahsizrr/voltron-1.3-mini/tree/e764b6c240fceba808c7e6226441f7cc52b5c047
- Modelo del que deriva la familia: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio de Kikyo: https://github.com/davidxifeng/kikyo
