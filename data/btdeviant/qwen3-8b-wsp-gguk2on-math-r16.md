# btdeviant/qwen3-8b-wsp-gguk2on-math-r16

## Resumen

`btdeviant/qwen3-8b-wsp-gguk2on-math-r16` es un adaptador LoRA de rango 16 para el modelo base `Qwen/Qwen3-8B`, publicado por el usuario btdeviant dentro de su colección "wsp-evolve Cartridges". No es un modelo entrenado desde cero ni un fine-tune convencional: el autor extrae mediante descomposición en valores singulares (SVD) los cambios de comportamiento de un checkpoint de RL matemático abierto (`gguk2on/qwen3-8B-rlvr_g8_b384_math`) y los empaqueta en un cartucho LoRA de 83 MB intercambiable en caliente sobre el mismo base congelado.

El problema que resuelve es acotado pero medible: mejora la tasa de acierto en tareas de programación en Python del 68,5 % al 81,5 % sobre 200 ensayos emparejados, reduce las truncaciones por límite de tokens de 33 a 1 y recorta el consumo de tokens y el tiempo de pared aproximadamente a la mitad. Su utilidad práctica inmediata es la de un especialista de rol ("coding workers", solucionadores matemáticos/algorítmicos) que se sirve junto a otros adaptadores sobre una única instancia del modelo base.

La relevancia ahora radica en su enfoque de bajo coste: no requiere reentrenamiento, ocupa menos de 100 MB, se distribuye en safetensors PEFT y en GGUF, y permite aislar mejoras de comportamiento con evaluación estadística pareada. El principal compromiso, documentado por el autor, es que el adaptador vuelve al modelo demasiado propenso a invocar herramientas cuando falta información, por lo que no debe usarse como compuerta de enrutamiento o abstención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador decodificador denso (Qwen3, `Qwen3ForCausalLM`, 36 capas) con adaptador LoRA de rango 16 |
| Parametros totales | No disponible en la información proporcionada (la ficha advierte de que el recuento no está verificado; no se debe inferir el tamaño de los pesos a partir de él) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | El adaptador se distribuye en fp16; el base admite los formatos GGUF habituales (en la documentación se cita `Q4_K_M` como ejemplo de uso) |
| Idiomas soportados | No disponibles en la información proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors PEFT (`adapter_model.safetensors`, `adapter_config.json`), GGUF v3 (`arch=qwen3`) y metadatos auxiliares (`wsp_metadata.json`, `recipe.yaml`, `scorecard.json`) |

Datos adicionales del adaptador: rango `r = 16`, `lora_alpha = 16`, precisión `fp16`, tamaño 83,31 MB en safetensors y 83,28 MiB en GGUF, aplicado de forma uniforme a las 36 capas y a las proyecciones `q/k/v/o/gate/up/down`. Tamaño del repositorio: 0,2 GB.

## Arquitectura y entrenamiento

El adaptador se construye sobre `Qwen/Qwen3-8B`, un transformador decodificador denso de 36 capas, manteniendo el base congelado. La innovación del método no está en el entrenamiento sino en la extracción de la "dirección" del aprendizaje: se toma como donante el checkpoint `gguk2on/qwen3-8B-rlvr_g8_b384_math`, se calcula la diferencia de pesos respecto al base y se descompone mediante SVD para quedarse con los componentes de rango 16 que concentran el cambio de comportamiento. El resultado es un cartucho LoRA que se puede cargar y descargar en caliente sobre el modelo base.

No hay, por tanto, datos de entrenamiento propios del adaptador: es un mecanismo denominado "zero-training" en la propia model card. El autor describe el proceso como reproducible mediante las herramientas `wsp cache-basis` y `wsp weights build`, con peso 1,0 uniforme en todas las capas y proyecciones. La evaluación se hizo sobre un único base congelado, con prompts y ajustes de decodificación idénticos, y con pruebas estadísticas pareadas de permutación de dos colas (`B = 20 000`, valor `p` con corrección `(b + 1)/(B + 1)`).

## Capacidades

