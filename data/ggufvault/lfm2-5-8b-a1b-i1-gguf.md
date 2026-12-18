# ggufvault/LFM2.5-8B-A1B-i1-GGUF

## Resumen

LFM2.5-8B-A1B-i1-GGUF es la versión cuantizada en formato GGUF del modelo LFM2.5-8B-A1B de LiquidAI, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje conversacional de arquitectura MoE (mezcla de expertos) con 8,47 mil millones de parámetros totales, diseñado para despliegue local en entornos de borde (edge) mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base pertenece a la familia LFM2.5 de LiquidAI y emplea la arquitectura `Lfm2MoeForCausalLM` (`lfm2_moe`), con una ventana de contexto de 128.000 tokens y soporte para ocho idiomas: inglés, árabe, chino, francés, alemán, japonés, coreano y español. La versión cuantizada utiliza cuantizaciones no lineales IQ (`IQ4_NL` e `IQ4_XS`) generadas con imatrix, con protección de tensores de salida y embeddings en `Q8_0`.

Su relevancia actual radica en que permite ejecutar un modelo MoE de 8,47B parámetros en hardware de consumo con cuantizaciones de 4 bits, manteniendo un contexto muy largo (128K) y capacidades de tool calling, lo que lo hace adecuado para asistentes locales, agentes y pipelines de generación de texto en producción sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2MoeForCausalLM (`lfm2_moe`), mezcla de expertos |
| Parametros totales | 8.467.856.832 (8,47B) |
| Parametros activos | No disponible (el nombre A1B sugiere ~1B activos, dato no confirmado en la informacion) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M en repositorio separado |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | other |
| Formato de pesos | GGUF (safetensors en el modelo base) |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), con soporte `--jinja` |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Muestreo por defecto | temperature=0.2, top_k=80, repetition_penalty=1.05 |
| Tamano del repositorio | 9,6 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) denominada `lfm2_moe` en la clase `Lfm2MoeForCausalLM`. Con 8,47B parámetros totales y una designación "A1B" que sugiere aproximadamente 1B de parámetros activos por token, el modelo está optimizado para inferencia eficiente en dispositivos de borde. La ventana de contexto alcanza los 128.000 tokens, lo que permite manejar documentos extensos y conversaciones multi-turno largas.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La versión cuantizada utiliza cuantizaciones no lineales IQ generadas con imatrix, con protección de los tensores de salida y embeddings en `Q8_0` para preservar la calidad numérica. La plantilla de chat es ChatML con soporte para modo thinking y tool calling, con etiquetas específicas `<|tool_call_start|>` y `<|tool_call_end|>` para las llamadas a herramientas.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 128.000 tokens.
- Soporte de tool calling y function calling mediante formato `<tool_call>` con argumentos JSON.
- Soporte de agentes y razonamiento multi-paso, con plantilla de chat "Thinking-Ready".
- Capacidades multilingües en ocho idiomas: inglés, árabe, chino, francés, alemán, japonés, coreano y español.
- Modo thinking (etiquetas think) integrado en la plantilla de chat.
- Compatibilidad con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidad de procesamiento de contenido multimodal en la plantilla (referencias a imágenes mediante `<image>`), aunque no se confirma soporte de visión en el modelo base.

## Casos de uso

- Asistente local de atención al cliente: el modelo puede gestionar conversaciones multi-turno con contexto de 128.000 tokens, lo que permite mantener el historial completo de una sesión de soporte sin truncamiento. Su licencia "other" debe revisarse para uso comercial.
- Generación de código en pipelines de CI/CD: con soporte de tool calling y function calling, puede integrarse en flujos automatizados para generar, revisar o documentar código, invocando herramientas externas mediante el formato `<tool_call>`.
- Agentes autónomos en dispositivos de borde: la arquitectura MoE con ~1B parámetros activos y cuantización IQ4 permite ejecutar agentes multi-paso en hardware de consumo, reduciendo costes de inferencia frente a modelos densos equivalentes.
- Procesamiento de documentos extensos: la ventana de 128K tokens permite resumir, extraer información o responder preguntas sobre contratos, informes o bases de conocimiento largas sin fragmentación.
- Asistentes multilingües para mercados internacionales: el soporte de ocho idiomas (incluidos árabe, chino, japonés y coreano) lo hace adecuado para aplicaciones de traducción, atención al cliente o generación de contenido en múltiples regiones.
- Chat local con privacidad de datos: al ejecutarse mediante Ollama o LM Studio en hardware local, permite desplegar asistentes conversacionales sin enviar datos a la nube, útil en entornos sanitarios, legales o corporativos con requisitos de confidencialidad.
- Prototipado rápido de aplicaciones LLM: la disponibilidad de GGUF con cuantizaciones IQ4_NL e IQ4_XS permite probar el modelo en portátiles o estaciones de trabajo con GPU de consumo antes de escalar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización IQ4_NL o IQ4_XS (aproximadamente 4 bits por peso), se estima un uso de VRAM en torno a 5-6 GB para los pesos, más overhead de contexto KV. Con cuantizaciones Q8_0 o Q6_K el requisito aumenta proporcionalmente.
- GPU recomendadas: el modelo cabe en GPU de consumo como RTX 4090 (24 GB), RTX 4080 (16 GB) o RTX 3090 (24 GB) con cuantizaciones IQ4. Para contexto completo de 128K tokens se recomienda VRAM adicional para la caché KV.
- Cabe en consumer GPU: sí, con cuantizaciones IQ4 en GPU de 8-12 GB o superiores, dependiendo de la longitud de contexto utilizada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. El repositorio incluye plantilla Jinja lista para `--jinja`.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B-i1-GGUF (este) | 8,47B (MoE) | 128K | other | GGUF (IQ4_NL, IQ4_XS) | Cuantizado por ggufvault, 8 idiomas |
| LFM2.5-8B-A1B (base) | 8,47B (MoE) | 128K | other | safetensors | Modelo original de LiquidAI |
| LFM2.5-8B-A1B-GGUF | 8,47B (MoE) | 128K | other | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantizaciones K-quants estándar, mismo autor |

No se dispone de información sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se ha documentado información específica sobre sesgos en la información disponible; al ser un modelo entrenado con datos web multilingües, es probable que herede sesgos de esos corpus.
- Riesgo de alucinación: como todo modelo de lenguaje generativo, puede producir información incorrecta o inventada, especialmente en contextos largos o dominios especializados.
- Limitaciones de contexto o idioma: aunque soporta 128K tokens, el rendimiento puede degradarse en contextos muy largos; el soporte multilingüe está declarado para ocho idiomas, pero no se especifica la calidad relativa entre ellos.
- Restricciones de licencia: la licencia es "other", lo que requiere revisar los términos específicos del modelo base LiquidAI/LFM2.5-8B-A1B antes de cualquier uso comercial.
- Caveats para producción: las cuantizaciones IQ4_NL e IQ4_XS introducen pérdida de precisión respecto al modelo base en safetensors; para aplicaciones sensibles a la calidad numérica se recomienda evaluar cuantizaciones superiores (Q6_K, Q8_0) disponibles en el repositorio separado.
- El repositorio tiene 364 descargas y 0 likes en el momento de la consulta, lo que indica una adopción limitada y poca validación comunitaria.
- La fecha de creación (2026-12-15) y actualización (2026-12-15) son recientes; no hay historial de mantenimiento prolongado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/LFM2.5-8B-A1B-i1-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Linaje upstream: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-Base
- Repositorio de cuantizaciones K-quants: https://huggingface.co/ggufvault/LFM2.5-8B-A1B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
