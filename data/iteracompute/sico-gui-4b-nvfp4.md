# IteraCompute/Sico-GUI-4B-NVFP4

## Resumen

Sico-GUI-4B-NVFP4 es una cuantización en formato NVFP4 (W4A16) del modelo multimodal microsoft/Sico-GUI-4B, un agente GUI para Android de 4B parámetros desarrollado por Microsoft y entrenado mediante un proceso de Data-Model Co-Evolution en bucle cerrado sobre Qwen3.5-4B. La versión NVFP4 la publica IteraCompute, que comprime los pesos del backbone lingüístico a FP4 E2M1 con escalas FP8-E4M3 por bloque, manteniendo en BF16 nativo el encoder de visión, las puertas de estado recurrente DeltaNet y los embeddings atados.

El resultado es un checkpoint de 3,68 GiB (frente a 8,46 GiB en BF16, una reducción del 56,5 %) con una SQNR media de 20,456 dB, pensado para ejecutarse en GPUs de 8 a 12 GB con margen suficiente para el KV-cache de trayectorias multi-pantalla. Es relevante porque permite desplegar un agente de computer-use móvil en hardware de consumo y en flotas de múltiples dispositivos, con licencia MIT y artefactos de verificación completos (SHA256SUMS, quantization-run.json).

La arquitectura combina atención completa con capas Gated DeltaNet recurrentes, un encoder de visión de 24 bloques y un vocabulario atado de 248.320 tokens. El modelo está orientado a la interacción con interfaces Android: grounding de píxeles, generación de acciones estructuradas y memoria de estado a lo largo de tareas de varios pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido multimodal con capas Gated DeltaNet recurrentes y atención completa; backbone Qwen3.5-4B con encoder de visión de 24 bloques y merger |
| Parametros totales | 4B (según el nombre del modelo base; recuento no verificado en la información disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (FP4 E2M1, group_size=16, escalas FP8-E4M3 por bloque, weight_global_scale compartido y fusionado); BF16 nativo en visión, puertas DeltaNet, embeddings atados y RMSNorms |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | Safetensors con compressed-tensors; librería vllm |

## Arquitectura y entrenamiento

El modelo base microsoft/Sico-GUI-4B se construye sobre Qwen/Qwen3.5-4B y se entrena mediante un esquema de Data-Model Co-Evolution en bucle cerrado, orientado específicamente a la interacción con interfaces Android. La arquitectura es híbrida: alterna capas de atención completa con capas Gated DeltaNet recurrentes, lo que reduce el coste de memoria del estado a lo largo de trayectorias largas. El componente visual consta de 24 bloques de encoder más un merger, con 297 tensores en total, y el modelo emplea un vocabulario atado de 248.320 tokens.

La cuantización de IteraCompute afecta a las 200 matrices lineales 2D pesadas del backbone lingüístico: 32 bloques Dense MLP (96 matrices), 24 capas Gated DeltaNet (72 matrices: in_proj_qkv, in_proj_z, out_proj) y 8 capas de atención completa (32 matrices: q/k/v/o_proj). Todas ellas pasan a NVFP4 E2M1 con group_size=16 y escalas FP8-E4M3 por bloque, con weight_global_scale compartido y fusionado en los grupos (gate_proj, up_proj), (q_proj, k_proj, v_proj) e (in_proj_qkv, in_proj_z) para alinearse con vLLM. Se protegen en BF16 nativo 297 tensores del encoder de visión, 24 puertas de estado recurrente DeltaNet (in_proj_a, in_proj_b, conv1d, A_log, dt_bias, norm), los embeddings atados y las RMSNorms. El artefacto se construyó desde el commit fijado 957a5a826427f933853282d9ae7a0bfe83120ada del modelo base, con validación estructural previa y sumas SHA256 publicadas.

## Capacidades

- Generación de texto y razonamiento multimodal sobre capturas de pantalla.
- Comprensión de imagen y texto (pipeline image-text-to-text), con grounding de píxeles para localizar iconos, etiquetas y coordenadas en interfaces Android.
- Generación de acciones estructuradas para control de dispositivo: clics, escrituras, gestos y navegación entre pantallas.
- Soporte de agentes y razonamiento multi-paso, con memoria de estado recurrente a través de capas Gated DeltaNet para mantener el historial de tareas en flujos largos.
- Capacidades multilingües limitadas a inglés y chino.
- Integración con tool calling y function calling en el sentido de acciones estructuradas del agente GUI (no se documenta un esquema genérico de herramientas en la información disponible).
- Modo de pensamiento (etiquetas think) no documentado en la información disponible.
- Capacidad de visión: sí, mediante encoder de 24 bloques mantenido en BF16.
- Capacidad de audio: no disponible.

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el modelo puede recibir capturas de pantalla sucesivas y emitir acciones estructuradas para recorrer flujos de UI, gracias a su grounding de píxeles y a la memoria de estado DeltaNet que conserva el contexto entre pantallas.
- Agente de asistencia en dispositivo móvil: integrado en un harness local, el modelo interpreta la pantalla actual y decide el siguiente paso en tareas como configuración de ajustes, gestión de notificaciones o navegación por menús, con la ventaja de caber en GPUs de 8 a 12 GB.
- Despliegue en flotas de dispositivos: la reducción a 3,68 GiB permite ejecutar instancias concurrentes en un solo servidor con GPU de gama media, sirviendo a varios dispositivos Android simultáneamente mediante vLLM.
- Investigación en computer-use agents: el checkpoint cuantizado sirve como banco de pruebas para estudiar el impacto de la cuantización FP4 en tareas de grounding y planificación multi-paso, con métricas de fidelidad (SQNR de 20,456 dB) y artefactos reproducibles.
- Automatización de tareas repetitivas de back-office móvil: extracción de datos de pantallas, rellenado de formularios y verificación de estados en aplicaciones empresariales, aprovechando el soporte bilingüe inglés/chino.
- Prototipado en estaciones de trabajo con RTX 5080 o RTX 5090: el formato NVFP4 está optimizado para arquitectura Blackwell, lo que permite iterar localmente sobre políticas de agente sin depender de infraestructura en la nube.
- Evaluación comparativa NVFP4 frente a MXFP4: al existir un gemelo Sico-GUI-4B-MXFP4 del mismo autor, el par permite medir diferencias de fidelidad y rendimiento entre ambos formatos en el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, tasas de éxito en Android) en la información disponible. Los únicos datos de rendimiento publicados son métricas de fidelidad de cuantización:

