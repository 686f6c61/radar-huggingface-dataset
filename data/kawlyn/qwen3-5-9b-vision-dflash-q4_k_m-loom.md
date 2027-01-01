# Kawlyn/qwen3.5-9b-vision-dflash-q4_k_m-loom

## Resumen

Qwen3.5-9B Vision + DFlash2 es un paquete compilado para HRX Loom (v0.3.0) que empaqueta los pesos Qwen3.5-9B en cuantizacion Q4_K_M (7,48 GB), un borrador de decodificacion especulativa DFlash2 (profundidad 3) y un proyector de vision en F16. Lo publica el usuario Kawlyn en Hugging Face y esta pensado para servir el modelo en GPU AMD de consumo (RDNA3 y RDNA4) mediante Loom Serve y Lemonade Server.

El modelo base, Qwen/Qwen3.5-9B, es una arquitectura hibrida Gated DeltaNet de aproximadamente 9.000 millones de parametros con capacidades multimodales (vision). El interes del bundle es que consolida en un unico repositorio los tres componentes necesarios para inferencia multimodal acelerada, con resultados medidos e verificados en una AMD Radeon RX 9070 XT (16 GB, gfx1201): 219,6 tok/s en decodificacion de codigo y 154,2 tok/s en texto tipo ensayo, frente a 80,7 y 76,8 tok/s con ROCm o 89,4 y 87,9 tok/s con Vulkan sobre el mismo GGUF base.

