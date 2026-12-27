# L3Digital/Muse-Glimmer-1.5-30B-Heretic-MXFP8-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Heretic-MXFP8-Basalt es un pack cuantizado en MXFP8 del modelo Muse-Glimmer-1.5-30B-Heretic de synthetic0x, que a su vez es una edición "refusal-reduced" (abliterated / uncensored) del modelo multimodal Muse Glimmer 1.5 30B de Meta. Lo publica L3Digital como conversión independiente para el motor de inferencia Basalt (proyecto de jesdga95), en un único archivo `.basalt` de 32,4 GB que empaqueta los pesos de texto en 8 bits junto con la torre de visión de Meta y un drafter DFlash 2 en NVFP4.

El modelo es un transformer denso de 30B parámetros con 52 capas, pensado para tareas image-text-to-text y con una ventana de contexto configurada de 1.048.576 tokens. Su relevancia actual radica en dos factores: por un lado, el pack requiere Basalt v0.11.0 o superior (primera release que incluye el PR #3752, desarrollado por L3Digital y fusionado el 22 de diciembre de 2026) y una GPU NVIDIA Blackwell; por otro, ofrece una alternativa de 8 bits con fidelidad muy alta respecto al BF16 padre (KLD medio de 0,0072), frente a la variante NVFP4 del mismo autor (KLD 0,0436, pero con mayor velocidad y menor huella de VRAM).

La model card documenta un proceso de validación detallado: pruebas funcionales (15 aprobadas, 1 sin confirmar, 0 fallos), evaluación de refusals con dos modelos jueces (5 y 6 de 100 frente a 97 y 96 del pack stock), precisión en tareas y benchmarks de velocidad con llama-benchy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas, con torre de visión |
| Parametros totales | 30B (familia Muse-Glimmer-1.5-30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (configuración del modelo; entrada máxima probada: 1.000.314 tokens) |
| Tipos de cuantizacion | MXFP8 (pesos de texto en 8 bits); drafter DFlash 2 en NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (archivo único de 32,4 GB para el motor Basalt) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parámetros con 52 capas y una torre de visión integrada, derivado de Muse Glimmer 1.5 30B de Meta. La edición de synthetic0x aplica técnicas de reducción de rechazos ("heretic", "abliterated", "uncensored"). El pack de L3Digital cuantiza los pesos de texto a MXFP8 (8 bits) e incluye, además, la torre de visión original de Meta y un drafter DFlash 2 en NVFP4 para decodificación especulativa, activada por defecto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO en el modelo base, ya que la model card del pack no lo detalla. La innovación técnica destacable es el soporte MXFP8 para Muse Glimmer en Basalt (PR #3752), que extiende tanto el conversor de checkpoints como el motor de inferencia; además, la decodificación especulativa con el drafter DFlash 2 produce salida greedy idéntica con drafting activado y desactivado.

## Capacidades

- Generación de texto y razonamiento.
- Capacidades de visión (image-text-to-text), validadas funcionalmente solo con imágenes sintéticas; el vídeo no está probado.
- Tool calling / function calling: en las pruebas se obtuvieron dos llamadas en una misma respuesta en 8 de 10 intentos sobre Basalt v0.11.0.
- Razonamiento multi-paso y uso en agentes.
- Decodificación especulativa mediante drafter DFlash 2, activada por defecto.
- Comportamiento con rechazos reducidos (abliterated) respecto al modelo original.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1.048.576 tokens, procesando historiales extensos sin truncamiento.
- Análisis de documentos largos con soporte visual: combina la torre de visión con un contexto de más de un millón de tokens, útil para revisar informes extensos con gráficos e imágenes integradas.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para tareas de generación, revisión o explicación de código (HumanEval 100% en la evaluación del autor).
- Razonamiento matemático y resolución de problemas: adecuado para asistentes de cálculo y verificación de pasos intermedios (GSM8K 99,0% en los primeros 200 problemas del test).
- Investigación científica asistida: con GPQA Diamond en 84,3%, puede emplearse en tareas de preguntas de nivel doctoral como apoyo a investigadores.
- Despliegue en entornos con requisitos de contenido permisivo: al ser una edición refusal-reduced, es apta para aplicaciones de investigación que requieren respuestas sin filtros de rechazo, siempre con las salvaguardas del caso.
- Servidores de inferencia de alto rendimiento: con Basalt v0.11.0 y GPU Blackwell, ofrece 172,4 tokens/s en decode con drafter a profundidad 0, apto para servicios con requisitos de latencia ajustados.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GSM8K (primeros 200 problemas del test) | 99,0% | 198 de 200 resueltos |
| HumanEval | 100% | 164 de 164 problemas resueltos |
| GPQA Diamond | 84,3% | Medido en el build del PR; NVFP4 obtuvo 87,4% |
| Tool calling (Tool Eval Bench) | 90,7 de media | Rangos solapados con NVFP4 (90,0) |
| Refusals (dos modelos jueces) | 5 y 6 de 100 | El pack stock: 97 y 96 de 100 |
| Fidelidad frente al BF16 padre | KLD medio 0,0072 | NVFP4: 0,0436 |
| Velocidad (llama-benchy 0.4.0, drafter a profundidad 0) | 172,4 ± 19,2 tokens/s | NVFP4: 280,9 ± 9,1 tokens/s |

Las mediciones se realizaron en una RTX PRO 6000 Blackwell (96 GB), salvo las de refusals y la comprobación funcional corta, ejecutadas sobre Basalt v0.11.0; el resto de métricas se obtuvieron en el build del PR.

## Requisitos de hardware

- GPU NVIDIA Blackwell obligatoria (el pack usa MXFP8 y el drafter NVFP4).
- Memoria GPU medida: 30,3 GiB de VRAM y 2,9 GiB de RAM de motor tras la carga, con contexto de 1.048.576 y caché FP16 (en una RTX PRO 6000 Blackwell de 96 GB). No es un mínimo: es el consumo observado en el entorno de pruebas del autor.
- No cabe en GPUs consumer convencionales por requisito de arquitectura Blackwell; en el rango profesional, la RTX PRO 6000 (96 GB) es el entorno validado.
- Opciones de despliegue: exclusivamente el motor Basalt (v0.11.0 o superior, primera versión con el PR #3752). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput estimado: 172,4 ± 19,2 tokens/s en decode con el drafter a profundidad 0 (llama-benchy 0.4.0).
- El modelo no fue medido con el contexto completo cargado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | KLD vs BF16 | Velocidad (tok/s) | VRAM tras carga | Licencia | Motor |
|---|---|---|---|---|---|---|---|
| MXFP8 (este pack) | 30B denso | 1.048.576 | 0,0072 | 172,4 ± 19,2 | 30,3 GiB | Apache-2.0 | Basalt v0.11.0+ |
| NVFP4 (mismo autor) | 30B denso | 1.048.576 | 0,0436 | 280,9 ± 9,1 | 18,0 GiB | Apache-2.0 | Basalt v0.10.0+ |
| Pack stock de Muse Glimmer 1.5 | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

Las diferencias en GPQA Diamond (84,3% MXFP8 frente a 87,4% NVFP4) y en tool calling (90,7 frente a 90,0) están dentro de la variación entre ejecuciones según el propio autor, por lo que no son concluyentes.

## Limitaciones y advertencias

- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no documentados.
- Dependencia de hardware: requiere GPU NVIDIA Blackwell; no funciona en GPUs anteriores.
- Dependencia de software: requiere Basalt v0.11.0 o superior (o el commit del PR #3752); versiones anteriores no cargan el pack.
- Visión validada solo funcionalmente con imágenes sintéticas; el vídeo no ha sido probado.
- Tool calling limitado: dos llamadas en una misma respuesta solo en 8 de 10 intentos.
- El contexto máximo de 1.048.576 tokens no se ha probado en una ejecución completa con caché FP16 (la mayor entrada probada fue de 1.000.314 tokens).
- Uso comercial: licencia Apache-2.0 permite uso comercial, pero el modelo es una edición refusal-reduced (abliterated) de un modelo de Meta; la conversión no está respaldada ni avalada por Meta, synthetic0x ni el autor de Basalt.
- El pack está empaquetado como conversión independiente; cualquier incidente debe reportarse a L3Digital y no a los autores originales.

## Enlaces

- Hugging Face del pack: https://huggingface.co/L3Digital/Muse-Glimmer-1.5-30B-Heretic-MXFP8-Basalt
- Modelo base (BF16/edición Heretic): https://huggingface.co/synthetic0x/Muse-Glimmer-1.5-30B-Heretic
- Variante NVFP4 del mismo autor: https://huggingface.co/L3Digital/Muse-Glimmer-1.5-30B-Heretic-NVFP4-Basalt
- Colección Basalt Model Packs: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Pull request #3752 (soporte MXFP8): https://github.com/jesdga95/basalt/pull/3752
