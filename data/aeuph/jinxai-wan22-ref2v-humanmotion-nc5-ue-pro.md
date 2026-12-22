# AEUPH/jinxai-wan22-ref2v-humanmotion-nc5-ue-pro

## Resumen

`jinxai-wan22-ref2v-humanmotion-nc5-ue-pro` es un LoRA (adaptador de bajo rango) publicado por el usuario AEUPH en Hugging Face, orientado a la generacion de video con la arquitectura Wan 2.2 (WAN_2_2). Segun la model card, el adaptador se ha entrenado para tareas de referencia-a-video (ref2v) con enfasis en identidad humana consistente y movimiento natural, y se presenta como compatible con Tensor.Art en formato SafeTensor FP16.

El entrenamiento se realizo, segun el autor, con una tecnica propia denominada "NC5-UE-Pro Top-2% Unclamped Super-Edge Preservation" sobre una GPU NVIDIA A16, y se reclama que supera a MiniMax-H3-REF2V y a Wan2.2 A14B High-Noise en una comparativa declarada por el autor. El repositorio tiene un tamano de 0.0 GB, 0 descargas y 0 likes en el momento de la consulta, y la model card contiene varias afirmaciones tecnicas que no van acompanadas de artefactos verificables (dataset, scripts de entrenamiento, pesos base).

Es relevante unicamente como punto de referencia dentro del ecosistema de LoRAs para Wan 2.2 en plataformas de generacion de video, pero la ausencia de documentacion reproducible, de ficha de modelo completa y de resultados de benchmarks estandarizados limita seriamente su evaluacion tecnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base Wan 2.2 (WAN_2_2); arquitectura del modelo base no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (F16) segun la model card; otras cuantizaciones no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensor (FP16), version "Pruned" segun ajustes de subida a Tensor.Art |

## Arquitectura y entrenamiento

El artefacto es un LoRA, es decir, un conjunto de matrices de bajo rango que se aplican sobre un modelo base de generacion de video identificado como Wan 2.2 (WAN_2_2). La model card no describe la arquitectura interna del modelo base (tipo de backbone, atencion, difusion o transformer de video), ni el numero de parametros del adaptador, ni el rango o los modulos objetivo del LoRA.

En cuanto al entrenamiento, el autor indica que se uso una tecnica denominada "NC5-UE-Pro Top-2% Unclamped Super-Edge Preservation" sobre una NVIDIA A16, y menciona un trigger prompt compuesto por `jinx_wan22_ref2v, consistent human character identity, fluid natural human motion, zero temporal drift`. No se especifica el numero de pasos, el dataset, la composicion de datos, ni si hubo tecnicas de alineacion como RLHF o DPO (poco habituales en LoRAs de difusion). Tampoco se detalla la innovacion tecnica mas alla del nombre de la tecnica propietaria, que no viene acompanada de paper, codigo ni descripcion algorítmica.

## Capacidades

- Generacion de video condicionada por una referencia (ref2v, reference-to-video) segun el nombre y la descripcion del modelo.
- Preservacion de identidad de personaje humano consistente entre fotogramas, segun el trigger prompt declarado.
- Generacion de movimiento humano fluido y con "zero temporal drift" (sin deriva temporal), segun la model card.
- Integracion en flujos de Tensor.Art con ajustes especificos de subida (SafeTensor, Pruned, FP16, base WAN_2_2).
- Soporte de tool calling / function calling: no disponible (no aplica a un LoRA de generacion de video).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Generacion de video con personaje consistente: aplicar el LoRA sobre Wan 2.2 con el trigger `jinx_wan22_ref2v` para producir clips donde la identidad del personaje se mantiene entre fotogramas, aprovechando la funcion ref2v del modelo base.
- Prototipado en Tensor.Art: cargar el adaptador con los ajustes indicados por el autor (SafeTensor, Pruned, FP16, base WAN_2_2) para experimentar con generacion de video de referencia sin infraestructura propia.
- Animacion de personajes para contenido corto: usar el LoRA como capa de personalizacion sobre Wan 2.2 para generar tomas de movimiento humano natural con una referencia de personaje fija.
- Evaluacion comparativa de LoRAs: emplear el adaptador como caso de estudio frente a otros LoRAs de Wan 2.2 para medir deriva temporal e identidad, siempre que se disponga de un conjunto de validacion propio.
- Investigacion sobre tecnicas de preservacion de bordes: el autor menciona "Super-Edge Preservation"; el LoRA puede servir como referencia para reproducir o contrastar dicha tecnica, aunque no se publica el algoritmo.
- Flujos de postproduccion asistida: combinar el adaptador con el modelo base para generar planos de recurso con personajes recurrentes que luego se editan en una suite de video.
- Demostraciones educativas: ilustrar el concepto de LoRA aplicado a modelos de video y el uso de triggers en plataformas como Tensor.Art.

