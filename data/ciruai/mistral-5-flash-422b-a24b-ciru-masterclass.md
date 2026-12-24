# ciruai/Mistral-5-Flash-422B-A24B-Ciru-MASTERCLASS

## Resumen

Mistral 5 Flash 422B A24B Ciru MASTERCLASS es una cuantización de alta velocidad del modelo multimodal Mistral 5 Flash 422B A24B, publicada por el usuario ciruai sobre el checkpoint base `mistralai/NemoChonk-Flash-422B-A24B-Preview`. Se trata de una arquitectura Mixture of Experts (MoE) con 422.000 millones de parámetros totales y 24.000 millones activos por token, que incorpora un codificador de visión Pixtral y soporta diez idiomas.

La variante MASTERCLASS está optimizada específicamente para ejecutarse en una única APU AMD Strix Halo (`gfx1151`) con 128 GB de memoria unificada, sin descarga a SSD. Comprime el tronco denso y la cabeza de salida a 3-4 bits (esquema G3/G4 con algunos bloques G6U) mientras mantiene los expertos enrutados en CVQ-v3 a 1,85 bits por peso y la visión en BF16 sin pérdida, totalizando 103,39 GiB de pesos. Frente a la variante CROWN del mismo autor, sacrifica una fracción mínima de fidelidad (diferencia de KL de 0,004) a cambio de aproximadamente un 20 % más de velocidad de decodificación y 4,35 GiB adicionales de margen para caché KV.

Es relevante ahora porque demuestra que un modelo MoE multimodal de más de 400.000 millones de parámetros puede servirse de forma interactiva en hardware de consumo de gama alta (AMD Strix Halo), con soporte de decodificación especulativa MTP-3, contexto largo verificado hasta 96.000 tokens y una ficha de calidad de 22/22 pruebas superadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + visión), con bloques densos, expertos enrutados, atención DSA y cabeza MTP para decodificación especulativa |
| Parametros totales | 422B |
| Parametros activos | 24B (A24B) |
| Longitud de contexto | Hasta 122K tokens evaluados en decodificación; NIAH verificado a 23K, 47K y 96K; caché KV en F16 exacta |
| Tipos de cuantizacion | Expertos enrutados en CVQ-v3 P4 a 1,85 bpw; tronco denso y `lm_head` en G3/G4 (3-4 bits) con bloques G6U seleccionados; visión en BF16 sin pérdida (3,16 GiB) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | Mistral 5 Ecosystem Open-Weight License (categoría `other`) |
| Formato de pesos | Safetensors (formato Loom, `model.json` + `model.json.lock`, esquema `loom-card/3`) |
| Tamaño del repositorio | 111,1 GB |
| Pesos totales del build | 103,39 GiB (100,23 GiB LLM + 3,16 GiB visión) |
| Librería de inferencia | hrx-loom 0.3.0+ciru.6 |
| Hardware objetivo | AMD Strix Halo (`gfx1151`), 128 GB de RAM unificada |

## Arquitectura y entrenamiento

El modelo es un transformer Mixture of Experts con 422.000 millones de parámetros totales y 24.000 millones activos por token, derivado del checkpoint `mistralai/NemoChonk-Flash-422B-A24B-Preview`. Incluye un codificador de visión Pixtral en BF16 sin pérdida (3,16 GiB) con FlashAttention-2 parcheado, que permite hasta 768 imágenes por conversación mediante `control.loom`. La atención utiliza DSA (atención dispersa) con Top-2048 y WMMA F16 sin spill, y el modelo incorpora una cabeza MTP (multi-token prediction) para decodificación especulativa con shortlist de 64K.

