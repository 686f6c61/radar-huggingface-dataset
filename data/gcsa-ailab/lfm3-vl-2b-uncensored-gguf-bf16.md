# GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-BF16

## Resumen

LFM3-VL-2B-Uncensored-GGUF-BF16 es una cuantización en formato GGUF (BF16) del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por el usuario GCSA-AiLab. Se trata de un modelo de tipo image-text-to-text, es decir, acepta texto e imágenes como entrada y genera texto, orientado a despliegue en el borde (edge) y en entornos con recursos limitados. El paquete incluye el modelo principal (`LFM3-VL-BF16.gguf`) y un proyector de visión (`mmproj-LFM3-VL-F16.gguf`) que debe cargarse junto al modelo para habilitar la entrada de imágenes.

La variante "Uncensored" indica que se ha modificado el comportamiento de rechazo del modelo base, presumiblemente mediante técnicas de abliteration (la etiqueta `abliterix` aparece en los metadatos), lo que puede debilitar las salvaguardas del modelo original. El modelo base fue desarrollado por LiquidAI y se distribuye bajo la licencia LFM Open License v1.0. Los metadatos del Hub indican 1.728.801.600 parámetros de pesos completos, si bien el nombre del modelo sugiere una familia de 2B. El repositorio ocupa 3,8 GB y declara soporte para inglés y chino.

Es relevante ahora porque ofrece una alternativa ligera y cuantizada para tareas de visión-lenguaje en hardware modesto mediante llama.cpp, aunque su naturaleza "uncensored" y la ausencia de benchmarks publicados exigen una evaluación cuidadosa antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text, familia LFM3-VL) |
| Parametros totales | 1.728.801.600 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (GGUF), proyector de visión en F16 |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF (modelo) + GGUF F16 (proyector de visión mmproj) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base LiquidAI/LFM3-VL-2B más allá de su naturaleza multimodal de tipo image-text-to-text y su orientación a edge. Los metadatos indican que se trata de un modelo conversacional con soporte de entrada de imagen mediante un proyector de visión separado (`mmproj`), que en el ecosistema llama.cpp se carga de forma independiente al modelo de lenguaje. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La modificación "Uncensored" se asocia a la etiqueta `abliterix`, lo que sugiere un proceso de abliteration para reducir los comportamientos de rechazo del modelo base. No se documentan en la información disponible los detalles técnicos de dicho proceso, ni el impacto cuantitativo sobre el rendimiento o la seguridad del modelo. Tampoco se describen innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes y texto combinados (image-text-to-text) mediante el proyector de visión F16.
- Capacidad de respuesta a instrucciones en inglés y chino.
- Soporte de entrada de imagen cuando se carga el archivo `mmproj-LFM3-VL-F16.gguf` junto al modelo.
- Comportamiento de rechazo reducido respecto al modelo base (variante "Uncensored").
- No se documenta en la información disponible soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Descripción y etiquetado de imágenes en el borde: el modelo puede procesar imágenes y generar descripciones textuales en dispositivos con recursos limitados gracias a su tamaño reducido y formato GGUF, integrándose en aplicaciones locales mediante llama.cpp.
- Asistencia visual para accesibilidad: generación de descripciones de imágenes para usuarios con discapacidad visual en aplicaciones de escritorio o móviles, aprovechando el proyector de visión incluido.
- Moderación y análisis de contenido visual en local: al ser una variante sin rechazos, puede resultar útil en tareas de clasificación o análisis de imágenes que el modelo base rechazaría, siempre que se apliquen controles de seguridad propios.
- Prototipado rápido de aplicaciones multimodal: desarrolladores que necesiten validar flujos de imagen-a-texto en un entorno local sin depender de APIs externas pueden desplegar el GGUF con llama.cpp.
- Investigación sobre alineación y seguridad: la variante "Uncensored" permite estudiar el efecto de la abliteration sobre el comportamiento del modelo, comparando respuestas frente al modelo base.
- Procesamiento de documentos con imágenes en inglés o chino: extracción de información textual a partir de capturas o documentos escaneados en esos idiomas, en entornos sin conexión.
- Evaluación de cuantizaciones GGUF: el paquete sirve como referencia BF16 para comparar el impacto de cuantizaciones posteriores (Q4, Q8, etc.) sobre la calidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 3,8 GB y la descarga indicada es de aproximadamente 3,582 GiB (modelo BF16 más proyector F16). El consumo en tiempo de ejecución será superior a esa cifra y depende del backend y del contexto; no se proporciona una estimación oficial.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: por el tamaño del paquete (unos 3,6 GiB de pesos), es plausible su ejecución en GPUs de consumo con al menos 6-8 GB de VRAM, aunque no se confirma en la documentación disponible.
- Opciones de despliegue: llama.cpp con una compilación que soporte LFM3-VL y su proyector F16; el autor menciona oMLX como cliente de descarga. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-GGUF-BF16 | 1.728.801.600 (metadatos) | no disponible | Sí (image-text-to-text) | LFM Open License v1.0 | GGUF en Hugging Face |
| LiquidAI/LFM3-VL-2B (base) | no disponible en esta ficha | no disponible | Sí | LFM Open License v1.0 | Hugging Face |
| LFM3-VL-2B-Uncensored-GGUF (versión previa) | no disponible | no disponible | Sí | LFM Open License v1.0 | Hugging Face |

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones detalladas de modelos comparables de otros fabricantes, por lo que la comparativa se limita a las variantes de la misma familia.

## Limitaciones y advertencias

- La modificación "Uncensored" reduce los comportamientos de rechazo y puede debilitar las salvaguardas del modelo base; el propio autor advierte de que los cambios en el comportamiento de rechazo pueden afectar a la seguridad y recomienda revisar la calidad y seguridad de las salidas.
- Riesgo de alucinación: no se documenta una evaluación específica; al ser un modelo de 2B orientado a edge, cabe esperar una tasa de alucinación superior a la de modelos de mayor tamaño.
- Cobertura lingüística limitada a inglés y chino; no se declara soporte de español ni de otros idiomas.
- Restricciones de licencia: se rige por la LFM Open License v1.0, que puede imponer condiciones de uso comercial; es necesario revisar el texto completo de la licencia antes de un uso en producción. Al redistribuir, deben conservarse los avisos de licencia, copyright y atribución.
- La información sobre arquitectura, contexto y entrenamiento es escasa; no se han publicado benchmarks que permitan validar el rendimiento.
- Requiere una compilación de llama.cpp que soporte LFM3-VL y cargar el proyector `mmproj-LFM3-VL-F16.gguf` para la entrada de imágenes; sin él, la funcionalidad multimodal no estará disponible.
- El tamaño en disco no incluye la memoria en tiempo de ejecución; una descarga correcta no garantiza que un backend concreto pueda ejecutar el modelo.
- El modelo no debe utilizarse para causar daño ni infringir la ley, según indicaciones del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-BF16
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Licencia LFM Open License v1.0: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-BF16/blob/main/LICENSE
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-BF16/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-BF16/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-BF16/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-BF16/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-BF16/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-BF16/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-BF16/blob/main/docs/pt.md
- Guía original: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF/blob/528aa4253b5483f6373878f7b71dcf73bace8971/README.md
- Archivos fuente: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF/tree/528aa4253b5483f6373878f7b71dcf73bace8971
