# asas2026/PocketGUI-VLM-3B-GGUF

## Resumen

PocketGUI-VLM-3B-GGUF es un paquete de modelos en formato GGUF orientado a agentes GUI en dispositivos Android, publicado por el usuario `asas2026`. Incluye dos componentes: un VLM de 3B parámetros afinado desde Qwen/Qwen2.5-VL-3B-Instruct para grounding de coordenadas en pantalla (tarea L3) y un router de texto puro de 1,5B parámetros afinado desde Qwen/Qwen2.5-1.5B-Instruct para enrutado de intenciones, desambiguación de candidatos y filtrado de relevancia (tarea L2).

El objetivo es ejecutar un agente de uso de teléfono de forma local y privada en un dispositivo Android `arm64-v8a`, sin root, usando `llama.cpp`. El VLM de 3B se exporta en cuantización Q4_K_M (1,80 GiB) junto con un proyector multimodal en FP16 (1,25 GiB); el router de 1,5B se ofrece en Q4_K_M (940,38 MiB) y Q4_0 (891,65 MiB) para CPU u OpenCL en Adreno 740. La verificación del autor se realizó en un Xiaomi 13 con Snapdragon 8 Gen 2, HyperOS 3.0 y Android 16.

La relevancia actual radica en que propone un esquema de dos niveles (router textual ligero y grounding visual solo cuando las reglas de accesibilidad no resuelven un control), con datos de evaluación auditados para evitar fuga de imágenes y con salida JSON estricta mediante gramáticas GBNF. La licencia es Apache 2.0 y el repositorio ocupa 5,2 GB con 530 descargas y 2 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM Qwen2.5-VL) para grounding visual + transformer de texto Qwen2.5 como router |
| Parametros totales | 3.085.938.688 (metadatos del Hub; el componente VLM es de 3B y el router de 1,5B) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible de forma explícita; la evaluación en dispositivo usa `-c 2048` |
| Tipos de cuantizacion | Q4_K_M y Q4_0 en los pesos de lenguaje; el proyector multimodal se distribuye en FP16 |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El componente de grounding visual parte de Qwen/Qwen2.5-VL-3B-Instruct, un VLM con codificador de visión y proyector multimodal, y se entrena sobre `OS-Copilot/OS-Atlas-data` (dominio `mobile_domain`, con `widget_captioning` y `ricosca`). El autor aplica un particionado por grupos a nivel de captura de pantalla para garantizar que no haya imágenes solapadas entre entrenamiento y evaluación: 4.000 muestras de SFT, 1.500 de GRPO y 400 de evaluación bloqueada, más un reparto B02 con 1.028 de GRPO y 300 de validación no vista. El post-entrenamiento es en dos etapas mediante QLoRA con `ms-swift` (`lora_rank=16`, `lora_alpha=32`, `MAX_PIXELS=301056` y `max_visual_tokens=364`, acotado a 384), seguido de GRPO. Las coordenadas de salida son enteros normalizados en el rango [0, 1000] con formato `[x, y]`.

El router textual de 1,5B se afina desde Qwen/Qwen2.5-1.5B-Instruct sobre un conjunto generado de forma determinista con `scripts/build_b03_text_data.py`: 1.082 muestras de entrenamiento con un 58,23 % de negativos difíciles y 192 de validación disjunta por dominio con un 59,38 % de negativos difíciles, auditado con cero solapamiento frente a los conjuntos bloqueados `eval/e0_benchmark.jsonl` y `eval/e0_smoke.jsonl`. Cubre los tres dialectos de enrutado en tiempo de ejecución (`e0_text`, `router.select_prompt` y `social_agent.judge_content_llm`) con negativos contrastivos de eliminación de objetivo, ambigüedad, cruce de dominio, alto riesgo e inyección de prompt. Se entrenó con LoRA de `ms-swift` durante 3 épocas (`lora_rank=16`, `lora_alpha=32`, `lr=1e-4`, `bfloat16` en NVIDIA L4, 327,4 s), y después se fusionó y cuantizó con `llama.cpp`.

## Capacidades