La cuantización es una obra de ingeniería propia del autor: CVQ-v3 es un cuantizador trellis con LDLQ ponderado por Hessian aplicado a los 512 expertos enrutados de cada capa MoE, mientras que el tronco denso y `lm_head` se comprimen a G3/G4. El paquete incluye kernels Loom v7 para `gfx1151` con scatter paralelo de MoE en prefill, aliasado de scratch en cinco pools disjuntos (-2,62 GB de GTT) y un shortlist argmax fusionado de 64K para MTP-3. No se han publicado en la información disponible detalles sobre el dataset de entrenamiento original, el número de tokens o si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto en diez idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Razonamiento matemático y de código: la ficha reporta 163/164 en HumanEval (99,4 % pass@1) y una batería de calidad de 22/22 pruebas, incluyendo 10/10 en matemáticas, código y JSON.
- Visión multimodal (image-text-to-text): codificador Pixtral en BF16 con soporte de hasta 768 imágenes por conversación.
- Tool calling / function calling: 5/5 en pruebas de tool calls de Mistral v15.
- Agentes de código multi-paso: evaluado como coding-agent con replay de contexto hasta 122K tokens.
- Contexto largo: NIAH sin caché a 23K, 47K y 96K tokens (3/3).
- Decodificación especulativa MTP-3 con shortlist de 64K y fallback de cabeza completa para tokens fuera de vocabulario.
- Servido multiusuario con decodificación batcheada; reutilización de prefijo multimodal y checkpoints de rollback pre-imagen para sesiones largas de agente.

## Casos de uso

- Agente de programación interactivo: el modelo mantiene sesiones de coding-agent con contexto de hasta 122K tokens y decodifica a 20,3-25,3 t/s con MTP-3, lo que permite iteraciones rápidas sobre repositorios grandes sin recargar el contexto.
- Asistente de atención al cliente multimodal: la ventana de contexto larga (verificada a 96K con NIAH) y la reutilización de prefijo multimodal permiten hilos multi-turno con imágenes adjuntas (capturas, documentos escaneados) sin perder el historial.
- Generación y revisión de código en CI/CD: el tool calling (5/5 en pruebas) y HumanEval de 99,4 % lo hacen apto para pipelines que invocan funciones o generan parches JSON verificables.
- Análisis de documentos con imágenes: el codificador Pixtral admite hasta 768 imágenes por conversación, útil para revisar informes, facturas o diagramas en una sola sesión.
- Razonamiento matemático con trazas: el rendimiento en matemáticas (35,5 t/s en decodificación) y la coincidencia Top-1 del 91,1 % respecto al modelo nativo permiten usarlo en tutoría o resolución paso a paso.
- Servicio multiusuario en hardware local: el throughput agregado de 50,5/63,3/71,1 t/s con 4/8/16 usuarios lo hace viable para un servidor de inferencia departamental sobre una única máquina Strix Halo.
- Procesamiento multilingüe: diez idiomas soportados con contexto largo para traducción, resumen o clasificación de documentos extensos.

## Benchmarks y rendimiento

| Métrica | Ciru MASTERCLASS | Ciru CROWN | EXL3 1,75bpw |
|---|---:|---:|---:|
| KL held-out | 0,055 | 0,051 | 0,094 |
| Coincidencia Top-1 held-out | 92,9 % | 93,3 % | 91,5 % |
| Coincidencia Top-10 held-out | 99,9 % | 99,9 % | 99,6 % |
| KL de razonamiento | 0,111 | 0,106 | 0,137 |
| Coincidencia Top-1 de razonamiento | 91,1 % | 91,6 % | 90,1 % |
| HumanEval (163-164 tareas, pass@1) | 163/164 (99,4 %) | 164/164 (100,0 %) | no disponible |

| Escenario de decodificación (MTP-3, 64K shortlist) | MASTERCLASS | CROWN |
|---|---:|---:|
| 1 usuario, prompt corto | 27-35 t/s | 24-27 t/s |
| Coding-agent 2K / 50K / 122K | 25,3 / 21,8 / 20,3 t/s | 20,0 / 17,7 / 16,2 t/s |
| Agregado 4 / 8 / 16 usuarios | 50,5 / 63,3 / 71,1 t/s | 42,4 / 56,4 / 62,4 t/s |
| Prefill sin caché 3,7K / 7,4K / 16K / 65K | 491 / 524 / 580 / 567 t/s | 517 / 531 / 589 / 574 t/s |

Datos adicionales de la ficha: replay de coding-agent con MTP desactivado frente a MTP-3 pasa de 18,6 a 25,3 t/s a 2K, de 17,0 a 21,8 t/s a 50K y de 15,2 a 20,3 t/s a 122K (+30-36 %); batería de calidad 22/22 (5/5 tool calls, 10/10 math/code/JSON, 3/3 NIAH, 4/4 vision Pixtral).

