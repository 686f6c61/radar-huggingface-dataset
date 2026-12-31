# BH-Language-AI/bh-vision-2-27b-cura

## Resumen

BH-Vision-2-27B-CURA es un adaptador LoRA de vision-lenguaje desarrollado por BH-Language-AI sobre el modelo base Qwen/Qwen3.5-27B (27,8B parámetros densos, Apache-2.0). Su tarea principal es el GUI grounding para aplicaciones de escritorio: dado un captura de pantalla y una instrucción en lenguaje natural, localiza el elemento de interfaz solicitado y devuelve coordenadas normalizadas en el rango 0-1000. El repo se publica como adaptador PEFT (1,3 GB), no como modelo fusionado ni GGUF.

El modelo está entrenado con 408k pares profesionales de escritorio de GroundCUA más un 15 % de pares de accesibilidad de Windows propios, mediante LoRA r64/α128 en bf16 sobre 8×MI250X (LUMI-G), con 320 pasos de optimización y learning rate 1e-6. Soporta cuatro idiomas: bosnio, croata, serbio e inglés.

Su relevancia actual radica en que ofrece una alternativa abierta y medible para agentes de computer-use, con resultados verificados bajo el protocolo oficial ScreenSpot-Pro: 71,73 % sin zoom y 78,05 % con zoom al 50 % en dos pasadas (texto 87,1 %, iconos 63,4 %). El repo se mantiene para reproducibilidad de resultados anteriores; el sistema actual de tres modelos en cascada se publica por separado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base Qwen3.5-27B denso) con adaptador LoRA |
| Parámetros totales | 27,8B en el modelo base; adaptador LoRA r64/α128 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (repo solo contiene pesos del adaptador en safetensors bf16) |
| Idiomas soportados | bs, hr, sr, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere modelo base Qwen/Qwen3.5-27B |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r64, α128) aplicado sobre Qwen/Qwen3.5-27B, un transformer denso de 27,8B parámetros con capacidad de visión (pipeline image-text-to-text). El entrenamiento se realizó en bf16 con DDP sobre 8 GPUs MI250X en LUMI-G, durante 320 pasos de optimización con acumulación de gradiente 2 (aproximadamente 5.100 muestras efectivas), learning rate 1e-6 y resolución de 2 MP.

Los datos de entrenamiento combinan 408.000 pares profesionales de escritorio del dataset GroundCUA con un 15 % de pares de accesibilidad de Windows propios. El objetivo es el grounding de elementos GUI: el modelo devuelve coordenadas normalizadas (0-1000) mediante tool calling con la función `computer_use`. La evaluación se realizó con el harness oficial `likaixin2000/ScreenSpot-Pro-GUI-Grounding` (ruta Qwen3-VL), con `max_pixels=1e8`, `smart_resize(factor=32)`, decodificación greedy y métrica point-in-bbox inclusiva sin tolerancia.

Una innovación operativa destacable es el esquema de zoom en dos pasadas: se obtiene primero un punto sobre la imagen completa, se recorta una región del 50 % centrada en ese punto y se redimensiona el recorte al tamaño original (obligatorio con interpolación bicúbica) antes de una segunda pasada. Este redimensionado aporta +6,3 pp frente a +2,5 pp sin él, porque sin redimensionar el recorte pierde el 75 % de los píxeles y el modelo recibe menos tokens.

## Capacidades

- GUI grounding en aplicaciones de escritorio: localiza elementos de interfaz y devuelve coordenadas normalizadas 0-1000.
- Tool calling / function calling: emite llamadas a la función `computer_use` en formato JSON dentro de etiquetas tool_call.
- Agentes de computer-use: diseñado para integrarse en bucles de acción de un solo clic (left_click) con coordenadas.
- Comprensión de imagen y texto (image-text-to-text) sobre capturas de pantalla.
- Soporte multilingüe en bosnio, croata, serbio e inglés.
- Modo de dos pasadas con zoom al 50 % para mejorar la precisión (+6,3 pp).
- Grounding tanto de texto como de iconos, con mejor rendimiento en texto (87,1 %) que en iconos (63,4 %).

## Casos de uso

- Automatización de pruebas de interfaz: el modelo localiza botones, campos y menús en capturas de una aplicación de escritorio y devuelve coordenadas para que un script de automatización ejecute clics, reduciendo la dependencia de selectores DOM o de accesibilidad.
- Agentes RPA de escritorio: integrado en un bucle de computer-use, el modelo interpreta una instrucción y emite llamadas `computer_use` con coordenadas para completar flujos administrativos sobre aplicaciones legacy sin API.
- Asistentes de accesibilidad: dado un comando en lenguaje natural en inglés, bosnio, croata o serbio, el modelo señala el control relevante en pantalla para usuarios con dificultades motoras o visuales.
- Soporte técnico guiado: un sistema puede mostrar al usuario el elemento exacto de la interfaz que debe pulsar a partir de una descripción textual del problema, usando las coordenadas devueltas para resaltar la zona.
- Extracción de datos de interfaces: localizar campos concretos (por ejemplo, un campo de importe o fecha) en capturas de aplicaciones de gestión para alimentar pipelines de extracción.
- Telemetría de calidad de UI: medir de forma automática si los elementos clave de una pantalla son localizables por un modelo de grounding, detectando regresiones de diseño o cambios de layout.
- Flujos de dos pasadas en pantallas densas: en interfaces con muchos controles pequeños, usar el recorte al 50 % redimensionado para mejorar la precisión en texto e iconos antes de ejecutar el clic.