| Metrica | Valor |
|---|---|
| SQNR media (matrices lineales) | 20,456 dB |
| SQNR mínima | 20,43 dB |
| Tamano de safetensors (NVFP4) | 3,68 GiB (3,95 GB) |
| Tamano de safetensors (BF16, referencia) | 8,46 GiB (9,08 GB) |
| Reduccion de VRAM vs BF16 | 56,5 % |
| Tensores en BF16 nativo | 297 del encoder de visión, 24 puertas DeltaNet, embeddings atados y RMSNorms |
| Matrices cuantizadas a NVFP4 | 200 (96 MLP, 72 DeltaNet, 32 atención completa) |

## Requisitos de hardware

- VRAM estimada para inferencia: 3,68 GiB de pesos en NVFP4; con KV-cache para trayectorias multi-pantalla, el objetivo práctico es una GPU de 8 a 12 GB.
- GPU recomendadas: RTX 5090 y RTX 5080 (arquitectura Blackwell, soporte nativo NVFP4); el modelo base en BF16 requiere 12 a 16 GB y queda ajustado con KV-cache de múltiples capturas.
- Cabe en GPU de consumo: sí, en GPUs de 8 a 12 GB con el checkpoint NVFP4; en BF16 no cabe cómodamente en 8 GB.
- Opciones de despliegue: vLLM (librería declarada del repo, con escalas alineadas a vLLM); no se documentan soportes para llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.
- Nota de compatibilidad: el formato NVFP4 está orientado a Blackwell; para Hopper, Ampere o ROCm el autor remite al gemelo MXFP4 (W4A4 en Blackwell, Marlin en Hopper/Ampere, ROCm).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Sico-GUI-4B-NVFP4 | 4B (no verificado) | No disponible | NVFP4 W4A16, 3,68 GiB | MIT | Hugging Face, vLLM |
| microsoft/Sico-GUI-4B (base) | 4B (no verificado) | No disponible | BF16, 8,46 GiB | MIT | Hugging Face |
| IteraCompute/Sico-GUI-4B-MXFP4 | 4B (no verificado) | No disponible | MXFP4, 3,58 GiB, SQNR 18,974 dB | MIT | Hugging Face |
| Qwen/Qwen3.5-4B (backbone) | 4B (no verificado) | No disponible | BF16 | No disponible en la información | Hugging Face |

La comparativa se limita a variantes del mismo modelo base y a su backbone, ya que la información disponible no incluye otros agentes GUI comparables con datos verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar entrenado sobre interfaces Android y datos en inglés y chino, es previsible un sesgo hacia esos idiomas y hacia patrones de UI de Android.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas de grounding de píxeles, una coordenada incorrecta puede provocar acciones erróneas sobre el dispositivo.
- Limitaciones de contexto e idioma: solo inglés y chino; la longitud de contexto no está documentada, lo que impide planificar trayectorias que superen un número desconocido de pantallas.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero el modelo base es de Microsoft y conviene conservar la atribución correspondiente.
- Caveats para producción: el formato NVFP4 depende de hardware Blackwell para rendimiento nativo; en otras arquitecturas hay que usar el gemelo MXFP4 o el modelo base en BF16. El recuento de parámetros no está verificado y el repo tiene solo 42 descargas y 0 likes, por lo que la validación comunitaria es escasa. No se publican benchmarks de tareas que confirmen que la cuantización preserva la tasa de éxito del agente.
- La cuantización deja en BF16 nativo el encoder de visión, las puertas DeltaNet y los embeddings, de modo que la pérdida de fidelidad se concentra en las matrices lineales del backbone lingüístico (SQNR mínima de 20,43 dB).

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Sico-GUI-4B-NVFP4
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Gemelo MXFP4: https://huggingface.co/IteraCompute/Sico-GUI-4B-MXFP4
- Colección de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio de herramientas de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
