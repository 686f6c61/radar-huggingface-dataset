# latentport/LPCombine-Qwen3.8-Flash-Next

## Resumen

LPCombine-Qwen3.8-Flash-Next es un artefacto publicado por latentport (Simon P. Villani) que no constituye un modelo de lenguaje completo, sino un componente de combinación de estados para el runtime LatentPort. Se construye sobre el modelo base Qwen/Qwen3.8-Flash-Next y su función es fusionar dos contextos capturados de forma independiente en un único estado reanudable, anexando el contexto derecho a la caché izquierda en ese orden.

El problema que resuelve es la composición de estados de caché (KV/activaciones) entre ejecuciones separadas: permite prellenar un contexto, capturar otro por separado y combinarlos para continuar la decodificación como si se hubieran procesado conjuntamente. Con LatentPort 0.4.11, las nuevas instantáneas almacenan activaciones de embedding de entrada, de modo que la combinación cache-only recupera el contexto derecho cotejando esas activaciones contra la tabla de embeddings del modelo activo.

Es relevante para desarrolladores que construyen pipelines con estado persistente (sesiones largas, agentes multi-turno, reutilización de prefijos) y necesitan reanudar contextos sin reprocesar tokens. El repositorio es minúsculo (0,0 GB) y el recuento real de parámetros en safetensors es de 1.640.960, coherente con un readout FP32 y metadatos, no con los pesos completos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base Qwen/Qwen3.8-Flash-Next); el artefacto es un componente de combinación de estados, no un modelo autónomo |
| Parametros totales | 1.640.960 (safetensors del repositorio); los pesos del modelo base no se incluyen |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo base) |
| Tipos de cuantizacion | BF16, NF4 y GGUF (soportados por el runtime LatentPort) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos del modelo base sujetos a sus términos upstream) |
| Formato de pesos | safetensors (readout FP32 en `model.safetensors`); runtime compatible con GGUF |

## Arquitectura y entrenamiento

El artefacto no entrena un transformer desde cero: opera sobre el modelo base Qwen/Qwen3.8-Flash-Next (revisión fijada 812d96e10a0dd82b69d749e68693698cf6c36daa) y añade un readout FP32 ajustado sobre 24.576 tokens sintéticos contra ese checkpoint BF16 fijado. El readout se almacena en `model.safetensors` y los pines de perfil y checkpoint se registran en `config.json`.

La innovación técnica es el mecanismo de combinación de estados: `combine()` anexa el contexto derecho a la caché izquierda, y en modo cache-only se recupera el contexto derecho cotejando las activaciones de embedding almacenadas contra la tabla de embeddings del modelo activo, sin necesidad de conservar los metadatos de tokens. El runtime NF4 empaqueta proyecciones de expertos enrutados bajo demanda y cachea los pesos activos, lo que sugiere una arquitectura MoE en el modelo base. No se detallan en la información disponible el número de tokens de entrenamiento del modelo base ni el uso de RLHF/DPO.

## Capacidades

- Combinación de dos contextos capturados independientemente en un único estado reanudable.
- Decodificación cache-only en los tres backends (BF16, NF4 y GGUF), recuperando el contexto derecho sin metadatos de tokens.
- Captura de estados con `model.live()` para omitir tokens de replay retenidos.
- Replay de tokens retenidos mediante `model.live(retain_replay=True)`.
- Instalación del resultado en la sesión actual con `session.combine(right)`.
- Combinación de estados guardados desde CLI: `latentport combine LEFT RIGHT OUTPUT --method cache`.
- Soporte de GGUF con offload de capas a CUDA mediante `NativeOptions(library=..., gpu_layers=...)`.
- Hereda del modelo base las capacidades de generación, razonamiento y código, aunque no se documentan en la información disponible.

## Casos de uso