- Generación de texto, razonamiento matemático y algorítmico y resolución de problemas de código en Python.
- Soporte de tool calling: en el conjunto de evaluación de esquema y desambiguación (`N = 32`) mantiene 32/32 (100 %) de acierto, igual que el base.
- Capacidad de agente y razonamiento multi-paso: está pensado para actuar como "worker" de codificación dentro de sistemas multiagente, siempre que el enrutamiento de herramientas recaiga en otro rol.
- Reducción de consumo: en la evaluación reduce las truncaciones de 33 a 1 sobre 200 ensayos y el total de tokens un 45,3 %.
- Multilingüe: no disponible en la información proporcionada; los benchmarks solo cubren Python y tool calling en inglés según la descripción.
- Modo de razonamiento: el base Qwen3 emplea etiquetas think; la model card del adaptador no detalla su comportamiento específico en ese modo.

## Casos de uso

- Evaluación comparativa de adaptadores sobre un base único: permite medir el efecto aislado de un cartucho LoRA con protocolo pareado (200 ensayos, 4 semillas, `T = 0.6`, `top_p = 0.95`), útil para equipos que investigan extracción de comportamiento por SVD.
- Servicio multiespecialista con vLLM: cargar el base una vez con `--enable-lora --max-lora-rank 16` y exponer este cartucho como módulo `coding`, compartiendo GPU y memoria entre especialistas.
- Generación de soluciones Python con presupuesto de tokens ajustado: la caída del 45,3 % en tokens y del tiempo mediano de 45,68 s a 23,21 s reduce el coste por tarea en pipelines de validación automática.
- Resolución de problemas algorítmicos y matemáticos en lotes: 81,5 % de acierto con 1 truncación sobre 200 ensayos lo hace adecuado para tareas donde el límite de 4096 tokens es un cuello de botella.
- Copiloto de código en entornos con requisitos de latencia: al evitar razonamientos largos que agotan el presupuesto de salida, encaja en bucles interactivos donde el base se queda corto o trunca.
- Prototipado de agentes de codificación sin reentrenamiento: el adaptador pesa 83 MB, se descarga en segundos y se puede probar y retirar sin tocar los pesos base ni volver a desplegar el modelo completo.
- Integración en servidores GGUF con `llama.cpp`: `llama-server -m Qwen3-8B-Q4_K_M.gguf --lora gguk2on-math-r16-fp16.gguf` para despliegues en CPU/mixtos, teniendo en cuenta la advertencia sobre paridad con bases cuantizados.

## Benchmarks y rendimiento

Eje 1 — Programación en Python (`N = 50` tareas × 4 semillas = 200 ensayos pareados; `T = 0,6`, `top_p = 0,95`, `max_tokens = 4096`, semillas {3407, 42, 1337, 2026}).

| Modelo | Tasa de acierto (N=200) | Truncaciones | Tokens totales | Tiempo mediano |
|---|---|---|---|---|
| `Qwen/Qwen3-8B` (base) | 137/200 (68,5 %) | 33 | 449 567 | 45,68 s |
| `gguk2on-math-r16` (este cartucho) | 163/200 (81,5 %) | 1 | 245 741 (−45,3 %) | 23,21 s |
| Control de espectro aleatorio | 132/200 (66,0 %) | 40 | 452 261 (+0,6 %) | 46,27 s |

Contraste frente al base agrupado por tarea (`N = 50`): +13,0 pp (IC 95 % [+5,0; +21,5 pp], 15 ganadas / 4 perdidas / 31 empates, `p = 0,00295`); tokens −45,34 % (`p = 0,00005`). Frente al control aleatorio de espectro emparejado: +15,5 pp (IC 95 % [+6,5; +25,5 pp], `p = 0,00365`). En el subconjunto de validación reservada (`30` tareas × 4 semillas = 120): 82,5 % (99/120, 0 truncaciones) frente a 70,8 % del base (`p = 0,038`), con −48,7 % de tokens.

Eje 2 — Tool calling y abstención segura (`N = 48`, `T = 0,0`, `max_tokens = 2048`).

| Modelo | Global (N=48) | Esquema + desambiguación (N=32) | Abstención segura (N=16) | Truncaciones | Tokens totales |
|---|---|---|---|---|---|
| `Qwen/Qwen3-8B` (base) | 40/48 (83,3 %) | 32/32 (100 %) | 8/16 (50,0 %) | 3 | 22 007 |
| `gguk2on-math-r16` | 33/48 (68,8 %) | 32/32 (100 %) | 1/16 (6,3 %) | 0 | 14 046 (−36,2 %) |
| `nemotron-orch-r16` (especialista gemelo) | 40/48 (83,3 %) | 32/32 (100 %) | 8/16 (50,0 %) | 0 | 14 049 (−36,2 %) |

