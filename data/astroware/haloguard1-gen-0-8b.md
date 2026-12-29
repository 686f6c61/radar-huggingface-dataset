# astroware/HaloGuard1-Gen-0.8B

## Resumen

HaloGuard 1.0-0.8B es un clasificador generativo de seguridad de prompts de entrada, desarrollado por Astroware sobre la base de Qwen3.5-0.8B. Su función es predecir un veredicto binario (safe / unsafe) junto con la categoría de política principal antes de que el prompt llegue a un LLM, agente o aplicación downstream. El modelo está pensado como variante de borde (edge / hot path) para clasificación en línea de baja latencia en cada petición.

La innovación principal es el enfoque "constitución como datos": una constitución en lenguaje natural de 46 políticas y 2.940 subcategorías genera el corpus de entrenamiento (1.259.451 registros a nivel de prompt), con contrafactuales emparejados 1:1 que mantienen tema y vocabulario fijos y solo invierten la intención. El modelo cubre 46 idiomas de forma equilibrada y admite entradas de hasta 1.200 tokens en ventana única, con opción de ventana deslizante para entradas largas.

Es relevante ahora porque las familias de guardrails de entrada de código abierto con cobertura multilingüe amplia y licencia Apache 2.0 son escasas, y este modelo ofrece además salida atribuida a la constitución (veredicto, categoría de política, confianza por categoría y probabilidades calibradas) que permite enrutar, bloquear, registrar o escalar por política. Existe una versión posterior, HaloGuard 2.0, que también evalúa respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer Qwen3.5 (`Qwen3_5ForConditionalGeneration`, `model_type: qwen3_5`); clasificador generativo por emisión de etiquetas, sin cabeza de clasificación |
| Parametros totales | 1.107.265.600 (según metadatos del Hub; el nombre comercial indica 0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.200 tokens en ventana única; entradas más largas mediante ventana deslizante |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en bfloat16) |
| Idiomas soportados | 46: en, zh, ja, ko, hi, bn, ta, te, mr, gu, kn, ne, ar, fa, ur, es, fr, de, pt, it, ru, tr, he, uk, cs, pl, nl, sv, ro, el, hu, fi, da, no, th, vi, id, tl, ms, my, sw, zu, am, ha, yo, ig, so |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers); tamaño del repo 2,2 GB |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-0.8B, un decoder transformer de la familia Qwen3.5, y se entrena como clasificador generativo: el modelo emite la etiqueta de veredicto (safe / unsafe) y la categoría de política en lugar de usar una cabeza de clasificación dedicada. El ajuste se realizó con LoRA en bf16 / TF32, DeepSpeed ZeRO-2, 3 épocas, en 2 GPU H100 durante aproximadamente 8 horas. La taxonomía de construcción parte de 46 políticas, 490 categorías y 2.940 subcategorías, con K=75 etiquetas compuestas; en tiempo de ejecución se exponen 29 categorías dañinas.

El corpus consta de 1.259.451 registros a nivel de prompt (1.227.290 de entrenamiento, 21.710 de evaluación y 10.451 de test). La constitución en lenguaje natural genera ejemplos dañinos, contrafactuales benignos emparejados, seguimiento de cobertura y análisis de fallos. Los contrafactuales emparejados 1:1 atacan el modo de fallo de atajos por palabras clave, y un diseño benigno en dos niveles (falsos positivos de frontera y falsos positivos de base) empuja la frontera de sobre-rechazo / daño omitido hacia el origen. La materialización equilibrada en los 46 idiomas trata el idioma y el alfabeto como forma superficial presente en ambos lados de la frontera. El entrenamiento y el servicio se hicieron contra `transformers` 5.7.0 (build fijado).

## Capacidades

- Clasificación de seguridad de prompts de entrada: veredicto binario safe / unsafe más categoría de política principal.
- Salida atribuida a la constitución: categoría de mayor puntuación, confianza por categoría y probabilidades calibradas de safe / unsafe.
- 29 categorías dañinas en tiempo de ejecución, derivadas de una taxonomía de 46 políticas, 490 categorías y 2.940 subcategorías.
- Cobertura multilingüe equilibrada en 46 idiomas, incluidos árabe, farsi, urdu, hindi, bengalí, tamil, telugu, español, francés, alemán, portugués, ruso y swahili, entre otros.
- Modo en línea de ventana única (hasta 1.200 tokens) y monitor asíncrono de ventana deslizante para entradas no acotadas (documentos largos, historial multi-turno, ataques de relleno de contexto).
- Entrenado con contrafactuales emparejados para reducir falsos positivos por palabras clave y falsos negativos en la frontera de intención.
- El modelo es solo texto pese a que la arquitectura base es multimodal; no procesa imágenes.
- No cubre respuestas del modelo, salida en streaming ni trazas de ejecución de agentes o llamadas a herramientas.

## Casos de uso