Es relevante ahora por su enfoque en el stack AMD abierto (son los tag rdna4, rdna3, amdgpu) y por la decodificacion especulativa con paridad exacta de tokens en modo codicioso frente al modelo base, lo que permite multiplicar el rendimiento sin degradar la salida. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Gated DeltaNet (Qwen3.5-9B), con proyector de vision F16 y borrador DFlash2 |
| Parametros totales | 9B nominalmente (metadatos del Hub: 1.470.621.184 parametros de pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | ~22,5K como techo de Loom con DFlash2; preset chat de 16K (rows=4); una definicion de 64K falla el registro |
| Tipos de cuantizacion | Q4_K_M (formato GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF empaquetado en bundle HRX Loom; incluye borrador DFlash2 y proyector de vision F16 |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-9B, una arquitectura hibrida Gated DeltaNet. Sobre ella, este repositorio no reentrena pesos: compila un bundle de Loom v0.3.0 con la cuantizacion Q4_K_M, el borrador de decodificacion especulativa DFlash2 con profundidad de borrador 3 y el proyector de vision en F16. El resultado es un paquete unico de 7,48 GB (7,5 GB de tamano de repositorio) que Loom Serve y Lemonade Server cargan directamente para inferencia multimodala.

La innovacion tecnica principal es la decodificacion especulativa DFlash2 con paridad exacta de tokens en modo codicioso frente al modelo base (verificado en todas las sondas). DFlash2 requiere epocas agrupadas (pooled epochs), lo que limita el contexto a ~22,5K en Loom. Las ganancias de decodificacion reportadas frente a la variante sin borrador (la gemela sin DFlash2) son del +45% en RX 9070 XT, +20% en Legion Go Z1E y +60% en iGPU 780M. No se aportan datos sobre el numero de tokens de entrenamiento, composicion del dataset ni etapas de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto multimodal: el bundle incluye proyector de vision F16 y pasa 6/6 controles de vision en RX 9070 XT, 780M y Z1E.
- Decodificacion especulativa con DFlash2 (profundidad 3) para acelerar la generacion sin cambiar la salida en modo codicioso.
- Soporte de JSON y tool calling: 8/8 en la suite de usabilidad reportada.
- Seguimiento de instrucciones: 10/10 en IFEval (Instruction-Following Evaluation).
- Recuperacion de contexto: 6/6 en mini Needle in a Haystack (NIAH).
- Concurrencia: N=4 con 245 tok/s agregados en RX 9070 XT.
- Modo "thinking" con 0 fugas de etiquetas think en las pruebas reportadas.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Capacidades de agentes y razonamiento multi-paso: no documentadas explicitamente; el soporte de tool calling y JSON sugiere uso en pipelines, pero no hay evaluacion publicada.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con el preset chat de 16K tokens, que cabe en los 16 GB de una RX 9070 XT y en GPUs de consumo AMD; el soporte 10/10 en IFEval indica buen seguimiento de instrucciones en produccion.
- Generacion de codigo asistida: con 219,6 tok/s en decodificacion de codigo, encaja en editores y asistentes interactivos; el tool calling 8/8 permite integrarlo en flujos que invocan herramientas.
- Procesamiento de documentos con imagenes: el proyector de vision F16 permite extraer texto de capturas, escaneos o facturas; el mini NIAH 6/6 avala la recuperacion de datos enterrados en contexto largo.
- Pipelines de CI/CD con salidas JSON: el 8/8 en JSON/Tools habilita validacion de respuestas estructuradas y agentes de revision automatizada.
- Despliegue en portatiles con GPU integrada: la variante con DFlash2 sube el rendimiento un +60% en iGPU 780M y un +20% en Legion Go Z1E, lo que la hace viable para prototipado local sin GPU dedicada.
- Servicio multi-usuario de bajo coste: con concurrencia N=4 a 245 tok/s agregados en RX 9070 XT, sirve una pequena flota de usuarios con latencias estables.
- Investigacion reproducible en hardware AMD: el bundle documenta cifras exactas frente a ROCm b12973 y Vulkan b12973 sobre el mismo GGUF base, lo que ayuda a comparar backends en equipos de consumo.

## Benchmarks y rendimiento

| Metrica | RX 9070 XT (Loom + DFlash2) | ROCm b12973 | Vulkan b12973 |
|---|---|---|---|
| Decodificacion codigo (tok/s) | 219,6 | 80,7 | 89,4 |
| Decodificacion ensayo (tok/s) | 154,2 | 76,8 | 87,9 |
| Prefill 1K (tok/s) | 5.721 | no disponible | no disponible |
| Usabilidad (JSON/Tools + IFEval) | 18/18 (8/8 + 10/10) | no disponible | no disponible |
| Fugas de etiquetas think | 0 | no disponible | no disponible |
| mini NIAH | 6/6 | no disponible | no disponible |
| Concurrencia N=4 (tok/s agregados) | 245 | no disponible | no disponible |
| Vision (controles) | 6/6 | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el bundle ocupa 7,48 GB en disco (Q4_K_M + borrador DFlash2 + proyector F16); no cabe en tarjetas de 8 GB segun la model card, que recomienda la gemela sin borrador para ese caso.
- GPU verificada: AMD Radeon RX 9070 XT (16 GB, gfx1201, RDNA4).
- Otras plataformas probadas: Legion Go Z1E y 780M (RDNA3), ademas de una flota de 4 dispositivos.
- Caben en GPU de consumo? Si, en RDNA4 y RDNA3 con al menos 16 GB de VRAM; no en tarjetas de 8 GB.
- Opciones de despliegue: Lemonade Server (`lemonade pull Kawlyn/qwen3.5-9b-vision-dflash-q4_k_m-loom`), HRX Loom v0.3.0 / Loom Serve. Protocolos: ROCm y Vulkan mencionados como linea base comparativa.
- Latencia y throughput: 219,6 tok/s codigo y 154,2 tok/s ensayo en decodificacion; 5.721 tok/s en prefill de 1K; 245 tok/s agregados con N=4 en RX 9070 XT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B Vision + DFlash2 (este bundle) | 9B (metadatos: ~1.470 M en pesos) | ~22,5K (preset 16K) | 219,6 tok/s codigo en RX 9070 XT | Apache 2.0 | Hugging Face (Kawlyn) |
| Qwen3.5-9B base (GGUF Q4_K_M) | 9B | no disponible en esta ficha | 80,7-89,4 tok/s codigo en RX 9070 XT segun backend | Apache 2.0 | Hugging Face (Qwen) |
| Variante gemela sin DFlash2 | 9B | no disponible en esta ficha | Del orden de un 45% menos en 9070 XT (-20% en Z1E, -60% en 780M) | Apache 2.0 | Repositorio de Kawlyn |

Otros modelos comparables de la misma categoria: no disponible en la informacion suministrada.

## Limitaciones y advertencias

- La decodificacion especulativa con DFlash2 exige epocas agrupadas que Loom limita a ~22,5K de contexto; una definicion de 64K no supera el registro. Usar el preset chat de 16K.
- No cabe en tarjetas de 8 GB; en ese caso hay que usar la variante sin borrador.
- El repositorio es un paquete compilado para HRX Loom v0.3.0 y Lemonade Server; no es un GGUF generico para cualquier runtime.
- Los metadatos del Hub declaran 1.470.621.184 parametros de pesos completos frente a los "9B nominales" del nombre, lo que puede inducir a confusion sobre el tamano real del modelo.
- No se han documentado sesgos, riesgos de alucinacion ni cobertura idiomatica en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion; el modelo base Qwen/Qwen3.5-9B deberia revisarse por si anade restricciones adicionales.
- Las cifras de rendimiento se midieron en una RX 9070 XT concreta; el comportamiento en otras GPU puede diferir.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kawlyn/qwen3.5-9b-vision-dflash-q4_k_m-loom
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Informe interactivo de benchmarks: https://lemoncream.paniclab.org/
