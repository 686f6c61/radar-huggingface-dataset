# ggufvault/LFM2.5-8B-A1B-GGUF

## Resumen

LFM2.5-8B-A1B-GGUF es la versión cuantizada en formato GGUF del modelo LiquidAI/LFM2.5-8B-A1B, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 8.467.856.832 parámetros totales y arquitectura `Lfm2MoeForCausalLM` (`lfm2_moe`), orientado a despliegue en el borde (edge) y ejecución local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El paquete ofrece cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp a partir del modelo base de LiquidAI, con una ventana de contexto máxima de 128.000 tokens y soporte para ocho idiomas (inglés, árabe, chino, francés, alemán, japonés, coreano y español). Su relevancia actual radica en que permite ejecutar un modelo MoE de 8,47B parámetros en hardware de consumo con cuantizaciones agresivas, manteniendo un contexto muy amplio y una plantilla de chat compatible con tool calling y modo de razonamiento.

La ficha describe la versión cuantizada de terceros; el modelo original, sus datos de entrenamiento y sus benchmarks pertenecen a LiquidAI y no se detallan en la información disponible en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2MoeForCausalLM (lfm2_moe), Mixture-of-Experts |
| Parametros totales | 8.467.856.832 (8,47B) |
| Parametros activos | no disponible (la nomenclatura "A1B" sugiere aproximadamente 1B activos, dato no confirmado en la información proporcionada) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estáticas K-Quant); variantes iQuant (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repositorio separado |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | other |
| Formato de pesos | GGUF (también disponible el modelo base en formato transformers/safetensors en LiquidAI/LFM2.5-8B-A1B) |

## Arquitectura y entrenamiento

La arquitectura es `Lfm2MoeForCausalLM`, una variante MoE (Mixture-of-Experts) de la familia LFM2.5 de LiquidAI. El modelo cuenta con 8,47B parámetros totales y la nomenclatura "A1B" indica que se activa aproximadamente 1B de parámetros por token, aunque este dato no está confirmado explícitamente en la información disponible. La ventana de contexto máxima es de 128.000 tokens.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La plantilla de chat es ChatML (estilo Qwen), descrita como "Thinking-Ready", lo que sugiere soporte para un modo de razonamiento con etiquetas think, aunque no se proporcionan detalles sobre el mecanismo. Los valores por defecto de muestreo del `generation_config.json` son temperature=0.2, top_k=80 y repetition_penalty=1.05. Esta versión GGUF se obtiene mediante conversión estática K-Quant con llama.cpp; no se indica si hubo calibración adicional.

## Capacidades

- Generación de texto conversacional en ocho idiomas (inglés, árabe, chino, francés, alemán, japonés, coreano y español).
- Soporte de tool calling / function calling mediante una plantilla específica con bloque `<tools>` y etiquetas `<tool_call>`.
- Plantilla de chat ChatML "Thinking-Ready", compatible con modo de razonamiento (etiquetas think).
- Conversaciones multi-turno con contexto de hasta 128.000 tokens.
- Compatibilidad con flujos de agentes y razonamiento multi-paso, inferida del soporte de tool calling y de la plantilla de chat.
- Ejecución local en runtimes de inferencia cuantizada: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidad multimodal no confirmada: la plantilla Jinja incluye manejo de elementos de tipo "image" (`<image>`), pero no se especifica que el modelo sea de visión.
- No se documentan capacidades de audio ni de generación de imágenes.

## Casos de uso

- Asistentes conversacionales locales en español: el modelo soporta español y una ventana de 128.000 tokens, lo que permite mantener conversaciones largas con contexto extenso sin salir del equipo del usuario mediante Ollama o LM Studio.
- Agentes con tool calling en entornos de escritorio: la plantilla ChatML incluye bloques `<tools>` y `<tool_call>`, lo que facilita integrar el modelo en asistentes que invocan funciones locales (calendario, ficheros, APIs internas) desde LM Studio o Jan.
- Procesamiento de documentos largos en el borde: con 128K de contexto y cuantización Q4_K_M, puede resumir o responder preguntas sobre contratos, informes o código extenso en hardware de consumo.
- Generación de código asistida en local: el modelo puede integrarse en editores o pipelines de desarrollo mediante llama.cpp, ofreciendo autocompletado y explicación de código sin enviar datos a la nube.
- Atención al cliente multilingüe: al cubrir inglés, árabe, chino, francés, alemán, japonés, coreano y español, es adecuado para bots de soporte en organizaciones con usuarios en varios idiomas.
- Prototipado de agentes multi-paso: la combinación de modo de razonamiento (etiquetas think) y tool calling permite construir prototipos de agentes que planifican y ejecutan llamadas a herramientas antes de responder.
- Despliegue en entornos con restricciones de conectividad: al ser GGUF y ejecutarse con llama.cpp u Ollama, funciona totalmente offline en portátiles o equipos sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización; el repositorio ocupa 27,3 GB en total, incluyendo todas las variantes):
  - Q8_0: aproximadamente 9-10 GB de VRAM.
  - Q6_K: aproximadamente 7-8 GB de VRAM.
  - Q5_K_M: aproximadamente 6-7 GB de VRAM.
  - Q4_K_M: aproximadamente 5-6 GB de VRAM.
  - Estas cifras son estimaciones basadas en el tamaño de parámetros y no están confirmadas en la información proporcionada.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, cabría esperar buen rendimiento en RTX 4090, RTX 3090, A100 y H100, y ejecución viable en GPUs de consumo de 8-12 GB con cuantizaciones Q4_K_M o Q5_K_M.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas de 8 GB o más con Q4_K_M, aunque no se confirma explícitamente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM2.5-8B-A1B-GGUF (este) | 8,47B (MoE) | 128.000 | other | GGUF en Hugging Face |