## Requisitos de hardware

- VRAM/RAM estimada: 103,39 GiB de pesos (100,23 LLM + 3,16 visión) más caché KV en F16; el servidor está recomendado con `--memory_bytes=122000000000` (122 GB) en escritorio y hasta 126-128 GB en cabezal dedicado.
- GPU recomendada para este build: una única AMD Strix Halo (`gfx1151`) con 128 GB de RAM unificada; no es para A100, H100 ni RTX 4090 por su tamaño (422B totales, 103 GiB cuantizados).
- Cabe en GPU de consumo: sí, específicamente en APUs AMD Strix Halo de 128 GB con Linux x86-64; en GPUs de consumo tipo RTX 4090 (24 GB) es inviable por tamaño.
- Opciones de despliegue: exclusivamente `hrx-loom` 0.3.0+ciru.6 (comando `loom-serve`); no hay datos sobre soporte de vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: decodificación 27-35 t/s con un usuario y prompt corto, 20,3-25,3 t/s con coding-agent, prefill 491-589 t/s hasta 65K, y agregado de 50,5-71,1 t/s con 4-16 usuarios.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Flash-422B-A24B-Ciru-MASTERCLASS | 422B / 24B | Hasta 122K evaluados; NIAH verificado a 96K | 27-35 t/s 1 usuario; 99,4 % HumanEval | Mistral 5 Ecosystem Open-Weight License | Solo en AMD Strix Halo 128 GB |
| Mistral-5-Flash-422B-A24B-Ciru-CROWN | 422B / 24B | Igual | 24-27 t/s 1 usuario; 100 % HumanEval; KL 0,051 | Mistral 5 Ecosystem Open-Weight License | Solo en AMD Strix Halo 128 GB |
| EXL3 1,75bpw (referencia comparativa de la ficha) | No disponible | No disponible | KL 0,094; Top-1 91,5 % | No disponible | No disponible |

No se dispone de comparativas frente a otros modelos de arquitectura similar fuera de las variantes del propio autor.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible (la ficha no documenta análisis de sesgo).
- Riesgo de alucinación: inherente a los modelos de esta escala; aunque la coincidencia Top-1 de 91,1 % con el modelo nativo indica fidelidad alta, no elimina el riesgo en tareas abiertas.
- Restricción de hardware muy estricta: solo funciona en AMD Strix Halo (`gfx1151`) con 128 GB y Linux x86-64, con el motor `hrx-loom` y la rueda incluida; no hay soporte documentado para GPUs NVIDIA ni para otros backends.
- Limitaciones de contexto: se han verificado 122K tokens en decodificación, pero el comportamiento más allá de ese punto no está documentado.
- Restricciones de licencia: licencia `Mistral 5 Ecosystem Open-Weight License` (categoría `other`), que debe revisarse antes de uso comercial; el autor no garantiza permisos más allá de esa licencia.
- El modelo es un derivado cuantizado del checkpoint base `mistralai/NemoChonk-Flash-422B-A24B-Preview`; la calidad final depende de la fidelidad de la cuantización (KL de 0,055 frente al nativo).
- Para más de 4 usuarios concurrentes la ficha recomienda decodificación batcheada simple en lugar de MTP-3.
- El repositorio es de código abierto con 0 descargas y 1 like en el momento de redactar la ficha, lo que supone un riesgo en cuanto a mantenimiento y comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ciruai/Mistral-5-Flash-422B-A24B-Ciru-MASTERCLASS
- Variante CROWN del mismo autor: https://huggingface.co/ciruai/Mistral-5-Flash-422B-A24B-Ciru-CROWN
- Modelo base: `mistralai/NemoChonk-Flash-422B-A24B-Preview` (no se ha facilitado URL)
- Motor `hrx-loom`: incluido en `engine/` del repositorio (README: `engine/README.md`); no se ha facilitado URL externa
- Licencia completa: `LICENSE.md` dentro del repositorio
- Paper, blog, repos adicionales o demos: no disponible en la información proporcionada
