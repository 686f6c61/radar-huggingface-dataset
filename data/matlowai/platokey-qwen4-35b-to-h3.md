# MATLOWAI/platokey-qwen4-35b-to-h3

## Resumen

PlatoKey (`Qwen4-35B → H3`) es un conjunto de adaptadores de proyección desarrollado por MATLOWAI que permite reutilizar un modelo de lenguaje ya cargado en memoria (`Qwen/Qwen4-35B-A3B`) como codificador de texto y visión para el generador de vídeo `MiniMax-H3`. En lugar de cargar un codificador de texto dedicado de 17,45 GiB (`Qwen3-VL-32B`), PlatoKey proyecta las activaciones internas del backbone congelado de Qwen4 hacia la manifold de condicionamiento de la capa 50 del DiT de MiniMax-H3 mediante un archivo de 50,28 MB en texto puro o 84,59 MB en la variante multimodal `PlatoKey-VL v4`.

El proyecto se enmarca en una investigación en fase alfa (`v0.4-alpha`) y no modifica ningún peso de Qwen4-35B ni de MiniMax-H3: el núcleo de texto puro mantiene un delta congelado de 0,00000000. Su relevancia radica en la reducción de huella de memoria (211× menor que el codificador nativo) y en la eliminación de un componente separado del pipeline de generación de vídeo con audio sincronizado (`Ref2VA`).

El repositorio ocupa 0,2 GB, tiene 34 descargas y 0 likes, y se distribuye bajo licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptadores de proyección (puente de capas) sobre backbone Qwen4-35B-A3B congelado hacia el DiT de MiniMax-H3 (capa 50) |
| Parámetros totales | No disponible (el repo contiene adaptadores de 50,28 MB en texto puro y 84,59 MB en multimodal; el backbone base Qwen4-35B-A3B no se incluye) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (pesos de los adaptadores); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

PlatoKey no es un modelo generativo autónomo, sino un conjunto de módulos de proyección entrenados sobre representaciones intermedias de Qwen4-35B-A3B. El núcleo de texto puro (`PlatoKey Core`, 50,28 MB en BF16) toma las capas de texto 10, 19, 27, 34, 38 y 39 del backbone congelado y las proyecta a la manifold de condicionamiento de la capa 50 del DiT de MiniMax-H3. La variante multimodal `PlatoKey-VL v4` añade un puente visual de 21,86 MB (profundidades ViT 20, 23, 25 y 26 más capas L19 y L34, con RMSNorm y Pos2D), un residual de sufijo multimodal de 7,54 MB y una pasada de pulido de un paso (`H3-KV Polish`, 4,91 MB) que corrige las claves y valores de texto del DiT.

El entrenamiento emplea una métrica de pullback riemanniano no lineal sobre el DiT (`g_c = J_D(c)^T J_D(c)`), reequilibrado de dominio para arte estilizado y una pasada de autocrrección de un paso. El autor reporta una reducción del MSE de `(K_text, V_text)` del −17,1 % frente a la versión anterior, y mejoras en `Ref2VA` de −35,8 % de MSE de píxel en un caso OOD no visto (`Red Fox Explorer Study`) y +18,78 puntos en `DINOv2 vs Native` en el caso `Observatory`. No se documentan el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Proyección de representaciones de texto de Qwen4-35B-A3B a la manifold de condicionamiento del DiT de MiniMax-H3 (capa 50) sin cargar un codificador de texto dedicado.
- Proyección multimodal de visión (ViT nativo de 27 capas de Qwen4) para generación de vídeo condicionada por imagen (`Ref2VA`).
- Generación de vídeo con audio hablado sincronizado (`p302`) a través de MiniMax-H3, con resultados reportados de 12/12 y 13/13 de fidelidad literal en los casos de prueba.
- Pasada de pulido de un paso (`1-Step Self-Correcting H3-KV Polish Pass`) que corrige las claves y valores de texto del DiT.
- Vista previa `x0` en el paso 4 de 20 sin pasadas adicionales del DiT (`TAEH3` Step-4 Live Eye), con 12/12 (100 %, AUROC 1,000) y 5,0× de cómputo ahorrado.
- Integración con el ecosistema `ComfyUI-MAINodes v4` y `KVDeck`.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso propias; estas dependen del backbone Qwen4-35B-A3B subyacente.