- Sesiones de agente multi-turno con estado persistente: se prellena el contexto de sistema y herramientas una vez (caché izquierda), se captura el contexto de cada turno por separado (caché derecha) y se combinan para continuar sin reprocesar el prefijo completo.
- Reutilización de prefijos en producción: en pipelines de inferencia con instrucciones largas y estables, la combinación evita recalcular el prefill del contexto izquierdo en cada petición.
- Composición de contextos de múltiples fuentes: se captura por separado el contexto de un documento y el de una conversación y se fusionan en orden controlado, útil en sistemas RAG con estado acumulado.
- Reanudación de trabajos interrumpidos: se guardan instantáneas de estado en disco con `latentport combine` y se reanudan sesiones posteriores sin repetir la codificación del contexto.
- Validación de pipelines de decodificación: los artefactos `cache-only-validation.json` y `runtime-validation.json` permiten comprobar recuperación exacta y logits nativos por backend antes de desplegar.
- Despliegue en hardware modesto con GGUF: el backend GGUF con offload parcial a CUDA permite ejecutar la combinación de estados en entornos con VRAM limitada, manteniendo la coherencia de logits frente al append nativo.

## Benchmarks y rendimiento

Los datos de evaluación disponibles son de validación funcional del runtime, no benchmarks de calidad del modelo base.

| Prueba | Backend | Resultado |
|---|---|---|
| Recuperación exacta y logits nativos (cache-only) | BF16 | Coincidencia del siguiente token greedy nativo en 2 de 2 ensayos; guardado/carga de instantánea correctos |
| Recuperación exacta y logits nativos (cache-only) | NF4 | Coincidencia de logits del siguiente token nativo en 1 de 1 ensayos y tras guardado/carga |
| Recuperación exacta y logits nativos (cache-only) | GGUF | Coincidencia de logits del siguiente token nativo en 2 de 2 ensayos y tras guardado/carga |
| HumanEval y GSM8K con prompt dividido entre dos estados | BF16 | 2 de 2 completaciones greedy nativas coincidentes; puntuación 2/2 con `combine()` y 2/2 con prefill nativo |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval completo, GSM8K completo) del modelo base en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el artefacto (1,64 M de parámetros en safetensors); el consumo real lo determina el modelo base Qwen3.8-Flash-Next.
- GPU recomendadas: no disponible; la validación GPU documentada usa el checkpoint Q2_K fijado de ggml-org.
- Compatibilidad con GPU de consumo: el backend GGUF con offload de capas a CUDA permite ajustar el uso de VRAM, aunque no se especifican modelos concretos.
- Despliegue: runtime LatentPort 0.4.11 o superior con extras `bf16`, `nf4` o `gguf`; para GGUF se instala la distribución CPU fijada de llama.cpp b12503 en el primer uso, y el offload a CUDA requiere la librería CUDA b12503 y un recuento de capas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada artefactos comparables de combinación de estados de caché con los que contrastar parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- La operación reproduce el contexto derecho: cada activación almacenada debe corresponder a un token único en el checkpoint activo.
- Las instantáneas antiguas deben recapturarse para obtener la caché de embeddings.
- Cualquier separador deseado debe insertarse antes de la captura.
- Requiere LatentPort 0.4.11 o superior y el mismo modelo, pesos, tokenizador, backend y política de posición en ambos estados de entrada.
- En GGUF, todos los shards de un checkpoint dividido deben mantenerse juntos.
- Los pesos del modelo base están sujetos a sus términos upstream, independientemente de la licencia Apache-2.0 del artefacto.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; dependen del modelo base.
- Idiomas soportados: no disponibles.
- El artefacto no es un modelo autónomo: no puede usarse para generación sin el modelo base y el runtime LatentPort.

## Enlaces

- [Hugging Face: latentport/LPCombine-Qwen3.8-Flash-Next](https://huggingface.co/latentport/LPCombine-Qwen3.8-Flash-Next)
- [Modelo base: Qwen/Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next)
- [Revisión fijada del modelo base](https://huggingface.co/Qwen/Qwen3.8-Flash-Next/tree/812d96e10a0dd82b69d749e68693698cf6c36daa)
- [LatentPort](https://latentport.com)
- [Repositorio en GitHub](https://github.com/LatentPort/latentport)
- [Paquete en PyPI](https://pypi.org/project/latentport/)
- [Checkpoint GGUF Q2_K fijado](https://huggingface.co/ggml-org/Qwen3.8-Flash-Next-GGUF/tree/a3e717e66206086bffa2be26abbbf22e84e93f36)
- [llama.cpp b12503](https://github.com/ggml-org/llama.cpp/releases/tag/b12503)
- [Perfil de Simon P. Villani](https://au.linkedin.com/in/simon-villani)
