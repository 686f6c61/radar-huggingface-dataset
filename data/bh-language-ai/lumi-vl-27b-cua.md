# BH-Language-AI/lumi-vl-27b-cua

## Resumen

LUMI-VL-27B-CUA es un adaptador LoRA sobre el modelo denso Qwen3.5-27B, especializado en GUI grounding para aplicaciones de escritorio. Lo desarrolla BH-Language-AI y su funcion es localizar un elemento de interfaz descrito en lenguaje natural dentro de una captura de pantalla, devolviendo coordenadas normalizadas en el rango 0-1000. Resuelve el problema del "computer use" en entornos profesionales, donde los agentes necesitan senalar con precision botones, menus y campos en aplicaciones de escritorio reales.

El modelo parte de la base multimodal Qwen3.5-27B (27,8B parametros densos, licencia Apache-2.0) y anade un adaptador LoRA de rango 64 y alpha 128 entrenado en bf16 sobre 8 GPU AMD MI250X (LUMI-G). El entrenamiento usa 408k pares profesionales de escritorio del dataset GroundCUA mas un 15 % de pares propios de accesibilidad de Windows, con 320 pasos de optimizacion, learning rate 1e-6 y resolucion de 2 MP.

Es relevante porque publica resultados medidos sobre el protocolo oficial ScreenSpot-Pro completo (1.581 anotaciones, sin contaminacion del test): 71,73 % sin zoom y 78,05 % con una segunda pasada de zoom al 50 %. El repositorio pesa solo 1,3 GB al contener unicamente los pesos del adaptador, lo que permite reutilizar la base Qwen3.5-27B ya desplegada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (base Qwen3.5-27B) con adaptador LoRA r64/alpha128 |
| Parametros totales | 27,8B (modelo base); adaptador LoRA de ~1,3 GB |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado en bf16; el adaptador se distribuye en safetensors) |
| Idiomas soportados | bs (bosnio), hr (croata), sr (serbio), en (ingles) |
| Licencia | Apache-2.0 (base y adaptador) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.5-27B |
| Dataset de entrenamiento | GroundCUA 408k pares + 15 % de pares Windows a11y propios |
| Hardware de entrenamiento | 8x AMD MI250X (LUMI-G), DDP, bf16 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (rango 64, alpha 128) montado sobre el transformer denso multimodal Qwen3.5-27B. La tarea se formula como tool calling: el modelo recibe la instruccion del usuario y una captura de pantalla, y emite una llamada `computer_use` con accion `left_click` y coordenadas normalizadas 0-1000 dentro de etiquetas XML `tool_call`. El procesador de imagen se configura con `max_pixels=1e8` y `smart_resize(factor=32)` para preservar resolucion nativa.

El entrenamiento se hizo con DDP sobre 8 GPU MI250X, 320 pasos de optimizacion con acumulacion de gradiente 2 (unas 5.100 muestras), learning rate 1e-6 y bf16. Los datos combinan 408k pares de escritorio profesionales de GroundCUA con un 15 % de pares de accesibilidad de Windows. No se reporta uso de RLHF ni DPO. La innovacion practica documentada es la estrategia de dos pasadas con zoom al 50 %: tras una primera prediccion sobre la imagen completa, se recorta un area centrada en el punto estimado y se reescala al tamano original con BICUBIC antes de la segunda prediccion. Sin ese reescalado el zoom aporta solo +2,5 pp; con el, +6,3 pp.

## Capacidades

- GUI grounding en aplicaciones de escritorio: localiza el elemento solicitado y devuelve coordenadas normalizadas 0-1000.
- Tool calling estructurado: emite llamadas `computer_use` en JSON dentro de etiquetas XML `tool_call`.
- Comprension de capturas de pantalla de alta resolucion (hasta 2 MP en entrenamiento, `max_pixels=1e8` en inferencia).
- Grounding sobre elementos con texto (87,1 % en ScreenSpot-Pro) e iconos sin texto (63,4 %).
- Razonamiento multimodal heredado de la base Qwen3.5-27B (generacion de texto, vision, codigo).
- Capacidades multilingues limitadas a bosnio, croata, serbio e ingles.
- Estrategia de refinamiento por zoom en dos pasadas como capacidad de inferencia, no entrenada de forma especifica.

## Casos de uso

- Automatizacion de tareas de escritorio: un agente recibe una instruccion ("pulsa Exportar en el menu Archivo") y el modelo devuelve el punto exacto de clic sobre la captura, habilitando RPA basada en vision en lugar de selectores fragiles.
- Testing de interfaces de escritorio: en pipelines de QA, el modelo localiza controles por descripcion para generar o validar pruebas end-to-end sobre aplicaciones nativas Windows.
- Asistentes de accesibilidad: dado que se entreno con pares de accesibilidad de Windows, puede ayudar a localizar controles para usuarios con dificultades motoras mediante instrucciones en lenguaje natural.
- Soporte remoto guiado: integrado en herramientas de asistencia, senala al usuario donde debe hacer clic en una aplicacion concreta a partir de una captura de su pantalla.
- Agentes computer-use multi-paso: combinado con un modelo planificador, el grounding preciso permite encadenar acciones (abrir menu, seleccionar opcion, rellenar campo) sobre aplicaciones de escritorio profesionales.
- Documentacion automatizada de software: genera capturas anotadas o tutoriales paso a paso localizando cada control mencionado en un manual.
- Entornos con idiomas del sudeste europeo: al cubrir bosnio, croata y serbio ademas del ingles, sirve para asistentes de escritorio en esos mercados.

