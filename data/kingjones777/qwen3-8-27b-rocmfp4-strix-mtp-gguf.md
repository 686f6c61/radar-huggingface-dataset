# kingjones777/Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF

## Resumen

Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen3.8-27B (base `Qwen/Qwen3.8-27B`, 27.320.697.856 parametros) creada por el usuario kingjones777 y optimizada especificamente para el APU AMD Ryzen AI Max+ 395 (arquitectura Strix Halo, gfx1151) con el runtime ROCm y el motor de inferencia Super Roc. El autor publica tres variantes de pesos con distinto compromiso entre velocidad y fidelidad: LEAN, FAST y COHERENT.

El problema que resuelve es la ejecucion local de un modelo de 27B en un APU con memoria unificada, donde la cuantizacion estandar de llama.cpp no aprovecha los formatos ROCmFP4/ROCmFP5 ni la decodificacion especulativa con drafter. Incluye recetas `.recipe.json` por fichero y soporte de MTP (multi-token prediction) combinado con el drafter DFlash2 de z-lab, lo que permite alcanzar hasta 77 tok/s de generacion en el perfil de maxima velocidad.

Es relevante porque demuestra que un modelo de 27B con ventana de 131.072 tokens puede servirse de forma interactiva en hardware consumer de clase APU, sin GPU dedicada, con ficheros de entre 15,3 GB y 18,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Qwen3.8-27B (detalle interno no disponible); cuantizacion ROCmFP4/ROCmFP5 con decodificacion especulativa MTP |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 131.072 tokens (valor usado en el ejemplo de servidor `--context 131072`; maxima nativa no disponible) |
| Tipos de cuantizacion | ROCmFP4 (4,25 y 4,5 bits por peso; media 4,48 bits en LEAN) y ROCmFP5 (5,25 bits por peso; medias 5,1 y 5,39 bits en FAST y COHERENT) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Super Roc) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre el entrenamiento del modelo base `Qwen/Qwen3.8-27B`: no se detallan numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si documenta la model card es el proceso de cuantizacion: los pesos se derivan del modelo original de Qwen y se almacenan en formatos ROCmFP4 y ROCmFP5, con capas concretas (feed-forward, atencion, capas recurrentes, cabeza de salida y embedding de entrada) en precisiones que pueden mezclar 4,25 y 4,5 bits, mas pequenos componentes en precision superior.

El punto tecnico diferencial es el uso de decodificacion especulativa con MTP y un drafter externo, `z-lab/Qwen3.8-27B-DFlash2-GGUF` en Q4_K_M. La model card reporta la tasa de coincidencia de la siguiente palabra con el modelo a precision completa: 94,5 % en LEAN, 95,9 % en FAST y 96,5 % en COHERENT. Tambien se distribuye un `mmproj` en BF16 (`mmproj-Qwen3.8-27B-BF16.gguf`), lo que sugiere soporte de entrada multimodal en el base, aunque la model card no lo detalla.

## Capacidades

- Generacion de texto conversacional multturno (pipeline `text-generation`, tag `conversational`).
- Razonamiento: el modelo y los ficheros incluyen el tag `reasoning` y la model card menciona el modo "thinking" desactivable en las mediciones.
- Codigo: los benchmarks del autor usan prompts de programacion y reportan mayor velocidad en codigo que en prosa.
- Contexto largo: hasta 131.072 tokens en la configuracion de ejemplo.
- Decodificacion especulativa mediante MTP y drafter DFlash2.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el servidor Super Roc (`superroc serve`).
- Capacidad multimodal: se distribuye un fichero `mmproj` BF16, aunque la model card no documenta que modalidades cubre.
- Tool calling, agentes y multi-step reasoning: no documentado en la informacion disponible.
- Idiomas: no disponible.

## Casos de uso

- Asistente de codigo local en estacion de trabajo AMD: con prompts de codigo el autor mide hasta 53,5 tok/s de generacion en LEAN y ventanas de 32K, suficiente para autocompletado y refactorizacion interactiva sin salir al cloud.
- Procesamiento de repositorios completos: la ventana de 131.072 tokens permite cargar ficheros de hasta 32K-46K tokens (los prompts de prueba miden entre 3.200 y 46.000 tokens) para revisar, explicar o resumir codigo en una sola pasada.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo sobre el APU, sirviendo el endpoint compatible con OpenAI mediante `superroc serve` en local, sin latencia de red.
- Analisis de documentacion tecnica extensa: LEAN procesa prompts a hasta 753 tok/s, por lo que ingerir manuales de decenas de miles de tokens es viable en segundos.
- Entorno de desarrollo con requisitos de privacidad: todo el pipeline corre en el APU con pesos en disco local, sin envio de datos a terceros.
- Comparacion de cuantizaciones y banco de pruebas de rendimiento: los tres ficheros (LEAN, FAST, COHERENT) permiten medir el compromiso velocidad/fidelidad en el mismo hardware antes de elegir uno para produccion.
- Despliegue en portatiles o mini-PC con Ryzen AI Max+ 395: 15,3 GB de pesos en LEAN caben en configuraciones de 128 GB de memoria unificada con margen amplio para el contexto.

## Benchmarks y rendimiento

Mediciones del autor (Super Roc 0.27.3, Ryzen AI Max+ 395, gfx1151, 128 GB, perfil "performance", ~140 W bajo carga; thinking desactivado, temperatura 0, una peticion a la vez, cache vacia, 128 tokens generados):

