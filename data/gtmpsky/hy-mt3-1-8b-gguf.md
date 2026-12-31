# gtmpsky/Hy-MT3-1.8B-GGUF

## Resumen

Hy-MT3-1.8B es la variante ligera de la tercera generación de la familia de modelos de traducción multilingüe de Tencent (Hunyuan). El modelo está diseñado específicamente para traducción automática de alta calidad y cubre 102 idiomas, ampliando los 38 idiomas de la generación anterior (Hy-MT2). La ficha corresponde a la cuantización GGUF Q4_K_M publicada por el usuario `gtmpsky` como réplica (mirror) sin modificar del repositorio oficial `tencent/Hy-MT3-1.8B-GGUF`.

Con 1.791.080.448 parámetros (aproximadamente 1,8B), este modelo busca ofrecer traducción de calidad competitiva con APIs comerciales en un paquete pequeño que puede ejecutarse en hardware de consumo. Según la documentación oficial, la familia Hy-MT3 reduce un 43% los errores de traducción, un 74% las omisiones o adiciones y un 40% los errores de seguimiento de instrucciones respecto a Hy-MT2. El modelo está optimizado para dos escenarios industriales: localización de videojuegos y traducción de imágenes en cascada OCR.

La relevancia actual radica en que un modelo de 1,8B parámetros en formato GGUF cuantizado (Q4_K_M) puede desplegarse localmente con llama.cpp u Ollama, ofreciendo una alternativa de código abierto (licencia Apache 2.0) a APIs comerciales de traducción para aplicaciones con requisitos de privacidad, latencia o coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de la familia Hy-MT3; arquitectura transformer según la documentación general de la familia, no detallada para esta variante) |
| Parametros totales | 1.791.080.448 (aproximadamente 1,8B) |
| Parametros activos | no aplica (no es MoE; la variante MoE de la familia es Hy-MT3-30B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (única cuantización incluida en este repositorio mirror) |
| Idiomas soportados | 102 idiomas (según la documentación de la familia Hy-MT3); la lista concreta no está disponible en esta ficha |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `Hy-MT3-1.8B-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

No se dispone de detalles específicos de la arquitectura de Hy-MT3-1.8B en la información proporcionada. La documentación de la familia Hy-MT3 menciona tres tamaños (1.8B, 7B y 30B-A3B con arquitectura MoE), lo que indica que la variante de 1.8B es un modelo denso. No se especifican el número de capas, dimensiones ocultas, mecanismo de atención ni detalles del tokenizador.

Respecto al entrenamiento, la información disponible indica que Hy-MT3 se entrenó con datos de alta calidad específicos del dominio de videojuegos (en colaboración con el equipo de Honor of Kings) y datos para traducción de imágenes con tolerancia a errores OCR. La familia amplía la cobertura de 38 a 102 idiomas respecto a Hy-MT2. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La documentación menciona que el modelo opera en modo "non-thinking" por defecto y que la familia incluye un modo "thinking" (etiquetas think) en algunas variantes, aunque no se detalla si esta variante de 1.8B lo soporta.

## Capacidades

- Traducción multilingüe entre 102 idiomas, con especial énfasis en traducción general, de baja recursos y mandarín-minorías.
- Seguimiento de instrucciones de traducción (restricciones del usuario), evaluado mediante el benchmark IFMTBench.
- Localización de videojuegos: manejo de texto enriquecido, marcadores de posición (placeholders) y terminología específica del dominio.
- Traducción de imágenes en cascada OCR: tolerancia a errores de OCR y corrección de contexto.
- Conversación multi-turno (etiqueta `conversational` en los metadatos del repositorio).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se dispone de información sobre soporte de tool calling, function calling, agentes, visión o audio en la información proporcionada.

## Casos de uso

- Localización de videojuegos: el modelo está optimizado con datos del dominio y puede integrarse en pipelines de desarrollo mediante la herramienta TiMiHOKGameTranslator, gestionando texto enriquecido, marcadores de posición y terminología específica con menor tasa de errores que modelos genéricos.
- Traducción de imágenes en cascada OCR: al tolerar errores de OCR, es adecuado para aplicaciones de traducción de capturas, documentos escaneados o carteles, donde el texto extraído contiene ruido.
- Traducción automática en aplicaciones móviles o de escritorio: con 1,8B parámetros en Q4_K_M (aproximadamente 1 GB), puede ejecutarse localmente en dispositivos con recursos limitados, ofreciendo privacidad y funcionamiento sin conexión.
- Atención al cliente multilingüe: el modelo puede gestionar conversaciones multi-turno (etiqueta `conversational`) para traducir interacciones en tiempo real entre agentes y clientes en 102 idiomas.
- Traducción de documentación técnica y contenidos web: su capacidad de seguimiento de instrucciones permite aplicar restricciones de terminología o estilo, útil en pipelines de localización de documentación.
- Evaluación automática de traducciones: la familia Hy-MT3 incluye la suite TransRubric, y el modelo puede emplearse como traductor de referencia en sistemas de evaluación o como componente en flujos de control de calidad.

## Benchmarks y rendimiento

La información proporcionada incluye referencias cualitativas a resultados, pero no tablas numéricas detalladas para la variante de 1.8B. Los datos disponibles son:

- La documentación oficial afirma que Hy-MT3-1.8B supera a APIs comerciales como iFlytek Translator, Microsoft Translator y Qwen-MT-Flash en traducción general.
- La familia Hy-MT3 reduce un 43% los errores de traducción, un 74% las omisiones/adiciones y un 40% los errores de seguimiento de instrucciones respecto a Hy-MT2 en datos de escenarios reales.
- Se mencionan los benchmarks FLORES-200, FLORES-200 low-resource, WMT26, Mandarin⇔Minority, WildMTBench-202611, IFMTBench y VISTA-Bench, pero no se proporcionan las puntuaciones numéricas de Hy-MT3-1.8B en esta información.

No se han publicado resultados numéricos de benchmarks en la información disponible para esta variante concreta.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa aproximadamente 1 GB (el repositorio completo mide 1,3 GB). Con overhead de contexto y KV cache, se estima un uso de VRAM de entre 1,5 y 3 GB según la longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; para mayor throughput, GPUs como RTX 3060, RTX 4060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en GPUs con 4 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060). También puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Hy-MT3-1.8B (este) | 1,8B | no disponible | 102 | Apache 2.0 | GGUF Q4_K_M | Optimizado para traducción, localización de juegos e imágenes |
| Hy-MT2-1.8B | 1,8B | no disponible | 38 | no disponible | no disponible | Generación anterior; Hy-MT3 reduce errores un 43-74% |
| Hy-MT3-7B | 7B | no disponible | 102 | Apache 2.0 | no disponible | Variante mayor de la misma familia |
| Hy-MT3-30B-A3B | 30B (3B activos, MoE) | no disponible | 102 | Apache 2.0 | no disponible | Mejor rendimiento global de la familia en modo non-thinking |
| Qwen-MT-Flash | no disponible | no disponible | no disponible | no disponible | no disponible | API comercial; superada por Hy-MT3-1.8B según la documentación |

## Limitaciones y advertencias

- Este repositorio es un mirror no modificado de `tencent/Hy-MT3-1.8B-GGUF` publicado por un tercero (`gtmpsky`); la fiabilidad y el mantenimiento dependen del autor del mirror, no de Tencent.
- Solo se incluye la cuantización Q4_K_M; no hay otras cuantizaciones disponibles en este repositorio.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación ni limitaciones específicas de contexto o idioma en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar el archivo LICENSE.txt del repositorio y la licencia del modelo base original.
- No se detalla la longitud de contexto soportada, lo que supone un riesgo para aplicaciones con documentos largos.
- El modelo está orientado a traducción; su rendimiento en otras tareas (razonamiento, código, matemáticas) no está documentado y no debería asumirse.
- La fecha de creación del repositorio (2026-12-31) y el número de descargas (0) indican que es un mirror reciente con poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face (mirror): https://huggingface.co/gtmpsky/Hy-MT3-1.8B-GGUF
- Repositorio oficial del modelo base GGUF: https://huggingface.co/tencent/Hy-MT3-1.8B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Colección Hy-MT3 en Hugging Face: https://huggingface.co/collections/tencent/hy-mt3
- Colección Hy-MT3 en ModelScope: https://modelscope.cn/collections/Tencent-Hunyuan/Hy-MT3
- Informe técnico (arXiv): https://arxiv.org/pdf/2611.27673
- GitHub del proyecto: https://github.com/Tencent-Hunyuan/Hy-MT3
- Herramienta de traducción de juegos TiMiHOKGameTranslator: https://github.com/Tencent/TiMiHOKGameTranslator
- Suite de evaluación TransRubric: https://github.com/Tencent-Hunyuan/Hy-MT3/blob/main/TransRubric/README.md
- Sitio oficial de Tencent AI Studio: https://aistudio.tencent.ai/chat/HunyuanDefault?from=modelSquare&modelId=hunyuan-translation-pro-chat-g
