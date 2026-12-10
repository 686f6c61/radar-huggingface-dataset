# fzkun/mini-qwen4-moe-160m-GGUF

## Resumen

Mini-Qwen4-MoE-160M es un modelo de lenguaje de pequeno tamano (183,99 millones de parametros totales, 76,67 millones activos) desarrollado por el usuario fzkun. Se presenta como una reimplementacion a escala reducida de la arquitectura Qwen4 con mezcla de expertos (MoE), pensada para experimentacion y despliegue en entornos con recursos muy limitados. El modelo se distribuye en formato GGUF, lo que permite ejecutarlo directamente en llama.cpp y Ollama sin infraestructura adicional.

La arquitectura combina 12 capas con un esquema hibrido que integra Gated DeltaNet, atencion QSA, una capa MoE de 16 expertos y PLE (probablemente "Parallel Layer Experts" o un mecanismo equivalente de expansion de parametros). El entrenamiento se realizo sobre A100 partiendo de MiniMind-3 500M en fase de preentrenamiento, seguido de 600k pasos de SFT, un ciclo completo de DPO y GRPO con CISPO.

Es relevante ahora porque demuestra que es posible empaquetar una arquitectura tipo Qwen4 con MoE en menos de 200 MB de pesos en Q8_0, lo que facilita su uso en pruebas de concepto, docencia y validacion de pipelines de inferencia local. No obstante, su tamano limita severamente sus capacidades reales frente a modelos de varios miles de millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 12 capas con Gated DeltaNet + QSA + MoE de 16 expertos + PLE (Qwen4MoeForCausalLM) |
| Parametros totales | 183.987.152 (183,99 M) |
| Parametros activos | 76,67 M |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 y BF16 (GGUF) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0: 221 MB; BF16: 369 MB) |

## Arquitectura y entrenamiento

El modelo sigue un diseno de transformer hibrido de 12 capas que combina tres mecanismos: Gated DeltaNet (una variante de atencion lineal con estado recurrente), atencion QSA y una capa de mezcla de expertos con 16 expertos y enrutamiento disperso. Adicionalmente incorpora PLE, un componente de expansion de parametros que incrementa la capacidad efectiva sin disparar los parametros activos. El resultado es un modelo con 183,99 M de parametros totales pero solo 76,67 M activos por token, lo que reduce el coste computacional de la inferencia.

El entrenamiento se realizo sobre GPUs A100 y siguio un pipeline por etapas: preentrenamiento sobre MiniMind-3 500M, 600k pasos de ajuste supervisado (SFT), una fase completa de DPO para alineamiento con preferencias y, finalmente, GRPO con CISPO como algoritmo de refuerzo. La model card no detalla el numero exacto de tokens de preentrenamiento ni la composicion del dataset, por lo que estos datos deben considerarse no disponibles.

## Capacidades

- Generacion de texto conversacional en chino e ingles, orientada a dialogos de un solo turno o multi-turno cortos.
- Razonamiento basico y respuesta a preguntas simples; el tamano del modelo limita tareas que requieran cadenas de razonamiento largas.
- Generacion de codigo muy basica, sin garantias de correccion en problemas no triviales.
- Soporte de plantilla conversacional (chat template) integrada en el Modelfile de Ollama.
- Compatibilidad con endpoints de inferencia estandar (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Prototipado rapido de pipelines de inferencia local: sirve para validar integraciones con llama.cpp u Ollama antes de migrar a un modelo mayor, gracias a su peso de 221 MB en Q8_0.
- Docencia y demostraciones de arquitecturas MoE: permite mostrar en un portatil como funciona un enrutador de 16 expertos con parametros activos reducidos.
- Pruebas unitarias de sistemas RAG o de agentes: util como modelo "mock" determinista y ligero para tests de integracion sin coste de GPU.
- Despliegue en dispositivos de borde con memoria muy limitada (Raspberry Pi, moviles, routers): el formato GGUF Q8_0 cabe en menos de 250 MB de RAM.
- Generacion de texto corto en chino e ingles para tareas de clasificacion, etiquetado o respuestas plantilla donde no se requiera alta calidad.
- Experimentacion con tecnicas de alineamiento (DPO, GRPO): el modelo ya incorpora estas fases, por lo que sirve como base para comparar variantes de RLHF a bajo coste.
- Benchmarking de infraestructura: medir latencia y throughput de llama.cpp en hardware modesto con un modelo de referencia reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,5 GB en Q8_0 y 0,5-0,8 GB en BF16, incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; tambien funciona en CPU.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3050, RTX 4090) e incluso en iGPU y CPU moderna.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama mediante el Modelfile incluido, y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera inferencia en tiempo real incluso en CPU, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Mini-Qwen4-MoE-160M | 183,99 M | 76,67 M | no disponible | Apache 2.0 | GGUF |
| MiniMind-3 500M (base de entrenamiento) | ~500 M | no aplica (denso) | no disponible | no disponible | safetensors |
| Qwen2.5-0.5B | ~494 M | no aplica (denso) | 32k (referencia publica) | Apache 2.0 | safetensors, GGUF |

La comparativa con MiniMind-3 y Qwen2.5-0.5B es orientativa: no se dispone de datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa. En terminos de tamano, Mini-Qwen4-MoE-160M es aproximadamente un tercio de Qwen2.5-0.5B en parametros totales, lo que se traduce en menor calidad esperada pero tambien en menor huella de memoria.

## Limitaciones y advertencias

- Modelo de muy bajo numero de parametros: alta probabilidad de alucinaciones, errores factuales y respuestas incoherentes en tareas complejas.
- Capacidad multilingue limitada a chino e ingles; no se garantiza un rendimiento aceptable en castellano.
- Longitud de contexto no documentada; no se recomienda su uso en conversaciones o documentos largos.
- Sin soporte documentado de tool calling, agentes o modos de razonamiento extendido.
- Sesgos: al entrenarse sobre MiniMind-3 y datos no especificados, puede reproducir sesgos de esos corpus; no se han publicado evaluaciones de sesgo.
- Aunque la licencia es Apache 2.0 (permite uso comercial), la ausencia de benchmarks y de garantias de calidad desaconseja su uso en produccion con usuarios finales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de un modelo recien publicado y sin validacion comunitaria.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/fzkun/mini-qwen4-moe-160m-GGUF
- Modelo base: https://huggingface.co/fzkun/mini-qwen4-moe-160m
- Repositorio llama.cpp (runtime compatible): https://github.com/ggml-org/llama.cpp
- Ollama (runtime compatible): https://ollama.com
