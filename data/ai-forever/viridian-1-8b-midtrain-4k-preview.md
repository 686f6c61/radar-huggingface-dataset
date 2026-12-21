# ai-forever/Viridian-1-8B-Midtrain-4K-Preview

## Resumen

Viridian-1-8B-Midtrain-4K-Preview es un checkpoint de modelo de lenguaje de tipo decoder-only híbrido desarrollado por ai-forever (Sberbank), con 8.313.537.098 parámetros en el modelo principal y una cabeza de predicción multi-token (MTP) de 250 millones de parámetros pensada para decodificación especulativa. Se trata de la etapa "Midtrain Stage 1" de una familia de checkpoints publicados en abierto bajo licencia Apache 2.0, con una ventana de contexto configurada de 4.096 tokens.

El modelo destaca por una arquitectura híbrida poco habitual: ocho grupos intercalados con 24 capas KDA y ocho capas MLA conectadas mediante Attention Residuals, sin codificación posicional explícita (NoPE). Las capas KDA soportan de forma nativa ventanas de 256K tokens, extensibles a 1M, aunque este checkpoint concreto está configurado a 4K. Fue entrenado con 5,26 billones de tokens en preentrenamiento y 151.030 millones en esta etapa de midtraining, con foco en matemáticas y tareas agénticas, e incorpora ruso durante el midtraining.

Su relevancia actual radica en que demuestra que un modelo denso de 8B con arquitectura híbrida puede competir con modelos de mayor tamaño y presupuesto de entrenamiento, y en que el autor publica recetas completas de entrenamiento, mezclas de datasets abiertas y código de evaluación. Es una release de tipo preview: el autor anuncia una versión completa con mayor presupuesto de preentrenamiento, alineamiento por RL agéntico y cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only híbrida: 8 grupos intercalados, 24 capas KDA + 8 capas MLA, Attention Residuals, NoPE (sin codificación posicional explícita), cabeza MTP de 250M para decodificación especulativa |
| Parametros totales | 8.313.537.098 (modelo principal) + 250M (cabeza MTP) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens en este checkpoint (la arquitectura KDA soporta nativamente 256K, extensible a 1M) |
| Tipos de cuantizacion | No disponible (el autor anuncia cuantizaciones para la release completa) |
| Idiomas soportados | Inglés (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 33,3 GB) |

## Arquitectura y entrenamiento

La arquitectura es una transformer híbrida decoder-only que combina dos tipos de capas de atención: KDA (atención lineal, presumiblemente de tipo kernelized/linear attention) y MLA (multi-head latent attention, el mecanismo popularizado por DeepSeek). Las capas se organizan en ocho grupos intercalados con 24 capas KDA y ocho capas MLA, unidas mediante Attention Residuals, una variante de conexiones residuales que, según el autor, mejora la estabilidad del entrenamiento y reduce la pérdida de entropía cruzada a igual presupuesto de tokens. El modelo omite por completo la codificación posicional explícita (NoPE). Se añade una cabeza de predicción multi-token (MTP) de 250M parámetros para decodificación especulativa, y el autor aplica model souping con pesos EMA tras cada etapa de entrenamiento para mejorar la estabilidad de los checkpoints.

El entrenamiento se divide en tres fases: preentrenamiento con 5,26 billones de tokens, midtraining con 400.000 millones de tokens repartidos en tres etapas (4K, 64K y 256K de contexto) y SFT con 21.600 millones de tokens. Este checkpoint concreto corresponde a la primera etapa de midtraining (151.030 millones de tokens, contexto 4K). El foco del entrenamiento son matemáticas y tareas agénticas, y los datasets en ruso se introducen durante el midtraining. El autor afirma que todos los datos de entrenamiento son públicos y están bajo licencias permisivas. En la variante Flash se sustituye MLA por Qwen Sparse Attention (QSA) junto con sliding-window attention y attention sinks explícitos, logrando una aceleración de más de 4x en cargas de contexto largo. La combinación de KDA y Attention Residuals permite, según el autor, un 100 % de recall en tareas NIAH de RULER con contexto de 256K.

## Capacidades