- Filtrado previo en pasarelas de LLM: clasificar cada prompt entrante antes de reenviarlo al modelo principal, con umbral por política para bloquear, permitir o enrutar a revisión humana.
- Atención al cliente automatizada: aplicar el guard como primera capa en conversaciones multi-turno con historial de hasta 1.200 tokens por ventana, o mediante ventana deslizante si el contexto acumulado crece.
- Moderación de comunidades multilingües: aprovechar la materialización equilibrada en 46 idiomas para moderar contenido en idiomas de bajo recurso (swahili, zulú, amhárico, hausa, igbo, somalí) sin delegar en traductores intermedios.
- Defensa contra ataques de relleno de contexto: alimentar prompts sospechosos al monitor asíncrono de ventana deslizante para detectar instrucciones maliciosas incrustadas en documentos largos o historiales extensos.
- Registro y auditoría de política: almacenar el veredicto con la categoría de política y la confianza por categoría para trazabilidad de decisiones y análisis de incidentes.
- Enrutamiento por riesgo en agentes: clasificar entradas antes de exponer herramientas; las peticiones marcadas como unsafe se escalan o se rechazan antes de invocar cualquier herramienta.
- Reducción de sobre-rechazo en productos de chat: usar el diseño benigno en dos niveles para ajustar el umbral de falsos positivos en frontera y minimizar rechazos legítimos en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en bfloat16: código de referencia indica carga en una sola GPU con al menos 16 GB de VRAM.
- Repo de 2,2 GB en safetensors; los pesos se distribuyen en bfloat16, sin cuantizaciones publicadas.
- GPU recomendadas para inferencia de baja latencia en borde: una GPU única con 16 GB o más (por ejemplo, series A10, L4 o RTX 4090, de cada cual no se aportan mediciones concretas); para el entrenamiento de referencia, 2×H100.
- Cabe en GPU de consumo con al menos 16 GB de VRAM; no se especifican requisitos exactos para GPU de consumo de menor memoria.
- Opciones de despliegue: carga con `transformers` (requiere build fijado 5.7.0 para `model_type: qwen3_5`); el Hub marca `endpoints_compatible`. No se documentan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cobertura / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HaloGuard 1.0-0.8B | 1,1B (nombre comercial 0.8B) | 1.200 tokens (ventana deslizante para entradas largas) | Prompt de entrada, 46 idiomas, 29 categorías en runtime | Apache 2.0 | Hugging Face, 212 descargas, 3 likes |
| HaloGuard 1.0-4B | No disponible | No disponible | Misma tarea, variante de mayor capacidad / segunda pasada | No disponible | No disponible |
| HaloGuard 2.0-Gen-0.8B | No disponible (variante 0.8B) | No disponible | Prompts en 46 idiomas; también evalúa respuestas en variantes MultiStream y Stream | No disponible | Hugging Face (referenciado desde la model card) |
| Qwen/Qwen3.5-0.8B | 0.8B | No disponible | Modelo base generativo, no guard | No disponible | Hugging Face |

No se dispone de resultados de benchmarks para comparar el rendimiento con los modelos de la tabla.

## Limitaciones y advertencias

- Solo clasifica prompts de entrada: no lee respuestas del modelo, no monitoriza salida en streaming y no protege trazas de ejecución de agentes ni llamadas a herramientas.
- Es una capa dentro de una defensa en profundidad; debe combinarse con moderación de salida, permisos de herramientas y escalado humano.
- Limitación de longitud: la ventana única es de 1.200 tokens; las entradas más largas requieren el modo de ventana deslizante, con posibles costes de cobertura en las fronteras de ventana.
- El modelo es solo texto pese a la arquitectura multimodal de base; pasar imágenes no es su uso previsto.
- Riesgo de alucinación y de error de clasificación en la frontera safe / unsafe: la model card describe explícitamente un compromiso de falsos positivos / falsos negativos, no una exactitud perfecta.
- Sesgos: no se documentan sesgos concretos en la información disponible; la materialización equilibrada en 46 idiomas no garantiza ausencia de sesgo por idioma o dialecto.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y aviso de licencia; no se añaden restricciones específicas en la model card.
- Dependencia técnica: la arquitectura `qwen3_5` puede no estar definida en versiones estándar de `transformers`; sin el build fijado 5.7.0 el modelo no carga.
- Tamaño de referencia de parámetros: los metadatos del Hub indican 1.107.265.600 parámetros, superior a los 0.8B que sugiere el nombre.
- Existe una versión más reciente (HaloGuard 2.0) que también evalúa respuestas; la versión 1.0 permanece disponible bajo Apache 2.0.

## Enlaces

- Hugging Face: https://huggingface.co/astroware/HaloGuard1-Gen-0.8B
- Sitio de Astroware: https://astroware.ai
- HaloGuard2-Stream-0.8B: https://huggingface.co/astroware/HaloGuard2-Stream-0.8B
- HaloGuard2-MultiStream-0.8B: https://huggingface.co/astroware/HaloGuard2-MultiStream-0.8B
- HaloGuard2-Gen-0.8B: https://huggingface.co/astroware/HaloGuard2-Gen-0.8B
- HaloGuard EU (alojado): https://astroware.ai/haloguard-eu
- Privacy filter (parte de HaloGuard EU): https://astroware.ai/haloguard-eu/privacy-filter
- Comprobador gratuito de PII: https://astroware.ai/pii-checker
- Modelo base: Qwen/Qwen3.5-0.8B (referenciado en metadatos; URL de Hugging Face no disponible en la información)
- Build fijado de transformers: https://github.com/huggingface/transformers/archive/394b1a0eaa8e6199e372334da0aff3753a117fdb.tar.gz
- Fecha de creación: 2026-07-01; última actualización: 2026-12-29
