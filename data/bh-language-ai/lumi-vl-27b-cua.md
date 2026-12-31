# BH-Language-AI/lumi-vl-27b-cua

## Resumen

LUMI-VL-27B-CUA es un adaptador LoRA de vision-lenguaje para *GUI grounding* sobre escritorio, construido sobre el modelo base denso Qwen/Qwen3.5-27B (27,8B parametros, licencia Apache-2.0). Lo desarrolla BH-Language-AI y su tarea es localizar el elemento de interfaz solicitado en una captura de pantalla y devolver coordenadas normalizadas en el rango 0-1000, que despues se traducen a un clic de raton mediante una llamada a herramienta (`computer_use`).

El adaptador se entrena con LoRA r64 / alpha128 en bf16 sobre 408k pares profesionales de escritorio de GroundCUA mas un 15 % de pares propios de accesibilidad de Windows, con 320 pasos de optimizador distribuidos en 8 GPU MI250X (LUMI-G). Su relevancia practica esta en que alcanza 71,73 % de acierto medio en el protocolo oficial ScreenSpot-Pro (1.581 anotaciones) en una sola pasada y 78,05 % con una segunda pasada de zoom al 50 %, a solo 2,9 puntos porcentuales del mejor modelo de 8B evaluado con el mismo arnes.

Conviene tener en cuenta que el repositorio es un alias duplicado, identico byte a byte, de `BH-Language-AI/bh-vision-2-27b-cura`, y que el nombre CUA canonico y activo de la linea es `BH-Language-AI/bh-vision-2-27b-cua`. No contiene pesos fusionados ni GGUF: solo el adaptador, por lo que requiere cargar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-27B) con adaptador LoRA r64 / alpha128 acoplado para vision-lenguaje |
| Parametros totales | 27,8B en el modelo base; adaptador LoRA de ~1,3 GB de pesos |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio solo publica pesos del adaptador en bf16; la cuantizacion aplicaria al modelo base) |
| Idiomas soportados | bs, hr, sr, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); no incluye pesos fusionados ni GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre un transformer denso de 27,8B parametros (Qwen/Qwen3.5-27B, Apache-2.0) con capacidad de entrada imagen-texto y salida de texto. El adaptador usa rango 64 y alpha 128, mantiene bf16 y se entrena con paralelismo de datos (DDP) en 8 aceleradores MI250X de LUMI-G durante 320 pasos de optimizador con acumulacion de 2, lo que equivale a unas 5.100 muestras vistas, con tasa de aprendizaje 1e-6 y resolucion de imagen de 2 MP.

Los datos proceden de GroundCUA (408k pares de escritorio profesional) mas un 15 % de pares de accesibilidad de Windows del propio equipo. La inferencia evaluada usa el arnes `likaixin2000/ScreenSpot-Pro-GUI-Grounding` por la ruta de Qwen3-VL, con `max_pixels=1e8` nativo, `smart_resize(factor=32)`, decodificacion codiciosa y prompt de llamada a herramienta; la metrica es `point-in-bbox` inclusivo sin tolerancia. Innovacion destacable: la segunda pasada de zoom al 50 % debe reescalar el recorte al tamano original de la imagen, de lo contrario el modelo recibe menos tokens y la ganancia cae de +6,3 pp a +2,5 pp.

## Capacidades

- Localizacion de elementos de interfaz (GUI grounding) sobre capturas de escritorio, con salida de coordenadas normalizadas 0-1000.
- Llamada a herramientas / function calling: emite la accion `left_click` con su coordenada mediante un objeto JSON en etiquetas `tool_call`.
- Razonamiento en dos pasadas (zoom iterativo al 50 %) con reescalado del recorte al tamano original.
- Comprension de imagen y texto (pipeline `image-text-to-text`).
- Multilingue en bosnio, croata, serbio e ingles, segun la etiqueta de idiomas del repositorio.
- Capacidad de "adivinar" cuando no esta seguro, segun la instruccion de sistema propuesta por el autor.
- No dispone de modo de razonamiento explicito (etiquetas think) documentado en la informacion disponible.

## Casos de uso

- Automatizacion de escritorio RPA: dado un objetivo en lenguaje natural ("pulsa Exportar como PDF"), el modelo devuelve la coordenada del control y un agente la traduce en un clic; su ventaja es que no necesita arboles de accesibilidad ni selectores por identificador.
- Pruebas end-to-end de interfaces de escritorio: integrar el adaptador en un runner de pruebas para hacer clic en botones, menus y enlaces de aplicaciones nativas a partir de sus etiquetas visibles.
- Asistentes de accesibilidad por voz: un usuario dicta la accion deseada y el sistema ejecuta el clic sobre el elemento, con la segunda pasada de zoom para iconos pequenos.
- Operacion de software heredado sin API: aplicaciones legacy, visores o herramientas internas donde la alternativa es la automatizacion por imagen y la precision de texto del modelo (87,1 % con zoom) cubre la mayoria de controles etiquetados.
- Soporte remoto asistido: localizar el control que el operador describe en la pantalla del usuario para guiar o ejecutar la accion, aprovechando que el modelo tolera instrucciones ambiguas.
- Automatizacion de flujos dentro de un agente multi-paso: encadenar clics en formularios o asistentes de escritorio con un orquestador que gestiona el estado y reintenta cuando la confianza es baja.
- Preprocesado de capturas para catalogar UI: extraer coordenadas de elementos descritos por texto para construir mapas de interactivos en aplicaciones de escritorio.

## Benchmarks y rendimiento

