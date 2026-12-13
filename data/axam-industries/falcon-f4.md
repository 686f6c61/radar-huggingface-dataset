# Axam-industries/Falcon-F4

## Resumen

Falcon-F4 es un modelo de lenguaje de 33.118.977.024 parámetros (aproximadamente 33,12B) desarrollado por Axam Industries como un ajuste fino del modelo base Nanbeige/Nanbeige4.3-33B. Se distribuye exclusivamente en formato GGUF cuantizado a Q4_K_M con una matriz de cuantización alineada al dominio (imatrix), lo que reduce el peso en disco a unos 20,05 GB y permite ejecutarlo en configuraciones híbridas de GPU de consumo más RAM del sistema. Está orientado a razonamiento, matemáticas y generación de código, con soporte declarado de inglés y español.

El modelo destaca por una decisión de diseño poco habitual: la desactivación a nivel de pesos del tool calling o function calling. El autor anula las filas 166105 y 166106 de la capa `lm_head` (los tokens `<tool_call>` y `</tool_call>`) y elimina dichos tokens de la plantilla de chat, de modo que el modelo no puede emitir llamadas a herramientas. Esto lo posiciona como un generador de texto puro para entornos locales donde se quiere evitar que el modelo intente invocar funciones de forma espuria.

La relevancia actual del modelo es acotada: se publicó en diciembre de 2026, cuenta con cero descargas y cero likes en Hugging Face, y sus métricas proceden de una suite de evaluación propia del autor no verificada externamente. Es útil como referencia de técnicas de cuantización (QAD con STE INT4, rsLoRA) y de control de comportamiento mediante manipulación de pesos, pero no dispone de validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`LlamaForCausalLM`), 52 capas, GQA con 56 cabezas de consulta y 8 de clave/valor (56Q/8KV) |
| Parametros totales | 33.118.977.024 (33,12B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (configuración de referencia del autor; el modelo base podría soportar más, no confirmado) |
| Tipos de cuantizacion | GGUF Q4_K_M con imatrix (única variante publicada) |
| Idiomas soportados | Inglés (en) y español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`falcon_F4-Q4_K_M.gguf`, 19.122,6 MB / 20,05 GB) |

## Arquitectura y entrenamiento

Falcon-F4 parte de Nanbeige4.3-33B, un transformer decoder-only de tipo Llama con 52 capas y atención GQA de 56 cabezas de consulta frente a 8 de clave/valor. Sobre esa base, el autor aplica un ajuste fino con rsLoRA (Rank-Stabilized LoRA), el optimizador HybridMuonAdamW y una variante de Sharpness-Aware Minimization denominada SAM-lite. Además, incorpora una fase de "Clean-QAD" (Quantization-Aware Distillation) con estimador de gradiente recto (STE) en INT4 con bloques de 32, divergencia KL bidireccional y una regularización que el autor llama "Optical Lattice".

La cuantización final emplea una imatrix alineada al dominio, lo que según el autor preserva mejor el rendimiento en las tareas objetivo (matemáticas, lógica, JSON estricto, código Python y HTML, español). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. La innovación técnica más destacable no es el entrenamiento sino la manipulación de pesos: la anulación de las filas 166105 y 166106 de `lm_head` para desactivar los tokens de tool calling, complementada con una plantilla de chat sin soporte de herramientas.

## Capacidades

- Generación de texto conversacional en inglés y español.
- Razonamiento lógico y matemático (aritmética y problemas de lógica).
- Generación de código en Python y HTML.
- Salida de JSON estricto, orientada a pipelines que requieren formato estructurado.
- Escritura clara en español (tarea `spanish_clear` de la suite del autor).
- Resistencia a la invocación de herramientas: cero fugas de tool calling por diseño (tokens anulados en pesos y plantilla).
- No soporta tool calling ni function calling: es una capacidad eliminada intencionadamente.
- No se declaran capacidades de visión, audio, agentes multi-paso ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Generación de código en local sin conexión: el modelo produce código Python y HTML y puede integrarse en editores o scripts de automatización en máquinas con GPU de 8 GB más RAM, evitando dependencias de la nube.
- Formateo de datos a JSON estricto: útil para tareas de extracción y transformación donde se necesita una salida parseable y se quiere un modelo que no intente invocar herramientas externas.
- Asistencia matemática y resolución de problemas aritméticos: adecuado para tutores o herramientas educativas en español e inglés que operan en local.
- Redacción y revisión de texto en español: la tarea `spanish_clear` de la suite del autor sugiere un uso para generar o pulir textos en castellano en entornos con requisitos de privacidad.
- Chat conversacional de propósito general en estaciones de trabajo modestas: con `-ngl 10` y cuantización Q4_K_M cabe en una RTX 3070 de 8 GB más 31 GB de RAM, lo que permite desplegar un asistente local sin GPU de datacenter.
- Entornos con políticas estrictas anti-herramientas: al tener el tool calling neutralizado a nivel de pesos, es apropiado para sistemas donde se prohíbe que el modelo emita llamadas a funciones, como sandboxes de evaluación o generadores de contenido controlado.
- Evaluación de técnicas de cuantización: sirve como referencia práctica de QAD INT4 con STE e imatrix para investigadores que estudian la degradación de modelos grandes en formatos de 4 bits.

