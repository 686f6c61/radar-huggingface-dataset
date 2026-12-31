# ggufvault/MiniCPM5-15B-A2.5B-GGUF

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por OpenBMB, con 15.000 millones de parámetros totales de los que solo 2.500 millones se activan por token. Esta ficha cubre la versión cuantizada en GGUF publicada por el usuario ggufvault, pensada para su despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo resuelve el problema de ejecutar un LLM de 15B de parámetros totales en hardware de consumo o dispositivos edge, manteniendo una ventana de contexto de 524.288 tokens y capacidades de tool calling. La arquitectura `MiniCPM5MoEForCausalLM` y el formato GGUF con cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M) permiten reducir el huella de memoria muy por debajo de los 28,4 GB del repositorio completo.

Es relevante ahora porque combina tres tendencias activas: modelos MoE con pocos parámetros activos, contextos ultra largos y distribución en GGUF para inferencia offline, con licencia Apache 2.0 que facilita el uso comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM5MoEForCausalLM (`minicpm5_moe`), transformer Mixture of Experts |
| Parametros totales | 15.002.556.640 (15,00B) |
| Parametros activos | 2,5B (A2.5B, según nombre del modelo) |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estáticos); iQuants IQ4_NL, IQ4_XS, IQ3_M en repo separado i1-GGUF |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado desde openbmb/MiniCPM5-15B-A2.5B con llama.cpp); plantilla de chat ChatML embebida en `tokenizer.chat_template` |

## Arquitectura y entrenamiento

El modelo base es openbmb/MiniCPM5-15B-A2.5B, un transformer de tipo Mixture of Experts con 15,00B parámetros totales y 2,5B activos por token. La model card de esta versión GGUF no detalla la composición interna del MoE (número de expertos, top-k, dimensión de capas) ni el número total de tokens de entrenamiento; esos datos no están disponibles en la información proporcionada.

Los datasets declarados en los metadatos del repo son openbmb/Ultra-FineWeb, openbmb/UltraX-Preview, openbmb/Ultra-FineWeb-L3, openbmb/UltraData-Math, openbmb/UltraData-Code y openbmb/UltraData-SFT-2605, lo que indica un entrenamiento en fases con corpus web de alta calidad, datos matemáticos, código y una etapa de SFT. No se especifica si hubo RLHF, DPO o refuerzo por reglas. La cuantización se realizó con llama.cpp usando calibración `bartowski_v6` (mezcla de chat multi-turno, tool calling, CoT matemático y código; ~20.480 tokens de calibración con `--chunks 40 --chunk 512`). La plantilla de chat es ChatML con soporte de etiquetas think y tool calling mediante bloques `<tools>` y `<tool_call>`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento de cadena de pensamiento (thinking-ready, según la plantilla).
- Tool calling / function calling con definición de herramientas en XML y llamadas multi-paso.
- Soporte de agentes con múltiples llamadas a funciones encadenadas (el template gestiona `multi_step_tool`).
- Contexto largo de hasta 524.288 tokens.
- Capacidades de código y matemáticas inferidas de los datasets de entrenamiento (UltraData-Code, UltraData-Math).
- Multilingüe limitado a inglés y chino.
- Despliegue en dispositivos edge y consumer GPU mediante GGUF.
- No se documentan capacidades de visión, audio ni multimodalidad en esta versión.

## Casos de uso