Protocolo oficial ScreenSpot-Pro completo (1.581 anotaciones), arnes `likaixin2000/ScreenSpot-Pro-GUI-Grounding`, `max_pixels=1e8`, greedy, metrica `point-in-bbox` inclusiva sin tolerancia:

| Modo | Media | Texto (977) | Icono (604) | Fallos de parseo |
|---|---|---|---|---|
| Sin zoom | 71,73 % | 83,0 % | 53,5 % | 0 |
| + zoom 50 % (2 pasadas, reescalado al original) | 78,05 % | 87,1 % | 63,4 % | 0 |

Comparativa con los mismos parametros de evaluacion y valores publicados:

| Modelo | Media | Texto | Icono |
|---|---|---|---|
| Cascada Indeed-UI-32B + KV-Ground-8B | 85,1 % | 92,1 % | 73,8 % |
| Indeed-UI-32B + zoom-in | 82,73 % | 90,4 % | 70,4 % |
| Indeed-UI-8B + zoom-in | 80,96 % | 89,9 % | 66,6 % |
| KV-Ground-8B + zoom | 80,5 % | 90,0 % | 65,2 % |
| Este modelo + zoom 50 % | 78,05 % | 87,1 % | 63,4 % |

Aclaracion del propio autor: el 85,71 % (1.355/1.581) atribuido a la linea corresponde a una cascada de tres modelos (27B + Indeed-UI-32B + KV-Ground-8B) publicada por separado como `GAMA-Cascade`, no a este adaptador.

## Requisitos de hardware

- Pesos del modelo base en bf16: 27,8B parametros, aproximadamente 55-56 GB solo de pesos, con memoria adicional para el adaptador (~1,3 GB) y las activaciones; en la practica implica una GPU de 80 GB o reparto en varias.
- GPU recomendadas para bf16: A100 80 GB, H100 80 GB o MI250X/MI300X; el entrenamiento citado uso 8x MI250X.
- Cuantizacion: el repositorio no distribuye versiones cuantizadas, pero al ser un adaptador PEFT puede aplicarse sobre el modelo base en GGUF/AWQ/GPTQ para buscar configuraciones de menor huella; los requisitos exactos no estan disponibles.
- Consumer GPU: no cabe en RTX 4090 (24 GB) en bf16; solo seria viable con cuantizacion agresiva del base en 2x24 GB o mas, sin datos medidos en la informacion disponible.
- Despliegue: Transformers + PEFT (`PeftModel.from_pretrained`), con `device_map="auto"` y `trust_remote_code=True`; `max_pixels=1e8` para resolucion nativa. Otros servidores (vLLM, TGI, llama.cpp) no tienen soporte documentado para este adaptador.
- Latencia y throughput: no disponibles; solo se conoce que la segunda pasada de zoom duplica el numero de inferencias por clic.

## Comparativa con modelos similares

| Modelo | Parametros | Media ScreenSpot-Pro | Zoom | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LUMI-VL-27B-CUA | 27,8B denso + LoRA | 78,05 % | 50 % (2 pasadas) | Apache-2.0 | HF (solo adaptador) |
| Indeed-UI-8B | 8B | 80,96 % | zoom-in | no disponible | publico, mismo arnes |
| KV-Ground-8B | 8B | 80,5 % | zoom | no disponible | publico, mismo arnes |
| Indeed-UI-32B | 32B | 82,73 % | zoom-in | no disponible | publico, mismo arnes |
| Cascada Indeed-UI-32B + KV-Ground-8B | 32B + 8B | 85,1 % | zoom | no disponible | publico, mismo arnes |

## Limitaciones y advertencias

- Iconos sin texto: 63,4 % de acierto frente a 87,1 % en texto; la brecha con el mejor 8B (2,9 pp) esta casi toda en iconos.
- Dos niveles de zoom empeoran el resultado (73,86 % sobre 528 items): demasiado zoom destruye el contexto.
- Zoom al 35 % en una sola pasada empeora respecto al 50 % (75,55 % sobre 683 items).
- Si no se reescala el recorte al tamano original de la imagen, la ganancia del zoom cae de +6,3 pp a +2,5 pp.
- La seleccion de k candidatos con un verificador YES/NO no mejora los resultados cuando la prediccion base es buena (saturacion de puntuaciones); el oraculo@8 llega a 84,5 % pero el selector no captura la ganancia.
- Ala de riesgos de alucinacion: el prompt recomendado pide "adivinar" cuando no se esta seguro, lo que puede producir clics en elementos incorrectos.
- Licencia Apache-2.0 permisiva para uso comercial, pero el repositorio solo distribuye el adaptador; el base Qwen/Qwen3.5-27B arrastra sus propios terminos.
- Idiomas declarados: bs, hr, sr, en; no hay datos de cobertura para espanol ni para interfaces en otros idiomas.
- Repositorio duplicado: no es la version canonica; los espejos en GitCode, CSDN y similares no se actualizan, por lo que correcciones como el tokenizer del 2026-12-05 pueden faltar alli.
- Requiere `trust_remote_code=True` al cargar el base, lo que ejecuta codigo del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/lumi-vl-27b-cua
- Alias byte-identico (CURA): https://huggingface.co/BH-Language-AI/bh-vision-2-27b-cura
- Nombre CUA canonico de la linea: https://huggingface.co/BH-Language-AI/bh-vision-2-27b-cua
- Sistema en cascada (resultados mas recientes): https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Arnes de evaluacion: `likaixin2000/ScreenSpot-Pro-GUI-Grounding` (según la model card)
