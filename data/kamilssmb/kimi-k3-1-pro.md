# Kamilssmb/Kimi-K3.1-Pro

## Resumen

Kimi K3.1 Pro es un modelo multimodal nativo de arquitectura Mixture-of-Experts (MoE) con pesos abiertos, post-entrenado a partir de Kimi K3 mediante aprendizaje por refuerzo conjunto a gran escala en cientos de dominios. Es el primer modelo de la serie K3.1 y está orientado a tareas agénticas, con una ventana de contexto de un millón de tokens. Su tamaño de clase 3T lo sitúa entre los modelos más grandes publicados con pesos abiertos.

La arquitectura alterna capas de atención híbrida: 69 capas KDA (atención lineal) y 24 capas Gated DSA (atención dispersa con índice), con 93 capas en total, 896 expertos por capa y 16 expertos seleccionados más 2 compartidos por token. Esto reduce el coste de inferencia frente a un modelo denso del mismo tamaño, aunque el despliegue en local sigue requiriendo infraestructura de centro de datos.

Esta ficha se basa en la publirección de la model card del repositorio comunitario `Kamilssmb/Kimi-K3.1-Pro`, que replica la documentación oficial de Moonshot AI. La información sobre cuantización, pesos concretos e benchmarks es limitada en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atención híbrida (69 capas KDA + 24 Gated DSA), 93 capas totales |
| Parámetros totales | 2,8T |
| Parámetros activos | 104B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantización | 8-bit (según tags del repositorio); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible (campo `language` vacío en el repositorio) |
| Licencia | Licencia propia "kimi-k3.1-pro" (`license: other`) |
| Formato de pesos | safetensors, `compressed-tensors`, `custom_code` (transformers) |

Otras especificaciones arquitectónicas de la model card:

| Parámetro | Valor |
|---|---|
| Capas densas | 1 |
| Dimensión oculta de atención | 7168 |
| Cabezas de atención | 96 |
| Dimensión de cabeza índice DSA | 128 |
| Cabezas índice DSA | 32 |
| Top-K índice DSA | 2048 |
| Dimensión latente MoE | 3584 |
| Dimensión oculta MoE por experto | 3072 |
| Número de expertos | 896 |
| Expertos seleccionados por token | 16 |
| Expertos compartidos | 2 |
| Vocabulario | 160K |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer MoE con dos mecanismos de atención combinados: 69 capas KDA, un mecanismo de atención lineal de bajo coste computacional, y 24 capas Gated DSA, atención dispersa con un índice de cabezas (32 cabezas, dimensión 128, top-K=2048) que selecciona una subconjunto de tokens relevantes. Esta combinación híbrida está diseñada para operar con ventanas de 1M de tokens manteniendo un coste subcuadrático en la mayoría de las capas. La ruta MoE usa un espacio latente de dimensión 3584 y 896 expertos, seleccionando 16 por token más 2 compartidos, con un vocabulario de 160K tokens.

Según la model card, el modelo se post-entrenó a partir de Kimi K3 mediante aprendizaje por refuerzo conjunto a gran escala en cientos de dominios downstream, con mejoras declaradas en programación, creación 3D, investigación financiera y precisión factual. No se detallan en la información disponible el número de tokens de preentrenamiento, la composición del dataset, la existencia de fases de SFT/RLHF/DPO ni los hiperparámetros del entrenamiento.

## Capacidades

- Generación de texto y conversación multidominio, con soporte de conversaciones multi-turno.
- Entrada imagen-texto (`image-text-to-text`): procesamiento multimodal nativo.
- Capacidades agénticas y razonamiento en múltiples pasos, según la descripción oficial de "nativamente multimodal y agéntico".
- Punto de mejora declarado en programación, creación 3D, investigación financiera y precisión factual.
- Ventana de contexto de 1M tokens, adecuada para documentos extensos y repositorios de código completos.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags) y con la librería `transformers` mediante código personalizado (`kimi_k31`, `custom_code`).
- Soporte de tool calling: no disponible en la información proporcionada; la model card lo menciona implícitamente mediante el perfil agéntico pero no detalla el formato.
- Idiomas cubiertos: no disponible.

## Casos de uso