- Grounding visual de controles en capturas de pantalla de Android mediante coordenadas normalizadas `[x, y]` en el rango [0, 1000].
- Salida JSON estricta, forzada con gramáticas GBNF: `{"id": int}` y `{"save": bool}` en el router.
- Enrutado de intención en texto puro (L2): selección de intención, desambiguación de candidatos y filtrado de relevancia de contenido.
- Comprensión multimodal de imagen y texto (pipeline `image-text-to-text`).
- Calibración frente a rechazos y negativos difíciles, incluidos casos de inyección de prompt y alto riesgo.
- Capacidad conversacional básica heredada del modelo base Qwen2.5-Instruct.
- Ejecución en dispositivo Android con `llama.cpp`, sin root, con soporte de CPU (`-t 4`) y de aceleración OpenCL en Adreno 740 (`-ngl 99`).
- Idiomas: chino e inglés.
- No se documentan capacidades de tool calling, agentes multi-paso nativos, audio ni modo de razonamiento explícito.

## Casos de uso

- Grounding de controles en apps Android: cuando las reglas de accesibilidad no identifican un control de forma unívoca, el VLM de 3B recibe la captura y devuelve coordenadas normalizadas para que el agente pueda pulsar el elemento correcto.
- Enrutado de intenciones en el dispositivo: el router de 1,5B clasifica la petición del usuario en texto puro y evita cargar el modelo visual cuando no hace falta, reduciendo el coste de cómputo en móvil.
- Desambiguación de candidatos: con la salida `{"id": int}`, el agente elige entre varias opciones propuestas por el sistema antes de ejecutar una acción.
- Filtrado de relevancia de contenido: mediante `{"save": bool}`, el router decide si un contenido debe persistirse o descartarse, lo que sirve para políticas de privacidad local.
- Automatización de pruebas de interfaz en Android: el VLM se puede usar para localizar botones y campos en capturas reales y generar coordenadas de clic en un pipeline de pruebas.
- Asistentes de accesibilidad: combinación de reglas de accesibilidad (L2) y verificación visual (L3) para usuarios que necesitan interpretar pantallas complejas.
- Ejecución con privacidad por diseño: al correr íntegramente en el dispositivo con llama.cpp, las capturas no salen del terminal, lo que permite su uso en entornos con datos sensibles.
- Evaluación de agentes GUI en investigación: el repositorio publica conjuntos bloqueados y benchmarks con particiones sin fuga, lo que facilita reproducir comparativas.

## Benchmarks y rendimiento

Evaluación de grounding visual en NVIDIA L4, `bfloat16`, `max_visual_tokens=364`, decodificación determinista (`temperature=0.0`, `cache_prompt=False`):

| Conjunto | Etapa | n | JSON válido (%) | Acción correcta (%) | Punto en bbox (%) | P50 / P90 (ms) | Tokens medios |
|---|---|---:|---:|---:|---:|---:|---:|
| B01 (`eval_gui.jsonl`) | SFT | 400 | 100,00 | 100,00 | 71,50 (286/400) | 2240,5 / 2428,7 | 49,1 |
| B01 (`eval_gui.jsonl`) | GRPO_old | 400 | 100,00 | 100,00 | 71,25 (285/400) | 2207,8 / 2386,4 | 49,2 |
| B02 (`val_b02_unseen_sft.jsonl`) | SFT (`max_new_tokens=160`) | 300 | 100,00 | no disponible | 72,00 (216/300) | 2228,2 / 2400,3 | 49,1 |
| B02 (`val_b02_unseen_sft.jsonl`) | B02_GRPO (`max_new_tokens=160`) | 300 | 100,00 | no disponible | 72,67 (218/300) | 2246,7 / 2415,0 | 49,1 |
| B02 (`val_b02_unseen_sft.jsonl`) | B02_GRPO (`max_new_tokens=64`) | 300 | 100,00 | no disponible | 72,67 (218/300) | 2305,1 / 2500,1 | 49,1 |

Pruebas de McNemar apareadas: en B01, ambos aciertan 277, SFT solo 9 y GRPO solo 8 (`p = 1,0`, `chi2 = 0,0`), sin diferencia estadísticamente significativa. En B02, ambos aciertan 213, SFT solo 3 y B02_GRPO solo 5 (`p = 0,7266`), ganancia positiva modesta aún no significativa.

