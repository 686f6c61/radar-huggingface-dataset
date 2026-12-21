# Merzar/Kimi-K3.1-Pro

## Resumen

Kimi K3.1 Pro es un modelo multimodal nativo de pesos abiertos orientado a tareas agénticas, desarrollado por Moonshot AI y distribuido en Hugging Face a través del repositorio `Merzar/Kimi-K3.1-Pro`. Se trata de un modelo de la clase 3T (2,8 billones de parámetros totales) con arquitectura Mixture-of-Experts (MoE) y una ventana de contexto de 1 millón de tokens. Según la model card, ha sido post-entrenado a partir de Kimi K3 mediante aprendizaje por refuerzo conjunto a gran escala sobre cientos de dominios.

La relevancia del modelo radica en su combinación de contexto extremadamente largo, multimodalidad nativa (pipeline `image-text-to-text`) y capacidades agénticas mejoradas en programación, creación 3D, investigación financiera y precisión factual. El repositorio ocupa 1561,4 GB y se distribuye en formato `safetensors` con cuantización de 8 bits mediante `compressed-tensors`, lo que condiciona fuertemente sus requisitos de hardware.

Es importante señalar que el repositorio aparece publicado bajo el espacio de usuario `Merzar` con 0 descargas y 0 likes en el momento de la consulta, mientras que la model card referencia los canales oficiales de Moonshot AI. Esta ficha recoge únicamente los datos disponibles en la información proporcionada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con 93 capas (1 capa densa) y composición de atención 69 KDA + 24 Gated DSA |
| Parametros totales | 2,8T (2,8 billones) |
| Parametros activos | 104B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | 8-bit (`compressed-tensors`); no se detallan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | `kimi-k3.1-pro` (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `safetensors` |
| Dimension oculta de atencion | 7168 |
| Cabezas de atencion | 96 |
| Dimension de indice DSA | 128 |
| Cabezas de indice DSA | 32 |
| Top-K de indice DSA | 2048 |
| Dimension latente MoE | 3584 |
| Dimension oculta MoE por experto | 3072 |
| Numero de expertos | 896 |
| Expertos seleccionados por token | 16 |
| Expertos compartidos | 2 |
| Tamano del vocabulario | 160K |
| Tamano del repositorio | 1561,4 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts con 93 capas, de las cuales solo una es densa. La composición de capas de atención combina 69 capas KDA (mecanismo de atención lineal propio de la familia Kimi) con 24 capas Gated DSA (atención dispersa con compuerta), lo que permite manejar ventanas de contexto de hasta 1 millón de tokens con un coste computacional subcuadrático en las capas KDA. La dimensión oculta de atención es 7168 con 96 cabezas, y el mecanismo DSA utiliza 32 cabezas de índice de dimensión 128 con un Top-K de 2048.

En la parte MoE, el modelo cuenta con 896 expertos, de los que se activan 16 por token, más 2 expertos compartidos. La dimensión latente del bloque MoE es 3584 y cada experto tiene una dimensión oculta de 3072. El vocabulario es de 160K tokens. Según la model card, el post-entrenamiento se realizó desde Kimi K3 mediante aprendizaje por refuerzo conjunto a gran escala sobre cientos de dominios downstream; no se detallan el número de tokens de preentrenamiento, la composición del dataset ni si hubo fases específicas de RLHF o DPO más allá de la mención al RL conjunto.

## Capacidades

- Generación de texto y razonamiento en contexto largo, con ventana de 1 millón de tokens.
- Capacidades multimodales nativas: el pipeline declarado es `image-text-to-text`, por lo que acepta imágenes como entrada junto a texto.
- Programación y tareas de código, con mejoras declaradas en coding respecto a Kimi K3.
- Creación 3D, según la model card.
- Investigación financiera y análisis de documentos extensos.
- Precisión factual mejorada mediante el post-entrenamiento con RL conjunto.
- Capacidades agénticas: el modelo se describe como "agentic model", orientado a flujos multi-paso.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags), lo que facilita su despliegue en infraestructuras de inferencia estándar.
- Soporte conversacional (`conversational` en los tags).
- No se detalla en la información disponible si soporta tool calling o function calling de forma explícita, ni si dispone de modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Análisis de repositorios completos de código: con 1M de tokens de contexto, el modelo puede ingerir bases de código extensas y responder preguntas de arquitectura, refactorización o detección de bugs sin fragmentar el contexto.
- Asistentes de investigación financiera: el modelo declara mejoras específicas en financial research, por lo que resulta adecuado para resumir informes anuales, comparar estados financieros y extraer métricas de documentos largos.
- Pipelines agénticos multi-paso: su orientación agéntica y su ventana de contexto permiten mantener el estado de tareas largas con múltiples herramientas y pasos intermedios.
- Generación y revisión de código en producción: integrable en flujos de revisión de pull requests y generación de tests, aunque requiere infraestructura de inferencia de gran escala.
- Procesamiento de documentos con imágenes: al ser multimodal nativo, puede extraer información de capturas, diagramas y documentos escaneados combinados con texto.
- Creación de contenido 3D asistida: la model card menciona mejoras en 3D creation, aplicable a generación de descripciones, scripts o assets en flujos de diseño.
- Atención al cliente con contexto largo: conversaciones multi-turno con historial extenso y documentos de producto adjuntos, aprovechando la ventana de 1M tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 1561,4 GB en `safetensors` con cuantización de 8 bits, lo que implica requisitos de almacenamiento y VRAM del orden de terabytes para cargar los pesos completos.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU de gama alta estándar (A100 80 GB, H100 80 GB); requiere despliegue multi-GPU o multi-nodo.
- Opciones de despliegue: los tags indican `transformers` y `endpoints_compatible`; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.
- Con 104B parámetros activos por token, el coste de inferencia por token es elevado incluso con MoE, y la ventana de 1M tokens incrementa la presión sobre memoria KV.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi K3.1 Pro | 2,8T | 104B | 1M | `kimi-k3.1-pro` (other) | Hugging Face (`Merzar/Kimi-K3.1-Pro`) |
| Kimi K3 | no disponible | no disponible | no disponible | no disponible | Referenciado como base del post-entrenamiento |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de otros modelos comparables de la clase 3T para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El repositorio está publicado bajo el usuario `Merzar` con 0 descargas y 0 likes, mientras que la model card apunta a los canales oficiales de Moonshot AI; conviene verificar la procedencia y autenticidad de los pesos antes de usarlos en producción.
- La licencia `kimi-k3.1-pro` está etiquetada como `other`; no se detallan en la información disponible las restricciones de uso comercial, por lo que es necesario consultar el archivo LICENSE del repositorio.
- No se especifican los idiomas soportados; el comportamiento multilingüe no está garantizado más allá de lo que indique la documentación oficial.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados en la información disponible.
- El tamaño del repositorio (1561,4 GB) y los 2,8T de parámetros totales hacen inviable el despliegue en infraestructura de consumo; el coste operativo es muy elevado.
- La cuantización de 8 bits puede introducir degradación de calidad frente a los pesos originales; no se documenta la pérdida asociada.
- La ventana de 1M tokens no garantiza recuperación fiable de información en posiciones extremas; no hay evaluaciones publicadas al respecto.
- No se confirma soporte explícito de tool calling ni de modo de razonamiento con etiquetas think en la documentación disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Merzar/Kimi-K3.1-Pro
- Organización oficial en Hugging Face: https://huggingface.co/moonshotai
- Blog técnico: https://www.kimi.ai/blog/kimi-k3-1-pro
- Quickstart de API: https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart
- Chat: https://www.kimi.ai
- Homepage: https://www.moonshot.ai
- X (Twitter): https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
- ModelScope: https://modelscope.cn/organization/moonshotai
- Licencia: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
