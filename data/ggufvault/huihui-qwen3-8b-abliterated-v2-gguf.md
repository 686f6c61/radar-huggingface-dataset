# ggufvault/Huihui-Qwen3-8B-abliterated-v2-GGUF

## Resumen

Huihui-Qwen3-8B-abliterated-v2-GGUF es la version cuantizada en formato GGUF del modelo Huihui-Qwen3-8B-abliterated-v2, un fine-tuning "abliterated" (sin censura) del Qwen3-8B de Alibaba. Lo publica el usuario ggufvault, que se limita a convertir los pesos originales a cuantizaciones estaticas K-Quant mediante llama.cpp para su despliegue local. El modelo base tiene 8.190.735.360 parametros (8,19B) y una ventana de contexto maxima de 40.960 tokens.

La relevancia de esta ficha radica en que ofrece una alternativa lista para usar en entornos locales (Ollama, llama.cpp, LM Studio, Jan, Open WebUI) con cuantizaciones Q8_0, Q6_K, Q5_K_M y Q4_K_M, lo que permite ejecutar un modelo de 8B en GPU de consumo. Al tratarse de una variante abliterated, se han eliminado o atenuado los mecanismos de rechazo del modelo original, algo relevante para casos de uso que requieren respuestas sin filtros, pero tambien con implicaciones legales y eticas que conviene evaluar antes de llevarlo a produccion.

El repositorio ocupa 27,5 GB e incluye el chat template ChatML de Qwen con soporte de modo thinking y tool calling. La licencia declarada es Apache 2.0, heredada del modelo base Qwen3-8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 8.190.735.360 (8,19B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant via llama.cpp); variantes iQuant (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repo separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Qwen3, con 8,19B de parametros y contexto nativo de 40.960 tokens. El chat template incluido es ChatML con soporte de modo thinking (etiquetas think) y de tool calling mediante etiquetas XML `<tool_call>`. Los parametros de muestreo por defecto en `generation_config.json` son temperature=0.6, top_p=0.95 y top_k=20.

El proceso de "abliteration" aplicado por huihui-ai sobre Qwen3-8B consiste en identificar y modificar las direcciones de activacion asociadas al rechazo, de modo que el modelo deja de negarse a responder ciertas peticiones. No se detalla en la informacion disponible el dataset ni el procedimiento exacto de entrenamiento del modelo abliterated. La cuantizacion de ggufvault se realizo con llama.cpp usando calibracion `bartowski_v6` (mezcla de chat multi-turno, tool calling, CoT matematico con GSM8K y codigo Python de Alpaca), con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion). No se indica si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 40.960 tokens.
- Modo thinking (razonamiento extendido) mediante etiquetas think, herencia de Qwen3.
- Soporte de tool calling / function calling mediante etiquetas `<tool_call>` y JSON de argumentos.
- Razonamiento multi-paso y uso en flujos de agentes, segun el chat template con soporte de `multi_step_tool`.
- Generacion de codigo y matematicas (el corpus de calibracion incluye GSM8K y codigo Python).
- Capacidades multilingues: no disponibles en la informacion proporcionada (Qwen3 es multilingue, pero no se especifica en esta ficha).
- Variante abliterated: sin mecanismos de rechazo activos, orientada a respuestas sin filtros.
- Compatible con endpoints (tag `endpoints_compatible`) y con runtimes llama.cpp, Ollama y LM Studio.

## Casos de uso

- Asistente local sin filtros para investigacion: el modelo puede desplegarse en un portatil con GPU de consumo mediante Ollama y usarse en experimentos de seguridad, red-teaming o analisis de sesgos, donde se necesita un modelo que no rechace peticiones sensibles.
- Generacion de codigo en pipelines locales: con 40K de contexto y soporte de tool calling, puede integrarse en flujos de autocompletado o revision de codigo ejecutados en local sin enviar datos a la nube.
- Chat multi-turno con contexto largo: la ventana de 40.960 tokens permite mantener conversaciones extensas o procesar documentos largos (contratos, informes) en una sola sesion.
- Agentes con function calling: el chat template incluye soporte de `<tool_call>` y de multi-step tool, adecuado para prototipos de agentes que invocan APIs o herramientas externas.
- Razonamiento matematico asistido: el modo thinking y la calibracion con GSM8K lo hacen util para resolver problemas paso a paso en entornos educativos o de analisis.
- Despliegue en entornos air-gapped: al ser GGUF y ejecutarse con llama.cpp u Ollama, puede correr en maquinas sin conexion a internet, util en entornos industriales o de defensa.
- Evaluacion comparativa de cuantizaciones: el repo ofrece Q8_0, Q6_K, Q5_K_M y Q4_K_M, lo que permite medir el impacto de la cuantizacion en calidad y latencia sobre un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion): Q8_0 ~8,7 GB; Q6_K ~6,6 GB; Q5_K_M ~5,7 GB; Q4_K_M ~4,9 GB (mas overhead de contexto KV cache, que crece con los 40K tokens).
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 con contexto largo; RTX 3090/4080 (16-24 GB) para Q6_K/Q5_K_M; RTX 4070/4060 Ti (12-16 GB) para Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando Q4_K_M, y en 12-16 GB con cuantizaciones superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Huihui-Qwen3-8B-abliterated-v2-GGUF (este) | 8,19B | 40.960 | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3-8B (original) | 8,19B | 40.960 | Apache 2.0 | HF (safetensors, GGUF comunitarios) |
| huihui-ai/Huihui-Qwen3-8B-abliterated-v2 (base) | 8,19B | 40.960 | Apache 2.0 | HF (safetensors) |
| ggufvault/Huihui-Qwen3-8B-abliterated-v2-i1-GGUF | 8,19B | 40.960 | Apache 2.0 | GGUF iQuant en HF |

La diferencia principal frente al Qwen3-8B original es la eliminacion de los mecanismos de rechazo (abliteration) y la disponibilidad en GGUF cuantizado para ejecucion local. Frente al modelo base de huihui-ai, este repo solo aporta la conversion a GGUF y las cuantizaciones K-Quant. Frente al repo i1-GGUF del mismo autor, la diferencia es el metodo de cuantizacion (K-Quant estatico frente a iQuant ponderado).

## Limitaciones y advertencias

- Al ser un modelo abliterated, no aplica los filtros de seguridad del Qwen3 original: puede generar contenido sensible, ofensivo o potencialmente peligroso. No es adecuado para aplicaciones orientadas al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion inherente a los modelos de 8B; la cuantizacion agresiva (Q4_K_M) puede incrementarlo.
- La informacion sobre idiomas soportados no esta disponible en esta ficha; conviene verificar el soporte multilingue en la model card del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el uso de una variante abliterated puede entrar en conflicto con politicas de proveedores o con normativa sectorial; revisar antes de produccion.
- La cuantizacion K-Quant estatica con calibracion `bartowski_v6` puede degradar ligeramente el rendimiento en tareas fuera del dominio de calibracion (chat, tool calling, CoT, codigo).
- El contexto de 40.960 tokens exige VRAM adicional para el KV cache; en GPU de 8 GB con Q4_K_M el contexto efectivo sera mucho menor.
- No se han publicado benchmarks en la informacion disponible, por lo que no hay evidencia cuantitativa del impacto de la abliteration ni de la cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Huihui-Qwen3-8B-abliterated-v2-GGUF
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen3-8B-abliterated-v2
- Modelo original Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Repo iQuant del mismo autor: https://huggingface.co/ggufvault/Huihui-Qwen3-8B-abliterated-v2-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