- Análisis de repositorios completos: con 1M de tokens de contexto, el modelo puede ingerir un monorepo entero o una base de código grande y responder preguntas arquitectónicas, generar parches o auditar dependencias sin dividir el contexto artificialmente.
- Investigación financiera asistida: la model card destaca mejoras en investigación financiera; el modelo puede procesar informes anuales y transcripciones de resultados (decenas de miles de tokens) para extraer cifras, comparar ejercicios y redactar resúmenes con citas del documento.
- Agente de automatización de escritorio y navegación web: con entrada imagen-texto y capacidad agéntica, puede actuar sobre capturas de pantalla o interfaces visuales en flujos de varios pasos, aunque el soporte de tool calling no esté documentado en esta información.
- Generación y creación 3D en pipelines creativos: la model card destaca mejoras específicas en creación 3D; el modelo puede integrarse en herramientas que generan descripciones y parámetros de escenas o scripts para motores 3D.
- Atención al cliente con historial largo: con 1M de tokens puede mantener el historial completo de una cuenta, tickets previos y documentación interna en un único contexto, reduciendo la pérdida de información en conversaciones encadenadas.
- Asistente de programación con imágenes: gracias a la multimodalidad, puede analizar diagramas de diseño o capturas de errores junto al código fuente y proponer correcciones o implementaciones.
- Extracción estructurada sobre bibliotecas documentales: el contexto largo permite ingestas masivas para tareas de resumen, clasificación y búsqueda semántica sobre corpus legales o regulatorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card describe mejoras cualitativas en programación, creación 3D, investigación financiera, precisión factual y capacidades agénticas, pero no aporta cifras de MMLU, HumanEval, GSM8K ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 1561,4 GB en safetensors (con cuantización 8-bit según los tags). Con 2,8T parámetros totales, el despliegue completo en BF16 requeriría del orden de varios terabytes de VRAM; con cuantización de 8 bits, aproximadamente la mitad de esa cifra. El tamaño del recuento de parámetros no está verificado por el repositorio.
- GPU recomendadas: no disponible en la documentación; por tamaño del modelo, se requiere infraestructura de centro de datos (clústeres multi-GPU tipo H100/H200/B200 con NVLink). No cabe en GPUs consumer (RTX 4090, 5090) ni en configuraciones de escritorio.
- Opciones de despliegue: la model card menciona `transformers` con `custom_code` (arquitectura `kimi_k31`) y compatibilidad con endpoints. No hay información sobre soporte de vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput: no disponibles.
- Enrutamiento MoE: con 104B parámetros activos por token, el coste de cómputo es mucho menor que el de un denso de 2,8T, pero el peso total en memoria sigue siendo el de 2,8T parámetros; la memoria de pesos domina los requisitos.

## Comparativa con modelos similares

No se han encontrado comparativas oficiales en la información proporcionada. Candidatos comparables por tamaño y perfil MoE abierto serían los modelos de la propia familia Kimi K3 y modelos open-weight de clase >1T como DeepSeek-V3/R1, pero no hay datos verificados en esta información para comparar parámetros, contexto, rendimiento y licencia de forma rigurosa. Se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan evaluaciones de sesgo ni de seguridad.
- Riesgo de alucinación: inherente a un modelo de este tamaño y perfil agéntico; la model card destaca mejoras en precisión factual, pero no aporta métricas de verificación.
- Idiomas soportados: el campo `language` del repositorio está vacío; la cobertura multilingüe no está documentada y debe validarse por caso de uso.
- Licencia: `license: other` con nombre "kimi-k3.1-pro"; las condiciones de uso comercial, redistribución y modificación deben consultarse en el archivo LICENSE del repositorio oficial de Moonshot AI. La licencia no es estándar y las restricciones exactas no están en esta información.
- Repositorio comunitario: la ficha corresponde a `Kamilssmb/Kimi-K3.1-Pro`, no al repositorio oficial de Moonshot AI; conviene contrastar pesos e integridad con la fuente oficial antes de usarlo en producción.
- Requisito de hardware extremo: 1561,4 GB de pesos y 2,8T parámetros totales hacen el modelo inviable fuera de infraestructura de centro de datos; la inferencia local no es una opción realista.
- Soporte de tool calling y formato de function calling no documentado en esta información, aunque el modelo se describe como agéntico.
- Código personalizado (`custom_code`, `kimi_k31`): requiere confianza en la implementación del repositorio para ejecutar pesos con `transformers`.
- Contexto de 1M tokens: el coste de memoria de la caché KV en un modelo de esta escala puede ser significativo y no se documenta el mecanismo de optimización aplicado en inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kamilssmb/Kimi-K3.1-Pro
- Repositorio oficial de Moonshot AI: https://huggingface.co/moonshotai
- Documentación de licencia: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
- Blog técnico: https://www.kimi.ai/blog/kimi-k3-1-pro
- Inicio rápido de API: https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart
- Web oficial: https://www.kimi.ai
- Página corporativa: https://www.moonshot.ai
- Twitter/X: https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
- ModelScope: https://modelscope.cn/organization/moonshotai
