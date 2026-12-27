# goodmai/Qwen3-0.6B-4bit

## Resumen

Qwen3-0.6B-4bit de goodmai es una conversión a formato MLX y cuantización de 4 bits del modelo Qwen/Qwen3-0.6B, realizada con mlx-lm 0.24.0 y publicada como réplica del repositorio comunitario mlx-community/Qwen3-0.6B-4bit. Está pensada para ejecutar inferencia de texto y conversación localmente en hardware Apple Silicon (macOS), sin dependencia de Python en el caso de la aplicación Basalt.

El modelo hereda la serie Qwen3 de Alibaba, con 0,6 mil millones de parámetros nominales y licencia Apache 2.0. Su relevancia estriba en que permite desplegar un modelo conversacional en un portátil o Mac de gama media con muy poco peso en disco (el repositorio ocupa 0,3 GB) y con compatibilidad con APIs locales compatibles con OpenAI, Anthropic y MCP a través de Basalt.

La ficha se basa exclusivamente en la información pública del repositorio; no se han publicado benchmarks, datos de idiomas ni detalles adicionales de entrenamiento para esta conversión concreta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (heredada de Qwen/Qwen3-0.6B, serie Qwen3) |
| Parametros totales | No disponible de forma verificada (el recuento de parámetros es sin verificar; el modelo base es Qwen3-0.6B) |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (formato MLX) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), biblioteca mlx-lm |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura, composición del dataset ni proceso de entrenamiento (RLHF, DPO u otras técnicas) en la información disponiblesobre esta conversión. El modelo base Qwen/Qwen3-0.6B pertenece a la familia Qwen3 de Alibaba, pero su model card original no se ha incluido en la información proporcionada.

La contribución específica de este repositorio es la conversión a MLX con cuantización de 4 bits, realizada con mlx-lm 0.24.0, y su empaquetado para su uso mediante Basalt (aplicación macOS en Swift 6.4 sin Python) que expone APIs locales compatibles con OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP (`basalt serve --mcp`).

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Soporte de chat estructurado mediante `chat_template` del tokenizador (aplicable a mensajes con roles).
- Ejecución local en Apple Silicon mediante MLX, sin necesidad de GPU dedicada.
- Integración con Basalt, que expone endpoints compatibles con OpenAI, Anthropic y MCP.
- Capacidades de razonamiento, código, matemáticas, tool calling o visión: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles (los idiomas no están listados en el repositorio).

## Casos de uso

- **Asistente de chat local en Mac**: ejecutar el modelo con `mlx_lm` o Basalt para conversaciones interactivas sin conexión a la nube, aprovechando el tamaño reducido (0,3 GB) y el soporte nativo de Apple Silicon.
- **Servidor local compatible con OpenAI**: usar `basalt serve --model goodmai/Qwen3-0.6B-4bit --rest` para exponer `/v1/*` y consumir el modelo desde aplicaciones existentes que ya hablan la API de OpenAI sin modificar el código cliente.
- **Integración con MCP**: desplegar `basalt serve --mcp` para conectar el modelo a herramientas externas mediante el protocolo MCP en un entorno de escritorio.
- **Desarrollo y pruebas de aplicaciones de IA en local**: iterar sobre prompts, plantillas de chat y flujos de agentes sin coste de API ni latencia de red, en un modelo pequeño y cuantizado.
- **Generación de texto de baja latencia en dispositivos con recursos limitados**: modelos de 4 bits y 0,3 GB de peso permiten tiempo de arranque y consumo de memoria bajos en portátiles Apple Silicon.
- **Prototipado de agentes conversacionales**: la combinación de chat_template, soporte API OpenAI/Anthropic y MCP permite prototipar pipelines multi-turno y de llamada a herramientas antes de migrar a modelos mayores.
- **Evaluación comparativa de cuantizaciones**: servir como referencia para comparar calidad de la versión 4-bit MLX frente a la versión original FP16 del Qwen3-0.6B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM/ memoria**: no se especifica un requisito de VRAM en la información disponible. El repositorio ocupa 0,3 GB en disco para la cuantización de 4 bits; la memoria en ejecución dependerá del backend (MLX / Basalt) y no se ha publicado.
- **GPU recomendadas**: hardware Apple Silicon (tag `apple-silicon`). No se indican modelos concretos de chip.
- **GPU de consumo**: no hay información publicada sobre compatibilidad con tarjetas NVIDIA, AMD u otras; el repositorio se orienta a Apple Silicon mediante MLX.
- **Opciones de despliegue**:
  - `mlx-lm` (Python): `pip install mlx-lm` y carga con `mlx_lm.load`.
  - Basalt v0.11.0 / v0.23.0 (macOS, Swift 6.4, sin Python): `basalt serve --model goodmai/Qwen3-0.6B-4bit --rest` y `basalt serve --mcp`.
  - Lanzador de un clic: Basalt Launch Buttons de la model card.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/Qwen3-0.6B-4bit | No disponible (base 0.6B) | No disponible | 4-bit, MLX | apache-2.0 | Hugging Face, Apple Silicon / Basalt |
