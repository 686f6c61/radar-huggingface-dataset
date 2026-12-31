# ggufvault/LFM2.5-8B-A1B-GGUF

## Resumen

LFM2.5-8B-A1B es un modelo de lenguaje conversacional de tipo Mixture-of-Experts (MoE) desarrollado por LiquidAI, con 8.470 millones de parámetros totales y una arquitectura denominada `Lfm2MoeForCausalLM` (`lfm2_moe`). Está entrenado para despliegue en el borde (edge) y en entornos con recursos limitados, con una ventana de contexto máxima de 128.000 tokens.

La ficha que nos ocupa corresponde a la versión cuantizada en GGUF publicada por el usuario `ggufvault`, que ofrece conversiones estáticas K-Quant (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) generadas con `llama.cpp`. Estas cuantizaciones permiten ejecutar el modelo en Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin necesidad de GPU de datacenter.

El modelo es relevante porque combina una arquitectura MoE de 8,47B parámetros con un contexto de 128K y soporte multilingüe en ocho idiomas (inglés, árabe, chino, francés, alemán, japonés, coreano y español), lo que lo sitúa como una opción viable para inferencia local en máquinas de consumo con cuantizaciones agresivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2MoeForCausalLM (`lfm2_moe`), Mixture-of-Experts |
| Parametros totales | 8.467.856.832 (8,47B) |
| Parametros activos | no disponible |
| Longitud de contexto | 128.000 tokens (125K según el badge del repositorio) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticas); IQ4_NL, IQ4_XS, IQ3_M disponibles en repositorio separado `ggufvault/LFM2.5-8B-A1B-i1-GGUF` |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | other (no especificada en detalle) |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors en `LiquidAI/LFM2.5-8B-A1B` |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts denominada `lfm2_moe` (clase `Lfm2MoeForCausalLM`), con 8,47B parámetros totales. No se dispone en la información proporcionada del número de parámetros activos por token, el número de expertos, el número de tokens de entrenamiento ni la composición del dataset. Tampoco se detalla si hubo fases de RLHF, DPO u otras técnicas de alineación.

La plantilla de chat es ChatML con soporte de razonamiento ("Thinking-Ready"), compatible con `--jinja` en llama.cpp, e incluye tokens especiales `<|im_start|>`, `<|im_end|>`, `<|tool_call_start|>` y `<|tool_call_end|>` para el formateo de llamadas a herramientas. Los valores por defecto de muestreo del `generation_config.json` son `temperature=0.2`, `top_k=80` y `repetition_penalty=1.05`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Soporte de tool calling / function calling mediante etiquetas `tool_call` y plantilla Jinja2 que serializa las herramientas en el system prompt.
- Modo de razonamiento ("Thinking-Ready") con etiquetas think y opción `preserve_thinking`.
- Multilingüe en ocho idiomas: inglés, árabe, chino, francés, alemán, japonés, coreano y español.
- Contexto largo de hasta 128.000 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Compatible con agentes multi-paso mediante el formato de tool calling incluido.
- No se documenta en la información disponible soporte de visión, audio ni otras modalidades.

## Casos de uso

- Asistente conversacional local en escritorio: ejecutable con llama.cpp, Ollama o LM Studio en GPUs de consumo mediante cuantizaciones Q4_K_M o Q5_K_M, manteniendo conversaciones multi-turno con contexto amplio.
- Atención al cliente automatizada: la ventana de 128K tokens permite mantener historiales largos de conversación y adjuntar documentación de referencia sin truncar el contexto.
- Agentes con uso de herramientas: el formato de tool calling integrado en la plantilla Jinja2 permite construir agentes que invocan APIs y funciones externas mediante `tool_call`.
- Procesamiento de documentos largos: análisis, resumen y extracción de información sobre textos de hasta 128K tokens, útil para contratos, informes o documentación técnica.
- Despliegue en el borde (edge): el modelo está etiquetado como `edge` y `lfm2_moe`, pensado para entornos con recursos limitados donde no se dispone de GPU de datacenter.
- Aplicaciones multilingües: cobertura de ocho idiomas que permite construir asistentes para usuarios en español, árabe, chino, francés, alemán, japonés, coreano e inglés con un único modelo.
- Integración en pipelines de desarrollo: uso mediante llama.cpp o servidores compatibles con la API de OpenAI para tareas de generación de texto y asistencia en código, aunque no se documentan benchmarks específicos de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización (cálculo aproximado a partir de 8,47B parámetros; no confirmado en la información):
  - Q8_0: en torno a 8,5-9 GB.
  - Q6_K: en torno a 6,5-7 GB.
  - Q5_K_M: en torno a 5,5-6 GB.
  - Q4_K_M: en torno a 4,5-5 GB.
- GPU recomendadas: no disponible en la información proporcionada; el modelo está etiquetado como `edge`, lo que sugiere orientación a GPUs de consumo.
- Compatibilidad con GPU de consumo: las cuantizaciones Q4_K_M y Q5_K_M son compatibles con GPUs de 8 GB o superiores; Q8_0 requiere alrededor de 10-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks ni de modelos comparables de referencia para construir una comparativa cuantitativa. Como referencia estructural, el modelo se posiciona en la categoría de MoE de ~8B parámetros con contexto de 128K y cuantizaciones GGUF para despliegue local, pero no se ofrecen métricas que permitan compararlo con alternativas concretas.

## Limitaciones y advertencias

- La licencia es `other`: no se detallan los términos exactos en la información disponible, por lo que debe revisarse el repositorio del modelo base antes de uso comercial.
- No se dispone de información sobre sesgos conocidos del modelo.
- No se dispone de información sobre tasas de alucinación ni evaluaciones de fiabilidad.
- El número de parámetros activos por token no está documentado, lo que dificulta estimar el coste real de inferencia en comparación con modelos densos del mismo tamaño.
- Las cuantizaciones GGUF introducen pérdida de precisión respecto al modelo base en safetensors; el impacto no está cuantificado en la información disponible.
- El repositorio es una conversión de terceros (`ggufvault`), no una publicación oficial de LiquidAI; la fidelidad de la conversión depende del proceso de cuantización de ese autor.
- La plantilla de chat es ChatML con tokens especiales propios (`<|im_start|>`, `<|im_end|>`, `<|tool_call_start|>`, `<|tool_call_end|>`); su uso incorrecto puede degradar el rendimiento.
- La cobertura multilingüe se declara en los metadatos, pero no se aportan métricas de calidad por idioma.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LFM2.5-8B-A1B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Modelo base upstream: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-Base
- Repositorio i1-GGUF (cuantizaciones IQ): https://huggingface.co/ggufvault/LFM2.5-8B-A1B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
