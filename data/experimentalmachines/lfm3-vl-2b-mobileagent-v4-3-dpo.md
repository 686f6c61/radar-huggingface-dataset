# experimentalmachines/LFM3-VL-2B-MobileAgent-v4.3-dpo

## Resumen

LFM3-VL-2B-MobileAgent-v4.3-dpo (renombrado por su autor como LFM3-VL-2B-MobileAgent-Dev-DPOAllMistakes) es un modelo de investigacion derivado de la familia LiquidAI LFM3-VL-2B, adaptado por ExperimentalMachines para actuar como agente de uso de telefono Android. Recibe una captura de pantalla y un historial textual de hasta 8 pasos previos, y emite una unica accion JSON (click, scroll, input_text, open_app, navigate_back, entre otras) con coordenadas normalizadas en una rejilla 0-1000.

El modelo parte de LFM3-VL-2B-MobileAgent-Dev-OwnHistory y aplica una ronda de DPO a nivel de paso (beta 0.1) combinada con un 0.5 de SFT sobre el paso preferido, usando como pares negativos los 4.163 errores que el propio modelo cometio durante la decodificacion greedy de sus filas de entrenamiento. Se fusiona un LoRA de lenguaje r64/alpha128 en los pesos, mientras la torre de vision y el proyector permanecen congelados.

Es relevante como resultado negativo documentado: el modelo fallo su puerta de validacion offline y su autor lo mantiene publico solo por reproducibilidad, recomendando explicitamente no usarlo. La precision de paso de alto nivel en AndroidControl cayo de 0.732 a 0.545, con colapso de tipos de accion completos (open_app de 0.95 a 0.16, wait de 0.59 a 0.00, scroll de 0.62 a 0.16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia LFM3-VL), vision tower + proyector + decodificador de lenguaje, con adaptador LoRA fusionado |
| Parametros totales | 1.918.181.888 (aprox. 1,92 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (historial textual limitado a 8 pasos previos; imagen de hasta 880 x 880 px, aprox. 720 tokens de imagen) |
| Tipos de cuantizacion | GGUF Q4_K_M (incluye proyector de vision) en el repo hermano DPOAllMistakes-GGUF; pesos originales en safetensors |
| Idiomas soportados | ingles (en) |
| Licencia | LFM Open License v1.0 (heredada de LiquidAI/LFM3-VL-2B) |
| Formato de pesos | safetensors (transformers, custom_code); GGUF Q4_K_M disponible en repo aparte |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia LFM3-VL: una torre de vision procesa una captura de pantalla redimensionada a un area maxima de 880 x 880 px (unos 720 tokens de imagen), un proyector la alinea con el espacio del decodificador de lenguaje, y el decodificador genera una secuencia con etiquetas think que contiene una intencion breve seguida de una accion JSON compacta. La entrada de texto combina el objetivo (`Goal:`), las apps instaladas (`Installed apps:`), los ultimos 8 pasos (`Previous steps:`) y la pregunta `What is the next action?`.

El entrenamiento parte de los pesos fusionados de OwnHistory. Se generan pares de preferencia decodificando greedy las propias filas de entrenamiento del modelo; donde su accion era incorrecta segun el scorer de AndroidControl, el par queda formado por el paso humano (preferido) frente al paso propio (rechazado), excluyendo filas con `wait` humano. Se aplica DPO a nivel de paso con beta 0.1 mas un 0.5 de SFT sobre el paso preferido, y se fusiona en los pesos un LoRA de lenguaje r64/alpha128 (el adaptador queda en `lora_adapter/`). La torre de vision y el proyector se congelan. No se usan datos de entorno, modelo profesor ni datos de benchmark. El resultado fue un fallo: 3.039 de los 4.163 pares eran clicks y escrituras erroneas genericas, y `wait` solo aparecia como lado rechazado, lo que provoco que DPO degradara esos tipos de accion en todas las pantallas.

## Capacidades

- Generacion de acciones de agente movil sobre capturas de pantalla Android: click, long_press, input_text, scroll, open_app, navigate_back, navigate_home, keyboard_enter, wait, answer y status.
- Salida estructurada en JSON con coordenadas enteras normalizadas en rejilla 0-1000.
- Modo de razonamiento breve mediante etiquetas think que preceden a la accion.
- Comprension de imagen-texto: interpretacion de capturas de pantalla de interfaz movil.
- Seguimiento de historial textual de hasta 8 pasos previos para mantener coherencia en tareas multi-paso.
- Capacidad de responder preguntas del objetivo con la accion `answer` y de marcar finalizacion con `status` (complete/infeasible).
- Soporte de tool calling / function calling: no disponible como tal; el mecanismo equivalente es el conjunto cerrado de acciones JSON.
- Capacidades multilingues: solo ingles.
- Vision, audio u otras modalidades: solo vision (captura de pantalla); audio no disponible.

## Casos de uso

- Investigacion sobre aprendizaje por preferencias en agentes GUI: el modelo sirve como caso de estudio documentado de como un DPO mal disenado (pares desequilibrados y accion `wait` solo en el lado rechazado) degrada tipos de accion completos; util para disenar experimentos de ablacion.
- Reproduccion de resultados: permite replicar la tabla de evaluacion offline (precision de paso AndroidControl, precision de `complete` terminal y dev_answer) junto con el harness del repositorio del proyecto.
- Analisis de colapso de clases en DPO: util para estudiar por que acciones minoritarias (`open_app`, `wait`, `scroll`) caen drasticamente y como corregirlo con variantes como DPOStopMistakes.
- Generacion de datos de contraste: sus pares preferido/rechazado pueden reutilizarse para construir datasets de preferencia mas equilibrados en investigacion de agentes moviles.
- Pruebas de robustez de pipelines de evaluacion offline: sirve para validar que un gate de aceptacion detecta regresiones antes de pasar a evaluacion online.
- Docencia y divulgacion: ejemplo real y reproducible de un resultado negativo en ajuste fino de modelos multimodales pequenos para agentes de telefono.

## Benchmarks y rendimiento

| Metrica (offline gate) | OwnHistory | DPOAllMistakes (este modelo) | Umbral |
|---|---|---|---|
| Precision de paso de alto nivel en AndroidControl | 0.732 | 0.545 | >= 0.712 (falla) |
| Precision de `complete` terminal | 0.738 | 0.885 | >= 0.70 |
| dev_answer | 0.868 | 0.875 | >= 0.848 |

Desglose por tipo de accion (AndroidControl, alto nivel): open_app 0.95 -> 0.16, wait 0.59 -> 0.00, scroll 0.62 -> 0.16. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El modelo no fue evaluado online.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,92 mil millones de parametros, en fp16 requiere aproximadamente 4 GB de pesos mas overhead de activaciones y KV cache; en cuantizacion Q4_K_M (GGUF disponible en el repo hermano) se reduce a alrededor de 1,5-2 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090, A100, H100); para Q4_K_M basta con GPUs de 4 GB o incluso CPU.
- Cabe en GPU de consumo: si, en RTX 3060/4060 en fp16 y en practicamente cualquier GPU moderna con la cuantizacion Q4_K_M.
- Opciones de despliegue: transformers (libreria indicada, con custom_code), llama.cpp u Ollama con el GGUF Q4_K_M del repo DPOAllMistakes-GGUF; vLLM y TGI no estan confirmados como soportados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision de paso AndroidControl | Licencia | Estado |
|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-v4.3-dpo (este) | 1,92 B | no disponible (historial de 8 pasos) | 0.545 (falla el gate) | LFM Open License v1.0 | Desarrollo, no recomendado |
| LFM3-VL-2B-MobileAgent-Dev-OwnHistory | 1,92 B (heredado) | no disponible (historial de 8 pasos) | 0.732 | LFM Open License v1.0 | Desarrollo, base de este modelo |
| LFM3-VL-2B-MobileAgent (Main) | no disponible | no disponible | no disponible | LFM Open License v1.0 | Recomendado por el autor |
| LiquidAI/LFM3-VL-2B | no disponible | no disponible | no disponible | LFM Open License v1.0 | Modelo base generalista |

