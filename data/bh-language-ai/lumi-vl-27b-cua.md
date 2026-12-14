# BH-Language-AI/lumi-vl-27b-cua

## Resumen

LUMI-VL-27B-CUA es un adaptador LoRA para grounding de interfaz grafica (GUI grounding) construido sobre el modelo denso Qwen3.5-27B. Lo desarrolla BH-Language-AI y su funcion es localizar un elemento concreto de una aplicacion de escritorio a partir de una instruccion en lenguaje natural y una captura de pantalla, devolviendo coordenadas normalizadas en el rango 0-1000. El resultado se entrega como una llamada a herramienta (`computer_use` con accion `left_click`), lo que lo hace directamente integrable en agentes de computer-use.

El modelo base es un transformer denso de aproximadamente 27,8B parametros con licencia Apache-2.0, y el adaptador se entrena con LoRA de rango 64 y alpha 128 en bf16 sobre 8 GPU AMD MI250X (LUMI-G). El repositorio pesa 1,3 GB y contiene unicamente los pesos del adaptador en safetensors, no los del modelo base. Segun la model card, este repositorio es byte-identico a `BH-Language-AI/bh-vision-2-27b-cura`, que se declara como canonico, y se mantiene por estabilidad de enlaces.

Su relevancia actual radica en que ofrece un punto de referencia reproducible sobre el protocolo oficial de ScreenSpot-Pro con las 1.581 anotaciones completas: 71,73 % sin zoom y 78,05 % con una segunda pasada de zoom al 50 %. Queda a 2,9 puntos porcentuales del mejor modelo de 8B publicado en el mismo arnes, con la mayor parte de la brecha concentrada en iconos sin texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5) con adaptador LoRA (r64, alpha 128) |
| Parametros totales | 27,8B (modelo base); el adaptador LoRA no se especifica en numero de parametros |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento y evaluacion en bf16) |
| Idiomas soportados | bs, hr, sr, en |
| Licencia | Apache-2.0 (base y adaptador) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base en su formato original |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-27B, un transformer denso de 27,8B parametros. El entrenamiento usa LoRA con rango 64 y alpha 128 en bf16, distribuido con DDP sobre 8 GPU AMD MI250X en LUMI-G. Se realizaron 320 pasos de optimizador con 8 GPU y acumulacion 2, lo que equivale a unos 5.100 muestras, con tasa de aprendizaje 1e-6 y resolucion de 2 MP.

Los datos de entrenamiento combinan GroundCUA con 408.000 pares profesionales de escritorio y un 15 % de pares propios de accesibilidad de Windows. Segun la model card, el modelo no se entrena con ScreenSpot-Pro, por lo que no hay contaminacion del conjunto de test. La innovacion practica documentada no esta en la arquitectura sino en el procedimiento de inferencia: una segunda pasada de zoom al 50 % en la que el recorte se reescala al tamano original de la imagen con interpolacion BICUBIC. Sin ese reescalado el zoom solo aporta +2,5 pp; con el, +6,3 pp, porque el recorte al 50 % tiene 4 veces menos pixeles y sin reescalar el modelo recibe menos tokens.

## Capacidades

- Grounding de elementos de interfaz en aplicaciones de escritorio: devuelve coordenadas normalizadas 0-1000 para un clic izquierdo.
- Salida estructurada mediante tool calling: genera un objeto JSON dentro de etiquetas `tool_call` con la funcion `computer_use`.
- Procesamiento de imagen y texto (pipeline image-text-to-text): recibe captura de pantalla e instruccion en lenguaje natural.
- Razonamiento de dos pasadas: prediccion global seguida de zoom local con reescalado para refinar el punto.
- Capacidades multilingues limitadas a bosnio, croata, serbio e ingles segun la model card.
- Integracion con el ecosistema PEFT y Transformers (`AutoProcessor`, `AutoModelForImageTextToText`, `PeftModel`).
- No se documentan capacidades de vision general, audio, thinking mode ni agentes multi-paso mas alla del bucle de clic.

## Casos de uso

- Automatizacion de tareas de escritorio: un agente recibe una instruccion como "abre el menu de exportacion" y el modelo devuelve el punto exacto de clic sobre la captura, habilitando RPA sobre aplicaciones sin API.
- Testing de interfaces GUI: integrado en pipelines de QA, localiza controles por descripcion para verificar que los elementos existen y estan en la posicion esperada en cada build.
- Asistentes de accesibilidad: traduce instrucciones en lenguaje natural a coordenadas de clic para usuarios con dificultades motoras, con soporte de bosnio, croata, serbio e ingles.
- Agentes computer-use en produccion: al emitir llamadas a herramienta en formato JSON estandar, se conecta directamente a frameworks de agentes que ejecutan acciones de raton.
- Automatizacion de flujos empresariales en Windows: el entrenamiento incluye pares de accesibilidad de Windows, lo que lo hace adecuado para tareas sobre aplicaciones corporativas de escritorio.
- Investigacion en GUI grounding: sirve como referencia reproducible sobre ScreenSpot-Pro con predicciones por item publicadas y arnes identificado, util para comparar tecnicas de zoom y seleccion de candidatos.
- Refinamiento por zoom en dos pasadas: en escenarios donde la precision importa mas que la latencia, la segunda pasada al 50 % con reescalado eleva el acierto de 71,73 % a 78,05 %.

## Benchmarks y rendimiento

