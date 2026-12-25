# Edge0/Edge0-35B-A3B-preview

## Resumen

Edge0-35B-A3B-preview es un modelo de lenguaje de tipo Mixture of Experts (MoE) disperso, derivado de Qwen/Qwen3.6-35B-A3B y desarrollado por Edge0, disenado para ejecutarse en dispositivos de gama movil con memoria limitada. El checkpoint se distribuye cuantizado a 4 bits e incluye adaptadores LoRA y prerouter entrenados especificamente para el framework de inferencia edge0, que permite la carga de expertos desde almacenamiento SSD bajo demanda.

La propuesta central es reducir la huella de memoria activa a menos de 3 GiB manteniendo un modelo de clase 35B, mediante tres mecanismos: descarga de expertos desde SSD, un prerouter que predice el enrutamiento con un paso de antelacion y adaptadores Recover-LoRA que recuperan la calidad perdida por la cuantizacion. Con 40 capas, 256 expertos (4 activos por token, K=4) y un tamano oculto de 2048, el modelo alcanza 15 tok/s en decodificacion y 140 tok/s en procesamiento de prompts largos.

Es relevante ahora porque demuestra que un LLM de 35B puede ejecutarse en iOS, macOS, Android y Windows con motores nativos de codigo abierto, sin necesidad de GPU dedicada ni de descargar todos los pesos en RAM. El estado es de preview temprana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), 40 capas, 256 expertos, K=4 activos por token, hidden size 2048 |
| Parametros totales | 35B (clase 35B; recuento sin verificar) |
| Parametros activos | 3B (clase A3B, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (int4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (base + `lora_edge0_35b.safetensors` + `prerouter_edge0_35b.safetensors`), libreria mlx |

## Arquitectura y entrenamiento

El modelo es un transformer MoE disperso con 40 capas, 256 expertos y 4 expertos activos por token (K=4), con tamano oculto de 2048. Se distribuye como checkpoint base cuantizado a 4 bits junto con adaptadores LoRA y prerouter separados (sin fusionar), de modo que una base de solo lectura puede servir a varios conjuntos de adaptadores. El entrenamiento de los adaptadores Recover-LoRA se realiza por destilacion (distillation) desde el profesor en FP16, recuperando la mayor parte de la perdida por cuantizacion; segun la model card, el modelo int4 queda a menos de 3.9 puntos de su base fp16.

La innovacion tecnica principal es el framework edge0, que combina tres mecanismos: offload de expertos a SSD (los pesos de expertos se transmiten desde almacenamiento solo cuando el enrutador los selecciona, acotando la memoria pico al conjunto activo y no al numero de parametros), un prerouter entrenado que predice el enrutamiento un paso por delante para solapar la carga de expertos con el forward pass (hasta +59% de throughput en decodificacion, con ganancia creciente segun latencia de almacenamiento, tamano del modelo y anchura K), y los adaptadores Recover-LoRA. El backend es MLX y los motores nativos estan abiertos para iOS, macOS, Android y Windows.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tags conversational).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.6-35B-A3B.
- Inferencia en dispositivo (edge inference) con memoria activa inferior a 3 GiB.
- Ejecucion multiplataforma con motores nativos: iOS, macOS, Android y Windows.
- Carga automatica de base, LoRA y prerouter mediante el framework edge0.
- Capacidades de tool calling, agentes y multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes locales en movil: el modelo cabe en menos de 3 GiB de RAM activa y corre a 15 tok/s, lo que permite un asistente conversacional offline en iOS o Android sin conexion a la nube.
- Procesamiento de documentos largos en escritorio: con 140 tok/s en relleno de prompts largos, es adecuado para resumir o extraer informacion de documentos extensos en macOS o Windows sin GPU dedicada.
- Aplicaciones de privacidad estricta: al ejecutarse completamente en dispositivo, los datos no salen del terminal, lo que encaja en entornos sanitarios, legales o corporativos con requisitos de confidencialidad.
- Prototipado de agentes en portatiles: los motores nativos y la carga automatica de adaptadores permiten desplegar agentes locales sin infraestructura de servidor.
- Inferencia en entornos sin GPU: al depender de almacenamiento SSD y no de VRAM, el modelo puede desplegarse en equipos con CPU y disco rapido.
- Evaluacion de tecnicas de cuantizacion y offload: el checkpoint incluye adaptadores Recover-LoRA y prerouter separados, lo que sirve como caso de estudio reproducible para investigadores en compresion de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de eficiencia: 15 tok/s en decodificacion, 140 tok/s en procesamiento de prompts, menos de 3 GiB de memoria activa, y una diferencia de calidad inferior a 3.9 puntos frente al base fp16.

## Requisitos de hardware

- Memoria activa estimada: menos de 3 GiB (los expertos se transmiten desde SSD bajo demanda; los pesos completos no residen en RAM).
- Tamano del repositorio: 19.7 GB (checkpoint 4-bit mas adaptadores).
- GPU recomendadas: no disponible; el modelo esta disenado para ejecutarse sin GPU dedicada mediante offload a SSD.
- Cabe en dispositivos consumer: si, en telefonos y portatiles de gama media-alta con almacenamiento SSD rapido; la model card indica ejecucion en iOS, macOS, Android y Windows.
- Opciones de despliegue: framework edge0 (backend MLX) con motores nativos open source para iOS, macOS, Android y Windows. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 15 tok/s en decodificacion y 140 tok/s en relleno de prompts; el prerouter aporta hasta +59% de throughput en decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Edge0-35B-A3B-preview | 35B MoE (3B activos) | no disponible | 15 tok/s decod., <3 GiB RAM activa | Apache 2.0 | Hugging Face, ModelScope, motores edge0 |
| Qwen3.6-35B-A3B (base) | 35B MoE | no disponible | no disponible | no disponible | Hugging Face |
| Edge0-8B-A1B-preview | 8B MoE (1B activos) | no disponible | no disponible | no disponible | Hugging Face, ModelScope |

El modelo base Qwen3.6-35B-A3B es el origen arquitectonico; Edge0-8B-A1B-preview es una variante menor del mismo framework, orientada a dispositivos con menos recursos.

## Limitaciones y advertencias

- Estado de preview temprana: la model card lo califica como lanzamiento temprano del pipeline edge0, con checkpoint int4 mas adaptadores LoRA y prerouter.
- El recuento de parametros no esta verificado; no se deben inferir tamano de pesos ni VRAM a partir de el.
- Longitud de contexto e idiomas soportados no disponibles en la informacion proporcionada.
- La calidad depende de la cuantizacion 4-bit; aunque Recover-LoRA reduce la brecha a menos de 3.9 puntos frente a fp16, persiste una perdida frente al modelo en precision completa.
- El rendimiento depende de la latencia del almacenamiento SSD; la model card indica que la ganancia del prerouter crece con la latencia de almacenamiento.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base Qwen3.6-35B-A3B.
- Requiere el framework edge0 y sus motores nativos; no se documenta compatibilidad con otros runners.

## Enlaces

- Hugging Face: https://huggingface.co/Edge0/Edge0-35B-A3B-preview
- Repositorio GitHub: https://github.com/Edge0-AI/edge0
- Licencia: https://github.com/Edge0-AI/edge0/blob/main/LICENSE
- Paper (arXiv): https://arxiv.org/abs/2609.18063
- Web oficial: https://edge0.ai/
- ModelScope: https://www.modelscope.cn/models/Edge0/Edge0-35B-A3B-preview
- Motor iOS: https://github.com/Edge0-AI/edge0/tree/main/ios
- Motor macOS: https://github.com/Edge0-AI/edge0/tree/main/macos
- Motor Android: https://github.com/Edge0-AI/edge0/tree/main/android
- Motor Windows: https://github.com/Edge0-AI/edge0/tree/main/windows
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Variante menor: https://huggingface.co/Edge0/Edge0-8b-a1b-preview