## Limitaciones y advertencias

- Modelo de investigacion fallido: su autor lo mantiene publico solo por reproducibilidad y recomienda usar LFM3-VL-2B-MobileAgent (Main) o OwnHistory en su lugar.
- Regresion severa de precision: la precision de paso de alto nivel cae de 0.732 a 0.545, por debajo del umbral de 0.712; colapsan open_app, wait y scroll.
- No evaluado online: puede comportarse peor de lo que sugieren las metricas offline.
- No debe usarse de forma desatendida en un telefono con cuentas reales, mensajes o pagos.
- Solo admite objetivos en ingles y una captura de pantalla por paso; no hay memoria mas alla del historial textual de 8 pasos.
- Riesgo de alucinacion en la identificacion de elementos de la interfaz y en la eleccion de apps no instaladas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: LFM Open License v1.0; revisar los terminos para uso comercial antes de cualquier despliegue.
- Caveat de produccion: el desequilibrio de pares de preferencia (3.039 de 4.163 pares eran clicks y escrituras erroneas genericas) es la causa documentada del fallo; no reutilizar este modelo como base sin corregir el dataset de preferencias.

## Enlaces

- Hugging Face: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-v4.3-dpo
- Modelo base (OwnHistory): https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-OwnHistory
- Version GGUF Q4_K_M: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-DPOAllMistakes-GGUF
- Modelo recomendado (Main): https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Variante de correccion (DPOStopMistakes): https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-DPOStopMistakes
- Modelo original de LiquidAI: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Repositorio del proyecto: https://github.com/ExperimentalMachines/lfm3-mobile-agent
- Guia de nomenclatura: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentacion de modelos: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/results.md