| Fichero | Tamano | Procesado de prompt, hasta | Generacion, hasta | Coincidencia con el original |
|---|---:|---:|---:|---:|
| LEAN (`ROCmFP4-LEAN-w3`) | 15,3 GB | 753 tok/s | 77,0 tok/s | 94,5 % |
| FAST (`ROCmFP5-FAST-w3`) | 17,4 GB | 602 tok/s | 68,0 tok/s | 95,9 % |
| COHERENT (`ROCmFP5-COHERENT-w3`) | 18,4 GB | 577 tok/s | 60,0 tok/s | 96,5 % |

Desglose por tipo de texto (prompt / generacion, tok/s):

| Fichero | Prosa 4K | Codigo 4K | Prosa 32K | Codigo 32K |
|---|---:|---:|---:|---:|
| LEAN | 753 / 27,4 | 737 / 53,5 | 654 / 24,6 | 621 / 43,3 |
| FAST | 602 / 24,1 | 593 / 46,2 | 540 / 24,6 | 517 / 37,8 |
| COHERENT | 577 / 22,5 | 570 / 43,6 | 523 / 22,6 | 502 / 36,4 |

Mediciones previas (Super Roc 0.27.1, fichero FAST-w2, mismas condiciones): procesado de prompt 686 tok/s y generacion 35,7 tok/s de media; en Lemonade, 681 tok/s de prompt sobre prompts de 14.400 a 22.200 tokens y 65,1 tok/s de generacion en tres peticiones cortas de codigo (rango 60,4-74,0).

No hay benchmarks academicos (MMLU, HumanEval, GSM8K) del modelo base en la informacion disponible.

## Requisitos de hardware

- RAM unificada: los pesos ocupan entre 15,3 GB (LEAN) y 18,4 GB (COHERENT); hay que anadir el contexto, el drafter DFlash2 en Q4_K_M y el `mmproj` BF16. El autor usa una maquina con 128 GB.
- Hardware objetivo: AMD Ryzen AI Max+ 395 (gfx1151, Radeon 8060S integrada). No se documenta soporte en otras GPUs.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; estos ficheros estan orientados a ROCm sobre Strix Halo.
- Opciones de despliegue: Super Roc (`superroc serve`, versiones 0.27.3 o posteriores; COHERENT requiere 0.28.1 o posterior), Lemonade y llama.cpp (etiquetado como compatible), con el drafter `Qwen3.8-27B-DFlash2-Q4_K_M.gguf` de z-lab.
- Control de memoria: `--context` define la longitud de chat reservada; sin el, el servidor reserva el maximo soportado.
- Consumo: aproximadamente 140 W para todo el chip bajo carga, con perfil "performance"; con limites de potencia inferiores las velocidades bajan.
- Latencia y throughput: hasta 753 tok/s de prompt y 77,0 tok/s de generacion en LEAN, hasta 602/68,0 en FAST y 577/60,0 en COHERENT, segun los textos de prueba.

## Comparativa con modelos similares

| Modelo / fichero | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| LEAN (ROCmFP4) | 27,3 B | 131.072 | 753 / 77,0 tok/s | Apache-2.0 | GGUF en este repo |
| FAST (ROCmFP5) | 27,3 B | 131.072 | 602 / 68,0 tok/s | Apache-2.0 | GGUF en este repo |
| COHERENT (ROCmFP5) | 27,3 B | 131.072 | 577 / 60,0 tok/s | Apache-2.0 | GGUF en este repo |
| `Qwen3.8-27B-Q4_0_ROCMFP4_FAST` (anterior) | 27,3 B | no disponible | 4,25 bits/peso, 14,3 GB | Apache-2.0 | Fichero previo del mismo autor |

Como comparativa externa solo se referencia el drafter `z-lab/Qwen3.8-27B-DFlash2-GGUF`, que no es un modelo alternativo sino un componente auxiliar. No hay datos de otros modelos de 27B cuantizados para Strix Halo en la informacion disponible.

## Limitaciones y advertencias

- Las velocidades publicadas corresponden a un unico hardware (Ryzen AI Max+ 395, 128 GB, perfil "performance") y dependen del tipo de texto: la generacion en prosa ronda 22-27 tok/s frente a 36-53 tok/s en codigo.
- La variante COHERENT presenta un fallo conocido en versiones de Super Roc anteriores a 0.28.1: se leian mal dos tablas pequenas al escribir una sola palabra; requiere actualizar el motor.
- La cuantizacion introducen perdida de fidelidad medida: hasta un 5,5 % de discrepancias en la siguiente palabra con LEAN y un 3,5 % con COHERENT.
- La licencia Apache-2.0 corresponde al modelo base; el autor no impone restricciones adicionales, pero no se detallan los terminos del modelo original Qwen mas alla de lo indicado.
- No se documentan idiomas soportados ni si las capacidades multilingues del base se preservan tras la cuantizacion.
- No hay datos de sesgo ni evaluaciones de seguridad ni de alucinacion en la model card.
- Riesgo de alucinacion inherente a modelos generativos de esta familia: no se aporta ninguna evaluacion especifica.
- No se documenta soporte de tool calling ni comportamiento en pipelines agente con multiples pasos; habria que validarlo antes de usarlo en produccion.
- El repositorio ocupa 208,2 GB por acumular varias versiones de ficheros; conviene descargar solo la variante necesaria junto a su `.recipe.json`.
- La arquitectura interna del modelo base no se detalla, por lo que no se puede verificar su naturaleza (densa o MoE) desde esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Drafter DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2-GGUF
- Super Roc 0.27.3: https://github.com/kingjones30/superroc/releases/tag/v0.27.3
- Super Roc 0.28.1: https://github.com/kingjones30/superroc/releases/tag/v0.28.1
- Strix Benchmarks: https://github.com/JohannesBertens/strix-benchmarks
- Video de demostracion: https://huggingface.co/kingjones777/Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF/resolve/main/media/qwen3.8-27b.mp4
