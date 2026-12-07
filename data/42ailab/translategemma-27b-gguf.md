# 42ailab/TranslateGemma-27B-GGUF

## Resumen

TranslateGemma-27B-GGUF es una compilación cuantizada del modelo Google TranslateGemma-27B-IT, un modelo de traducción automática neuronal derivado de Gemma 3 y desarrollado por el equipo de Google Translate. El repositorio lo publica 42ailab, que no entrena un modelo nuevo, sino que convierte los pesos abiertos de Google (27.009.346.304 parámetros) en un único fichero GGUF de aproximadamente 16,5 GB con cuantización Q4_K_M, pensado para ejecutarse íntegramente en local mediante llama.cpp y clientes de chat compatibles.

El problema que resuelve es la dependencia de servicios de traducción en la nube para contenido sensible (contratos, historiales médicos, documentación interna) o en entornos sin conectividad. Al ejecutarse en el propio equipo, el texto no abandona el dispositivo. La adaptación principal de 42ailab consiste en sustituir el formato estructurado original de TranslateGemma (que exige campos de idioma origen y destino que los clientes de chat convencionales no generan) por el formato conversacional estándar de Gemma 3, sin modificar los pesos.

El modelo cubre 55 idiomas según la documentación de Google, aunque las etiquetas del repositorio declaran explícitamente ocho (chino, inglés, japonés, coreano, francés, alemán, español y ruso). Está pensado para traducción a nivel de frase y párrafo, con un contexto de aproximadamente 2K tokens por llamada, y se distribuye bajo los Términos de Uso de Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Gemma 3), ajustada para traducción |
| Parametros totales | 27.009.346.304 (27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ~2K tokens por llamada (según model card) |
| Tipos de cuantizacion | Q4_K_M (único fichero publicado, ~16,5 GB) |
| Idiomas soportados | 55 según Google; declarados en el repo: zh, en, ja, ko, fr, de, es, ru |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (un fichero: translategemma-27b-it-Q4_K_M.gguf) |

## Arquitectura y entrenamiento

El modelo subyacente es TranslateGemma-27B-IT de Google, un transformer decoder-only derivado de Gemma 3 y afinado específicamente para traducción automática. Google lo entrenó para cubrir 55 idiomas y lo publicó bajo los Términos de Uso de Gemma; el informe técnico está disponible en arXiv (2601.09012). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La contribución de 42ailab es puramente de empaquetado e integración: cuantización a Q4_K_M en un único GGUF, adaptación al formato conversacional de Gemma 3 (el usuario envía un mensaje natural como "Translate the following text into Chinese" en lugar de rellenar campos estructurados de idioma) y verificación de carga e inferencia en el motor local de 42model. La model card indica que los pesos no se modifican y que, para traducción, se reducen los valores de aleatoriedad por defecto para favorecer la reproducibilidad entre llamadas. No se mencionan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Traducción de texto entre idiomas, con cobertura declarada de 55 lenguas en el modelo original y ocho etiquetadas en el repositorio.
- Traducción bidireccional en direcciones como chino-inglés y combinaciones con japonés, coreano, francés, alemán, español y ruso.
- Funcionamiento conversacional: acepta instrucciones en lenguaje natural para indicar el idioma destino.
- Ejecución 100% local y offline, sin llamadas a servicios externos.
- Inferencia sobre llama.cpp y clientes de chat compatibles con GGUF.
- Reproducibilidad reforzada mediante parámetros de muestreo bajos por defecto.
- No incluye visión: la conversión tomó solo el componente de texto, por lo que la traducción de texto en imágenes del modelo original no está disponible.
- No se documentan tool calling, function calling ni capacidades de agente multi-paso.

## Casos de uso

- Traducción de documentación confidencial: contratos, informes internos o expedientes médicos que no pueden enviarse a un servicio en la nube; el modelo procesa párrafos completos en local y el texto nunca sale del equipo.
- Traducción de correo profesional: redactar mensajes en inglés, alemán o francés a partir de un borrador en español mediante una instrucción conversacional, adecuado por su latencia baja en hardware de consumo y su consistencia entre ejecuciones.
- Lectura de material técnico en idiomas extranjeros: artículos, manuales o documentación de APIs en chino o japonés traducidos por párrafos, con la ventana de ~2K tokens suficiente para secciones individuales.
- Entornos aislados o sin conectividad: redes air-gapped, vuelos, despliegues en campo o instalaciones industriales donde no hay acceso a APIs de traducción.
- Integración en herramientas ofimáticas o de escritorio: al ser un GGUF de llama.cpp, puede embeberse en aplicaciones locales de escritura, navegadores o visores de documentos para traducción bajo demanda.
- Preprocesado en pipelines de datos multilingües: traducción por lotes de corpus de tamaño moderado en local, dividiendo documentos largos en fragmentos de párrafo para respetar el contexto.
- Atención al cliente multilingüe con requisitos de privacidad: traducción de conversaciones en soporte interno sin exponer datos de clientes a terceros, con revisión humana posterior.

## Benchmarks y rendimiento

Resultados citados por la model card, procedentes del informe oficial de Google para el nivel de 27B (no medidos por 42ailab):

| Benchmark (informe oficial de Google) | Resultado 27B | Metrica |
|---|---|---|
| WMT24++ (55 idiomas) | 3,09 | MetricX (menor es mejor) |
| WMT24++ (55 idiomas) | 84,4 | Comet (mayor es mejor) |
| WMT25 (10 idiomas) | 5,86 | MQM (menor es mejor) |

42ailab no ha reejecutado estos benchmarks tras la cuantización, por lo que no hay datos publicados sobre la pérdida de calidad atribuible a Q4_K_M. Solo se verificaron carga, inferencia y calidad cualitativa en chino-inglés y otras direcciones.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero Q4_K_M ocupa ~16,5 GB, por lo que se necesitan al menos ~17-20 GB de memoria disponible (VRAM o memoria unificada) para cargarlo, más margen para el contexto.
- GPU recomendadas: no hay recomendaciones oficiales en la información disponible; por tamaño, encajan GPUs con 24 GB o más (RTX 3090, RTX 4090, A100, H100). También puede ejecutarse en CPU con suficiente RAM.
- GPU de consumo: cabe en RTX 3090 y RTX 4090 (24 GB) con Q4_K_M; en tarjetas de 16 GB no cabe el fichero completo y requeriría cuantizaciones menores no publicadas en este repo.
- Mac con memoria unificada: viable en equipos con 24 GB o más (la model card menciona macOS como plataforma soportada).
- Opciones de despliegue: llama.cpp y el cliente de escritorio 42model (vía Model Library → Translation); el tag endpoints_compatible sugiere compatibilidad con endpoints de chat.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TranslateGemma-27B-GGUF (42ailab) | 27B | ~2K tokens | Traducción, GGUF local | Gemma Terms of Use | Hugging Face, ModelScope, 42model |
| TranslateGemma-27B-IT (Google) | 27B | ~2K tokens | Traducción, pesos originales | Gemma Terms of Use | Hugging Face (google/translategemma-27b-it) |
| Gemma 3 27B-IT (Google) | 27B | mayor que 2K (no disponible en la información) | Modelo generalista multimodal | Gemma Terms of Use | Hugging Face |

No se dispone en la información proporcionada de benchmarks comparativos frente a otros sistemas de traducción (por ejemplo, NLLB o modelos especializados de traducción), por lo que la comparación cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Solo texto: no incluye el componente de visión del TranslateGemma original, así que no traduce texto dentro de imágenes.
- Contexto corto: ~2K tokens por llamada; los documentos largos deben dividirse en fragmentos, con riesgo de perder coherencia entre segmentos.
- Calidad en registros difíciles: la model card advierte sobre argot, juegos de palabras e ironía, y recomienda revisión humana en contenido crítico.
- Riesgo de alucinación e inexactitudes: como todo modelo de lenguaje, puede producir traducciones incorrectas o inventar matices.
- Idiomas: aunque Google declara 55 lenguas, el repositorio solo etiqueta ocho; el rendimiento en las demás no está verificado en esta compilación.
- Licencia: se mantienen los Términos de Uso de Gemma, que imponen restricciones de uso comercial y de redistribución; conviene revisarlos antes de un despliegue en producción.
- Cuantización: no hay evaluación publicada del impacto de Q4_K_M en las métricas de calidad.
- Dependencia de plataforma: el uso recomendado es la aplicación 42model; fuera de ella requiere montar llama.cpp manualmente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/42ailab/TranslateGemma-27B-GGUF
- Modelo base: https://huggingface.co/google/translategemma-27b-it
- Informe técnico (arXiv): https://arxiv.org/pdf/2601.09012
- Blog de Google sobre TranslateGemma: https://blog.google/innovation-and-ai/technology/developers-tools/translategemma/
- Términos de Uso de Gemma: https://ai.google.dev/gemma/terms
- ModelScope: https://modelscope.cn/models/42ailab/TranslateGemma-27B-GGUF
- Plataforma 42model: https://42model.com
- Sitio de 42ailab: https://42ailab.com
