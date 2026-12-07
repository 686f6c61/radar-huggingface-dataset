# BH-Language-AI/bh-vision-2-27b-cura

## Resumen

BH-Vision-2-27B-CURA es un adaptador LoRA sobre el modelo denso Qwen3.5-27B (27,8B parámetros) especializado en *computer-use GUI grounding*: dada una captura de pantalla y una instrucción en lenguaje natural, localiza el elemento de interfaz solicitado y devuelve coordenadas normalizadas en el rango 0-1000. Lo desarrolla BH-Language-AI y forma parte de su colección BH-Vision. El modelo anterior se llamaba `lumi-vl-27b-cua`; el repositorio antiguo se conserva intacto por reproducibilidad.

El interés técnico está en su protocolo de evaluación: sobre las 1.581 anotaciones completas de ScreenSpot-Pro alcanza un 71,73 % sin zoom y un 78,05 % con una segunda pasada de zoom al 50 % que reescala el recorte al tamaño original. Esa segunda pasada aporta +6,3 puntos porcentuales frente a los +2,5 que daría sin el reescalado, un detalle de implementación crítico que la model card documenta explícitamente.

El adaptador es pequeño (repo de 1,3 GB en safetensors) y se distribuye bajo Apache-2.0, igual que la base. Está entrenado para bosnio, croata, serbio e inglés, y su punto débil medido son los iconos no textuales (63,4 % de acierto frente al 87,1 % en texto).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5) con adaptador LoRA (r64 / α128) |
| Parámetros totales | 27,8B (modelo base); adaptador LoRA de tamaño no especificado |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (entrenamiento en bf16; el repo publica safetensors) |
| Idiomas soportados | bs, hr, sr, en |
| Licencia | Apache-2.0 (base y adaptador) |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT (LoRA con rango 64 y alpha 128) montado sobre Qwen/Qwen3.5-27B, un transformer denso de 27,8B parámetros con capacidades visión-lenguaje. El entrenamiento se hizo en bf16 con paralelismo de datos distribuido sobre 8 GPUs MI250X en el clúster LUMI-G, durante 320 pasos de optimización con acumulación 2 (aproximadamente 5.100 muestras), learning rate 1e-6 y resolución de 2 megapíxeles.

Los datos de entrenamiento combinan GroundCUA (408.000 pares profesionales de escritorio) más un 15 % de pares propios de accesibilidad de Windows. La model card afirma explícitamente que no se entrenó con ScreenSpot-Pro, por lo que no hay contaminación del conjunto de test. El prompt de inferencia usa tool calling con una herramienta `computer_use` que devuelve la acción `left_click` y una coordenada, con la pantalla normalizada a 1000x1000.

## Capacidades

- Localización de elementos de interfaz en capturas de pantalla de escritorio con salida de coordenadas normalizadas 0-1000.
- Tool calling / function calling mediante la herramienta `computer_use` con acción `left_click`.
- Grounding guiado por instrucción en lenguaje natural sobre imágenes de pantalla completa.
- Procesamiento de imágenes de alta resolución (hasta `max_pixels=1e8` en la ruta nativa de Qwen3-VL).
- Capacidad de refinamiento en dos pasadas: predicción global y recorte con zoom al 50 % reescalado al tamaño original.
- Soporte multilingüe de instrucciones en bosnio, croata, serbio e inglés.
- Capacidades heredadas del modelo base Qwen3.5-27B (generación de texto y visión), aunque el adaptador está especializado en grounding.

## Casos de uso

- Automatización de pruebas de interfaz: el modelo puede localizar botones y campos en capturas de aplicaciones de escritorio para generar scripts de clic en pipelines de QA, gracias a su salida de coordenadas normalizadas y su soporte de tool calling.
- Agentes de computer-use: integrado en un bucle de agente que captura la pantalla, pide la coordenada al modelo y ejecuta el clic, con la segunda pasada de zoom para mejorar la precisión en elementos pequeños.
- Asistentes de accesibilidad: interpretar instrucciones en bosnio, croata o serbio para guiar a usuarios con dificultades motoras hacia el elemento correcto de la pantalla.
- Soporte remoto asistido: dado un pantallazo compartido por un usuario, el modelo señala el control que debe pulsar, útil en herramientas de helpdesk con interfaz de escritorio.
- RPA (automatización robótica de procesos): sustituir selectores frágiles por grounding visual en flujos sobre aplicaciones legacy de Windows, aprovechando los pares de accesibilidad usados en el entrenamiento.
- Extracción de coordenadas para anotación semiautomática: preetiquetar datasets de GUI grounding y revisar manualmente, con la ventaja de que el modelo no se entrenó con ScreenSpot-Pro.
- Evaluación comparativa de modelos de grounding: usar el harness oficial de ScreenSpot-Pro con la configuración documentada (zoom 50 % con reescalado BICUBIC) para reproducir el 78,05 %.

## Benchmarks y rendimiento

