# ddalcu/NemoChonk-Nano-95B-A7B-Preview-MLX-Serve-MXFP4-8bit

## Resumen

NemoChonk Nano 95B-A7B-Preview es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Mistral AI, con 95.000 millones de parámetros totales y aproximadamente 7.000 millones activos por token. Esta ficha corresponde a la conversión a MLX realizada por el usuario ddalcu para su servidor nativo mlx-serve en Apple Silicon, no al modelo original. La conversión preserva los 512 expertos enrutados en su formato MXFP4 nativo y cuantiza a 8 bits el resto de componentes (proyecciones densas, embeddings, cabeza LM, torre de visión Pixtral y lineales del cabezal MTP).

El modelo resuelve tareas de generación de texto, razonamiento, código, matemáticas y visión-lenguaje (pipeline image-text-to-text), e incorpora un cabezal MTP (Multi-Token Prediction) de profundidad 3 que habilita decodificación especulativa nativa. Su relevancia radica en que permite ejecutar un MoE de 95B en equipos Apple Silicon con 96 GB o más de memoria unificada, manteniendo una divergencia KL de 0,0052 respecto a la versión oficial y una tasa de coincidencia top-1 del 97,75 %.

El repositorio ocupa 56,9 GB en disco y se distribuye en formato safetensors para la librería MLX, bajo la licencia Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer con torre de visión Pixtral y cabezal MTP de profundidad 3 |
| Parametros totales | 95B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | A7B según el nombre del modelo (aproximadamente 7B activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativo para los 512 expertos enrutados; 8-bit affine con grupo 64 para el resto; bf16/f32 para router, indexador, normas y convoluciones |
| Idiomas soportados | no disponible (la evaluación de calidad incluye una categoría multilingüe) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (librería MLX) |
| Tamano del repositorio | 56,9 GB |
| Pipeline | image-text-to-text |
| Libreria | mlx |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 512 expertos enrutados, top-10 por token, presentes en todas las capas MoE y en la capa MTP. El modelo original incluye componentes adicionales como proyecciones GDP y DSA, FFNs densas, expertos compartidos, proyecciones latentes up/down, embeddings, cabeza LM y lineales MTP. La conversión a MLX mantiene los expertos en sus bytes MXFP4 originales (49,6 GB) y cuantiza a 8-bit affine con grupo 64 el resto de componentes bf16 (5,2 GB), la torre de visión Pixtral y su adaptador (1,8 GB), y deja en bf16/f32 el router, el indexador lightning, las normas, convoluciones, factores de decaimiento y factores wide-residual (0,1 GB).

La model card no proporciona datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es el cabezal MTP de profundidad 3 nativo, que permite decodificación especulativa, junto con la torre de visión Pixtral integrada. La cuantización se validó con una divergencia KL de 0,0052 y una coincidencia top-1 del 97,75 % frente a la versión oficial, medida sobre 14.319 posiciones de token en 8 categorías.

## Capacidades

- Generación de texto, razonamiento, matemáticas, código y redacción creativa.
- Comprensión de imágenes mediante la torre de visión Pixtral (pipeline image-text-to-text).
- Soporte de tool calling y function calling.
- Modo de razonamiento con etiquetas think.
- Decodificación especulativa mediante el cabezal MTP de profundidad 3 nativo.
- Capacidades multilingües (la evaluación de calidad incluye una categoría multilingüe con KLD de 0,0023).
- Compatibilidad con clientes OpenAI y Anthropic a través de la API HTTP de mlx-serve en el puerto 11234.
- Integración con agentes y MCP tool calling a través de MLX Core.

## Casos de uso

- Asistente de programación local: el modelo puede integrarse con clientes como Claude Code, Continue o Cursor apuntando a la API compatible en localhost:11234, aprovechando su soporte de tool calling y su calidad en código (KLD de 0,0047 en la categoría code).
- Análisis de documentos con imágenes: gracias a la torre de visión Pixtral, puede procesar capturas, diagramas o documentos escaneados junto con texto en un mismo prompt.
- Razonamiento multi-paso con modo think: adecuado para tareas que requieren cadena de pensamiento explícita, con una coincidencia top-1 del 96,40 % en la categoría reasoning.
- Atención al cliente automatizada en local: puede gestionar conversaciones multi-turno sin salida a la nube, lo que resulta relevante para entornos con requisitos de privacidad.
- Generación de código en pipelines de CI/CD: su soporte de function calling permite integrarlo como componente de revisión o generación de parches en flujos automatizados.
- Investigación en cuantización y decodificación especulativa: el paquete sirve como referencia reproducible para evaluar MXFP4 más 8-bit y el cabezal MTP en Apple Silicon.
- Despliegue de agentes con MCP: MLX Core incluye modo agente y llamadas a herramientas MCP, lo que permite construir flujos agénticos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente reporta métricas de fidelidad de la cuantización frente a la versión oficial:

| Categoria | KLD | Coincidencia top-1 |
|---|---:|---:|
| Todas | 0,0052 | 97,75 % |
| Texto generado | 0,0023 | 98,21 % |
| Matemáticas | 0,0016 | 99,10 % |
| Multilingüe | 0,0023 | 97,86 % |
| Wikitext | 0,0028 | 97,91 % |
| Diseño | 0,0042 | 98,32 % |
| Código | 0,0047 | 97,89 % |
| Razonamiento | 0,0062 | 96,40 % |
| Relato | 0,0064 | 96,92 % |
| STEM | 0,0133 | 97,65 % |

Estas métricas se midieron sobre 14.319 posiciones de token en 8 categorías, con 16 prompts y las respuestas greedy del release puntuadas en modo teacher-forced en mlx-serve. La ejecución del release dos veces da 0,0000 como referencia.

## Requisitos de hardware

- Memoria recomendada: Mac con 96 GB de memoria unificada o más, según la model card.
- Tamano en disco: 56,9 GB.
- VRAM equivalente: no disponible de forma explícita; el paquete está pensado para memoria unificada de Apple Silicon, no para GPU NVIDIA.
- GPU compatibles: Apple Silicon exclusivamente (librería MLX); no se mencionan GPU NVIDIA, A100, H100 ni RTX 4090.
- Opciones de despliegue: mlx-serve (servidor nativo en Zig para Apple Silicon), MLX-Serve.app y MLX Core (app de barra de menús para macOS). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Compatibilidad de API: OpenAI-compatible y Anthropic-compatible en el mismo puerto (11234).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk Nano 95B-A7B-Preview (MLX MXFP4+8bit, este repo) | 95B totales, ~7B activos | no disponible | Mistral 5 Ecosystem Open-Weight | MLX / Apple Silicon |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original) | 95B totales, ~7B activos | no disponible | Mistral 5 Ecosystem Open-Weight | Hugging Face, formato original |
| Otros MoE de Mistral (p. ej. Mixtral) | no disponible en esta búsqueda | no disponible | no disponible | no disponible |

