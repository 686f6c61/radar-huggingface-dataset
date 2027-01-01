# kingjones777/Muse-Glimmer-1.5-30B-ROCmFP4-GGUF

## Resumen

Muse Glimmer 1.5 30B es un modelo de lenguaje denso desarrollado por meta-models, publicado en Hugging Face como `meta-models/Muse-Glimmer-1.5-30B`. Esta ficha corresponde a la cuantizacion comunitaria ROCmFP4 en formato GGUF creada por el usuario kingjones777, orientada especificamente a maquinas AMD "Strix Halo" (Ryzen AI Max+ 395, arquitectura gfx1151) con memoria unificada.

El modelo base cuenta con 27.854.794.240 parametros (aproximadamente 27,85 mil millones), 52 capas y una ventana de contexto de entrenamiento de 1M tokens. Esta disenado para agentes y generacion de codigo en local, con soporte de razonamiento y tool calling. La cuantizacion ROCmFP4 reduce el peso a 14,8 GB en su variante FAST, permitiendo ejecutarlo en un unico SoC con 128 GB de memoria unificada.

Su relevancia actual radica en que demuestra que un modelo de ~28B con contexto de 1M tokens puede ejecutarse a velocidades pratiques (hasta 704 tok/s de prompt processing y 159 tok/s de generacion en el hardware objetivo) usando decodificacion especulativa con el drafter DFlash2 del propio autor del modelo base, sin necesidad de GPU dedicada de gran VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas, con capas de atencion de ventana deslizante (39 capas) y contexto completo de 1M |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1M tokens (contexto de entrenamiento); soporte completo de 1M desde Super Roc 0.26.9 |
| Tipos de cuantizacion | ROCmFP4 (4 bits), variante FAST (Q4_0-ROCmFP4-FAST) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con 27,85B de parametros y una ventana de contexto de entrenamiento de 1M tokens. Incorpora un esquema hibrido de atencion: 39 capas usan atencion de ventana deslizante, lo que reduce el coste computacional en contextos largos mientras las capas restantes mantienen acceso a contexto completo. El modelo soporta entrada de texto e imagen, razonamiento (con etiquetas think) y tool calling.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion ROCmFP4 ha sido refinada por el autor de la ficha: el 25 de diciembre de 2026 se rehizo el redondeo de cada peso de 4 bits, reduciendo a la mitad la perdida frente al modelo de precision completa (0,0289 frente a 0,0576) y elevando la coincidencia de siguiente token mas probable al 93,8 % (frente al 91,0 % anterior). El sistema de decodificacion especulativa utiliza el drafter DFlash2 del propio autor del modelo base.

## Capacidades

- Generacion de texto conversacional y continuacion de contexto largo (hasta 1M tokens).
- Razonamiento explicito mediante etiquetas think, con modo de pensamiento activado por defecto.
- Tool calling y function calling, con soporte para agentes y razonamiento multi-paso.
- Generacion y comprension de codigo en el contexto de herramientas como OpenCode y GitHub Copilot CLI.
- Entrada multimodal de texto e imagen (segun la model card del modelo base).
- Decodificacion especulativa mediante drafter DFlash2 para acelerar la generacion.
- Soporte de servidor con batching de sesiones (variable `SUPERROC_GLIMMER_BATCH_SESSIONS=1` y `-j 8`) para atender multiples peticiones simultaneas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local en AMD Strix Halo: el modelo se integra en herramientas como OpenCode o GitHub Copilot CLI mediante Super Roc 0.28.3 o posterior. En una prueba con 160 peticiones del formato que envian estas herramientas, la variante FAST resolvio correctamente todas las solicitudes o inspecciono primero los ficheros relevantes, lo que lo hace adecuado para un asistente de codigo en local sin dependencia de la nube.
- Agente autonomo multi-paso: la combinacion de tool calling, razonamiento con etiquetas think y contexto de 1M tokens permite mantener cadenas largas de llamadas a herramientas y ficheros dentro de un mismo turno, algo critico en tareas de refactorizacion o depuracion complejas.
- Servidor de codigo compartido para un equipo pequeno: con `SUPERROC_GLIMMER_BATCH_SESSIONS=1` y `-j 8`, ocho peticiones de codigo concurrentes alcanzan 84,7 tok/s frente a 39,7 tok/s en serie, con respuestas identicas palabra por palabra, lo que permite compartir una unica maquina Ryzen AI Max+ 395 entre varios desarrolladores.
- Despliegue en portatil o mini-PC con memoria unificada: al requerir solo 14,8 GB en la variante FAST, el modelo cabe en equipos con 128 GB de memoria unificada y perfil de rendimiento de ~140 W, habilitando inferencia de un modelo de 27,85B en hardware de escritorio sin GPU dedicada de gran VRAM.
- Analisis de repositorios y documentos extensos: la ventana de contexto de 1M tokens con 39 capas de atencion de ventana deslizante permite procesar prompts de 32K a 46K tokens manteniendo velocidades de generacion de 81 a 120 tok/s segun el tipo de contenido.
- Generacion de codigo en pipelines de CI/CD: al soportar tool calling y funcionar sobre el runtime HIP o HRX de AMD, puede integrarse como servicio local en automatizaciones de revision de codigo o generacion de parches sin coste de API.
- Evaluacion comparativa de cuantizaciones FP4 en ROCm: la ficha documenta perdida (0,0289), coincidencia de siguiente token (93,8 %) y velocidades por tipo de prompt, lo que la convierte en referencia practica para medir el impacto de la cuantizacion de 4 bits en hardware AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos de rendimiento disponibles son mediciones de velocidad y fidelidad de cuantizacion en hardware Ryzen AI Max+ 395 (gfx1151, 128 GB, perfil "performance", ~140 W):