## Casos de uso

- Generación de vídeo condicionada por texto en pipelines existentes de MiniMax-H3: sustituir el codificador de texto `Qwen3-VL-32B` de 17,45 GiB por el adaptador de 50,28 MB permite liberar memoria en GPUs con VRAM limitada sin cambiar el DiT ni el backbone.
- Generación de vídeo con imagen de referencia (`Ref2VA`) y audio hablado sincronizado: la variante `PlatoKey-VL v4` unifica texto y visión en un único archivo de 84,59 MB, adecuada para escenarios donde se requiere coherencia entre la imagen de referencia y el diálogo generado.
- Prototipado rápido en ComfyUI: la integración con `ComfyUI-MAINodes v4` y `KVDeck` permite construir flujos de generación de vídeo con memoria de mundo (`kvdeck-world-memory-mainodes`) reutilizando un backbone Qwen4 ya cargado.
- Investigación en adaptadores de proyección entre backbones: el enfoque de pullback riemanniano y la pasada de pulido de un paso son reproducibles como técnica para conectar un LLM congelado a un modelo de difusión sin reentrenar ninguno de los dos.
- Evaluación de calidad de condicionamiento en tiempo real: la `TAEH3` Step-4 Live Eye (8,73 ms de slice más 19,33 ms de ViT de Qwen4, 28,06 ms totales) permite inspeccionar la calidad de la condición en el paso 4 de 20 con 5,0× menos cómputo, útil para depurar prompts y referencias antes de lanzar la generación completa.
- Despliegue en entornos con presupuesto de memoria ajustado: al eliminar el codificador de 17,45 GiB, el pipeline completo cabe en configuraciones donde antes no era viable, manteniendo el DiT de MiniMax-H3 y el backbone Qwen4-35B-A3B.

## Benchmarks y rendimiento