## Benchmarks y rendimiento

Resultados medidos con el harness `likaixin2000/ScreenSpot-Pro-GUI-Grounding` (ruta Qwen3-VL), protocolo oficial completo de 1.581 anotaciones, greedy, metrica point-in-bbox sin tolerancia.

| Modo | Avg | Text (977) | Icon (604) | Fallos de parseo |
|---|---|---|---|---|
| Sin zoom | 71,73 % | 83,0 % | 53,5 % | 0 |
| Con zoom 50 % (2 pasadas, reescalado al original) | 78,05 % | 87,1 % | 63,4 % | 0 |

Comparativa con modelos publicados bajo el mismo harness:

| Modelo | Avg | Text | Icon |
|---|---|---|---|
| Cascada Indeed-UI-32B + KV-Ground-8B | 85,1 % | 92,1 % | 73,8 % |
| Indeed-UI-32B + zoom-in | 82,73 % | 90,4 % | 70,4 % |
| Indeed-UI-8B + zoom-in | 80,96 % | 89,9 % | 66,6 % |
| KV-Ground-8B + zoom | 80,5 % | 90,0 % | 65,2 % |
| LUMI-VL-27B-CUA + zoom 50 % | 78,05 % | 87,1 % | 63,4 % |

La brecha con el mejor modelo de 8B es de 2,9 pp y se concentra casi por completo en los iconos. El autor reporta ademas que la cascada de tres modelos (27B + Indeed-UI-32B + KV-Ground-8B) alcanza 85,71 % (1.355/1.581), pero ese resultado corresponde a `GAMA-Cascade`, no a esta ficha.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base es de 27,8B densos, por lo que en bf16 requiere del orden de 55-60 GB solo para pesos, mas activaciones y cache de atencion para imagenes de alta resolucion.
- GPU recomendadas: A100 80 GB, H100 80 GB o MI250X/MI300 para bf16 sin cuantizar; el entrenamiento se hizo en MI250X.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en bf16 sin cuantizacion agresiva, no documentada por el autor.
- Despliegue: transformers con `AutoModelForImageTextToText` y `PeftModel`; requiere `trust_remote_code=True`. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles. La estrategia de dos pasadas duplica el coste de inferencia por cada clic predicho.

## Comparativa con modelos similares

| Modelo | Parametros | Avg ScreenSpot-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|
| LUMI-VL-27B-CUA + zoom | 27,8B (dense) + LoRA | 78,05 % | Apache-2.0 | Hugging Face (adaptador) |
| Indeed-UI-8B + zoom-in | 8B | 80,96 % | no disponible | Hugging Face |
| KV-Ground-8B + zoom | 8B | 80,5 % | no disponible | Hugging Face |
| Indeed-UI-32B + zoom-in | 32B | 82,73 % | no disponible | Hugging Face |

El modelo compite en precision con alternativas de menor tamano que obtienen resultados superiores en iconos, aunque con mayor coste de despliegue. Su ventaja es la licencia Apache-2.0 y la reutilizacion de una base Qwen3.5-27B ya en produccion.

## Limitaciones y advertencias

- Los iconos sin texto son el principal punto debil: 63,4 % frente a 87,1 % en elementos con texto.
- Dos niveles de zoom empeoran el resultado (73,86 % sobre 528 items); el zoom al 35 % en una pasada da 75,55 %, peor que el 50 %.
- La verificacion por multiples candidatos con verificador YES/NO no mejora la prediccion base (las puntuaciones se saturan); el oracle@8 es 84,5 %, pero el selector no captura esa ganancia.
- El zoom debe devolver el recorte al tamano original con BICUBIC; omitirlo reduce la mejora a +2,5 pp.
- No se entreno con ScreenSpot-Pro, por lo que se declara ausencia de contaminacion, pero conviene verificar independientemente.
- Cobertura linguistica limitada a bosnio, croata, serbio e ingles.
- Riesgo de alucinacion de coordenadas cuando la instruccion es ambigua: el prompt del sistema indica explicitamente adivinar, lo que puede producir clics erroneos.
- Los espejos en GitCode, CSDN y similares no se actualizan; solo el repositorio de Hugging Face es la version oficial (correccion de tokenizer del 2026-12-05).
- No se documentan sesgos especificos ni resultados de benchmarks fuera de GUI grounding.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/lumi-vl-27b-cua
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Cascada relacionada: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Harness de evaluacion: https://github.com/likaixin2000/ScreenSpot-Pro-GUI-Grounding
- DOI evaluacion (ultima version): https://doi.org/10.5281/zenodo.24732631
- DOI registro v1.2.0: https://doi.org/10.5281/zenodo.24899989
