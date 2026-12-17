# ggufvault/MiniCPM5-15B-A2.5B-GGUF

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por OpenBMB, con 15.000 millones de parámetros totales y aproximadamente 2.500 millones activos por token (de ahí el sufijo A2.5B). Emplea la arquitectura `MiniCPM5MoEForCausalLM` y una ventana de contexto de 524.288 tokens, lo que lo sitúa en la categoría de modelos de contexto largo orientados a despliegue en dispositivo y edge AI.

El repositorio aquí documentado es una cuantización GGUF estática (Q8_0, Q6_K, Q5_K_M, Q4_K_M) realizada por ggufvault mediante llama.cpp, pensada para ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. Su relevancia actual radica en que permite llevar un modelo MoE de 15B con contexto de 512K a hardware local, manteniendo soporte de tool calling y un formato de chat ChatML compatible con plantillas tipo Qwen.

La licencia Apache 2.0 y los idiomas soportados (inglés y chino) lo convierten en una opción práctica para desarrolladores que necesitan un modelo abierto, cuantizable y con capacidad de llamada a herramientas sin depender de APIs cerradas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MiniCPM5MoEForCausalLM (`minicpm5_moe`), Mixture-of-Experts |
| Parámetros totales | 15.002.556.640 (15,00B) |
| Parámetros activos | ~2,5B (según el sufijo A2.5B del nombre) |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (edición estática K-Quants); IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors vía transformers |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), compatible con `--jinja` |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Muestreo por defecto | temperature=1.0, top_p=0.95 |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 15B parámetros totales y ~2,5B activos, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. La ventana de contexto alcanza 524.288 tokens, adecuada para tareas de contexto largo como análisis de documentos extensos o conversaciones multi-turno prolongadas.

Los datasets de entrenamiento declarados en la model card son todos de OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code y UltraData-SFT-2605. Esto indica un entrenamiento en fases con datos web filtrados, datos matemáticos, código y una fase de ajuste supervisado (SFT). No se especifica en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO.

La cuantización GGUF se realizó con llama.cpp usando calibración `bartowski_v6` (mezcla estratificada de chat multi-turno, tool calling, cadena de pensamiento matemática y código), con `--chunks 40` y `--chunk 512` (~20.480 tokens de calibración). Existe además una edición separada con iMatrix ponderado (iQuants) en el repositorio `ggufvault/MiniCPM5-15B-A2.5B-i1-GGUF`.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento de cadena de pensamiento (la plantilla de chat se describe como "Thinking-Ready").
- Soporte de tool calling / function calling mediante etiquetas XML `<function>` y `<tool_call>`.
- Razonamiento multi-paso con tool responses (`<tool_response>`), gestionado por la plantilla Jinja2.
- Contexto largo de hasta 512K tokens para documentos extensos y conversaciones prolongadas.
- Capacidades matemáticas y de código (datasets UltraData-Math y UltraData-Code en el entrenamiento).
- Despliegue en dispositivo y edge AI mediante cuantización GGUF.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 512K tokens, lo que permite mantener historiales largos de cliente sin truncar información relevante.
- Generación de código en producción: el soporte de tool calling y la plantilla ChatML con `--jinja` permiten integrarlo en pipelines de CI/CD para generar, revisar o completar código con llamadas a herramientas externas.
- Agentes autónomos multi-paso: la plantilla maneja `<tool_call>` y `<tool_response>`, lo que facilita bucles de razonamiento con herramientas en entornos de agente.
- Análisis de documentos extensos: la ventana de 512K tokens permite procesar contratos, informes o bases de código completas en una sola pasada.
- Asistente local en edge AI: al ser un MoE de ~2,5B activos cuantizado en GGUF, puede ejecutarse en portátiles y equipos de sobremesa con Ollama o LM Studio sin GPU de gama alta.
- Razonamiento matemático asistido: los datos UltraData-Math y la cadena de pensamiento lo hacen adecuado para resolución de problemas paso a paso en entornos educativos o de análisis.
- Chat multilingüe inglés-chino: útil para aplicaciones bilingües de soporte o traducción asistida entre ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 28,4 GB en total, lo que sugiere que las cuantizaciones Q8_0 rondan los 15-16 GB y las Q4_K_M alrededor de 8-9 GB.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: previsiblemente sí en cuantizaciones Q4_K_M/Q5_K_M en GPUs con 12-16 GB de VRAM, aunque no se confirma en la model card.
- Opciones de despliegue: Ollama, llama.cpp, LM Studio, Jan, Open WebUI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni comparativas en la información disponible, por lo que no es posible establecer una comparación cuantitativa con alternativas de la misma categoría (MoE de ~15B con contexto largo). Los modelos comparables habituales en esta franja serían otros MoE abiertos de 14-16B con licencia permisiva, pero no se dispone de sus cifras en esta ficha.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se declara soporte para castellano ni otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas en la model card.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La cuantización GGUF introduce pérdida de precisión respecto al modelo base en safetensors; conviene validar tareas sensibles con Q8_0 o con el modelo original.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero debe conservarse el aviso de licencia.
- La plantilla de chat y el formato de tool calling dependen de la integración correcta de `--jinja` en el runtime; sin ella, el tool calling puede fallar.
- No se especifican límites de contexto efectivos tras la cuantización ni el impacto de la calibración en tareas fuera del dominio de calibración (chat, tool, código, matemáticas).

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio i1-GGUF (iQuants): https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
