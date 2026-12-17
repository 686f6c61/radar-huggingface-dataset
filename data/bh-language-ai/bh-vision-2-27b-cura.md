# BH-Language-AI/bh-vision-2-27b-cura

## Resumen

BH-Vision-2-27B-CURA es un adaptador LoRA de tipo vision-language especializado en GUI grounding para agentes de uso de ordenador (computer-use agents). Lo desarrolla BH-Language-AI sobre el modelo base Qwen/Qwen3.5-27B (27,8B parámetros densos, licencia Apache-2.0) y su tarea concreta es localizar un elemento de interfaz solicitado en una captura de pantalla y devolver sus coordenadas normalizadas en el rango 0-1000. El repositorio es un PEFT/LoRA (r64, alfa 128) en safetensors de 1,3 GB, no un modelo completo.

Su relevancia actual radica en que el grounding de escritorio es el cuello de botella de los agentes CUA: el modelo reporta un 71,73 % de precisión media sobre las 1.581 anotaciones completas de ScreenSpot-Pro sin zoom y un 78,05 % con una segunda pasada de zoom al 50 %, con 0 fallos de parseo. Los idiomas declarados son bosnio, croata, serbio e inglés. El repo conserva el nombre `cura` por estabilidad de enlaces, aunque el repositorio canónico es `bh-vision-2-27b-cua`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (Qwen3.5) con adaptador LoRA (r64, alfa 128) |
| Parametros totales | 27,8B (modelo base denso) + adaptador LoRA sobre el base |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenamiento y referencia en bf16) |
| Idiomas soportados | bs, hr, sr, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; requiere el base Qwen/Qwen3.5-27B) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA acoplado a Qwen/Qwen3.5-27B, un transformer denso de 27,8B parámetros con capacidad de entrada imagen-texto. El adaptador se entrenó con rango 64 y alfa 128 en precisión bf16, usando entrenamiento distribuido DDP sobre 8 GPU MI250X (LUMI-G). El dataset combina 408.000 pares profesionales de escritorio de GroundCUA más un 15 % de pares de accesibilidad de Windows propios. El entrenamiento consistió en 320 pasos de optimización con 8 GPU y acumulación 2 (aproximadamente 5.100 muestras), con tasa de aprendizaje 1e-6 y resolución de 2 MP.

La innovación operativa no está en la arquitectura sino en el protocolo de inferencia: el modelo emite una llamada a herramienta `computer_use` con acción `left_click` y coordenadas normalizadas 0-1000 sobre un espacio de pantalla declarado de 1000x1000. La segunda pasada de zoom al 50 % exige reescalar el recorte al tamaño original con interpolación bicúbica; sin ese reescalado la ganancia cae de +6,3 pp a +2,5 pp, porque un recorte al 50 % tiene 4 veces menos píxeles y el modelo recibe menos tokens.

## Capacidades

- GUI grounding sobre capturas de pantalla de escritorio: localiza el elemento solicitado y devuelve coordenadas normalizadas 0-1000.
- Llamada a herramientas (tool calling) mediante el esquema `computer_use` con acción `left_click` y coordenadas, emitida como objeto JSON en etiquetas XML de tool_call.
- Razonamiento de dos pasadas: predicción sobre imagen completa y refinamiento sobre recorte ampliado al 50 % y reescalado.
- Comprensión de imagen y texto (pipeline image-text-to-text).
- Multilingüe en bosnio, croata, serbio e inglés, tanto en instrucciones como en texto de interfaz.
- Capacidad de agente de un solo paso (click); el bucle multi-paso lo gestiona el sistema anfitrión.

## Casos de uso

- Automatización de escritorio y RPA: dado un objetivo en lenguaje natural ("abre Preferencias"), el modelo devuelve la coordenada del icono o menú correspondiente, que el orquestador traduce a un clic real; es adecuado porque su salida es directamente una llamada a herramienta con coordenadas normalizadas.
- Agentes CUA sobre aplicaciones profesionales: integrado en un bucle de observación-acción, el modelo actúa como módulo de grounding de cada paso mientras el planificador decide la secuencia; su precisión en elementos de texto (87,1 % con zoom) lo hace fiable en menús y formularios.
- Testing automatizado de interfaces: localizar botones y campos por descripción semántica en lugar de por selectores frágiles, útil cuando la UI cambia de versión o de idioma.
- Accesibilidad y automatización asistida: traducir órdenes verbales de un usuario con dificultad motora en coordenadas de clic sobre aplicaciones sin API accesible.
- Soporte remoto y documentación interactiva: generar guías paso a paso señalando el elemento exacto de la pantalla en capturas de aplicaciones de escritorio.
- Evaluación y benchmarking de agentes: servir como componente de grounding medible bajo el protocolo oficial ScreenSpot-Pro para comparar pipelines de computer-use.
- Localización multilingüe de aplicaciones: al cubrir bs/hr/sr/en, permite grounding en interfaces en lenguas eslavas del sur con el mismo adaptador.

## Benchmarks y rendimiento

Protocolo oficial ScreenSpot-Pro sobre las 1.581 anotaciones completas (harness `likaixin2000/ScreenSpot-Pro-GUI-Grounding`, ruta Qwen3-VL, `max_pixels=1e8`, `smart_resize(factor=32)`, decodificación greedy, métrica point-in-bbox inclusiva sin tolerancia):

