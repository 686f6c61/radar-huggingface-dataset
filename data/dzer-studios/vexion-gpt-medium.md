# DZER-Studios/Vexion-gpt-medium

## Resumen
Vexion-GPT Medium es un modelo de lenguaje denso de tipo GPT, desarrollado desde cero en PyTorch por DZER-Studios. Se trata de la variante intermedia de la familia Vexion-WPE, con 345 millones de parámetros y una ventana de contexto de 1024 tokens, entrenada sobre el corpus ruso CulturaX. El proyecto nace como un ejercicio de ingeniería para comprender y optimizar el entrenamiento de transformers sin depender de frameworks de terceros pesados.

El modelo emplea una arquitectura causal clásica sin RoPE ni mezcla de expertos, con atención flash integrada y un DataLoader propio que transmite datos binarios en streaming. Fue entrenado con 39 mil millones de tokens durante 570 horas en una única GPU de consumo (RTX 3060 Ti de 8 GB o RTX 4060 Ti de 16 GB), lo que lo convierte en un caso poco habitual de entrenamiento de un LLM de este tamaño en hardware doméstico.

Su relevancia radica en su carácter didáctico y en su licencia Apache 2.0, aunque presenta una limitación importante: no es compatible con la API estándar de `transformers`, por lo que requiere los scripts propios del repositorio para su inferencia y reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (GPT clásico, sin RoPE ni MoE) |
| Parametros totales | 345.303.040 (~345M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/INT8/INT4) |
| Idiomas soportados | Ruso (`ru`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code, PyTorch) |

## Arquitectura y entrenamiento
Vexion-GPT Medium sigue una arquitectura GPT densa convencional: atención causal con activaciones GELU/SiLU y sin innovaciones como RoPE, atención lineal o mezcla de expertos. La configuración se expone mediante `config.json` siguiendo los campos habituales de Hugging Face (`hidden_size`, `num_hidden_layers`, etc.), pero la implementación del modelo es completamente propia y no se carga con clases estándar como `AutoModelForCausalLM`.

El entrenamiento se realizó sobre el dataset CulturaX (subconjunto en ruso), con 39 mil millones de tokens procesados en 382.500 pasos totales. Se empleó el optimizador Adaw en precisión de 32 bits, con `batch_size` de 12 y `accumulate_steps` de 8 a contexto 256, o `batch_size` de 8 y `accumulate_steps` de 32 a contexto 1024. El vocabulario tiene un tamaño de 40.960 tokens. La pérdida final reportada es de 2,58 en entrenamiento y 2,53 en validación. El entrenamiento completo llevó 570 horas en una sola GPU de consumo.

## Capacidades
- Generación de texto autoregresiva en ruso.
- Modelo base (no instruido): no se ha aplicado RLHF, DPO ni ajuste por instrucciones, por lo que su comportamiento es el de un modelo de continuación de texto.
- Sin soporte de tool calling ni function calling.
- Sin capacidades de agente ni razonamiento multi-paso estructurado.
- Sin capacidades multimodales (visión, audio) ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al ruso, según los metadatos del modelo.
- Entrenamiento con atención flash integrada que reduce el consumo de VRAM durante el entrenamiento.

