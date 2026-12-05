# geoffsym/Naphula_Goetia-26B-A4B-v1.7-basalt

## Resumen

Naphula_Goetia-26B-A4B-v1.7-basalt es un empaquetado en formato Basalt del modelo Goetia-26B-A4B-v1.7, un transformer de mezcla de expertos (MoE) de la familia Gemma 4 desarrollado por el usuario Naphula y empaquetado por geoffsym. El paquete aplica cuantización NVFP4 a los expertos enrutados y FP8 a la atención, MLP y cabeza de salida, e incorpora un modelo drafter de decodificación especulativa (google/gemma-4-26B-A4B-it-assistant). El resultado es un artefacto de 16,0 GB (17,2 GB de repositorio) pensado para servirse con el runtime Basalt.

La particularidad principal es que se trata de un pack solo texto: el merge upstream eliminó el codificador de visión, por lo que no incluye torre visual y debe servirse con la opción `--no-vision`. El modelo está orientado a despliegue en GPUs NVIDIA Blackwell (arquitectura `sm_120`) con Basalt 0.6.0 o superior, lo que restringe su uso a hardware relativamente reciente.

El interés actual del artefacto reside en su estrategia de compresión agresiva combinada con decodificación especulativa: según la verificación del autor, alcanza 1722,6 t/s en prefill y 109,4 t/s en generación sobre una RTX 5060 Ti de 16 GB con una ventana de contexto declarada de 262 144 tokens, lo que lo sitúa como una opción de inferencia local de alta eficiencia para modelos MoE de ~26B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Gemma 4), solo texto, sin torre de visión |
| Parametros totales | 26B (según nomenclatura del modelo base) |
| Parametros activos | A4B (aproximadamente 4B activos, según nomenclatura) |
| Longitud de contexto | 262 144 tokens (configuración verificada por el autor con `--max-context 262144`) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados, FP8 en atención/MLP/head, KV cache en fp16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (pack `.basalt`, 16,0 GB), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de la familia Gemma 4 con 26B parámetros totales y aproximadamente 4B activos por token, según la nomenclatura "26B-A4B". El pack Basalt conserva la topología del modelo original pero aplica cuantización mixta: los expertos enrutados se almacenan en NVFP4 (formato de 4 bits a nivel de bloque para Blackwell) mientras que las capas de atención, MLP y la cabeza de salida se mantienen en FP8. Esta combinación busca reducir el peso en memoria sin degradar en exceso las componentes más sensibles.

El artefacto incorpora además un drafter de decodificación especulativa, google/gemma-4-26B-A4B-it-assistant, que permite generar varios tokens candidatos por paso y validarlos con el modelo principal. El autor reporta una tasa de aceptación del 61,5 % en la verificación. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de datos ni si hubo fases de RLHF o DPO, ya que la model card del pack no los detalla. Tampoco se documenta ninguna innovación de atención más allá de la propia arquitectura Gemma 4.

## Capacidades

- Generación de texto en modo solo texto: el pack no incluye torre de visión, por lo que no procesa imágenes.
- Razonamiento y generación de lenguaje natural heredados del modelo base Goetia-26B-A4B-v1.7.
- Decodificación especulativa integrada mediante el drafter gemma-4-26B-A4B-it-assistant, con aceptación reportada del 61,5 %.
- Ventana de contexto larga: hasta 262 144 tokens en la configuración verificada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, function calling y razonamiento multi-paso en agentes: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: el pack cabe en 16 GB de VRAM (11,21 GiB reportados) en una RTX 5060 Ti, lo que permite ejecutar un MoE de 26B en hardware de gama media-alta con cuantización NVFP4.
- Procesamiento de documentos largos: con 262 144 tokens de contexto se pueden ingerir contratos, informes o bases de código extensas en una sola pasada sin troceado.
- Generación de texto de alta velocidad en local: los 109,4 t/s de generación reportados lo hacen adecuado para asistentes interactivos con baja latencia percibida.
- Servicio de chat multi-turno con contexto persistente: la ventana larga y la KV cache en fp16 permiten mantener historiales extensos sin recortes agresivos.
- Prototipado de pipelines de razonamiento sobre hardware Blackwell: útil para evaluar modelos MoE cuantizados en flujos de agentes antes de migrar a despliegues mayores.
- Evaluación comparativa de cuantización NVFP4 frente a FP8/FP16: el pack sirve como referencia para medir la pérdida de calidad de NVFP4 en expertos enrutados.
- Despliegue en estaciones de trabajo con una sola GPU: al requerir solo 11,21 GiB de VRAM y 11,03 GiB de RAM, encaja en equipos con una RTX 5060 Ti o superior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor solo reporta métricas de inferencia:

| Metrica | Valor | Hardware |
|---|---|---|
| Prefill (PP) | 1722,6 t/s | RTX 5060 Ti 16 GB |
| Generación (TG) | 109,4 t/s | RTX 5060 Ti 16 GB |
| Aceptación del drafter | 61,5 % | RTX 5060 Ti 16 GB |
| VRAM utilizada | 11,21 GiB | RTX 5060 Ti 16 GB |
| RAM utilizada | 11,03 GiB | RTX 5060 Ti 16 GB |

## Requisitos de hardware

- VRAM estimada: 11,21 GiB en la configuración verificada (contexto 262 144, KV en fp16, sin visión).
- RAM del sistema: 11,03 GiB en la misma configuración.
- GPU recomendadas: NVIDIA Blackwell con `sm_120` (por ejemplo, RTX 5060 Ti, RTX 5070, RTX 5080, RTX 5090). No es compatible con arquitecturas anteriores según los requisitos del runtime.
- Cabe en GPU de consumo: sí, verificado en RTX 5060 Ti de 16 GB.
- Opciones de despliegue: exclusivamente el runtime Basalt (versión 0.6.0 o superior), con las opciones `--max-context 262144 --kv fp16 --no-vision`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1722,6 t/s en prefill y 109,4 t/s en generación sobre RTX 5060 Ti 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Naphula_Goetia-26B-A4B-v1.7-basalt | 26B (A4B) | 262 144 | Basalt NVFP4/FP8 | Apache 2.0 | NVIDIA Blackwell |
| Naphula/Goetia-26B-A4B-v1.7 (base) | 26B (A4B) | no disponible | safetensors (presumible) | no disponible | no disponible |
| jesdga/Gemma-4-Basalt | 26B (A4B) | no disponible | Basalt NVFP4/FP8 | no disponible | NVIDIA Blackwell |

La comparativa con alternativas de la misma categoría (otros MoE de ~26B en formato cuantizado) no está disponible en la información proporcionada, ya que no se aportan datos de rendimiento de calidad ni de otros packs comparables más allá del Gemma-4-Basalt del mismo autor de runtime.

## Limitaciones y advertencias

- Modelo solo texto: no procesa imágenes; debe servirse con `--no-vision` y cualquier caso de uso multimodal queda fuera de alcance.
- Compatibilidad restringida: requiere Basalt 0.6.0 o superior y GPU NVIDIA Blackwell (`sm_120`); no funciona en GPUs Ampere, Ada ni en hardware no NVIDIA.
- Sin benchmarks de calidad publicados: no hay evidencia en la información disponible sobre MMLU, HumanEval u otras métricas, por lo que la calidad real frente al modelo base no está cuantificada.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Idiomas soportados no documentados: no se puede confirmar el rendimiento en castellano ni en otros idiomas.
- Sesgos: no se documentan sesgos conocidos en la model card.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el drafter pueden tener condiciones adicionales no detalladas en la información disponible.
- Cuantización NVFP4 en expertos: puede introducir degradación de calidad respecto al modelo en precisión completa, no cuantificada por el autor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de usuarios muy reducido y poca validación externa.
- Fecha de creación futura (2026-12-05) en los metadatos: conviene verificar la integridad del artefacto mediante el SHA-256 indicado (`244d2f20bff4453b932c236ee44ae54486aca4faac41e23bd47ce939732cd1d7`).

## Enlaces

- Hugging Face del pack: https://huggingface.co/geoffsym/Naphula_Goetia-26B-A4B-v1.7-basalt
- Modelo base: https://huggingface.co/Naphula/Goetia-26B-A4B-v1.7
- Pack de referencia Gemma-4-Basalt: https://huggingface.co/jesdga/Gemma-4-Basalt
- Drafter: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentación de Basalt para Gemma 4: https://github.com/jesdga95/basalt/blob/main/docs/models/gemma4.md