La información disponible no permite comparar con alternativas concretas de benchmarks ni de contexto, ya que la model card no incluye esos datos.

## Limitaciones y advertencias

- La cuantización introduce una divergencia KL de 0,0052 respecto al release; la categoría STEM es la más afectada (KLD de 0,0133), por lo que tareas técnicas muy sensibles pueden requerir validación adicional.
- El modelo está orientado a Apple Silicon y a la librería MLX; no es directamente ejecutable en GPU NVIDIA ni en ecosistemas como vLLM o llama.cpp.
- Requiere 96 GB o más de memoria unificada, lo que excluye la mayoría de equipos consumer.
- La licencia Mistral 5 Ecosystem Open-Weight License impone restricciones específicas de uso comercial que deben revisarse en el archivo LICENSE.md antes de desplegar en producción.
- No se dispone de información sobre sesgos, tasa de alucinación ni longitud de contexto, por lo que deben evaluarse empíricamente antes de usar en producción.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir del nombre del modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una conversión reciente sin validación comunitaria extendida.
- El modelo base es una versión Preview, lo que implica que puede cambiar o ser reemplazada por una versión estable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ddalcu/NemoChonk-Nano-95B-A7B-Preview-MLX-Serve-MXFP4-8bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Sitio de mlx-serve: https://mlxserve.com
- Repositorio GitHub de mlx-serve: https://github.com/ddalcu/mlx-serve
- Descarga de MLX-Serve.app: https://github.com/ddalcu/mlx-serve/releases/latest/download/MLX-Serve.dmg
- Discord de mlx-serve: https://discord.gg/NJQrf3TaP
- X del autor: https://x.com/ddalcu
- MLX Chat en App Store: https://apps.apple.com/us/app/mlx-chat-local-ai/id6787603518