Protocolo oficial de ScreenSpot-Pro con el harness `likaixin2000/ScreenSpot-Pro-GUI-Grounding` (ruta Qwen3-VL), `max_pixels=1e8`, `smart_resize(factor=32)`, decodificación greedy, prompt de tool call y métrica point-in-bbox inclusiva sin tolerancia, sobre las 1.581 anotaciones completas.

| Modo | Avg | Texto (977) | Icono (604) | Fallos de parseo |
|---|---|---|---|---|
| Sin zoom | 71,73 % | 83,0 % | 53,5 % | 0 |
| Con zoom 50 % (2 pasadas, reescalado al original) | 78,05 % | 87,1 % | 63,4 % | 0 |

Comparativa con valores publicados en el mismo harness:

| Modelo | Avg | Texto | Icono |
|---|---|---|---|
| Cascade Indeed-UI-32B + KV-Ground-8B | 85,1 | 92,1 | 73,8 |
| Indeed-UI-32B + zoom-in | 82,73 | 90,4 | 70,4 |
| Indeed-UI-8B + zoom-in | 80,96 | 89,9 | 66,6 |
| KV-Ground-8B + zoom | 80,5 | 90,0 | 65,2 |
| Este modelo + zoom 50 % | 78,05 | 87,1 | 63,4 |

La diferencia con el mejor modelo de 8B es de 2,9 puntos porcentuales, concentrada casi por completo en los iconos. La model card también reporta que dos etapas de zoom empeoran el resultado (73,86 % sobre 528 muestras) y que el zoom al 35 % en una sola pasada da 75,55 % (683 muestras). Un verificador YES/NO para selección de K candidatos no mejora la predicción base (oracle@8 = 84,5 %, pero el selector no captura la ganancia).

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el modelo base es de 27,8B parámetros, por lo que en bf16 requiere del orden de 55-60 GB solo para pesos, más memoria para el procesador de imagen y el contexto.
- GPU recomendadas: A100 80 GB, H100 80 GB o MI250X (la model card cita 8×MI250X para entrenamiento). Para inferencia en una sola GPU hacen falta al menos 80 GB en bf16.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en bf16; requeriría cuantización, de la que no hay datos publicados.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `PeftModel` (el método documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modo de dos pasadas duplica el coste de inferencia respecto a una sola pasada.
- El adaptador LoRA en sí ocupa 1,3 GB en el repo, pero requiere cargar el modelo base completo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ScreenSpot-Pro (avg) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-Vision-2-27B-CURA | 27,8B denso + LoRA | no disponible | 78,05 % (con zoom 50 %) | Apache-2.0 | Hugging Face |
| Indeed-UI-32B + zoom-in | 32B | no disponible | 82,73 % | no disponible | no disponible |
| Indeed-UI-8B + zoom-in | 8B | no disponible | 80,96 % | no disponible | no disponible |
| KV-Ground-8B + zoom | 8B | no disponible | 80,5 % | no disponible | no disponible |

El modelo compite en la misma categoría de GUI grounding para escritorio, pero con un tamaño mayor que las alternativas de 8B y sin superarlas en la métrica principal. Su ventaja relativa es la licencia Apache-2.0 explícita y la reproducibilidad del protocolo de evaluación.

## Limitaciones y advertencias

- Los iconos no textuales son el principal origen de errores: 63,4 % frente al 87,1 % en texto.
- Dos etapas de zoom empeoran el resultado (73,86 % sobre 528 muestras); el zoom excesivo destruye el contexto.
- El zoom al 35 % en una sola pasada rinde peor (75,55 %) que el 50 %.
- El reescalado del recorte al tamaño original es obligatorio: sin él, el zoom solo aporta +2,5 puntos en lugar de +6,3.
- La selección de K candidatos con verificador YES/NO no mejora la predicción base porque las puntuaciones se saturan.
- Cobertura lingüística limitada a bosnio, croata, serbio e inglés.
- Riesgo de alucinación de coordenadas: el prompt del sistema pide explícitamente adivinar cuando no hay certeza, lo que puede producir clics en elementos incorrectos.
- Solo se documenta la acción `left_click`; no hay evidencia de soporte para otras acciones de ratón o teclado.
- No se han publicado datos sobre sesgos demográficos ni de otro tipo.
- La model card advierte de que los mirrors en GitCode, AtomGit y CSDN no se actualizan y pueden contener correcciones desactualizadas (por ejemplo, el tokenizer del 2026-12-05).
- Las cifras del 85,71 % corresponden a la cascada de tres modelos del repo `gama-cascade-sspro`, no a este modelo individual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-vision-2-27b-cura
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Colección BH-Vision: https://huggingface.co/collections/BH-Language-AI/bh-vision
- Cascada de tres modelos: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Predicciones y scorer: https://github.com/gamai-io/cua
- Harness de evaluación ScreenSpot-Pro: https://huggingface.co/likaixin2000/ScreenSpot-Pro-GUI-Grounding