Perfilado en dispositivo (C08, Xiaomi 13, 20 capturas reales, `pocketgui-3b-q4_k_m.gguf` + `mmproj-f16.gguf`, `-c 2048 -np 1`, `temperature=0.0`, `cache_prompt=False`, `max_tokens=160`, `warmup=1`):

| Métrica | CPU (`-t 4`) | Adreno 740 OpenCL (`-ngl 99`) |
|---|---:|---:|
| JSON válido | 95,0 % (19/20) | 95,0 % |

El resto de métricas de la tabla C08 no está disponible en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM para el VLM: aproximadamente 1,80 GiB para `pocketgui-3b-q4_k_m.gguf` más 1,25 GiB para `mmproj-f16.gguf`, es decir, unos 3,05 GiB de pesos; hay que añadir el contexto KV, que en la evaluación en dispositivo se configura con `-c 2048`.
- VRAM/RAM para el router: 940,38 MiB en Q4_K_M o 891,65 MiB en Q4_0.
- GPU de referencia usada en la evaluación: NVIDIA L4 en `bfloat16`, con latencias P50 de 2,2 a 2,3 s por muestra y P90 de 2,4 a 2,5 s.
- Cabe en GPU de consumo: sí, por tamaño de pesos cabría en tarjetas con 4-6 GB de VRAM; no se ha publicado validación específica en RTX 4090 u otras GPU de consumo.
- Despliegue: `llama.cpp` (formato GGUF) y, en Android, ejecución en CPU con `-t 4` o aceleración OpenCL en Adreno 740 con `-ngl 99`. No se mencionan vLLM, Ollama ni TGI.
- En dispositivo (Xiaomi 13, Snapdragon 8 Gen 2): salida JSON válida en el 95,0 % de las 20 capturas probadas tanto en CPU como en OpenCL; la tabla completa de latencias y throughput de C08 no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| PocketGUI-VLM-3B-GGUF | 3B (VLM) + 1,5B (router) | no disponible (uso con `-c 2048`) | Grounding GUI Android en GGUF y agente de móvil | Apache 2.0 | Hugging Face (gguf), código en GitHub |
| Qwen/Qwen2.5-VL-3B-Instruct | 3B | no disponible en la información proporcionada | VLM generalista | Apache 2.0 (según model card de referencia) | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | no disponible en la información proporcionada | LLM de texto generalista | Apache 2.0 (según model card de referencia) | Hugging Face |

La comparativa se limita a los modelos base citados; no se dispone de datos de otros agentes GUI móviles en GGUF para comparar parámetros, contexto ni rendimiento.

## Limitaciones y advertencias

- Idiomas limitados a chino e inglés; no se documenta soporte de castellano ni de otros idiomas.
- El conjunto de entrenamiento del VLM es de dominio móvil Android (`mobile_domain`), por lo que el grounding fuera de ese dominio no está validado.
- Riesgo de alucinación de coordenadas: aunque la salida JSON es válida en el 100 % de las evaluaciones de laboratorio, el acierto de punto dentro de la caja delimitadora se sitúa en torno al 71-73 %, lo que implica un 27-29 % de fallos en la localización.
- En dispositivo, la validez JSON baja al 95,0 % (19/20) sobre 20 capturas, con `max_tokens=160` y decodificación determinista.
- La mejora de GRPO frente a SFT no alcanza significación estadística en las pruebas apareadas (`p = 1,0` en B01 y `p = 0,7266` en B02).
- El router está entrenado para tres dialectos concretos de enrutado en tiempo de ejecución; fuera de esos formatos, el comportamiento no está documentado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las licencias de los modelos base.
- El paquete depende de `llama.cpp` y de gramáticas GBNF para forzar la salida JSON; no se documentan integraciones con servidores de inferencia como vLLM o TGI.
- La evaluación en dispositivo se limita a un único modelo de teléfono (Xiaomi 13, Snapdragon 8 Gen 2, HyperOS 3.0, Android 16); el rendimiento en otros SoC o versiones de Android no está verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asas2026/PocketGUI-VLM-3B-GGUF
- Repositorio GitHub (código, puente de accesibilidad, benchmarks y salvaguardas): https://github.com/KBber/PocketGUI-VLM
- Modelo base VLM: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Modelo base del router: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
- Conjunto de datos: `OS-Copilot/OS-Atlas-data` (no se proporciona URL directa en la información disponible)
