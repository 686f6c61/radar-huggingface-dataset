# FastFlowLM/Hy-MT3-1.8B-NPU3

## Resumen

Hy-MT3-1.8B-NPU3 es una conversión de pesos del modelo de traducción Hy-MT3-1.8B de Tencent, publicada por FastFlowLM para su ejecución en aceleradores NPU3 (aie_next) de AMD mediante el runtime FastFlowLM. No es un modelo nuevo: es un checkpoint derivado del original en BF16, recuantizado a Q4_K en proyecciones y `lm_head` (con redondeo calibrado por matriz de importancia) y manteniendo embeddings y capas de normalización en BF16.

El modelo base pertenece a la tercera generación de la familia Hy-MT de traducción multilingüe de Tencent, que cubre 102 idiomas (frente a 38 en Hy-MT2) y se distribuye en tres tamaños: 1.8B, 7B y 30B-A3B (MoE). La variante de 1.8B está orientada a traducción general de bajo coste y, según la documentación del autor, supera a API comerciales como iFlytek Translator, Microsoft Translator y Qwen-MT-Flash en traducción general.

La relevancia de esta ficha concreta es de despliegue: los ficheros están en el formato propietario `.q4nx` de FastFlowLM y no son cargables con `transformers`, por lo que solo tienen sentido dentro del ecosistema FastFlowLM sobre hardware AMD con NPU3. La licencia es Apache-2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`hunyuan_v1_dense`) |
| Parametros totales | 1.8B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K en proyecciones y `lm_head`; embeddings y normas en BF16; formato `.q4nx` |
| Idiomas soportados | 102 idiomas (familia Hy-MT3); listado concreto no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.q4nx` (FastFlowLM); no cargable por `transformers` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `hunyuan_v1_dense`, un transformer denso de 1.8B parámetros. La model card del repositorio no detalla el número de capas, dimensión oculta, cabezas de atención ni la longitud de contexto soportada. Tampoco se especifican en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

La información técnica concreta disponible corresponde al proceso de conversión realizado por FastFlowLM, no al entrenamiento: las proyecciones y la cabeza de salida se cuantizan a Q4_K con el layout de llama.cpp y redondeo calibrado mediante matriz de importancia, mientras que embeddings y normas permanecen en BF16. La evaluación de la conversión, con teacher forcing sobre 283 prompts de 5 conjuntos de traducción (incluidos prompts de 1k a 4k tokens) y 7430 posiciones de salida, reporta una concordancia top-1 del 93,4 % y una divergencia KL media de 0,051 frente al modelo BF16 original.

A nivel de familia, Hy-MT3 incorpora mejoras de fidelidad a restricciones del usuario: según Tencent, reduce un 43 % las muestras con errores de traducción, un 74 % las omisiones o adiciones y un 40 % los errores de seguimiento de instrucciones respecto a Hy-MT2. También se optimiza para localización de videojuegos (con datos de dominio del equipo de Honor of Kings) y para traducción de imágenes en cascada con OCR, tolerando errores de OCR.

## Capacidades

- Traducción automática multilingüe en 102 idiomas, con pipeline `translation`.
- Traducción de prompts largos: la evaluación de la conversión incluye entradas de 1k a 4k tokens.
- Seguimiento de restricciones e instrucciones del usuario (terminología, formato, placeholders), con mejora declarada del 40 % en errores de instruction-following frente a Hy-MT2.
- Localización de videojuegos: métricas de off-target rate, errores de placeholder, errores de rich-text y errores de terminología.
- Traducción de imágenes en cascada OCR, con tolerancia a errores de reconocimiento (evaluado en VISTA-Bench para modelos de tamaño comparable).
- Integración en la cadena de herramientas `TiMiHOKGameTranslator` para pipelines de desarrollo de juegos.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión nativa ni modo thinking.

## Casos de uso

- Traducción de documentación técnica en producción: el modelo procesa entradas de hasta varios miles de tokens, adecuado para secciones de manuales y guías con contexto amplio, y su cuantización Q4_K reduce el coste de despliegue en NPU.
- Localización de videojuegos: con datos de dominio específico y métricas orientadas a placeholders y rich-text, encaja en pipelines de traducción de diálogos, cadenas de interfaz y textos con marcado, integrándose mediante TiMiHOKGameTranslator.
- Traducción de imágenes en cascada OCR: al tolerar errores de OCR, sirve como etapa de traducción en aplicaciones de captura de pantalla o digitalización de documentos escaneados.
- Atención al cliente multilingüe: como motor de traducción de mensajes entrantes y salientes en 102 idiomas, con bajo coste por inferencia al ser un modelo de 1.8B.
- Traducción de contenidos web y extensiones de navegador: el caso de uso que Tencent cubre con su extensión Tencent Hy Translate (traducción de selección, página completa y panel lateral) es replicable con este checkpoint en despliegues propios.
- Procesamiento por lotes de corpus multilingües: el tamaño reducido y la cuantización Q4_K permiten ejecutar traducción masiva en hardware con NPU3 sin GPU dedicada.
- Evaluación automática de traducciones: combinable con TransRubric, la suite de evaluación por rúbricas publicada por Tencent, para construir pipelines de control de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para este checkpoint concreto. La model card del modelo base menciona gráficas de resultados (FLORES-200, FLORES-200 low-resource, WMT26 y traducción mandarín-minorías) y afirma que Hy-MT3-1.8B supera a iFlytek Translator, Microsoft Translator y Qwen-MT-Flash en traducción general, pero no se incluyen cifras numéricas en el texto disponible.

El único dato cuantitativo disponible es la fidelidad de la conversión frente al BF16 original:

| Metrica | Valor |
|---|---|
| Concordancia top-1 (teacher-forced) | 93,4 % |
| Divergencia KL media | 0,051 |
| Prompts evaluados | 283 (5 conjuntos, 1k-4k tokens) |
| Posiciones de salida evaluadas | 7430 |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,5 GB en formato `.q4nx`, lo que da una huella de pesos en torno a 1,5 GB; el consumo total de memoria depende del runtime FastFlowLM y de la longitud de contexto.
- GPU recomendadas: no aplica en sentido estricto; el checkpoint está destinado a NPU3 (aie_next) de AMD. No se documenta soporte para GPU NVIDIA o AMD vía CUDA/ROCm en la información disponible.
- Cabe en hardware consumer: sí, por tamaño (1,5 GB de pesos), pero condicionado a que el dispositivo tenga NPU3 y ejecute FastFlowLM.
- Opciones de despliegue: FastFlowLM (runtime previsto). No es cargable con `transformers`, vLLM, llama.cpp estándar, Ollama ni TGI, al estar en formato `.q4nx`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-NPU3 (esta ficha) | 1.8B | No disponible | 102 (familia) | Apache-2.0 | `.q4nx`, solo FastFlowLM / NPU3 |
| tencent/Hy-MT3-1.8B | 1.8B | No disponible | 102 (familia) | Apache-2.0 | BF16, `transformers` |
| Hy-MT3-7B | 7B | No disponible | 102 (familia) | Apache-2.0 | `transformers` |
| Hy-MT3-30B-A3B | 30B totales / 3B activos (MoE) | No disponible | 102 (familia) | Apache-2.0 | `transformers` |

La comparativa relevante es interna a la familia: el checkpoint NPU3 replica el modelo de 1.8B con pérdida medida (93,4 % de concordancia top-1) a cambio de un formato ejecutable en NPU. Frente a los modelos de 7B y 30B-A3B, el de 1.8B es la opción de menor coste computacional; la documentación de Tencent atribuye al 30B-A3B el mejor rendimiento global en modo no-thinking entre los modelos evaluados. No se dispone de datos para comparar con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint no es cargable con `transformers` ni con runtimes estándar: requiere FastFlowLM y hardware NPU3 de AMD. Su portabilidad es nula fuera de ese ecosistema.
- La cuantización Q4_K introduce degradación medible: 6,6 % de desacuerdo top-1 y KL media de 0,051 frente al BF16, con posible impacto en terminología y nombres propios.
- No se documentan sesgos conocidos, pero un modelo de traducción entrenado con datos de dominio (incluido contenido de videojuegos) puede arrastrar sesgos de esos corpus; no hay información disponible al respecto.
- Riesgo de alucinación y de omisiones o adiciones en traducción: la propia documentación de la familia reconoce este tipo de errores, aunque declara reducirlos respecto a Hy-MT2.
- La longitud de contexto no está especificada; la evaluación incluye prompts de hasta 4k tokens, pero no se garantiza un límite formal.
- El listado concreto de los 102 idiomas y su calidad relativa no está disponible en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar `LICENSE.txt` y las atribuciones del modelo original de Tencent.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día: es una publicación reciente y sin validación comunitaria.
- La model card advierte explícitamente de que los ficheros están en el layout `.q4nx` de FastFlowLM y no son cargables por `transformers`; no debe asumirse compatibilidad con otras herramientas.

## Enlaces

- Repositorio Hugging Face de esta ficha: https://huggingface.co/FastFlowLM/Hy-MT3-1.8B-NPU3
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Colección Hy-MT3 en Hugging Face: https://huggingface.co/collections/tencent/hy-mt3
- Colección Hy-MT3 en ModelScope: https://modelscope.cn/collections/Tencent-Hunyuan/Hy-MT3
- Repositorio FastFlowLM: https://github.com/FastFlowLM/FastFlowLM
- Repositorio Hy-MT3 en GitHub: https://github.com/Tencent-Hunyuan/Hy-MT3
- Informe técnico Hy-MT3 (arXiv): https://arxiv.org/pdf/2611.27673
- TransRubric (suite de evaluación): https://github.com/Tencent-Hunyuan/Hy-MT3/blob/main/TransRubric/README.md
- TiMiHOKGameTranslator: https://github.com/Tencent/TiMiHOKGameTranslator
- Sitio oficial de Tencent Hy: https://aistudio.tencent.ai/chat/HunyuanDefault?from=modelSquare&modelId=hunyuan-translation-pro-chat-g
