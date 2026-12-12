# DevHunterAI/Cakir-1B-A150M-Instruct

## Resumen

Cakir-1B-A150M-Instruct (Çakır) es la variante ajustada por instrucciones del modelo base Cakir-1B-A150M-Base, un modelo de lenguaje híbrido de nivel de byte (tokenizer-free) para turco, desarrollado por DevHunterAI como proyecto de investigación independiente. Su interés principal no reside en la calidad conversacional, sino en la arquitectura que demuestra: combina Byte Latent Transformer, un híbrido Mamba2/GQA, mezcla de expertos dispersa (MoE) y un bucle latente tipo Ponder, eliminando por completo el tokenizador (entrada y salida en bytes UTF-8 crudos).

El modelo totaliza aproximadamente 1,13B de parámetros, de los cuales solo unos 153M están activos por token gracias a un MoE disperso con top-1 de 16 expertos. La longitud de contexto es de 3072 bytes, estructurados como 512 parches de 6 bytes. El preentrenamiento se realizó sobre unos 3B tokens (~12GB) de texto turco, y el ajuste por instrucciones empleó aproximadamente 59.000 diálogos nativos en turco junto con paquetes sintéticos de identidad y memoria episódica.

Es relevante ahora porque explora una vía poco común en modelos de este tamaño: prescindir del tokenizador y usar una arquitectura híbrida SSM/atención con MoE, lo que permite estudiar el comportamiento de modelos de byte a pequeña escala con un coste de inferencia reducido por token activo. El propio autor lo posiciona honestamente como un artefacto de investigación, no como un chatbot de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte Latent Transformer + híbrido Mamba2/GQA + MoE disperso + bucle latente tipo Ponder |
| Parametros totales | ~1,13B |
| Parametros activos | ~153M (MoE disperso, top-1 de 16 expertos) |
| Longitud de contexto | 3072 bytes (512 parches × 6 bytes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch (`.pt`); no disponible en safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un híbrido poco convencional: un Byte Latent Transformer que opera directamente sobre bytes UTF-8 agrupados en parches de 6 bytes, combinado con capas Mamba2 y atención con query grouping (GQA), una capa MoE dispersa que activa 1 de 16 expertos por token y un bucle latente de estilo Ponder. Al no existir tokenizador, la interfaz es byte a byte, lo que evita problemas de vocabulario y permite tratar cualquier secuencia UTF-8, a costa de secuencias más largas en bytes.

El preentrenamiento usó aproximadamente 3B tokens (~12GB) del corpus turco hasankursun/turkish-corpus-100b. El ajuste por instrucciones (SFT v2) se diseñó de forma conservadora tras un primer intento (SFT v1) con datos traducidos automáticamente que borró el conocimiento del modelo base. La receta final combinó 4.440 diálogos de serhatkagans/turkish-chat-sft-v3, 54.561 diálogos de MarulAI/Marul-SFT-TR (filtrando trazas de razonamiento, diálogos de uso de herramientas y respuestas de más de ~1500 bytes), un paquete sintético de identidad y smalltalk (~940 diálogos) y un paquete de memoria episódica (~940 diálogos, ~373 plantillas únicas). La técnica clave fue el replay mixing: el 40% de cada lote de entrenamiento provenía del corpus de preentrenamiento original, lo que preservó el conocimiento base (por ejemplo, sigue respondiendo "Ankara" a la capital de Turquía). La deriva de pesos mediana respecto al base fue de ~2,1%, y se aplicó una micro-pasada final de ~95 pasos con LR 2e-5 sobre el paquete episódico.

## Capacidades

- Generación de texto conversacional corto en turco, con cumplimiento fiable de la plantilla de chat (`### Kullanıcı:` / `### Çakır:`).
- Conocimiento del mundo preservado del preentrenamiento gracias al replay mixing (preguntas factuales básicas como la capital de Turquía).
- Memoria episódica en conversación: recuerdo de datos aportados por el usuario (nombre, ciudad, trabajo, mascota, equipo, comida) y respuestas negativas del tipo "no me lo has dicho, no lo sé" para evitar confabulación.
- Identidad consistente como Çakır, desarrollado por DevHunterAI, y respuestas preparadas a preguntas habituales (cómo estás, cuéntame un chiste, qué puedes hacer).
- Interfaz byte-level sin tokenizador: acepta y emite bytes UTF-8 crudos.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (las trazas de razonamiento se excluyeron del entrenamiento).

## Casos de uso

- Investigación en modelos tokenizer-free: estudiar el comportamiento de un Byte Latent Transformer con MoE a escala pequeña, comparando su calidad y eficiencia frente a modelos con tokenizador en turco.
- Experimentos de arquitecturas híbridas SSM/atención: evaluar el rendimiento de Mamba2 + GQA + bucle latente Ponder en tareas de generación causal con contexto de 3072 bytes.
- Prototipado de asistentes conversacionales en turco: para demos y pruebas de concepto donde se prioriza la conformidad de formato y respuestas cortas sobre la profundidad, usando temperatura baja (0,4) y `best_of` para mejorar la fluidez.
- Evaluación de técnicas de ajuste conservador: replicar la receta de replay mixing (40% del lote desde el corpus base) y medir la retención de conocimiento frente a ajustes sin replay.
- Estudio de memoria episódica en modelos pequeños: analizar cómo un paquete sintético de ~940 diálogos enseña recuerdo de datos del usuario y respuestas de "no lo sé" sin confabular.
- Benchmarking de inferencia byte-level: medir latencia y deriva de generación libre frente a generación con rescoring (`best_of`) en hardware consumer, dado el bajo número de parámetros activos (~153M).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con ~1,13B parámetros totales, en fp16 rondaría los 2,3GB de pesos, más overhead de activaciones y del bucle latente.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU consumer con 8GB o más debería alojar el modelo en fp16.
- Cabe en GPU consumer: probablemente sí (RTX 3060/4060 en adelante), aunque no hay confirmación oficial.
- Opciones de despliegue: carga mediante el paquete `Cakir` (`CakirByteLM`, `CakirConfig`) con PyTorch; requiere `mamba_ssm` o, en su defecto, la variable `CAKIR_FORCE_NAIVE=1` para el backend naive (por ejemplo, en Windows). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor advierte que `best_of` multiplica el tiempo de generación por N (recomienda `best_of=2` como compromiso).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokenizador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cakir-1B-A150M-Instruct | ~1,13B totales / ~153M activos | 3072 bytes | No (byte-level) | MIT | Hugging Face (checkpoint .pt) |
| Cakir-1B-A150M-Base | ~1,13B totales / ~153M activos | 3072 bytes | No (byte-level) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El propio autor lo describe como un artefacto de investigación, no como un chatbot de producción; la capacidad conversacional es real pero limitada e inconsistente.
- La generación libre a nivel de byte a esta escala deriva con facilidad; se recomienda `best_of` con rescoring teacher-forced y `no_repeat_ngram=10` para evitar bucles degenerados.
- Contexto muy corto (3072 bytes), insuficiente para documentos largos o conversaciones extensas.
- Solo soporta turco; no hay capacidades multilingües documentadas.
- Riesgo de alucinación y confabulación, mitigado parcialmente por el paquete episódico de ejemplos negativos, pero no eliminado.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse con corpus turcos, puede heredar sesgos de esas fuentes.
- Licencia MIT, que permite uso comercial, pero sin garantías de calidad para producción.
- Requiere el paquete `Cakir` y dependencias específicas (`mamba_ssm` o backend naive); no hay formatos estándar (safetensors, GGUF) ni integración con servidores de inferencia habituales.
- El tamaño del repositorio es de 0.0 GB en el momento de la consulta, lo que puede indicar que los pesos no están disponibles públicamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DevHunterAI/Cakir-1B-A150M-Instruct
- Modelo base: https://huggingface.co/DevHunterAI/Cakir-1B-A150M-Base
- Dataset de preentrenamiento: https://huggingface.co/datasets/hasankursun/turkish-corpus-100b
- Dataset SFT: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v3
- Dataset SFT: https://huggingface.co/datasets/MarulAI/Marul-SFT-TR