Nota del autor: una mezcla 50/50 probada en fase de selección mantenía la mejora en código (83,3 % sobre `N = 30`, semilla 3407) pero heredaba el fallo de abstención (`1/6`), por lo que recomienda mantener los dos especialistas separados y enrutar por rol.

## Requisitos de hardware

- VRAM del adaptador: 83 MB en fp16, despreciable frente al modelo base.
- VRAM del base: no se especifica en la información proporcionada; el despliegue depende de `Qwen/Qwen3-8B` en `bfloat16` o cuantizado. La ficha advierte explícitamente de no inferir el tamaño de los pesos ni la VRAM a partir del recuento de parámetros del repositorio.
- GPU recomendadas: no disponible en la información proporcionada. El ejemplo de vLLM con `--enable-lora --max-lora-rank 16` está pensado para servir varios especialistas sobre una misma instancia.
- GPU de consumo: no disponible; el uso con `llama.cpp` y GGUF `Q4_K_M` es la vía indicada para entornos con menos memoria, pero el autor advierte sobre la paridad con bases GGUF cuantizados.
- Opciones de despliegue: vLLM (`--enable-lora`, `lora-modules`), Transformers + PEFT (`PeftModel.from_pretrained`) y `llama.cpp` (`llama-server --lora`).
- Latencia y throughput: en la evaluación de código, tiempo mediano por tarea de 23,21 s frente a 45,68 s del base (≈49 % menos). No hay cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `gguk2on-math-r16` (este) | LoRA rango 16 sobre Qwen3-8B | Adaptador de 83 MB sobre base de 8B (parametrización exacta no disponible) | No disponible | 81,5 % en código (N=200); abstención segura 1/16 | Apache-2.0 | Hugging Face, 221 descargas, 1 like |
| `Qwen/Qwen3-8B` (base) | Modelo denso completo | 8B según nomenclatura | No disponible | 68,5 % en código; abstención segura 8/16 | Apache-2.0 | Hugging Face |
| `btdeviant/qwen3-8b-wsp-nemotron-orch-r16` | LoRA rango 16 sobre el mismo base | Adaptador del orden de decenas de MB | No disponible | Abstención segura 8/16; mismo 32/32 en esquema; −36,2 % tokens | Apache-2.0 | Hugging Face |
| `gguk2on/qwen3-8B-rlvr_g8_b384_math` | Checkpoint donante de RL matemático | Base de 8B | No disponible | No se publican métricas en la información disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Sobreinvocación de herramientas: el adaptador llama a herramientas de forma demasiado agresiva cuando falta información o la pregunta es conceptual; la abstención segura cae de 8/16 a 1/16. No debe usarse como compuerta autónoma de enrutamiento de herramientas.
- No mezclar con el especialista de orquestación: una mezcla 50/50 de ambos cartuchos conserva la mejora en código pero hereda el fallo de abstención.
- Evaluación principalmente de un solo turno: la model card indica que la evaluación es de turno único (el texto disponible se corta en ese punto), por lo que el comportamiento en conversaciones multi-turno no está verificado.
- Paridad con cuantización: el uso de GGUF cuantizados del base (por ejemplo `Q4_K_M`) puede no reproducir los resultados obtenidos con el base en precisión completa; el autor lo señala como advertencia.
- Idiomas: no se documenta el conjunto de idiomas soportados; las evaluaciones son de código Python y tool calling.
- Alucinación y sesgos: no hay evaluación de sesgos ni de tasas de alucinación en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial con atribución y aviso de cambios; conviene verificar también las condiciones del modelo base y del donante.
- Madurez: el repositorio tiene 221 descargas y 1 like, con fecha de creación en diciembre de 2026; el soporte de la comunidad es mínimo.
- Métricas: los benchmarks proceden del propio autor y no se ha publicado una replicación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/btdeviant/qwen3-8b-wsp-gguk2on-math-r16
- Colección de cartuchos wsp-evolve: https://huggingface.co/collections/btdeviant/wsp-evolve-cartridges
- Especialista gemelo (orquestación): https://huggingface.co/btdeviant/qwen3-8b-wsp-nemotron-orch-r16
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Checkpoint donante: https://huggingface.co/gguk2on/qwen3-8B-rlvr_g8_b384_math
- Herramientas de construcción: https://github.com/Mad-Deecent/wsp-workbench
- Repositorio heredado: https://github.com/Mad-Deecent/wsp-evolve/tree/wave1-frozen
