# BH-Language-AI/lumi-vl-8b-cua

## Resumen
LUMI-VL-8B-CUA es un adaptador LoRA de tipo vision-language para *GUI grounding* y uso de ordenador (computer use, CUA), desarrollado por BH-Language-AI sobre el modelo base Qwen/Qwen3.5-9B. Su función es localizar el elemento solicitado por el usuario en una captura de pantalla de escritorio y devolver sus coordenadas normalizadas en el rango 0-1000 con el formato JSON `{"tool":"tap","args":{"x":...,"y":...}}`.

El modelo resuelve el problema de convertir una instrucción en lenguaje natural ("pulsa en Guardar") en una acción ejecutable sobre una interfaz, lo que lo hace relevante en la construcción de agentes de automatización de escritorio. Se distribuye como adaptador PEFT (r64 / alpha 128 sobre atención y MLP) y exige el modelo base Qwen3.5-9B en bf16 con `enable_thinking=False`, ya que no fue entrenado con razonamiento explícito.

Según la model card, el adaptador añade alrededor de +0,6 puntos porcentuales sobre el modelo base en ScreenSpot-Pro, mientras que la mayor parte de la mejora medida en el pipeline (+5,0 pp) proviene de la ampliación (zoom/cascada) aplicada en inferencia y no del entrenamiento adicional.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language basado en transformer (Qwen3.5-9B) con adaptador LoRA r64 / alpha 128 en atención y MLP |
| Parametros totales | 8B nominales segun el nombre comercial sobre base Qwen3.5-9B; tamaño del adaptador en repo de 0.5 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos LoRA en safetensors; no se publica GGUF) |
| Idiomas soportados | bs, hr, sr, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; requiere el modelo base Qwen/Qwen3.5-9B) |

## Arquitectura y entrenamiento
El modelo se compone de un backbone multimodal Qwen3.5-9B sobre el que se inserta un adaptador LoRA de rango 64 y alpha 128 aplicado a las capas de atención y MLP. El entrenamiento de la Stage-2 se realizó en bf16 sobre LUMI-G (8x MI250X) con 4.165 capturas de pantalla de escritorio propias (aplicaciones Windows, 1280x720) a 2 MP de entrada. El adaptador se entrena con `enable_thinking=False` obligatorio, lo que implica que el modelo no produce cadena de razonamiento y responde directamente con el JSON de acción.

La model card documenta varias pruebas de datos adicionales que no mejoraron el resultado: 13,2M de pares web GUI (Aria-UI) redujeron la precisión a 61,9 % (-7 pp) y 408k pares profesionales de escritorio (GroundCUA) arrojaron 67,5 %, sin ganancia frente a Stage-2. La mejora operativa proviene sobre todo del procedimiento de zoom/cascada en inferencia: se ejecuta una primera predicción sobre la imagen completa, se recorta un 50 % alrededor del punto predicho, se recalcula y se aplica una segunda recorta del 25 %, remapeando coordenadas.

## Capacidades
- GUI grounding en capturas de escritorio: devuelve coordenadas normalizadas 0-1000 para el elemento solicitado.
- Salida estructurada en JSON con esquema `{"tool":"tap","args":{"x":...,"y":...}}`.
- Entrada image-text-to-text (imagen + instrucción en lenguaje natural).
- Soporte de instrucciones en bosnio, croata, serbio e inglés.
- Compatible con procedimientos de zoom/cascada en inferencia para aumentar la precisión.
- No dispone de modo de razonamiento activable (se exige `enable_thinking=False`).
- No se documentan capacidades de tool calling general, audio ni generación de código.

## Casos de uso
- Automatización de pruebas sobre aplicaciones de escritorio: el modelo localiza botones y campos en capturas para ejecutar clics desde un runner de QA, sustituyendo selectores frágiles por grounding visual.
- Agentes RPA para tareas administrativas: un orquestador encadena instrucciones ("abrir factura", "pulsar Exportar") y traduce cada paso en coordenadas normalizadas sobre la ventana activa en Windows.
- Asistentes de accesibilidad: permite a un usuario con dificultades motoras dictar acciones sobre la interfaz y obtener la posición del elemento a pulsar.
- Soporte remoto asistido: el sistema sugiere al operador dónde pulsar en una pantalla capturada durante una sesión de soporte, con salida JSON consumible por el cliente.
- Onboarding y documentación de software: generación automática de tutoriales anotando coordenadas de elementos sobre capturas reales de la aplicación.
- Automatización de escritorio en equipos sin acceso a APIs internas: al basarse en píxeles, funciona sobre aplicaciones de terceros o legadas donde no hay DOM ni API accesible.
- Sistemas de validación de UI: comprobar que un texto objetivo ("Save") existe en la pantalla y obtener su posición en un pipeline de pruebas visuales.

## Benchmarks y rendimiento
Resultados medidos en ScreenSpot-Pro con protocolo oficial (el punto debe caer dentro del bbox sin tolerancia, resolución nativa, greedy decoding, `max_new_tokens=32`, `enable_thinking=False`):

| Modo | Exactitud | Text | Icon |
|---|---|---|---|
| Single-shot (593 items, dev shard) | 65,8 % | 75,7 % | 50,2 % |
| + zoom (crop 35 %) | 69,5 % | 79,6 % | 53,7 % |
| + zoom (crop 50 %) | 69,8 % | 80,4 % | 53,2 % |
| + cascada zoom (50 % -> 25 %) | 70,8 % | 81,8 % | 53,7 % |