## Benchmarks y rendimiento

Los únicos datos disponibles proceden de la suite propia del autor (Axam Unified 8-Task Suite, ejecutada en una RTX 3070 con `-ngl 10`). No están verificados de forma independiente.

| Benchmark | Metrica | Valor |
|---|---|---|
| Axam Unified 8-Task Suite | Precisión GGUF Q4_K_M | 87,5 % (7/8 tareas) |
| Axam Unified 8-Task Suite | Velocidad de generación (RTX 3070, `-ngl 10`) | 2,5 tok/s |
| Axam Unified 8-Task Suite | Velocidad de procesamiento de prompt (RTX 3070, `-ngl 10`) | 89,0 tok/s |
| Zero-Tool | Fugas de tool calling | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 4.499 MiB en modo híbrido con `-ngl 10` y contexto de 8K; se requieren además unos 16 GB de RAM del sistema. En GPU completa se necesitan 24 GB o más de VRAM.
- GPU recomendadas: RTX 3070 (8 GB) en modo híbrido con RAM; para carga completa, GPU de 24 GB o más (RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en RTX 3070 u otras GPU de 8 GB, siempre que se acompañe de suficiente RAM del sistema (31 GB en la configuración de referencia).
- Opciones de despliegue: llama.cpp y `llama-server` (formato GGUF nativo). No se declara soporte para vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: 2,5 tok/s de generación y 89,0 tok/s de procesamiento de prompt en RTX 3070 con `-ngl 10`, según el autor.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables verificados para modelos de la misma categoría. Se ofrece una comparación estructural con el modelo base y con alternativas genéricas de tamaño similar, indicando solo lo que consta en la información disponible.

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Falcon-F4 | 33,12B | 8K (config. de referencia) | GGUF Q4_K_M | Apache 2.0 | Tool calling desactivado por pesos; sin benchmarks estándar |
| Nanbeige/Nanbeige4.3-33B | 33B (aprox.) | No disponible | Safetensors (base) | Apache 2.0 | Modelo base del que deriva Falcon-F4 |
| Alternativas de ~30B | No disponible | No disponible | No disponible | No disponible | Sin datos comparables en la información disponible |

## Limitaciones y advertencias

- Los benchmarks proceden de una suite propia del autor, con `verified: false`; no hay validación independiente ni resultados en benchmarks estándar.
- El modelo tiene cero descargas y cero likes en Hugging Face en el momento de la ficha, lo que implica ausencia de validación por la comunidad.
- El tool calling está desactivado de forma permanente: no es reconfigurable sin modificar los pesos y la plantilla, por lo que no sirve para casos de uso que requieran function calling.
- El contexto de referencia es de 8K tokens; no se confirma si el modelo soporta ventanas mayores.
- Solo se declaran inglés y español; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación inherente a los modelos de 33B cuantizados a 4 bits; la cuantización Q4_K_M puede degradar tareas sensibles a la precisión.
- No se documentan sesgos conocidos ni la composición del dataset de ajuste fino, lo que dificulta evaluar riesgos de sesgo.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la atribución al modelo base Nanbeige4.3-33B.
- El rendimiento de 2,5 tok/s en RTX 3070 en modo híbrido es bajo para aplicaciones interactivas en tiempo real.

## Enlaces

- Hugging Face: https://huggingface.co/Axam-industries/Falcon-F4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Archivo de pesos: https://huggingface.co/Axam-industries/Falcon-F4/blob/main/falcon_F4-Q4_K_M.gguf
- Plantilla de chat: https://huggingface.co/Axam-industries/Falcon-F4/blob/main/chat_template.jinja
- Configuración del tokenizador: https://huggingface.co/Axam-industries/Falcon-F4/blob/main/tokenizer_config.json
- Licencia: https://huggingface.co/Axam-industries/Falcon-F4/blob/main/LICENSE