- Asistente local en portátil o sobremesa: con cuantizaciones Q4_K_M o Q5_K_M el modelo puede ejecutarse en GPUs consumer (RTX 3090/4090 o incluso GPUs de 12-16 GB con offload parcial) sin conexión a internet, usando Ollama o llama.cpp.
- Atención al cliente automatizada: la ventana de 524.288 tokens permite arrastrar historiales conversacionales muy largos o documentación de producto completa sin truncar.
- Agente de automatización con tool calling: integración en pipelines donde el modelo llama a APIs externas mediante `<tool_call>` para consultas a bases de datos, envío de correos o gestión de tickets.
- Generación y revisión de código en local: aprovechando los datos UltraData-Code y el soporte de function calling para integrarse en editores (LM Studio con API compatible con OpenAI) y revisar parches antes de subirlos a CI/CD.
- Resolución de problemas matemáticos con razonamiento extendido: el modo thinking y el entrenamiento con UltraData-Math lo hacen apto para asistencia educativa offline o tutoría programada.
- Análisis de documentos extensos en chino e inglés: contratos, informes técnicos o logs largos que caben en el contexto de 512K, con despliegue en servidor interno sin coste por token.
- Prototipado de aplicaciones edge/on-device: por su tamaño activo de 2,5B, es adecuado para demos en dispositivos con recursos limitados usando los formatos GGUF y el runtime llama.cpp.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece Q8_0, Q6_K, Q5_K_M y Q4_K_M para medir el compromiso calidad/memoria en una misma carga de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (15,00B parámetros totales):
  - Q8_0: ~16-17 GB.
  - Q6_K: ~12-13 GB.
  - Q5_K_M: ~10-11 GB.
  - Q4_K_M: ~8-9 GB.
- GPU recomendadas:
  - Servidor: A100 40/80 GB, H100, L40S; también válido para múltiples RTX 4090.
  - Consumer: RTX 4090 (24 GB) ejecuta Q8_0 completo; RTX 3090 (24 GB) igual; RTX 4080/4070 Ti Super (16 GB) con Q6_K o Q5_K_M; GPUs de 12 GB con Q4_K_M y offload parcial a CPU.
  - En equipos con poca VRAM, llama.cpp permite dividir capas entre GPU y CPU (offload) siempre que la RAM acompañe.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, servidor compatible con OpenAI (endpoints_compatible) y, para pesos sin cuantizar de origen, vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser MoE con 2,5B activos, se espera que sea sensiblemente más rápido que un denso de 15B, pero no hay cifras oficiales.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia estructural, este modelo se sitúa en la categoría de MoE de ~15B totales con ~2,5B activos y contexto de 512K, licencia Apache 2.0, distribuido en GGUF; la comparativa cuantitativa con alternativas (por ejemplo, otros MoE de 14-16B como Qwen MoE o DeepSeek MoE de tamaño similar) queda como "no disponible" al no haber cifras oficiales en el repositorio.

## Limitaciones y advertencias

- Idiomas: solo inglés y chino están declarados; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: como cualquier LLM generativo, puede producir contenido plausible pero incorrecto, especialmente en contextos largos o con tool calling encadenado.
- Sesgos: los datasets Ultra-FineWeb y UltraX-Preview provienen de web, con los sesgos inherentes a ese corpus; no se documentan mitigaciones específicas.
- Cuantización: las versiones Q4_K_M y Q5_K_M introducen pérdida de calidad respecto a los pesos originales; conviene validar en la tarea concreta antes de producción.
- No multimodal: esta versión no incluye visión ni audio.
- Licencia Apache 2.0: permite uso comercial con atribución; no obstante, el modelo base debe cumplir también con su propia licencia y términos de uso (consultar la model card de openbmb/MiniCPM5-15B-A2.5B).
- Plantilla de chat: es imprescindible respetar el formato ChatML con `<|im_start|>`/`<|im_end|>` y las etiquetas `<tools>`/`<tool_call>`; un formato incorrecto degrada gravemente las respuestas y las llamadas a herramientas.
- Calibración: los cuantizados se calibraron con un corpus mixto de ~20K tokens; en dominios muy especializados (médico, legal) puede ser recomendable recalibrar con datos propios.
- Repositorio gestionado por tercero (ggufvault): la autoría de la cuantización no es del desarrollador original del modelo; conviene verificar hashes y, en producción, evaluar los pesos frente al modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio iQuants (i1-GGUF): https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets: openbmb/Ultra-FineWeb, openbmb/UltraX-Preview, openbmb/Ultra-FineWeb-L3, openbmb/UltraData-Math, openbmb/UltraData-Code, openbmb/UltraData-SFT-2605 (todos en Hugging Face bajo el usuario openbmb)