| mlx-community/Qwen3-0.6B-4bit | No disponible (base 0.6B) | No disponible | 4-bit, MLX | apache-2.0 | Hugging Face, Apple Silicon / mlx-lm |
| Qwen/Qwen3-0.6B (base) | 0.6B (nominal, no verificado en esta ficha) | No disponible | Original (precisión completa) | apache-2.0 | Hugging Face |

La diferencia principal entre el repositorio de goodmai y el de mlx-community es el empaquetado y la integración con Basalt (aplicación macOS y APIs locales), además de la posibilidad de servir el modelo mediante la CLI de Basalt. La comparación con modelos de otros ecosistemas (llama.cpp, GGUF, vLLM) no es posible con los datos disponibles.

## Limitaciones y advertencias

- No hay benchmarks publicados para esta conversión: el rendimiento real de la cuantización 4-bit frente al modelo base Qwen/Qwen3-0.6B no está documentado.
- El contador de descargas (81) y likes (1) es bajo; el modelo es un empaquetado comunitario, no una publicación oficial de Qwen.
- La información verifica explícitamente que el recuento de parámetros no está verificado; no deben inferirse tamaños de peso ni requisitos de VRAM a partir de él.
- No se listan idiomas soportados, por lo que la cobertura multilingüe es desconocida.
- La cuantización de 4 bits puede introducir degradación en tareas de razonamiento, matemáticas o generación de código; no se han publicado evaluaciones que lo cuantifiquen.
- La integración con Basalt es específica de macOS y Apple Silicon; no se ha probado ni documentado compatibilidad con otros sistemas operativos o GPUs.
- La licencia Apache 2.0 permite uso comercial, pero la model card advierte de que cada repositorio de modelo lleva su propia licencia de pesos; conviene verificar la licencia del modelo base Qwen/Qwen3-0.6B antes de uso en producción.
- Riesgo de alucinación: no se documenta nada específico; al ser un modelo pequeño de 0.6B es previsible que el riesgo sea mayor, si bien esto no está cuantificado en la información disponible.

## Enlaces

- Repositorio del modelo: https://huggingface.co/goodmai/Qwen3-0.6B-4bit
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-0.6B/blob/main/LICENSE
- Upstream MLX: https://huggingface.co/mlx-community/Qwen3-0.6B-4bit
- Basalt (GitHub, v0.11.0): https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Basalt (GitHub, v0.23.0): https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Basalt website: https://bas-alt.vercel.app
- Basalt launcher (1 clic): https://goodmai-run-with-basalt.static.hf.space/
- Basalt Agent Index (llms.txt): https://bas-alt.vercel.app/llms.txt
- ModelScope Index: https://www.modelscope.ai/models/goodmai/Basalt