- Generación de texto autoregresiva en inglés y ruso; es un modelo base (midtraining), no un modelo alineado por instrucciones.
- Razonamiento matemático reforzado: el entrenamiento se centra explícitamente en matemáticas.
- Tareas agénticas: el autor indica foco en tareas de tipo agente durante el entrenamiento.
- Decodificación especulativa mediante cabeza MTP de 250M parámetros, integrada en la arquitectura.
- Procesamiento de contexto largo a nivel arquitectónico: las capas KDA soportan 256K nativamente y hasta 1M, aunque este checkpoint está limitado a 4K.
- Integración con vLLM mediante plugin incluido (requiere vLLM 0.34.0 y Python 3.11.18).
- Soporte multilingüe limitado a inglés y ruso.
- Tool calling / function calling: no disponible en este checkpoint base (el alineamiento por RL agéntico se anuncia para la release completa).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Generación de texto y completado de documentos en inglés y ruso: al ser un modelo base con 4K de contexto, encaja en tareas de continuación de texto, redacción asistida y resumen de documentos cortos, donde la ventana de 4.096 tokens es suficiente.
- Investigación en arquitecturas híbridas: el modelo es un banco de pruebas abierto con recetas completas, mezclas de datasets y código de evaluación para estudiar atención lineal (KDA), MLA, Attention Residuals y NoPE en un modelo denso de 8B.
- Evaluación de decodificación especulativa: la cabeza MTP de 250M permite medir ganancias de latencia en inferencia con speculative decoding frente a modelos densos equivalentes.
- Fine-tuning sobre dominio matemático: dado el foco del entrenamiento en matemáticas, es un punto de partida razonable para ajuste supervisado en tareas de razonamiento numérico y resolución de problemas.
- Desarrollo de asistentes en ruso: la inclusión de datasets rusos durante el midtraining lo hace útil como base para modelos ajustados orientados al mercado rusohablante.
- Prototipado de pipelines agénticos: aunque este checkpoint no está alineado, el foco agéntico del entrenamiento y la integración con vLLM permiten construir prototipos de agentes multi-paso antes de disponer de la versión con RL agéntico.
- Benchmarking de contextos largos: para reproducir las evaluaciones NIAH/RULER del autor es necesario usar los checkpoints de midtraining de 64K o 256K, no este de 4K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor afirma en la model card que el modelo alcanza un nuevo estado del arte entre LLMs híbridos densos de 8B y que compite con modelos de mayor tamaño, pero no se incluyen tablas numéricas de MMLU, HumanEval, GSM8K u otros benchmarks en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16-17 GB solo para pesos (8,3B parámetros × 2 bytes), más overhead de KV cache y activaciones; en la práctica se recomienda una GPU de 24 GB o más.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16 con secuencias moderadas.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) o RTX 3090 (24 GB) con bfloat16 y contexto 4K; en GPUs de 16 GB requeriría cuantización, no disponible en esta release.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (backend KDA de referencia en PyTorch, lento en prefills largos) y vLLM 0.34.0 con el plugin incluido para serving nativo en GPU. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que el backend KDA de referencia en PyTorch prioriza corrección sobre velocidad y recomienda vLLM para serving en GPU; en la variante Flash se reporta una aceleración de más de 4x en cargas de contexto largo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Viridian-1-8B-Midtrain-4K-Preview | 8,3B + 250M MTP | 4K (arquitectura hasta 256K/1M) | Híbrida KDA + MLA, NoPE | Apache 2.0 | Hugging Face |
| Qwen3-8B | 8,2B | 32K-128K | Transformer densa | Apache 2.0 | Hugging Face |
| Llama 3.1 8B | 8,0B | 128K | Transformer densa | Llama 3.1 Community | Hugging Face |
| DeepSeek-V3 (MLA) | 671B (37B activos) | 128K | MoE con MLA | MIT (código) / licencia propia | Hugging Face |

La comparativa se limita a parámetros, contexto, arquitectura, licencia y disponibilidad; no hay datos de rendimiento publicados en la información disponible para comparar numéricamente. Frente a Qwen3-8B y Llama 3.1 8B, Viridian ofrece una arquitectura híbrida con atención lineal y decodificación especulativa integrada, pero este checkpoint concreto tiene un contexto mucho menor (4K frente a 32K-128K) y es un modelo base sin alineamiento por instrucciones.

## Limitaciones y advertencias

- Es un checkpoint base de midtraining, no un modelo de chat: no está alineado por instrucciones ni por RLHF/DPO, por lo que puede producir continuaciones incoherentes o no seguir instrucciones.
- Contexto efectivo limitado a 4.096 tokens en este checkpoint; las capacidades de 256K/1M requieren los checkpoints de midtraining de 64K o 256K.
- Solo inglés y ruso: no hay soporte declarado para castellano ni otros idiomas.
- Riesgo de alucinación estándar en modelos base de 8B, sin mitigaciones de alineamiento en esta release.
- Sesgos desconocidos: no se documentan análisis de sesgo en la información disponible; los datasets rusos introducidos en midtraining pueden sesgar la distribución lingüística.
- Licencia Apache 2.0: permite uso comercial, pero el código personalizado (`custom_code`) debe auditarse antes de desplegar en producción, ya que requiere `trust_remote_code=True`.
- El backend KDA de referencia en PyTorch es lento en prefills largos; para producción se recomienda vLLM 0.34.0 con el plugin incluido, que exige Python 3.11.18.
- Release preview: el autor anuncia cambios en la versión completa (mayor presupuesto de preentrenamiento, RL agéntico y cuantizaciones), por lo que la API y los pesos pueden cambiar.
- No hay cuantizaciones publicadas para este checkpoint, lo que limita el despliegue en GPUs de menos de 24 GB.

## Enlaces

- Hugging Face: https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-4K-Preview
- Checkpoint de preentrenamiento: https://huggingface.co/ai-forever/Viridian-1-8B-Pretrain-Preview
- Midtrain Stage 2 (64K): https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-64K-Preview
- Midtrain Stage 3 (256K): https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-256K-Preview
- Midtrain Stage 3 Flash: https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-256K-Flash-Preview
- SFT: https://huggingface.co/ai-forever/Viridian-1-8B-Preview-SFT
- SFT Flash: https://huggingface.co/ai-forever/Viridian-1-8B-Preview-SFT-Flash
- Artículo en Habr (ruso): https://habr.com/ru/companies/sberbank/articles/1112484/