## Benchmarks y rendimiento

La model card incluye una tabla declarada por el autor que compara el LoRA NC5-UE-Pro frente a un "Standard Dense LoRA" en una GPU NVIDIA A16. Los valores se reproducen tal cual aparecen, incluidas las incoherencias de signo:

| Metrica | Standard Dense LoRA | NC5-UE-Pro | Variacion declarada |
|---|---|---|---|
| Held-Out Validation MSE | 0.000426 | 0.000489 | "-14.72% lower error" (el valor numerico es mayor) |
| PSNR | 33.71 dB | 33.11 dB | "+-0.6 dB gain" (el valor numerico es menor) |
| Top-2% Super-Edge Cosine | 0.99834 | 0.99866 | no indicada |

Advertencia: los valores numericos y las variaciones porcentuales declaradas no son coherentes entre si (un MSE mayor implica peor error, y un PSNR menor implica peor calidad). No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, VBench, etc.) en la informacion disponible. No se han publicado datos verificables de la comparativa reclamada frente a MiniMax-H3-REF2V ni frente a Wan2.2 A14B High-Noise.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser un LoRA, el requisito depende del modelo base Wan 2.2, cuyos requisitos no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible. El autor menciona que el entrenamiento se realizo en una NVIDIA A16, sin especificar requisitos de inferencia.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: Tensor.Art (plataforma indicada por el autor). No se mencionan vLLM, llama.cpp, Ollama, TGI ni otros servidores de inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| jinxai-wan22-ref2v-humanmotion-nc5-ue-pro | LoRA sobre Wan 2.2 | no disponible | no disponible | solo metricas declaradas por el autor, no verificables | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| MiniMax-H3-REF2V | Modelo de generacion de video ref2v | no disponible | no disponible | citado por el autor como referencia a superar, sin datos verificables | no disponible | no disponible |
| Wan2.2 A14B High-Noise | Modelo base de generacion de video | 14B (segun el nombre) | no disponible | citado por el autor como referencia a superar, sin datos verificables | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al ser un LoRA de generacion de video de personajes humanos, es esperable que herede los sesgos del modelo base y del dataset de entrenamiento, pero no se documentan.
- Riesgo de alucinacion: no aplica en el sentido de LLM; en generacion de video el riesgo equivalente es la deriva temporal y la inconsistencia de identidad, que el autor afirma mitigar sin evidencia publicada.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: el adaptador declara Apache 2.0, pero la licencia del modelo base Wan 2.2 y las condiciones de uso de Tensor.Art deben verificarse por separado antes de un uso comercial.
- Caveats para produccion: el repositorio tiene 0.0 GB, 0 descargas y 0 likes; la model card contiene afirmaciones no verificables (tecnica propietaria, comparativa frente a MiniMax-H3-REF2V y Wan2.2 A14B, metricas con incoherencias de signo); no se publican scripts de entrenamiento, dataset ni evaluacion reproducible. No se recomienda su uso en produccion sin una validacion independiente.
- El trigger prompt incluye la frase "zero temporal drift", que es una afirmacion de calidad y no una garantia tecnica verificada.

## Enlaces

- Hugging Face: https://huggingface.co/AEUPH/jinxai-wan22-ref2v-humanmotion-nc5-ue-pro
- Tensor.Art: no disponible (la model card menciona la plataforma pero no enlaza una URL concreta)
- Paper: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
