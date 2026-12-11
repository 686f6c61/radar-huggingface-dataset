# mradermacher/ArchyCore-Msirda-2B-VL-i1-GGUF

## Resumen

ArchyCore-Msirda-2B-VL-i1-GGUF es la colección de cuantizaciones GGUF generadas por mradermacher a partir del modelo multimodal medismera/ArchyCore-Msirda-2B-VL. Se trata de un modelo de visión-lenguaje (image-text-to-text) de aproximadamente 1.730 millones de parámetros, orientado a tareas de agente visual, OCR, grounding de interfaces gráficas y razonamiento, con soporte de tool calling y function calling. La model card lo etiqueta como "uncensored" y "abliterated", es decir, con los mecanismos de rechazo mitigados.

El modelo base se distribuye en bfloat16 y esta versión aporta cuantizaciones con imatrix (i1) en un rango muy amplio de tipos, desde IQ1_S (~0,6 GB) hasta Q6_K (~1,5 GB), lo que permite ejecutarlo en hardware de consumo. Los archivos mmproj necesarios para la parte visual no están en este repositorio, sino en el repositorio de cuantizaciones estáticas del mismo autor.

Es relevante ahora porque combina un tamaño reducido con capacidades multimodales y de agente, lo que lo hace util para despliegues locales y para pipelines donde el coste por token y la privacidad importan. La información disponible sobre entrenamiento, licencia y benchmarks es escasa, por lo que debe evaluarse con cautela antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas: lfm3, liquid-ai; transformer multimodal image-text-to-text) |
| Parametros totales | 1.728.801.600 (~1,73 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en, ar |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); safetensors en el modelo base (bfloat16) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base. Las etiquetas de la model card apuntan a la familia "lfm3" de Liquid AI, lo que sugiere una base de tipo transformer con capacidades multimodales, pero no se confirma en la documentación proporcionada. El pipeline declarado es image-text-to-text, con soporte de visión, OCR y grounding de interfaz gráfica (gui-grounding). El modelo base se distribuye en bfloat16.

No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Las etiquetas "abliterated", "uncensored" y "zero-refusal" indican que se ha aplicado alguna técnica de eliminación o mitigación de las capas de rechazo, pero no se describe el procedimiento. Esta versión concreta es una cuantización con imatrix generada por mradermacher, no un modelo entrenado por él.

## Capacidades

- Generación de texto y razonamiento multi-paso, con etiquetas think según la model card.
- Comprensión de imágenes y texto (VLM): descripción, respuesta a preguntas visuales y análisis de contenido gráfico.
- OCR y extracción de texto en imágenes.
- Grounding de interfaces gráficas (gui-grounding), útil para agentes que operan sobre pantallas.
- Tool calling y function calling.
- Comportamiento orientado a agentes autónomos.
- Generación de código y tareas de ciberseguridad y red-team según las etiquetas del autor.
- Multilingüe limitado a inglés y árabe.
- Modo sin rechazo (zero-refusal) por la naturaleza abliterated del modelo.

## Casos de uso

- Automatización de atención al cliente con soporte visual: el modelo puede procesar capturas o imágenes enviadas por el usuario junto con el texto de la conversación, siempre que se configure con el contexto adecuado del modelo base.
- Extracción de datos de documentos escaneados: uso de OCR y comprensión de imagen para digitalizar facturas, formularios o tickets en pipelines locales.
- Agentes que operan interfaces gráficas: con gui-grounding, puede localizar elementos en pantallas para tareas de automatización de escritorio o pruebas de UI.
- Asistente de código en local: generación y revisión de código con tool calling integrado en editores o pipelines de CI/CD, aprovechando las cuantizaciones pequeñas para ejecución en estaciones de trabajo.
- Análisis de imágenes en entornos con requisitos de privacidad: al poder ejecutarse en hardware local con cuantizaciones de 1-1,5 GB, permite procesar imágenes sensibles sin enviarlas a la nube.
- Pruebas de seguridad y red-team: por sus etiquetas de ciberseguridad y ausencia de rechazo, puede emplearse en entornos controlados para generar casos de prueba y análisis de vulnerabilidades.
- Prototipado de agentes multimodales: su tamaño reducido facilita iterar rápidamente en investigación sobre agentes visuales y flujos multi-paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,6-1,5 GB para los pesos según la cuantización (IQ1_S a Q6_K), más el archivo mmproj de la parte visual y el espacio de contexto, que no se especifica.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones intermedias; tarjetas de consumo como RTX 3060, RTX 4060 o superiores son suficientes. Para Q6_K se recomienda 6 GB o más.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU modernas con 4 GB o más, y también en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base soporta vLLM, SGLang y transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ArchyCore-Msirda-2B-VL (esta ficha) | ~1,73 B | no disponible | no disponible | GGUF, safetensors | Multimodal, agente, en/ar |
| Modelos VLM de ~2B de la familia Qwen2-VL | ~2 B | no disponible | no disponible | safetensors, GGUF | Referencia habitual en VLM pequeños |
| Modelos VLM de ~2B de la familia SmolVLM | ~2 B | no disponible | no disponible | safetensors, GGUF | Enfoque ligero para edge |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a categoría y tamaño.

## Limitaciones y advertencias

- La licencia no está disponible, por lo que no se puede confirmar el uso comercial; verificar en el repositorio del modelo base antes de producción.
- El modelo está marcado como "uncensored" y "abliterated": puede generar contenido sensible o inapropiado sin filtros, lo que exige moderación externa en aplicaciones abiertas al público.
- Riesgo de alucinación inherente a modelos de este tamaño, especialmente en tareas de razonamiento complejo y OCR con imágenes de baja calidad.
- Idiomas limitados a inglés y árabe; el rendimiento en castellano no está garantizado.
- La longitud de contexto no está documentada, lo que dificulta dimensionar conversaciones largas.
- Los archivos mmproj para la parte visual están en el repositorio de cuantizaciones estáticas, no en este; hay que descargarlos por separado.
- Las cuantizaciones muy bajas (IQ1, IQ2) degradan la calidad de forma notable; se recomienda Q4_K_M o superior para uso real.
- No hay benchmarks publicados que permitan validar el rendimiento frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/ArchyCore-Msirda-2B-VL-i1-GGUF
- Modelo base: https://huggingface.co/medismera/ArchyCore-Msirda-2B-VL
- Cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/ArchyCore-Msirda-2B-VL-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#ArchyCore-Msirda-2B-VL-i1-GGUF
