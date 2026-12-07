# Liquor-06/Ember-2B-base

## Resumen

Ember-2B-base es un modelo de lenguaje en inglés de aproximadamente 2.000 millones de parámetros entrenado desde cero por Liquor-06 (Zihao Wu), con un enfoque explícito en razonamiento matemático y de código. Emplea una arquitectura MoE poco convencional que combina 18 capas de Kimi Delta Attention (KDA) con 6 capas de atención completa (GQA, NoPE, QK-norm), 32 expertos de 512 dimensiones con top-4 más un experto compartido, y mecanismos propios como la memoria de n-gramas hasheada Engram y las residuales Block AttnRes. De los 1,97B de parámetros totales, solo 0,39B se activan por token, y 0,50B residen en las tablas Engram.

El modelo se preentrenó con 25.000 millones de tokens a 4K de contexto en una única RTX 4090, y después se sometió a un preentrenamiento continuado que extendió la ventana hasta 128K. Es un modelo base, sin ajuste por instrucciones ni alineamiento (sin RLHF/DPO), por lo que su uso directo en producción requiere etapas posteriores de fine-tuning o prompting estructurado.

Su relevancia actual es doble: por un lado, demuestra que es viable entrenar una arquitectura híbrida con atención lineal y MoE en hardware de consumo; por otro, su arquitectura personalizada implica que no se carga con `transformers`, sino con el código del repositorio del autor, lo que limita su adopción inmediata pero lo convierte en un caso de estudio interesante para investigación en eficiencia y contextos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 18 capas Kimi Delta Attention (KDA) + 6 capas de atención completa (GQA, NoPE, QK-norm), con Engram hashed n-gram memory y Block AttnRes residuals |
| Parametros totales | 1.965.192.934 (~1,97B) |
| Parametros activos | 0,39B por token (MoE top-4 de 32 expertos + 1 compartido) |
| Longitud de contexto | 128K (entrenado); passkey validado también a 256K |
| Tipos de cuantizacion | no disponible (solo se publican pesos fp32) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 24 capas con dimensión oculta d=1024 y vocabulario de 65.536 tokens. El mezclador de tokens combina 18 capas de Kimi Delta Attention (un mecanismo de atención lineal con estado recurrente) y 6 capas de atención completa con GQA, sin codificación posicional (NoPE) y con QK-norm. La capa MoE usa 32 expertos de dimensión 512 con enrutamiento top-4 más un experto compartido, lo que reduce el coste computacional por token a 0,39B de parámetros activos. Además, incorpora una memoria de n-gramas hasheada llamada Engram en las capas 1 y 11 (0,50B de parámetros en tablas) y residuales Block AttnRes.

El entrenamiento consta de dos fases: un preentrenamiento de 25.000 millones de tokens con contexto de 4K ejecutado en una sola RTX 4090, seguido de un preentrenamiento continuado que extendió el contexto hasta 128K. No se menciona en la información disponible el uso de RLHF, DPO ni ningún tipo de alineamiento; se trata de un checkpoint base (paso 2862 de la etapa de 128K). La innovación técnica principal es la combinación de atención lineal KDA con atención completa en un MoE de pequeño tamaño, junto con el mecanismo Engram para memorización de n-gramas, todo ello entrenado en hardware de consumo.

## Capacidades