| LiquidAI/LFM2.5-8B-A1B (base) | 8,47B (MoE) | 128.000 | other | Transformers/safetensors en Hugging Face |
| ggufvault/LFM2.5-8B-A1B-i1-GGUF | 8,47B (MoE) | 128.000 | other | GGUF iQuant en Hugging Face |

No se dispone de datos de rendimiento comparativo ni de otros modelos de referencia en la información proporcionada, por lo que no es posible establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- La licencia es "other": no se especifican los términos exactos, por lo que es imprescindible revisar la licencia del modelo base LiquidAI/LFM2.5-8B-A1B antes de cualquier uso comercial.
- No se han publicado benchmarks en la información disponible, por lo que el rendimiento real en tareas de razonamiento, código o matemáticas no está verificado.
- El número de parámetros activos (A1B) no está confirmado explícitamente; la nomenclatura sugiere aproximadamente 1B activos, pero conviene verificarlo en la model card del modelo base.
- Las cuantizaciones K-Quant estáticas pueden degradar la calidad respecto al modelo original, especialmente en Q4_K_M; no se documenta la pérdida de precisión.
- El riesgo de alucinación es inherente a los modelos de lenguaje y no se cuantifica en la información disponible.
- No se detallan sesgos conocidos ni limitaciones por idioma más allá de la lista de ocho idiomas soportados.
- La plantilla Jinja menciona elementos de imagen, pero no se confirma que el modelo tenga capacidades de visión; no debe asumirse multimodalidad.
- El repositorio tiene 27,3 GB por incluir varias cuantizaciones; descargar solo el fichero GGUF deseado para evitar consumo innecesario de disco.
- Es una cuantización de terceros (ggufvault), no oficial de LiquidAI; para producción conviene validar la fidelidad frente al modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LFM2.5-8B-A1B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Modelo base upstream: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-Base
- Variantes iQuant: https://huggingface.co/ggufvault/LFM2.5-8B-A1B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