Medición independiente posterior sobre el test completo de ScreenSpot-Pro (1.581 items, `likaixin/ScreenSpot-Pro`, rev `210e78d38442`), resolución nativa:

| Conjunto | Exactitud | Text | Icon |
|---|---|---|---|
| Test completo 1.581 items, nativo | 64,71 % (1.023/1.581) | 76,05 % (743/977) | 46,36 % (280/604) |
| Subconjunto 400 items a 4 MP | 64,25 % (257/400) | no disponible | no disponible |

Referencias de la propia model card: Qwen/Qwen3.5-9B base rinde 65,2 % (proveedor) en la misma plataforma; Indeed-UI-32B da 61,8 %; Qwen3.5-27B zero-shot da 64,3 %; y Qwen3.5-122B-A10B con LoRA y los mismos datos cae a 41 %. La cifra de 85,71 % (1.355/1.581) corresponde a la cascada de tres modelos `GAMA-Cascade`, no a este adaptador.

## Requisitos de hardware
- VRAM estimada en inferencia: no disponible de forma explícita en la información proporcionada; el adaptador ocupa 0.5 GB y requiere cargar el Qwen3.5-9B base en bf16, por lo que el requisito dominante es el del modelo base.
- GPU recomendadas: el propio autor reportó entrenamiento en 8x AMD MI250X (LUMI-G); para inferencia se ha validado con `device_map={"": 0}` en una única GPU CUDA en bf16.
- Cabe en GPU de consumo: no confirmado en la documentación; el peso del adaptador es reducido (0.5 GB) frente al del modelo base, que determina el consumo real.
- Opciones de despliegue: `transformers` (`AutoProcessor` y `AutoModelForImageTextToText`) combinado con `peft` (`PeftModel.from_pretrained`), más un script `zoom_cascade.py` incluido en el repo. No se publica variante GGUF, por lo que llama.cpp u Ollama no son aplicables sin fusionar y convertir previamente. El autor recomienda usar la release merged/GGUF cuando exista.
- Nota operativa: `proc.image_processor.max_pixels = 10**8` para resolución nativa; `enable_thinking=False` obligatorio; `max_new_tokens=32` en los experimentos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | SS-Pro (medido) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LUMI-VL-8B-CUA (este) | 8B nominales sobre Qwen3.5-9B (LoRA) | no disponible | 64,71 % test completo nativo; 64,25 % en 400 items a 4 MP | apache-2.0 | Hugging Face, solo adaptador PEFT |
| Qwen/Qwen3.5-9B (base, zero-shot) | 9B | no disponible | 65,2 % (dato del proveedor) | no disponible | Hugging Face |
| Indeed-UI-32B | 32B | no disponible | 61,8 % | no disponible | no disponible |
| Qwen3.5-27B zero-shot | 27B | no disponible | 64,3 % | no disponible | Hugging Face |
| Qwen3.5-122B-A10B + LoRA (mismos datos) | 122B totales / 10B activos | no disponible | 41 % | no disponible | no disponible |
| GAMA-Cascade (sistema de 3 modelos) | 27B + 32B + 8B | no disponible | 85,71 % (1.355/1.581) | no disponible | `BH-Language-AI/gama-cascade-sspro` |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos sociales o demográficos específicos; el dominio de entrenamiento está restringido a capturas de escritorio de Windows a 1280x720, lo que induce sesgo hacia esa apariencia y resolución.
- Riesgo de alucinación: el modelo siempre devuelve un JSON con coordenadas, incluso si el elemento solicitado no existe en la imagen; el orquestador debe validar la salida.
- Debilidad en iconos: 46,36 % en iconos frente a 76,05 % en texto en el test completo nativo; los iconos sin texto son la principal fuente de error.
- Limitación de idioma: solo bosnio, croata, serbio e inglés; no hay soporte documentado de castellano en la card.
- Restricción de licencia: apache-2.0 sobre el adaptador; el uso comercial queda sujeto también a la licencia del modelo base Qwen3.5-9B, cuyo detalle no se incluye en la información disponible.
- Estado del repo: es solo un adaptador LoRA, no un modelo fusionado ni GGUF; requiere descargar el base para funcionar.
- Modo de razonamiento desactivado obligatoriamente (`enable_thinking=False`); no se ha entrenado con razonamiento y activarlo degrada la salida esperada.
- Datos de entrenamiento no generalizan a todos los dominios: los pares web GUI (13,2M, Aria-UI) empeoraron el resultado en 7 pp, lo que sugiere poca robustez en interfaces web.
- Los resultados difieren según el subconjunto evaluado (65,8 % en dev shard de 593 items frente a 64,71 % en el test completo de 1.581), por lo que conviene citar el conjunto exacto.
- Cualquier número superior (85,71 %) proviene de una cascada de tres modelos y no debe atribuirse a este adaptador.
- Los espejos (GitCode/AtomGit, CSDN) se actualizan de forma automática y desfasada; la card advierte de que pueden omitir correcciones, como el tokenizer del 05-12-2026.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Sistema de cascada GAMA-Cascade: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Predicciones per-item (test completo, 1.581): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_native_1581.clean.jsonl
- Predicciones per-item (400 items a 4 MP): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_4mp_400.jsonl
- Script de zoom/cascada: `zoom_cascade.py` en el repositorio del modelo
- Dataset ScreenSpot-Pro: `likaixin/ScreenSpot-Pro` (rev `210e78d38442`)