- Generación de texto en inglés como modelo base, sin instrucciones.
- Razonamiento matemático y de código, objetivo explícito del entrenamiento.
- Generación de código (HumanEval y MBPP evaluados).
- Manejo de contexto largo: passkey 50/50 a 128K y 256K.
- Decodificación incremental con caché de KV, estado recurrente KDA, short-conv y ventanas de n-gramas (función `decode.generate_ids`).
- Inferencia en CPU con PyTorch puro (overrides `CPU_OVERRIDES`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación en arquitecturas híbridas de atención: el modelo sirve como banco de pruebas para estudiar la combinación de KDA y atención completa en un MoE pequeño, comparando calidad y coste frente a transformers convencionales.
- Fine-tuning para generación de código: partiendo del checkpoint base, se puede ajustar con instrucciones para tareas de autocompletado o generación de funciones, aprovechando sus resultados en HumanEval (28,7) y MBPP (34,4) como punto de partida.
- Experimentos de contexto largo: con passkey 50/50 a 128K y 256K, es adecuado para probar recuperación de información en documentos extensos y evaluar el degradado de la atención lineal frente a la completa.
- Reproducción de entrenamiento en hardware de consumo: el hecho de haberse entrenado en una RTX 4090 lo convierte en referencia para validar pipelines de entrenamiento de MoE con atención lineal en GPUs asequibles.
- Estudio de memorias Engram: las tablas de n-gramas hasheadas (0,50B de parámetros) permiten investigar el impacto de memorias explícitas en modelos pequeños y su interacción con el enrutamiento MoE.
- Evaluación comparativa de eficiencia: con 0,39B de parámetros activos, sirve para medir throughput y latencia en CPU y GPU frente a modelos densos de tamaño similar.
- Docencia y experimentación con decodificación incremental: la implementación de caché (KV, estado KDA, short-conv, n-gramas) es un ejemplo práctico de decodificación eficiente en arquitecturas no estándar.

## Benchmarks y rendimiento

Resultados publicados en la model card para el checkpoint de 128K (paso 2862):

| Checkpoint | HellaSwag | ARC-E | ARC-C | PIQA | Winogrande | MMLU | GSM8K | HumanEval | MBPP |
|---|---|---|---|---|---|---|---|---|---|
| Ember-2B-base (128K) | 50,6 | 64,4 | 31,6 | 71,2 | 56,2 | 23,9 | 15 | 28,7 | 34,4 |

Contexto largo: passkey 50/50 a 128K y 256K. No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos se publican en fp32 (7,9 GB de repo), por lo que la inferencia en fp32 requiere al menos ~8 GB de VRAM; no se publican versiones cuantizadas (GGUF, int8, etc.).
- GPU recomendadas: el modelo se entrenó en una RTX 4090, por lo que cabe en GPUs de consumo con 8-24 GB; para contexto largo (128K) el coste de memoria de la caché KV y del estado recurrente crece y conviene una GPU con más VRAM (A100, H100) si se busca throughput alto.
- Cabe en GPU de consumo: sí, en RTX 4090 y probablemente en GPUs con 8 GB o más en fp32; también ejecuta en CPU con PyTorch puro.
- Opciones de despliegue: no es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI de forma nativa; requiere el código del repositorio de GitHub (`moe_llm`, `mac_lm`, `decode`). Un modelo por proceso de Python.
- Latencia y throughput: no disponibles. La model card indica que `decode.generate_ids` es varias veces más rápido que `mac_lm.generate` por el uso de caché, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada. A modo orientativo estructural (sin cifras de rendimiento comparables):

| Modelo | Parametros totales | Activos | Contexto | Licencia | Carga con transformers |
|---|---|---|---|---|---|
| Ember-2B-base | 1,97B | 0,39B | 128K | Apache 2.0 | No (código propio) |
| Alternativas densas ~2B | ~2B | ~2B | variable | variable | Sí (habitual) |
| Alternativas MoE pequeñas | variable | variable | variable | variable | variable |

No se han publicado resultados de benchmarks comparativos en la información disponible.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable ni mantiene formato conversacional.
- Riesgo de alucinación alto, especialmente en MMLU (23,9) y GSM8K (15), que indican un conocimiento factual y matemático limitado.
- Solo entrenado en inglés; no se garantiza calidad en otros idiomas.
- Arquitectura personalizada: no se carga con `transformers` ni con herramientas estándar de despliegue, lo que complica producción e integración.
- Pesos únicamente en fp32; no hay cuantizaciones publicadas, lo que limita el despliegue eficiente en memoria.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo base sin alineamiento, el usuario asume la responsabilidad de fine-tuning, filtrado y evaluación de sesgos.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse solo con datos en inglés, es probable que herede sesgos de ese corpus.
- El contexto largo se valida con passkey, pero no se documenta el rendimiento en tareas de razonamiento de contexto largo más complejas.
- Creado en 2026-11-25 y con 56 descargas, no hay evidencia de uso en producción ni comunidad de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/Liquor-06/Ember-2B-base
- Repositorio de código, logs de entrenamiento y scripts de evaluación: https://github.com/Zihao-Wu06/Ember-2B-base