## Casos de uso
- Experimentación educativa en arquitecturas transformer: el modelo sirve para estudiar el ciclo completo de preentrenamiento (tokenización, DataLoader binario, bucle de entrenamiento, checkpoints) sin depender de `transformers`.
- Generación de texto en ruso para prototipos: continuación de prompts y generación libre en aplicaciones de demostración o pruebas de concepto en lengua rusa.
- Fine-tuning desde un checkpoint base: al ser un modelo base con licencia Apache 2.0, puede ajustarse sobre dominios específicos en ruso (por ejemplo, textos técnicos o corpus sectoriales) partiendo de los pesos publicados.
- Investigación sobre optimizadores y precisión: el uso de Adaw en 32 bits y los registros de pérdida publicados lo convierten en un banco de pruebas para comparar dinámicas de entrenamiento.
- Reproducción de entrenamiento en hardware de consumo: con 345M de parámetros y scripts propios, es viable reproducir o extender el entrenamiento en una RTX 3060 Ti o RTX 4060 Ti.
- Evaluación de DataLoaders en streaming: el DataLoader binario propio puede reutilizarse en otros proyectos que necesiten alimentar tokens sin sobrecarga del recolector de basura de Python.
- Benchmarking de arquitecturas sin RoPE: útil para comparar el impacto de prescindir de RoPE frente a implementaciones GPT estándar en tareas de generación en ruso.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de pérdida durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Train_Loss | 2,58 |
| Val_Loss | 2,53 |
| Total_Steps | 382.500 |
| Tokens de preentrenamiento | 39 mil millones |

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,4 GB en FP32 (tamaño del repositorio de pesos), con margen adicional para el contexto y buffers de atención; en cuantizaciones de menor precisión (no documentadas) podría reducirse, pero no se proporcionan datos oficiales.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM es suficiente para inferencia en FP32; el autor reporta entrenamiento en RTX 3060 Ti (8 GB) y RTX 4060 Ti (16 GB).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 3060 Ti, RTX 4060 Ti, RTX 4070 o superiores.
- Opciones de despliegue: no es compatible con vLLM, TGI, llama.cpp, Ollama ni con la API estándar de `transformers`; debe usarse con los scripts propios del repositorio (`model.py`, `generate.py`, `generation.py`, `generate_base.py`).
- Latencia y throughput estimados: no disponibles. El autor no publica cifras de latencia ni de tokens por segundo en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Compatibilidad | Notas |
|---|---|---|---|---|---|
| Vexion-GPT Medium | 345M | 1024 | Apache 2.0 | Solo scripts propios | Base, ruso, sin RoPE |
| GPT-2 Medium | 355M | 1024 | MIT | `transformers` | Inglés, ampliamente soportado |
| Vexion-gpt-wpe | 117M | 1024 | Apache 2.0 (según familia) | Solo scripts propios | Variante pequeña de la misma familia |
| Pythia-410M | 410M | 2048 | Apache 2.0 | `transformers` | Inglés, con RoPE, benchmarks públicos |

La comparación con GPT-2 Medium y Pythia-410M es aproximada por tamaño, pero conviene señalar que ambos tienen ecosistema estándar y benchmarks publicados, mientras que Vexion-GPT Medium carece de evaluación pública y de compatibilidad con herramientas comunes.

## Limitaciones y advertencias
- Modelo base sin ajuste por instrucciones: no responde de forma fiable a preguntas directas ni sigue instrucciones; su salida es continuación de texto.
- Contexto muy limitado (1024 tokens), insuficiente para tareas de razonamiento largo o documentos extensos.
- Solo entrenado en ruso; su rendimiento en castellano u otros idiomas es impredecible y probablemente deficiente.
- Riesgo de alucinación elevado por el tamaño reducido y por la ausencia de RLHF.
- Incompatibilidad total con la API estándar de `transformers` (`AutoModelForCausalLM`), lo que impide usar pipelines, vLLM, TGI, llama.cpp u Ollama sin adaptaciones.
- Sin benchmarks publicados que permitan evaluar su calidad frente a alternativas.
- La model card incluye avisos sobre el estado del lanzamiento ("temporarily") y enlaces a artículos en Habr y GitHub con información adicional que puede no estar consolidada.
- Aunque la licencia es Apache 2.0, el uso comercial está permitido en principio, pero la falta de evaluación y de soporte de herramientas estándar limita su viabilidad en producción.

## Enlaces
- Hugging Face: https://huggingface.co/DZER-Studios/Vexion-gpt-medium
- Dataset CulturaX: https://huggingface.co/datasets/uonlp/CulturaX
- Repositorio del proyecto de imagen asociado (mencionado en la model card): https://github.com/DZER-STUDIOS/Vexion-Image/tree/main
- No se han encontrado otros enlaces (papers, blogs o demos) en la información proporcionada.
