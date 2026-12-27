# Kuba-Dev/saccade-1-29m

## Resumen

Saccade-1-29M es un modelo especializado en *GUI grounding* desarrollado por Kuba-Dev dentro del proyecto Fovea. Su funcion es recibir una captura de pantalla y una instruccion en lenguaje natural, y devolver las coordenadas (x, y) del pixel donde hacer clic, junto a una puntuacion de confianza. No es un modelo conversacional ni un VLM general: es una red de 28,9 millones de parametros entrenada desde cero para una unica tarea, pensada para acompanar a modelos locales pequenos (1-14B) que no tienen capacidad de vision fiable.

El modelo forma parte de un ecosistema de tres componentes: la red de grounding (28,9M), un detector de elementos (1,8M) y un nombrador de iconos (2,0M), ademas de un OCR PP-OCRv5 movil que se usa como receta de inferencia. Se distribuye con licencia Apache-2.0 y pesos en safetensors (ademas de ONNX), con un tamano de repositorio de 0,2 GB. Su relevancia actual radica en que habilita agentes de *computer use* sobre hardware muy modesto, integrуandose via MCP en herramientas como Cline, Roo Code, Continue, Goose u OpenCode.

El modelo se posiciona como una alternativa ligera frente a VLMs de miles de millones de parametros para tareas de clic literal sobre interfaces de Windows y web, con un rendimiento medio del 55,6 % en el split interno FoveaBench-Real cuando se dispone de asistencia de estructura (UI Automation / arbol de accesibilidad) y del 53,0 % en modo solo vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (red de grounding entrenada desde cero; componentes auxiliares: detector de elementos e icon namer; OCR PP-OCRv5 movil) |
| Parametros totales | 28.929.763 (28,9M red de grounding + 1,8M detector + 2,0M icon namer) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (prompt: texto de instruccion + OCR de hasta 512 lineas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (texto de interfaz tambien en aleman segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (tags del Hub: pytorch, onnx, safetensors) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red de grounding. Se describe como una red entrenada desde cero (sin pesos preentrenados) y complementada por un detector de elementos (1,8M) y un nombrador de iconos (2,0M); el unico componente con pesos preentrenados es el OCR PP-OCRv5 movil de PaddlePaddle, utilizado sin modificaciones. La receta de inferencia combina OCR a resolucion completa (hasta 512 lineas), nombres de iconos, una segunda vista con colores invertidos y una pasada de zoom 2x; los pesos de mezcla se seleccionaron sobre el split de validacion propio del modelo, no sobre un benchmark.

El entrenamiento se realizo integramente en una unica GPU consumer AMD Radeon RX 7800 XT de 16 GB, creciendo por etapas desde el modelo Saccade-1-6M, con unas 45.000 iteraciones en el preset de 29M. Los datos provienen de GroundCUA (MIT) y OS-Atlas (Windows y web, Apache-2.0), completados con plantillas de frases escritas por el autor. No se usaron datos de benchmark ni salidas de modelos comerciales.

## Capacidades

- Grounding de interfaces graficas: dada una captura y una instruccion, devuelve un punto de clic (x, y) en pixeles de la captura y un valor de confianza.
- Interpretacion de texto visible en la interfaz (ingles y aleman) gracias al OCR integrado PP-OCRv5.
- Deteccion y nombrado de iconos mediante los componentes auxiliares detector y namer.
- Asistencia opcional por estructura: consumo de nombres de UI Automation en Windows o del arbol de accesibilidad del navegador para mejorar la precision.
- Integracion via MCP como herramienta de agentes (Cline, Roo Code, Continue, Goose, OpenCode).
- Ejecucion local junto a modelos LLM pequenos (Ollama, LM Studio, llama.cpp).
- Soporte de entrada a cualquier resolucion de captura (hasta escritorios 1440p en los datos de evaluacion).
- NO realiza razonamiento, subtitulado, generacion de texto libre ni salida de OCR completa.

## Casos de uso

- Agentes de escritorio autonomos en Windows: un LLM local (1-14B) delega en Saccade la localizacion del elemento a pulsar, recibiendo coordenadas concretas en vez de tener que razonar sobre la pantalla.
- Asistente MCP para Cline, Roo Code, Continue, Goose u OpenCode: el agente invoca `saccade --model Kuba-Dev/saccade-1-29m mcp` y obtiene clics precisos en interfaces de escritorio y navegador.
- Automatizacion de tareas repetitivas de escritorio (formularios, menues, ventanas de configuracion): el modelo resuelve instrucciones del tipo "the 'Save' button" o "Anmelden" sobre capturas reales, con asistencia de UI Automation para maximizar la tasa de acierto.
- Automatizacion de pruebas de UI sobre aplicaciones Windows y paginas web: localiza botones y etiquetas por texto visible para guiar scripts de QA sin necesidad de selectores estables.
- Ejecucion en entornos con hardware limitado: al pesar 28,9M parametros, puede correr junto a un LLM local en portatiles modestos o en CPU, reduciendo la dependencia de APIs externas de vision.
- Agentes multilingues sobre interfaces en aleman e ingles: el OCR soporta texto de interfaz en ambos idiomas, lo que permite interactuar con aplicaciones locales en German sin reentrenamiento.
- Postprocesado de capturas para tareas de relleno de formularios: combinar la salida del detector de elementos y el icon namer con la salida de grounding para obtener inventario de controles clicables y coordenadas objetivo.
- Prototipado de computer-use en investigacion: modelo pequeno, licencia Apache-2.0 y repo de 0,2 GB, adecuado como base para experimentos academicos y ablaciones sobre grounding GUI.

## Benchmarks y rendimiento

FoveaBench-Real (split interno de desarrollo: 619 instrucciones sobre pantallas reales de Windows y web, incluyendo escritorios 1440p):

| Estilo | Ejemplo | Con asistencia estructural | Solo vision |
|---|---|---|---|
| literal | `Versionsgeschichte` | 91,2 | 85,7 |
| guided | `the 'Diskussion' tab` | 66,7 | 61,1 |
| funcional | `reload the page` | 28,0 | 29,0 |
| posicional | `the third tab from the left` | 20,4 | 20,4 |
| icono | `the gear icon` | 14,5 | 16,0 |
| elementos pequenos (< 32x32 px) | | 33,3 | 32,7 |
| **todos** | | **55,6** | **53,0** |

FoveaBench-Win (solo vision, benchmarks publicos):

| Categoria | Fuente | Precision |
|---|---|---|
| Windows · Texto | ScreenSpot-v2 | 64,6 |
| Windows · Simbolo | ScreenSpot-v2 | 33,3 |
| Web · Texto | ScreenSpot-v2 | 65,4 |
| Web · Simbolo | ScreenSpot-v2 | 29,1 |
| Tareas web | WebClick (1.639 tareas) | 43,7 |
| Windows cotidiano (apps conocidas) | OS-Atlas held-out | 81,2 |
| Elementos pequenos | ScreenSpot-v2 + WebClick | 35,9 |
| **media** | | **50,5** |

Metrica utilizada: el punto de clic cae dentro de la caja objetivo. La asistencia estructural se corresponde con nombres leidos en vivo desde UI Automation de Windows o el arbol de accesibilidad del navegador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 28,9M de parametros en la red de grounding y ~0,2 GB de repositorio, el modelo entra en cualquier GPU consumer actual e incluso en CPU.
- Entrenamiento: el autor lo realizo en una unica AMD Radeon RX 7800 XT de 16 GB, con ~45.000 pasos para el preset de 29M.
- GPU recomendadas: no hay lista oficial; por tamano cabe en cualquier GPU doméstica. El repo indica que la inferencia es viable incluso junto a un LLM 1-14B en el mismo equipo.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con muy poca VRAM (incluidas iGPU y CPU).
- Opciones de despliegue: paquete Python `saccade` instalado desde `git+https://github.com/TimGasch/fovea`, con modo MCP (`saccade --model Kuba-Dev/saccade-1-29m mcp`) para integrarse en clientes compatibles. Pesos tambien en ONNX, lo que abre la puerta a runtimes de tipo ONNX Runtime.
- Latencia y throughput: no disponibles. La model card menciona una receta de inferencia con OCR a resolucion completa, icon names, vista invertida y zoom 2x, lo que sugiere un coste superior al de una simple pasada, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / alcance | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Saccade-1-29M** | 28,9M (grounding) + auxiliares | Grounding GUI en Windows y web, instrucciones literales | 55,6 medio en FoveaBench-Real con estructura; 50,5 en FoveaBench-Win | Apache-2.0 | Hugging Face, repo Fovea, MCP |
| Saccade-1-6M | ~6M (grounding) | Igual proposito, 5x menor; a ~1 punto en pantallas reales y ~5 en benchmarks publicos | Segun la model card, ~1 punto por detras en real y ~5 en publico | Apache-2.0 (mismo proyecto) | Hugging Face (`Kuba-Dev/saccade-1-6m`) |
| VLMs generales tipo comerciales | Miles de millones | Razonamiento, vision, caption, OCR | No disponibles en la model card | No disponible | No disponible |
| OS-Atlas / GroundCUA (fuentes de datos) | No disponible | Datasets de grounding, no modelos comparables directos | No disponible | Apache-2.0 / MIT | Repos academicos |

## Limitaciones y advertencias

- Es una vista previa de investigacion: lejos de grandes VLMs salvo en instrucciones literales.
- Instrucciones funcionales ("reload the page"), posicionales ("the third tab from the left") e iconos descritos por su aspecto fallan con frecuencia (por debajo del 30 % en los datos publicados).
- El valor `confidence` es una guia aproximada y no esta calibrado: no usarlo como umbral unico en automatizacion sin verificacion posterior.
- Tras cada clic es necesario tomar una nueva captura; el modelo no mantiene estado entre pasos.
- No sustituye a un VLM: no razona, no genera captions, no devuelve OCR completo.
- Fuera de alcance: macOS, escritorios Linux y UIs moviles.
- Clics irreversibles o criticos para la seguridad requieren un paso de confirmacion externo.
- Riesgo de alucinacion: en elementso pequenos (<32x32) la precision ronda el 33 %, por lo que puede devolver puntos plausibles pero erroneos; la metrica mide solo el acierto dentro de la caja objetivo, sin penalizar falsos positivos no capturados en benchmarks propios.
- El split interno FoveaBench-Real fue anotado por Claude (Anthropic) solo para evaluation; los resultados en FoveaBench-Real no deben interpretarse como comparable directo a benchmarks publicos.
- Licencia Apache-2.0: permite uso comercial, pero la responsabilidad sobre acciones de clic en produccion recae en el integrador.
- Idiomas: solo ingles y aleman en texto de interfaz; no se declaran otros idiomas.
- Datos de cuantizacion, contexto exacto y latencia no estan disponibles publicamente.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Kuba-Dev/saccade-1-29m
- Modelo pequeno alternativo: https://huggingface.co/Kuba-Dev/saccade-1-6m
- Repositorio del proyecto Fovea: https://github.com/TimGasch/fovea
- Guia de entrenamiento: https://github.com/TimGasch/fovea/blob/main/training/README.md
- Dataset FoveaBench-Real: https://huggingface.co/datasets/Kuba-Dev/foveabench-real
- Instalacion: `pip install "saccade[mcp] @ git+https://github.com/TimGasch/fovea"`
- Modo MCP: `saccade --model Kuba-Dev/saccade-1-29m mcp`