| Metrica | Valor | Condiciones |
|---|---|---|
| Prompt processing, hasta | 704 tok/s | FAST, Super Roc 0.27.3 |
| Generacion, hasta | 159,4 tok/s | FAST, Super Roc 0.27.3 |
| Coincidencia de siguiente token con modelo completo | 93,1 % | Medicion Super Roc 0.27.3 |
| Coincidencia de siguiente token (pesos 25-dic-2026) | 93,8 % | Frente a 91,0 % anterior |
| Perdida frente a precision completa | 0,0289 | Frente a 0,0576 anterior |
| Prose 4K, prompt/generacion | 687 / 122,4 tok/s | Super Roc 0.27.3 |
| Code 4K, prompt/generacion | 670 / 159,4 tok/s | Super Roc 0.27.3 |
| Prose 32K, prompt/generacion | 653 / 81,1 tok/s | Super Roc 0.27.3 |
| Code 32K, prompt/generacion | 640 / 120,5 tok/s | Super Roc 0.27.3 |
| 8 sesiones concurrentes | 84,7 tok/s | Frente a 39,7 tok/s en serie |
| 4 sesiones concurrentes | 79,1 tok/s | Frente a 40,4 tok/s en serie |
| HRX vs HIP (media de 16 respuestas) | 47,2 vs 46,2 tok/s | Generacion; prompts 666 vs 655 tok/s |

## Requisitos de hardware

- VRAM/memoria unificada: la variante FAST ocupa 14,8 GB (tamano del repo 33,2 GB incluyendo otros artefactos). En Strix Halo se ejecuta sobre memoria unificada de 128 GB; no se especifica el minimo de memoria preferente para GPU.
- GPU objetivo: AMD Ryzen AI Max+ 395 (gfx1151, Strix Halo). No se documenta soporte en A100, H100 ni RTX 4090, ya que la cuantizacion ROCmFP4 esta orientada a hardware AMD con ROCm 7.2.4 / 7.13 y el runtime HRX experimental de AMD.
- Ejecucion en GPU consumer: el modelo esta pensado para el SoC Ryzen AI Max+ 395; no hay datos de ejecucion en GPUs consumer NVIDIA o AMD discretas.
- Opciones de despliegue: Super Roc 0.27.3 o posterior (recomendado 0.28.3+ para herramientas de codigo; 0.28.2+ para runtime HRX). Compatible con Lemonade. No se documenta soporte en vLLM, llama.cpp estandar, Ollama ni TGI.
- Latencia y throughput medidos: hasta 704 tok/s de prompt processing y 159,4 tok/s de generacion en FAST; en prompts de 32K, 640-653 tok/s de prompt processing y 81-120 tok/s de generacion. En peticiones de codigo cortas en Lemonade se midio 51,5 tok/s de generacion (rango 49,2-64,0). En HRX, 47,2 tok/s de media en generacion.
- Configuracion de batching: variable de entorno `SUPERROC_GLIMMER_BATCH_SESSIONS=1` y `-j 8` para concurrencia.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Solo se puede contrastar con el modelo base:

| Modelo | Parametros | Contexto | Formato | Licencia | Uso |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (base) | 27,85B | 1M | Safetensors (presuntamente) | Apache-2.0 (no confirmado en la ficha) | Precision completa |
| Muse-Glimmer-1.5-30B-ROCmFP4-GGUF (FAST) | 27,85B | 1M | GGUF (ROCmFP4) | Apache-2.0 | Inferencia local en Strix Halo |

No hay comparativa con modelos de otros fabricantes (Llama, Qwen, etc.) disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Orientado exclusivamente a AMD Strix Halo (gfx1151) con ROCm y el runtime Super Roc; no se documenta compatibilidad con GPUs NVIDIA, Intel ni con runners GGUF genericos como llama.cpp u Ollama.
- La cuantizacion de 4 bits introduce perdida frente al modelo de precision completa (0,0289 tras el refinamiento del 25 de diciembre de 2026); la coincidencia de siguiente token es del 93,8 %, lo que implica divergencias en generaciones largas.
- El runtime HRX de AMD se califica como experimental en la model card.
- Todas las cifras de velocidad proceden de una unica configuracion de hardware (Ryzen AI Max+ 395 con perfil de rendimiento ~140 W); con un limite de potencia menor, el rendimiento cae.
- El batching concurrente trastoca las velocidades en serie pero mantiene respuestas identicas; conviene probar en cada entorno.
- Riesgo de alucinacion, sesgos conocidos y limitaciones de idioma no se detallan en la informacion proporcionada; los idiomas soportados figuran como no disponibles.
- Aunque la licencia de la ficha es Apache-2.0, la ficha apunta al modelo base `meta-models/Muse-Glimmer-1.5-30B`; conviene verificar la licencia del modelo base antes de uso comercial.
- El aviso de la model card indica que el contenido es material de referencia; las pruebas de codigo se hicieron con Super Roc 0.28.3 o posterior, por lo que versiones anteriores pueden ofrecer menor calidad.
- No se han publicado benchmarks estandar, por lo que la evaluacion de calidad debe hacerse con pruebas propias.

## Enlaces

- Repositorio del modelo: https://huggingface.co/kingjones777/Muse-Glimmer-1.5-30B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Super Roc 0.28.3: https://github.com/kingjones30/superroc/releases/tag/v0.28.3
- Super Roc 0.28.2: https://github.com/kingjones30/superroc/releases/tag/v0.28.2
- Strix Benchmarks: https://github.com/JohannesBertens/strix-benchmarks
- Video de demostracion: https://huggingface.co/kingjones777/Muse-Glimmer-1.5-30B-ROCmFP4-GGUF/resolve/main/media/muse-glimmer-1.5-30b.mp4
