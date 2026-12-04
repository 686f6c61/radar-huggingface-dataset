# nativ-community/granite-docling-v2-2b-8bit

## Resumen

Granite Docling V2 2B en formato 8-bit es una cuantización MLX del modelo multimodal de IBM `ibm-granite/granite-docling-v2-2b`, publicada por el usuario nativ-community para su ejecución en Apple Silicon. El modelo original está especializado en conversión de documentos: recibe imágenes de páginas (PDF renderizado a imagen) y las transforma en DocLang, un formato estructurado que preserva texto, disposición, tablas y fórmulas matemáticas. No es un modelo conversacional general, sino una herramienta de OCR y análisis de layout con prompts de tarea específicos.

La versión aquí descrita pesa 2.78 GB en cuantización afín de 8 bits con group size 64, mientras que el stack de visión se mantiene en BF16. Cuenta con una ventana de contexto de 131.072 tokens, lo que permite procesar páginas densas y tablas extensas sin truncamiento. El modelo base declara 2.201.851.376 parámetros y se distribuye bajo licencia Apache 2.0.

Su relevancia actual reside en la posibilidad de ejecutar localmente en un Mac una tarea de digitalización documental de calidad, sin depender de servicios en la nube y con soporte para doce idiomas. Al ser una cuantización comunitaria, conviene tener presente que no incluye los pesos del drafter MTP (multi-token prediction) del modelo original, por lo que no se beneficia de decodificación especulativa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje) especializado en conversión de documentos; detalles internos no disponibles |
| Parámetros totales | 2.201.851.376 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | 8-bit afín, group size 64 (stack de visión en BF16) |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es un sistema visión-lenguaje de IBM diseñado específicamente para tareas de conversión documental. La información disponible no detalla la composición exacta del transformer ni el número de tokens de entrenamiento, pero la model card original referencia el formato DocLang como objetivo de salida y ofrece prompts de tarea documentados para página completa (`<doclang>`) y para tablas (`<doclang> [<table>]`). Esta cuantización concreta mantiene el stack de visión en BF16 para preservar la calidad de reconocimiento visual, mientras que el resto de pesos se comprimen a 8 bits.

Un aspecto técnico relevante es que estos checkpoints son de generación estándar y no incluyen los pesos separados del drafter MTP del modelo original, por lo que la decodificación especulativa que podría acelerar la inferencia no está disponible en esta exportación. Los autores indican que cada exportación fue recargada y verificada con conversión de página completa y solo de tablas, aunque se trata de comprobaciones funcionales y no de una evaluación de benchmarks.

## Capacidades

- Conversión de imágenes de página a DocLang, preservando texto, layout, tablas y fórmulas.
- Reconocimiento de tablas mediante el prompt específico `<doclang> [<table>]`.
- Reconocimiento de fórmulas matemáticas dentro del documento.
- Análisis de disposición (layout analysis) de la página.
- OCR multilingüe en doce idiomas (inglés, chino, japonés, coreano, árabe, alemán, español, francés, italiano, neerlandés, polaco y portugués).
- Entrada imagen-texto con plantilla de chat aplicada mediante MLX-VLM.
- No está diseñado para preguntas conversacionales: debe usarse con los prompts de tarea documentados.

## Casos de uso

- Digitalización de archivos PDF escaneados: renderizando cada página a imagen y ejecutando el prompt `<doclang>`, se obtiene texto estructurado listo para indexar en un sistema de búsqueda documental.
- Extracción de tablas financieras o científicas: con el prompt de solo tabla se aísla el contenido tabular en DocLang, facilitando su posterior parseo a CSV o bases de datos.
- Procesamiento local en Mac para equipos de investigación: al ejecutarse con MLX-VLM en Apple Silicon, permite convertir documentos sensibles sin enviarlos a servicios externos.
- Conversión de artículos científicos con fórmulas: el modelo reconoce expresiones matemáticas en la página, útil para construir repositorios de literatura técnica consultable.
- Pipeline de ingesta documental multilingüe: su soporte para doce idiomas permite normalizar documentos corporativos en distintos idiomas a un formato único.
- Generación de datasets de entrenamiento: la salida DocLang estructurada sirve como dato supervisado para modelos de comprensión documental o para evaluación de sistemas OCR.
- Automatización de facturación y formularios: la detección de layout y tablas permite extraer campos estructurados de documentos administrativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los autores de la cuantización indican explícitamente que las comprobaciones realizadas son funcionales y no una evaluación comparativa.

## Requisitos de hardware

- Tamaño de pesos: 2.78 GB en 8-bit, más el stack de visión en BF16; el repositorio completo ocupa 2.8 GB.
- Diseñado para Apple Silicon; requiere MLX y MLX-VLM.
- VRAM/unified memory estimada: no disponible de forma oficial; por el tamaño de pesos, debería caber en equipos con 8 GB o más de memoria unificada, aunque no se confirma en la información proporcionada.
- GPU recomendadas: no disponible; el formato MLX está orientado a chips Apple (M-series), no a A100, H100 o RTX.
- Despliegue: `mlx-vlm` (instalación con `pip install -U mlx-vlm`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| nativ-community/granite-docling-v2-2b-8bit | 2,2 B | 131.072 | MLX 8-bit | Apache 2.0 | Cuantización para Apple Silicon; sin drafter MTP |
| ibm-granite/granite-docling-v2-2b | 2,2 B | 131.072 | safetensors (BF16) | Apache 2.0 | Modelo original; incluye drafter MTP |
| Alternativas OCR/VLM de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- No es un modelo conversacional: usarlo con preguntas abiertas en lugar de los prompts de tarea documentados produce resultados no fiables.
- Requiere renderizar previamente las páginas PDF a imágenes; no acepta PDF directamente.
- Al ser una cuantización de 8 bits, puede haber una ligera degradación de calidad frente al modelo original en BF16, aunque no se cuantifica en la información disponible.
- No incluye los pesos del drafter MTP, por lo que se pierde la aceleración por decodificación especulativa del modelo base.
- Riesgo de error en tablas complejas, fórmulas ambiguas o documentos con layout atípico; las comprobaciones publicadas son funcionales y no exhaustivas.
- Sesgos conocidos: no documentados en la información disponible.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las condiciones del modelo base y citar adecuadamente a IBM y al autor de la cuantización.
- Soporte limitado a los doce idiomas declarados; otros idiomas pueden degradar el OCR.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación todavía muy reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/granite-docling-v2-2b-8bit
- Modelo base original: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Prompts de tarea del modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b#task-prompts
- Repositorio MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Sitio del autor de la cuantización: https://runnativ.ai/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