| Prueba | Métrica | Resultado reportado |
|---|---|---|
| `Observatory` (Archmage Penguin), `Ref2VA` 864×480×141f, 20 pasos | `DINOv2 vs Native` | +18,78 pts (0,6466 → 0,8344) |
| `Observatory` | `CLIP vs Ref` | 0,7939 (nativo 32B: 0,7886) |
| `Observatory` | MSE de píxel vs. nativo | −7,0 % |
| `Observatory` | Fidelidad de habla `p302` | 12/12 literal, 0 clips, −1,09 dBFS |
| `Greenhouse` (no visto) | `DINOv2 vs Ref` | 0,6089 (nativo 32B: 0,5909) |
| `Greenhouse` | MSE de píxel vs. v3 | −6,0 % (SSIM 0,276 → 0,290) |
| `Greenhouse` | Fidelidad de habla `p302` | 14/14 léxica, 0 clips, −0,40 dBFS |
| `Red Fox Explorer Study` (no visto) | MSE de píxel vs. nativo 32B | −35,8 % |
| `Red Fox Explorer Study` | `DINOv2` | 0,9368 |
| `Red Fox Explorer Study` | Fidelidad de habla `p302` | 13/13 literal |
| `TAEH3` Step-4/20 Live Eye | Acierto / AUROC | 12/12 (100 %) / 1,000 |
| `TAEH3` Step-4/20 Live Eye | Latencia | 8,73 ms slice + 19,33 ms ViT Qwen4 = 28,06 ms (5,0× cómputo ahorrado) |
| Núcleo de texto puro | Delta congelado | 0,00000000 |
| Reducción de MSE `(K_text, V_text)` del DiT | vs. versión anterior | −17,1 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM de los adaptadores: 50,28 MB (texto puro) o 84,59 MB (multimodal `PlatoKey-VL v4`) en BF16, más el backbone Qwen4-35B-A3B y el DiT de MiniMax-H3 que deben estar cargados.
- Ahorro de VRAM: elimina el codificador de texto `Qwen3-VL-32B` de 17,45 GiB del pipeline.
- GPU recomendadas: no disponible en la información proporcionada; el requisito dominante es el del backbone Qwen4-35B-A3B y el DiT de MiniMax-H3.
- Cabe en GPU de consumo: no disponible; depende del backbone y del DiT, no de los adaptadores.
- Opciones de despliegue: `ComfyUI-MAINodes v4` (`MATLOWAI/kvdeck-world-memory-mainodes`), `KVDeck` (`matlowai/KVDeck`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: `TAEH3` Step-4 Live Eye con 8,73 ms de slice y 19,33 ms de ViT de Qwen4 (28,06 ms totales). No se documenta throughput de generación completa.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlatoKey (`Qwen4-35B → H3`) | Adaptador de proyección texto | 50,28 MB | No disponible | Apache-2.0 | Hugging Face (34 descargas) |
| PlatoKey-VL v4 (`Qwen4-35B → H3`) | Adaptador de proyección multimodal | 84,59 MB | No disponible | Apache-2.0 | Hugging Face |
| Codificador nativo `Qwen3-VL-32B` | Codificador de texto/visión dedicado | 17,45 GiB | No disponible | No disponible | Uso en pipeline MiniMax-H3 |
| `PlatoEar (MOSS-0.6B → Qwen4-35B)` | Adaptador de audio a Qwen4 | 52 MB | No disponible | Apache-2.0 / MIT | Hugging Face (`MATLOWAI/platoear-moss-to-qwen4-35b`) |

La comparativa se limita a los componentes del mismo ecosistema `Plato*` y al codificador nativo que sustituye; no se dispone de alternativas externas equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Estado de investigación alfa (`v0.4-alpha`): el autor lo etiqueta como "Active Research Alpha", por lo que la API y los pesos pueden cambiar sin aviso.
- Dependencia estricta del backbone: requiere `Qwen/Qwen4-35B-A3B` cargado y congelado; no funciona de forma autónoma ni con otros backbones.
- Dependencia del DiT: los adaptadores están entrenados específicamente para la capa 50 de `MiniMax-H3`; no son portables a otros modelos de difusión.
- Las métricas reportadas (`DINOv2`, `CLIP`, MSE de píxel, fidelidad `p302`) provienen del propio autor y no de una evaluación independiente.
- El autor reconoce una nota menor de pronunciación (`"peetal"`) en el caso `Greenhouse`, lo que indica que la fidelidad de habla no es perfecta en todos los casos.
- No se documentan sesgos, cobertura de idiomas ni comportamiento fuera de los dominios de prueba (arte estilizado, escenas OOD).
- Licencia Apache-2.0 para los adaptadores; las licencias del backbone Qwen4-35B-A3B y del DiT MiniMax-H3 deben verificarse por separado antes de uso comercial.
- El repositorio ocupa 0,2 GB y no incluye el backbone ni el DiT; el despliegue completo requiere descargar esos componentes aparte.

## Enlaces

- Hugging Face: https://huggingface.co/MATLOWAI/platokey-qwen4-35b-to-h3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PlatoEar: https://huggingface.co/MATLOWAI/platoear-moss-to-qwen4-35b
- ComfyUI-MAINodes v4 (Hugging Face): https://huggingface.co/MATLOWAI/kvdeck-world-memory-mainodes
- ComfyUI-MAINodes (GitHub): https://github.com/matlowai/ComfyUI-MAINodes/tree/kvdeck-text-bricks
- KVDeck: https://github.com/matlowai/KVDeck
- Vídeo de prueba 1 (Observatory): https://huggingface.co/MATLOWAI/platokey-qwen4-35b-to-h3/resolve/main/assets/prompt1_observatory_native_v3_v4_1x3_discord20mb.mp4
- Vídeo de prueba 2 (Greenhouse): https://huggingface.co/MATLOWAI/platokey-qwen4-35b-to-h3/resolve/main/assets/prompt2_greenhouse_native_v3_v4_1x3_discord20mb.mp4
- Vídeo de prueba 3 (Red Fox Explorer Study): https://huggingface.co/MATLOWAI/platokey-qwen4-35b-to-h3/resolve/main/assets/prompt3_fox_study_native_v3_v4_1x3_discord20mb.mp4