| Modo | Media | Texto (977) | Icono (604) | Fallos de parseo |
|---|---|---|---|---|
| Sin zoom | 71,73 % | 83,0 % | 53,5 % | 0 |
| Con zoom 50 % (2 pasadas, reescalado al original) | 78,05 % | 87,1 % | 63,4 % | 0 |

Comparativa con el mismo harness y valores publicados por terceros:

| Modelo | Media | Texto | Icono |
|---|---|---|---|
| Cascada Indeed-UI-32B + KV-Ground-8B | 85,1 | 92,1 | 73,8 |
| Indeed-UI-32B + zoom-in | 82,73 | 90,4 | 70,4 |
| Indeed-UI-8B + zoom-in | 80,96 | 89,9 | 66,6 |
| KV-Ground-8B + zoom | 80,5 | 90,0 | 65,2 |
| Este modelo + zoom 50 % | 78,05 | 87,1 | 63,4 |

La brecha con el mejor modelo de 8B es de 2,9 pp y casi toda se concentra en iconos. Otras mediciones reportadas: zoom al 35 % en una pasada da 75,55 % (683 muestras); dos etapas de zoom empeoran a 73,86 % (528 muestras); un selector de K candidatos con verificador YES/NO no mejora cuando la predicción base es buena (oracle@8 = 84,5 %, pero el selector no alcanza ese techo). El 85,71 % (1.355/1.581) citado en el aviso de la model card pertenece a una cascada de tres modelos, no a este repositorio.

## Requisitos de hardware

- VRAM estimada: el base es de 27,8B parámetros; en bf16 requiere del orden de 55-60 GB solo para pesos, más activaciones de imagen a 2 MP. El adaptador LoRA añade 1,3 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o MI250X (el hardware de entrenamiento). Con cuantización de 8 bits o 4 bits del base podría caber en una RTX 4090 de 24 GB, pero no se han publicado mediciones de precisión en esos formatos.
- Consumer GPU: no cabe en bf16 en ninguna GPU de consumo; solo con cuantización agresiva del base, con impacto no evaluado en el grounding.
- Despliegue: el ejemplo oficial usa `transformers` (AutoProcessor, AutoModelForImageTextToText) más `peft` (PeftModel) con `device_map="auto"` y `trust_remote_code=True`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el adaptador PEFT requeriría fusión previa para la mayoría de esos motores.
- Latencia y throughput: no disponibles. El modo con zoom implica dos pasadas de inferencia por clic.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ScreenSpot-Pro (media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-Vision-2-27B-CURA (este) | 27,8B + LoRA | No disponible | 71,73 % / 78,05 % con zoom | Apache-2.0 | Hugging Face (PEFT) |
| Indeed-UI-8B + zoom-in | 8B | No disponible | 80,96 % | No disponible | No disponible |
| KV-Ground-8B + zoom | 8B | No disponible | 80,5 % | No disponible | No disponible |
| Indeed-UI-32B + zoom-in | 32B | No disponible | 82,73 % | No disponible | No disponible |

El modelo compite en la misma tarea (GUI grounding de escritorio) con modelos de 8B y 32B, pero con un base de 27,8B y licencia Apache-2.0 explícita. Su principal desventaja medible es el rendimiento en iconos (63,4 % frente a 65,2-73,8 % de los comparables).

## Limitaciones y advertencias

- Iconos: 63,4 % con zoom es la principal fuente de error; el texto alcanza 87,1 %. Los elementos no textuales son poco fiables.
- Dos etapas de zoom empeoran el resultado (73,86 % en 528 muestras): demasiado zoom destruye el contexto.
- Zoom al 35 % en una sola pasada (75,55 %) es peor que el 50 %.
- El reescalado bicúbico del recorte al tamaño original es obligatorio; omitirlo reduce la ganancia de +6,3 pp a +2,5 pp.
- La selección de K candidatos con verificador YES/NO no aporta cuando la predicción base es buena: las puntuaciones se saturan.
- Solo emite `left_click`; no cubre arrastrar, escribir, scroll ni clic derecho según el esquema de herramientas documentado.
- El adaptador depende del base Qwen/Qwen3.5-27B y de `trust_remote_code=True`; no es un modelo autónomo.
- Los espejos en GitCode, AtomGit y CSDN no se actualizan; pueden faltar correcciones como el tokenizer del 2026-12-05.
- No hay datos publicados de cuantización, latencia ni contexto máximo; el uso en producción con cuantización o motores de alta concurrencia requiere validación propia.
- Licencia Apache-2.0: uso comercial permitido con las obligaciones de atribución y aviso de cambios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-vision-2-27b-cura
- Repositorio canónico: https://huggingface.co/BH-Language-AI/bh-vision-2-27b-cua
- Colección BH-Vision: https://huggingface.co/collections/BH-Language-AI/bh-vision
- Cascada de tres modelos (resultados medidos actuales): https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Predicciones y scorer: https://github.com/gamai-io/cua
- Harness ScreenSpot-Pro: https://github.com/likaixin2000/ScreenSpot-Pro-GUI-Grounding
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