## Benchmarks y rendimiento

Resultados medidos con el protocolo oficial ScreenSpot-Pro sobre las 1.581 anotaciones completas (977 texto, 604 icono), harness `likaixin2000/ScreenSpot-Pro-GUI-Grounding`, error de parseo 0.

| Modo | Avg | Texto (977) | Icono (604) | Fallos de parseo |
|---|---|---|---|---|
| Sin zoom | 71,73 % | 83,0 % | 53,5 % | 0 |
| Con zoom 50 % (2 pasadas, resize al original) | 78,05 % | 87,1 % | 63,4 % | 0 |

Comparativa publicada en la misma model card, con el mismo harness:

| Modelo | Avg | Texto | Icono |
|---|---|---|---|
| Cascada Indeed-UI-32B + KV-Ground-8B | 85,1 % | 92,1 % | 73,8 % |
| Indeed-UI-32B + zoom-in | 82,73 % | 90,4 % | 70,4 % |
| Indeed-UI-8B + zoom-in | 80,96 % | 89,9 % | 66,6 % |
| KV-Ground-8B + zoom | 80,5 % | 90,0 % | 65,2 % |
| Este modelo + zoom 50 % | 78,05 % | 87,1 % | 63,4 % |

La brecha con el mejor modelo de 8B es de 2,9 pp, concentrada casi por completo en los iconos. Los resultados del sistema en cascada de tres modelos (85,71 %, 1.355/1.581) pertenecen al repo `gama-cascade-sspro`, no a este modelo individual.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo base es de 27,8B parámetros en bf16 (aproximadamente 55-56 GB de pesos solo del modelo base, más el adaptador de 1,3 GB y la memoria de activaciones para visión a 2 MP).
- GPU recomendadas: el entrenamiento se realizó en 8×MI250X (LUMI-G); para inferencia en bf16 se requiere hardware de clase A100/H100 80 GB o similar.
- GPU de consumo: no cabe en GPUs consumer de 24 GB en bf16 sin cuantización del modelo base; la model card no publica variantes GGUF ni cuantizadas de este adaptador.
- Opciones de despliegue: la model card muestra código con `transformers` (`AutoProcessor`, `AutoModelForImageTextToText`) y `peft` (`PeftModel`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este repo.
- Latencia y throughput: no disponibles; la inferencia en modo zoom realiza dos pasadas por instrucción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ScreenSpot-Pro (avg) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-Vision-2-27B-CURA (este) | 27,8B base + LoRA r64 | No disponible | 78,05 % con zoom; 71,73 % sin zoom | Apache-2.0 | Adaptador LoRA en Hugging Face |
| Indeed-UI-8B + zoom-in | 8B | No disponible | 80,96 % | No disponible en la información | Referenciado en la model card |
| KV-Ground-8B + zoom | 8B | No disponible | 80,5 % | No disponible en la información | Referenciado en la model card |
| Indeed-UI-32B + zoom-in | 32B | No disponible | 82,73 % | No disponible en la información | Referenciado en la model card |

El modelo compite en la categoría de grounding de GUI en escritorio; frente a los modelos de 8B referencia queda 2,9 pp por debajo del mejor, con la diferencia concentrada en iconos.

## Limitaciones y advertencias

- Los iconos son la principal fuente de error: 63,4 % frente a 87,1 % en texto.
- Dos etapas de zoom empeoran el rendimiento (73,86 % sobre 528 anotaciones): demasiado zoom destruye el contexto.
- El zoom al 35 % en una sola pasada rinde 75 % (dato truncado en la model card); el zoom al 50 % en dos pasadas es la configuración recomendada.
- El redimensionado bicúbico del recorte al tamaño original es obligatorio; sin él el zoom solo aporta +2,5 pp en lugar de +6,3 pp.
- El repo contiene únicamente pesos de adaptador LoRA: no es un modelo fusionado ni GGUF y requiere cargar Qwen/Qwen3.5-27B con `trust_remote_code=True`.
- Solo soporta cuatro idiomas (bs, hr, sr, en); no se declara soporte de español.
- Riesgo de alucinación de coordenadas: el prompt del sistema instruye a adivinar el punto más probable cuando no hay certeza, por lo que puede emitir clics sobre elementos incorrectos.
- Los espejos automáticos (GitCode/AtomGit, CSDN y similares) no se actualizan; la model card advierte de correcciones como el tokenizer del 2026-12-05 que pueden faltar en ellos.
- Licencia Apache-2.0 en el adaptador y en el modelo base; no se indican restricciones comerciales adicionales en la información disponible.
- El repo se mantiene por reproducibilidad de resultados anteriores; para el sistema en producción se recomienda consultar la cascada publicada en `gama-cascade-sspro`.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/BH-Language-AI/bh-vision-2-27b-cura
- Repo canónico CUA: https://huggingface.co/BH-Language-AI/bh-vision-2-27b-cua
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Cascada de tres modelos: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Colección BH-Vision: https://huggingface.co/collections/BH-Language-AI/bh-vision
- Predicciones y scorer: https://github.com/gamai-io/cua
- Harness de evaluación ScreenSpot-Pro: https://huggingface.co/likaixin2000/ScreenSpot-Pro-GUI-Grounding
