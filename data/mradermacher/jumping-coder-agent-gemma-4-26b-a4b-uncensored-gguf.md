# mradermacher/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF

## Resumen

Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF es una cuantización estática en formato GGUF del modelo Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored, publicada por el usuario mradermacher. El modelo base, alojado por el usuario master-is-six, se presenta nominalmente como un modelo orientado a código y agentes, derivado de la familia Gemma 4, con una denominación que sugiere una arquitectura Mixture of Experts (MoE) con aproximadamente 26.000 millones de parámetros totales y unos 4.000 millones activos por token (según la convención de nomenclatura "26B-A4B").

El dato más relevante y contradictorio es que el recuento real de parámetros en los tensores safetensors asociados asciende a 572.794.416 parámetros, muy lejos de los 26.000 millones que sugiere el nombre. Esto indica que o bien el modelo es un fine-tuning de un modelo mucho más pequeño renombrado de forma engañosa, o bien la información de parámetros corresponde a otro artefacto del repositorio. El tamaño del repositorio es de 2,0 GB, coherente con un modelo de aproximadamente 0,5 a 1,0 mil millones de parámetros cuantizado, no con un modelo de 26B.

La relevancia de esta ficha es principalmente como advertencia: se trata de una publicación sin descargas ni likes, sin licencia declarada, sin idiomas especificados y sin model card sustantiva más allá de metadatos de cuantización. Cualquier evaluación de producción debe partir de verificar la procedencia y las capacidades reales del modelo antes de considerarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la nomenclatura sugiere transformer MoE, pero no confirmado en la model card) |
| Parametros totales | 572.794.416 (dato real de safetensors); el nombre indica 26B, dato no verificado |
| Parametros activos | no disponible (el nombre sugiere A4B, es decir, ~4B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base en la model card proporcionada. La denominación "26B-A4B" sigue la convención habitual para modelos Mixture of Experts (parámetros totales - parámetros activos), lo que sugeriría un transformer con capas MoE y enrutamiento disperso, pero no hay confirmación documental. El recuento real de parámetros safetensors (572.794.416) contradice esa lectura y apunta a un modelo denso de tamaño mucho menor, posiblemente un fine-tuning de un modelo base de la familia Gemma de pequeño tamaño.

Tampoco hay datos sobre el corpus de entrenamiento, número de tokens, composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. El sufijo "Uncensored" indica habitualmente la eliminación o atenuación de capas de rechazo mediante fine-tuning, pero no se documenta el procedimiento. La model card del repositorio cuantizado se limita a metadatos de la herramienta de cuantización (quantize_version 2, output_tensor_quantised 1, convert_type hf) y a la lista de cuantizaciones generadas.

## Capacidades

- Generación de texto y código: el nombre del modelo sugiere orientación a tareas de programación y agentes, sin evidencia documentada en la model card.
- Razonamiento multi-paso y uso de herramientas: no confirmado.
- Soporte de function calling: no confirmado.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Modo thinking o visión: no disponible.
- Al no existir model card sustantiva, ninguna capacidad debe asumirse sin evaluación empírica previa.

## Casos de uso

- Evaluación exploratoria de modelos pequeños cuantizados: dado el reducido recuento real de parámetros (572M), el modelo puede probarse en tareas de generación de código sencillo en entornos de desarrollo con recursos limitados, siempre verificando primero su comportamiento real.
- Prototipado local con llama.cpp u Ollama: el formato GGUF y el tamaño del repositorio (2,0 GB) permiten cargarlo en equipos de consumo para experimentación, no para producción.
- Pruebas de pipelines de cuantización: útil como caso de estudio de cómo se generan múltiples variantes GGUF (Q2 a Q8, IQ4_XS) a partir de un modelo base y cómo afecta cada una a la calidad.
- Generación de snippets de código en herramientas de edición: potencialmente viable para autocompletado simple si la evaluación muestra calidad aceptable, aunque sin garantías.
- Investigación sobre modelos "uncensored": para estudiar el efecto de la atenuación de rechazos en modelos pequeños, comparando respuestas frente al modelo base original.
- Detección de publicaciones engañosas: como ejemplo práctico de discrepancias entre nombre del modelo, recuento de parámetros y contenido real del repositorio, útil en auditorías de cadena de suministro de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 572M parámetros reales, las cuantizaciones Q4_K_M ocuparían aproximadamente 0,4-0,5 GB; la variante f16 rondaría 1,1-1,2 GB. Si el modelo fuera realmente de 26B (como sugiere el nombre), las necesidades serían de 14-16 GB en Q4_K_M y 50+ GB en f16; la discrepancia debe resolverse antes de planificar el despliegue.
- GPU recomendadas: para el tamaño real observado, cualquier GPU consumer con 4 GB o más (GTX 1650, RTX 3060, RTX 4060) es suficiente; una RTX 4090 o A100 estarían sobredimensionadas.
- Cabe en GPU consumer: sí, según el recuento real de parámetros.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput: no disponibles; para un modelo de este tamaño en GPU consumer se esperaría un throughput alto, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF | 572M reales (26B nominales) | no disponible | no disponible | GGUF en HF |
| Gemma 2 2B (Google) | 2.600M | 8K | Gemma Terms | safetensors, GGUF |
| Qwen2.5-Coder-1.5B | 1.500M | 32K | Apache 2.0 | safetensors, GGUF |
| CodeGemma-2B | 2.500M | 8K | Gemma Terms | safetensors, GGUF |

La comparativa es aproximada: no hay datos de rendimiento del modelo evaluado, y su procedencia y licencia no están claras, lo que lo sitúa en desventaja frente a alternativas con documentación completa y licencias explícitas.

## Limitaciones y advertencias

- Discrepancia crítica entre el nombre (26B-A4B) y el recuento real de parámetros safetensors (572M): no debe asumirse ninguna capacidad derivada del nombre.
- Licencia no declarada: riesgo legal para uso comercial; no se puede verificar si el modelo base permite redistribución o uso comercial.
- Sin model card sustantiva: no hay información sobre entrenamiento, datos, alineación ni limitaciones conocidas.
- Sin idiomas declarados: el soporte multilingüe es desconocido.
- El calificativo "Uncensored" implica ausencia o atenuación de filtros de seguridad; puede generar contenido inapropiado y requiere moderación externa en cualquier despliegue.
- Riesgo de alucinación no evaluado; sin benchmarks no hay evidencia de fiabilidad.
- Cero descargas y cero likes en el momento de la ficha: sin validación por parte de la comunidad.
- Procedencia dudosa: el modelo base pertenece a un usuario no verificado (master-is-six) y la cuantización a otro (mradermacher); conviene auditar los archivos antes de usarlos.
- No apto para producción sin evaluación previa exhaustiva.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF
- Modelo base referenciado: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored
