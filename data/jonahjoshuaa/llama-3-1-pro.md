# jonahjoshuaa/Llama-3.1-Pro

## Resumen

`jonahjoshuaa/Llama-3.1-Pro` es un repositorio de Hugging Face publicado por el usuario `jonahjoshuaa` que, pese al nombre, contiene pesos y configuración de un modelo de la familia Kimi K3.1 Pro de Moonshot AI. La model card describe un modelo multimodal nativo y orientado a agentes, con arquitectura Mixture-of-Experts (MoE) de 2,8 billones de parámetros totales y 104 000 millones activados por token, y una ventana de contexto de un millón de tokens.

El modelo se presenta como post-entrenado a partir de Kimi K3 mediante aprendizaje por refuerzo conjunto a gran escala en cientos de dominios, con mejoras declaradas en programación, creación 3D, investigación financiera y precisión fáctica. Es relevante porque combina pesos abiertos con capacidades agénticas y multimodales en una escala de 3T-class, algo poco habitual en modelos con licencia de pesos abiertos.

El repositorio tiene 1561,4 GB y emplea `compressed-tensors` con cuantización de 8 bits, lo que indica que se distribuye en formato comprimido para reducir el coste de almacenamiento e inferencia. El pipeline declarado es `image-text-to-text`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE); 69 capas KDA + 24 Gated DSA, 1 capa densa |
| Parametros totales | 2,8 T (2.8T) |
| Parametros activos | 104 B (104B) |
| Longitud de contexto | 1 000 000 tokens (1M) |
| Tipos de cuantizacion | 8-bit (compressed-tensors) |
| Idiomas soportados | no disponible |
| Licencia | `other` (license_name: `kimi-k3.1-pro`) |
| Formato de pesos | safetensors (librería transformers, `custom_code`) |

Datos adicionales de arquitectura declarados en la model card:

| Parametro | Valor |
|---|---|
| Numero de capas | 93 |
| Capas densas | 1 |
| Dimension oculta de atencion | 7168 |
| Cabezas de atencion | 96 |
| Dimension de cabeza de indice DSA | 128 |
| Cabezas de indice DSA | 32 |
| Top-K de indice DSA | 2048 |
| Dimension latente MoE | 3584 |
| Dimension oculta MoE por experto | 3072 |
| Numero de expertos | 896 |
| Expertos seleccionados por token | 16 |
| Expertos compartidos | 2 |
| Tamano de vocabulario | 160K |
| Tamano del repositorio | 1561,4 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture-of-Experts con 93 capas, de las cuales solo una es densa. La composición de capas de atención combina 69 capas KDA (atención lineal) y 24 capas Gated DSA (atención dispersa con índice top-K de 2048 sobre 32 cabezas de índice de dimensión 128). El bloque MoE utiliza 896 expertos con 16 seleccionados por token más 2 expertos compartidos, y una dimensión latente de 3584 con dimensión oculta de 3072 por experto. La dimensión oculta de atención es 7168 con 96 cabezas y vocabulario de 160K tokens.

Según la model card, el modelo se obtiene por post-entrenamiento desde Kimi K3 con aprendizaje por refuerzo conjunto a gran escala en cientos de dominios downstream. No se detallan en la información disponible el número de tokens de preentrenamiento, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO más allá de la mención genérica a refuerzo conjunto. La atención lineal KDA y la atención dispersa Gated DSA son las innovaciones técnicas destacadas para sostener el contexto de 1M tokens con coste subcuadrático.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto (`image-text-to-text`), con capacidad multimodal nativa.
- Razonamiento agéntico y multi-paso, según la model card orientada a agentes.
- Programación y generación de código, con mejoras declaradas en coding.
- Creación 3D y tareas de investigación financiera, según la model card.
- Precisión fáctica reforzada mediante post-entrenamiento con RL.
- Contexto largo de hasta 1 000 000 tokens para documentos extensos y conversaciones prolongadas.
- Compatibilidad con `endpoints_compatible` y con la librería `transformers` mediante `custom_code`.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Análisis de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir bases de código extensas y responder preguntas de arquitectura o refactorización sin trocear el repositorio.
- Asistentes de programación en producción: integración en pipelines de CI/CD para revisión de pull requests y generación de parches, aprovechando sus capacidades de código y su naturaleza agéntica.
- Investigación financiera asistida: extracción y síntesis de informes, comparación de estados financieros y generación de resúmenes con citas sobre documentos largos.
- Creación 3D asistida: generación y edición de descripciones y assets 3D a partir de instrucciones multimodales, según las capacidades declaradas.
- Agentes autónomos multi-paso: orquestación de tareas con múltiples herramientas y planificación de pasos intermedios gracias a su entrenamiento con refuerzo en dominios agenticos.
- Atención al cliente multimodal: gestión de conversaciones con imágenes adjuntas (capturas, documentos escaneados) y contexto largo de historial.
- Procesamiento de documentos legales o técnicos extensos: resumen y respuesta a preguntas sobre contratos o manuales de cientos de miles de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1561,4 GB en cuantización de 8 bits, lo que da una cota inferior del orden de terabytes de memoria para cargar los pesos completos.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del repositorio, el despliegue requiere clústeres multi-GPU de gama alta (A100/H100) con agregación de memoria muy superior a la de una GPU individual.
- Cabe en consumer GPU: no; 1561,4 GB de pesos exceden con holgura cualquier GPU de consumo.
- Opciones de despliegue: `transformers` con `custom_code` y `compressed-tensors`; compatibilidad con `endpoints_compatible`. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la información proporcionada para construir una comparativa fiable. Los modelos de la misma categoría (MoE de escala 3T-class con contexto de 1M tokens y multimodalidad nativa) no están identificados en la información disponible.

## Limitaciones y advertencias

- El repositorio está publicado por un usuario tercero (`jonahjoshuaa`) y no por la organización oficial `moonshotai`, pese a que la model card referencia enlaces de Moonshot AI; conviene verificar la procedencia y la integridad de los pesos antes de usarlos en producción.
- La licencia es `other` con nombre `kimi-k3.1-pro`; no se detallan en la información disponible las restricciones concretas de uso comercial, por lo que es necesario consultar el fichero LICENSE del repositorio.
- Los idiomas soportados no están declarados; no se puede asumir cobertura multilingüe más allá de lo que indique la documentación oficial.
- El tamaño del repositorio (1561,4 GB) y la escala del modelo implican requisitos de infraestructura muy elevados y costes de inferencia significativos.
- No hay datos publicados de benchmarks en la información disponible, por lo que el rendimiento declarado en la model card no está cuantificado.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; como en cualquier modelo generativo, debe validarse la salida en dominios sensibles.
- El pipeline `image-text-to-text` y la cuantización de 8 bits pueden introducir degradaciones de calidad frente a los pesos originales en precisión completa; no se documenta el impacto en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jonahjoshuaa/Llama-3.1-Pro
- Repositorio oficial de referencia (Moonshot AI): https://huggingface.co/moonshotai
- Blog técnico: https://www.kimi.ai/blog/kimi-k3-1-pro
- Documentación de la API: https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart
- Página principal de Moonshot AI: https://www.moonshot.ai
- Chat: https://www.kimi.ai
- X (Twitter): https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
- ModelScope: https://modelscope.cn/organization/moonshotai
- Licencia: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