Evaluacion sobre el protocolo oficial de ScreenSpot-Pro con las 1.581 anotaciones completas, arnes `likaixin2000/ScreenSpot-Pro-GUI-Grounding` (ruta Qwen3-VL), `max_pixels=1e8`, `smart_resize(factor=32)`, decodificacion greedy y metrica point-in-bbox inclusiva sin tolerancia.

| Modo | Avg | Text (977) | Icon (604) | Fallos de parseo |
|---|---|---|---|---|
| Sin zoom | 71,73 % | 83,0 % | 53,5 % | 0 |
| Con zoom 50 % (2 pasadas, reescalado al original) | 78,05 % | 87,1 % | 63,4 % | 0 |

Comparativa con valores publicados en el mismo arnes:

| Modelo | Avg | Text | Icon |
|---|---|---|---|
| Cascada Indeed-UI-32B + KV-Ground-8B | 85,1 | 92,1 | 73,8 |
| Indeed-UI-32B + zoom-in | 82,73 | 90,4 | 70,4 |
| Indeed-UI-8B + zoom-in | 80,96 | 89,9 | 66,6 |
| KV-Ground-8B + zoom | 80,5 | 90,0 | 65,2 |
| Este modelo + zoom 50 % | 78,05 | 87,1 | 63,4 |

La model card indica que la brecha frente al mejor modelo de 8B es de 2,9 pp y que casi toda se concentra en los iconos. Tambien documenta que dos niveles de zoom empeoran el resultado (73,86 % sobre 528 items), que el zoom al 35 % en una sola pasada da 75,55 % (683 items) y que la seleccion de K candidatos con un verificador YES/NO no captura la ganancia (oracle@8 = 84,5 %).

## Requisitos de hardware

- VRAM estimada: el modelo base es de 27,8B parametros; en bf16 requiere aproximadamente 56 GB solo para pesos, mas memoria para activaciones y procesamiento de imagen a 2 MP. En cuantizacion de 8 bits rondaria los 28 GB y en 4 bits unos 14-16 GB, aunque la model card no documenta cuantizaciones probadas.
- GPU recomendadas: el entrenamiento se realizo en 8 AMD MI250X (LUMI-G). Para inferencia en bf16 se necesitan aceleradores con 80 GB (A100, H100) o configuraciones multi-GPU.
- GPU de consumo: no cabe en tarjetas consumer de 24 GB en bf16. Seria necesario cuantizar y aun asi el margen es ajustado por el procesamiento de imagen de alta resolucion.
- Opciones de despliegue: la model card solo documenta Transformers con PEFT (`PeftModel.from_pretrained`) y `trust_remote_code=True`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La inferencia con zoom implica dos pasadas completas por instruccion, lo que duplica el coste respecto a una sola pasada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-Pro (avg) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LUMI-VL-27B-CUA | 27,8B denso + LoRA | no disponible | 78,05 % (con zoom) | Apache-2.0 | Hugging Face (adaptador) |
| Indeed-UI-32B | 32B | no disponible | 82,73 % (con zoom) | no disponible | publico |
| Indeed-UI-8B | 8B | no disponible | 80,96 % (con zoom) | no disponible | publico |
| KV-Ground-8B | 8B | no disponible | 80,5 % (con zoom) | no disponible | publico |

Los tres modelos alternativos aparecen unicamente como valores de referencia en la model card; no se detallan sus especificaciones completas ni sus licencias en la informacion disponible.

## Limitaciones y advertencias

- Los iconos sin texto son la principal fuente de error: 63,4 % de acierto frente al 87,1 % en elementos de texto.
- Dos niveles de zoom empeoran el resultado (73,86 % sobre 528 items); el zoom excesivo destruye el contexto.
- El zoom al 35 % en una sola pasada rinde peor (75,55 %) que el zoom al 50 %.
- La seleccion de K candidatos con verificador YES/NO no mejora la prediccion base porque las puntuaciones se saturan.
- El zoom solo aporta su ganancia completa si el recorte se reescala al tamano original; omitir ese paso reduce la mejora a +2,5 pp.
- Cobertura linguistica limitada a bosnio, croata, serbio e ingles.
- El repositorio es un duplicado byte-identico de `BH-Language-AI/bh-vision-2-27b-cura`, declarado canonico; las correcciones pueden no reflejarse aqui.
- Los espejos en GitCode, CSDN y sitios similares no se actualizan, por lo que pueden faltar correcciones como la del tokenizer del 2026-12-05.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio del modelo base.
- El rendimiento de 85,71 % (1.355/1.581) corresponde a una cascada de tres modelos y no a este modelo; atribuirlo a esta ficha seria incorrecto.
- Riesgo de alucinacion de coordenadas: la propia instruccion del sistema pide adivinar cuando el modelo no esta seguro, lo que puede producir clics en elementos equivocados sin senal de incertidumbre.
- No se documentan sesgos especificos, pero el entrenamiento se limita a pares de escritorio profesionales y accesibilidad de Windows, lo que puede reducir la generalizacion a otras plataformas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BH-Language-AI/lumi-vl-27b-cua
- Repositorio canonico: https://huggingface.co/BH-Language-AI/bh-vision-2-27b-cura
- Cascada GAMA: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Arnes de evaluacion ScreenSpot-Pro: https://github.com/likaixin2000/ScreenSpot-Pro-GUI-Grounding
- DOI del benchmark (ultima version): https://doi.org/10.5281/zenodo.24732631
- DOI version v1.2.0: https://doi.org/10.5281/zenodo.24899989
