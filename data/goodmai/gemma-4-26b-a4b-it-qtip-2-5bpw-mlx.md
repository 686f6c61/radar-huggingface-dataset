# goodmai/gemma-4-26B-A4B-it-QTIP-2.5bpw-MLX

## Resumen

Este repositorio contiene una cuantización experimental de Gemma 4 26B-A4B-it, el modelo instructivo de Google de arquitectura MoE (26.000 millones de parámetros totales, 4.000 millones activos por token). La cuantización ha sido realizada por el usuario goodmai con la herramienta Basalt mediante el método QTIP 2.5 bits por peso (trellis + Kronecker RHT + BlockLDLQ), pensada específicamente para Apple Silicon y el framework MLX. El resultado ocupa 14,94 GB de pesos, lo que permite ejecutar un modelo MoE de 26B en un Mac con 24 GB de memoria unificada.

El interés de esta ficha no está en Gemma 4 en sí (el modelo base es público y ampliamente documentado), sino en el formato comprimido: QTIP a 2,5 bpw sobre las 205 proyecciones densas, dejando los expertos enrutados en 4 bits. El autor reporta una perplejidad de 348,23 en WikiText-2 (contexto 16k) y un 98,0 % de acierto en una prueba propia de "System One Accuracy" con N=300.

Se trata de un artefacto de baja difusión (60 descargas, 0 likes, creado en noviembre de 2026) y marcado como experimental. La licencia heredada es la licencia Gemma de Google, por lo que el uso comercial está sujeto a sus términos.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (heredada de Gemma 4 26B-A4B-it); detalle interno no disponible |
| Parámetros totales | 26B (según el identificador del modelo base) |
| Parámetros activos | 4B (según el identificador del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | QTIP 2,5 bits/peso con trellis (L=16, V=2, HYB Q=9) + Kronecker RHT + BlockLDLQ en 205 proyecciones densas; expertos enrutados en 4 bits |
| Idiomas soportados | No disponible |
| Licencia | Gemma (términos de uso de Google) |
| Formato de pesos | Safetensors (formato MLX, librería `mlx`) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint `google/gemma-4-26B-A4B-it`, un modelo MoE con 26B parámetros totales y 4B activos. La arquitectura interna de Gemma 4, los datos de entrenamiento (número de tokens, composición del corpus, si hubo RLHF/DPO) y cualquier innovación de la familia original (atención lineal, decodificación especulativa, etc.) no se describen en la información proporcionada y corresponden a la documentación del modelo base de Google, no a este repositorio.

La contribución técnica de este repositorio es la cuantización: 205 proyecciones densas comprimidas a 2,5 bpw con QTIP (Quantization with Trellis and Incoherent Processing), que combina un retículo trellis con transformada de Hadamard aleatoria de Kronecker (RHT) para reducir la correlación entre pesos, más retroalimentación de Hessian mediante BlockLDLQ en el proceso de optimización de cuantización. Los expertos enrutados del MoE se mantienen en 4 bits, presumiblemente porque su contribución a la calidad es más sensible. El autor reporta una divergencia KL de 0,399 en el paso 0 frente a 27.082,19 de una cuantización RTN de 2 bits, lo que indica que el método preserva mucho mejor la distribución de salida que la cuantización de 2 bits ingenua. Según el README, el checkpoint se reproduce con el comando `basalt models convert mlx-community/gemma-4-26B-A4B-it-qat-4bit --experimental-qtip 2.5 --out ./out`, es decir, se parte de una versión QAT de 4 bits de la comunidad MLX.

## Capacidades

- Generación de texto conversacional (pipeline declarado: `text-generation`, con etiqueta `conversational`).
- Hereda las capacidades del modelo base Gemma 4 26B-A4B-it: razonamiento, código, matemáticas y multilingüismo; el detalle concreto no está documentado en este repositorio.
- Soporte de agentes y herramientas a través del servidor local Basalt, que expone API compatible con OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP (`basalt serve --mcp`).
- Formato optimizado para ejecución en Apple Silicon mediante MLX.
- No se documentan capacidades de visión, audio ni modo de pensamiento ("thinking") específicas de este checkpoint.

## Casos de uso

- Asistente conversacional local en Mac con 24 GB: el modelo cabe en memoria unificada (14,94 GB de pesos) y puede servir chats multi-turno mediante `basalt serve --model ... --rest`, sin dependencias de Python y con API compatible con OpenAI.
- Agente de código offline: al exponer API Anthropic y MCP, se integra en herramientas de agente que necesiten un modelo local en un MacBook Pro M4 Pro, útil cuando no se quiere enviar código a la nube.
- Pruebas de cuantización extrema: el checkpoint sirve como caso de estudio para investigadores que evalúan el compromiso calidad/tamaño de QTIP a 2,5 bpw frente a QAT 4 bits o RTN 2 bits, con métricas reproducibles (PPL WikiText-2, KL en paso 0, exactitud en N=300).
- Desarrollo de aplicaciones Apple Silicon: integra directamente con MLX y Swift 6.4, por lo que es adecuado para prototipos de apps macOS nativas que necesiten un LLM MoE local sin servidor externo.
- Inferencia en portátil sin GPU dedicada: al ser un MoE con solo 4B activos, la velocidad de inferencia en un M4 Pro es más alta que la de un modelo denso de 26B, lo que lo hace viable para generación interactiva en movilidad.
- Servidor MCP de propósito general para equipos de desarrollo: `basalt serve --mcp` permite conectar el modelo a clientes MCP que orquesten tareas de análisis, resumen o extracción sobre documentos locales.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| WikiText-2 16k PPL (`4×4096`) | 348,23 |
| KL de divergencia en paso 0 vs RTN 2-bit (27.082,19) | 0,399 |
| "System One Accuracy" (N=300) | 294/300 (98,0 %) |
| Huella de pesos | 14,94 GB |
| Hardware de medición | Apple M4 Pro 24 GB |

No se reportan benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 16-18 GB para cargar los 14,94 GB de pesos más el estado KV y el overhead de MLX; el autor lo valida en un M4 Pro de 24 GB.
- GPU recomendadas: Apple Silicon con al menos 24 GB de memoria unificada (M4 Pro, M4 Max, M3 Max, M2 Ultra); no está pensado para GPU NVIDIA, ya que el formato es MLX.
- En GPU de consumidor NVIDIA: no aplicable directamente, porque los pesos están en formato MLX y no en GGUF cuantizado. Convertirlos a otros formatos requeriría trabajo adicional no documentado.
- Opciones de despliegue: Basalt (v0.11.0 o posterior; el README cita v0.23.0 en el índice de agentes) y MLX (`mlx` como `library_name`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan nativamente el formato QTIP.
- Latencia y throughput estimados: no disponibles. El tamaño del repo en Hugging Face es de 15,0 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/gemma-4-26B-A4B-it-QTIP-2.5bpw-MLX | 26B totales / 4B activos | QTIP 2,5 bpw (densas), 4 bits (expertos); 14,94 GB | No disponible | Gemma | HF, MLX |
| mlx-community/gemma-4-26B-A4B-it-qat-4bit | 26B / 4B | QAT 4 bits | No disponible | Gemma | HF, MLX (citado como base de conversión) |
| google/gemma-4-26B-A4B-it | 26B / 4B | BF16 original | No disponible en esta ficha | Gemma | HF |

La comparación cuantitativa frente a QAT 4 bits o BF16 no se aporta en la información disponible; solo se indica que QTIP 2,5 bpw reduce la huella a 14,94 GB y mantiene la KL de paso 0 en 0,399.

## Limitaciones y advertencias

- Cuantización experimental: el propio README la etiqueta como "Experimental" y QTIP 2,5 bpw es una técnica agresiva; la PPL de 348,23 en WikiText-2 indica degradación notable frente a modelos de mayor precisión, aunque no se dan cifras de referencia para cuantificar cuánto.
- Solo Apple Silicon: no se puede ejecutar en GPU NVIDIA u otras plataformas sin conversión adicional, lo que limita su portabilidad a servidores tradicionales.
- Licencia Gemma: el uso comercial está sujeto a los términos de uso de la licencia Gemma de Google; hay que revisar las restricciones antes de desplegarlo en producción.
- Idiomas soportados, longitud de contexto, sesgos y modo de pensamiento no están documentados en la ficha; deben consultarse en la documentación de Gemma 4.
- Riesgo de alucinación no medido en este repositorio; no hay benchmarks estándar publicados (MMLU, HumanEval, etc.) que permitan comparar con el modelo base.
- Adopción mínima (60 descargas, 0 likes): no hay evidencia comunitaria de robustez en producción.
- Repo de 15,0 GB: requiere espacio en disco y RAM significativos; en máquinas con menos de 16 GB de memoria unificada no cargará.

## Enlaces

- [Hugging Face: goodmai/gemma-4-26B-A4B-it-QTIP-2.5bpw-MLX](https://huggingface.co/goodmai/gemma-4-26B-A4B-it-QTIP-2.5bpw-MLX)
- [Modelo base: google/gemma-4-26B-A4B-it](https://huggingface.co/google/gemma-4-26B-A4B-it)
- [Basalt v0.11.0 (GitHub)](https://github.com/goodmai/basalt/releases/tag/v0.11.0)
- [Basalt v0.23.0 (GitHub)](https://github.com/goodmai/basalt/releases/tag/v0.23.0)
- [Sitio web de Basalt](https://bas-alt.vercel.app)
- [Índice de agentes de Basalt (llms.txt)](https://bas-alt.vercel.app/llms.txt)
- [Lanzador de un clic para Basalt en Apple Silicon](https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2Fgemma-4-26B-A4B-it-QTIP-2.5bpw-MLX&role=chat)
- [Repositorio Basalt en ModelScope](https://www.modelscope.ai/models/goodmai/Basalt)
