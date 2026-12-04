# Kuba-Dev/saccade-1-6m

## Resumen

Saccade-1-6M es un modelo especializado en GUI grounding desarrollado por Kuba-Dev dentro del proyecto Fovea. Su funcion no es conversar ni razonar: recibe una captura de pantalla y una instruccion en lenguaje natural, y devuelve las coordenadas (x, y) del punto donde se debe hacer clic, junto con una puntuacion de confianza. Con solo 6,3 millones de parametros en la red de grounding, es un componente auxiliar disenado para ejecutarse junto a modelos de lenguaje locales de 1 a 14 mil millones de parametros (Ollama, LM Studio, llama.cpp), aportandoles la capacidad de interactuar con interfaces graficas.

El modelo se entrena desde cero, sin pesos preentrenados, sobre un corpus de datos de interaccion con escritorio y web (GroundCUA y OS-Atlas). Se distribuye bajo licencia Apache-2.0 y ocupa unos 60 MB en disco incluyendo los modelos OCR auxiliares. Es, por tanto, una pieza ligera de infraestructura para agentes de computer-use, no un modelo de proposito general.

Su relevancia actual radica en que resuelve el problema del "ultimo metro" de los agentes de escritorio: un LLM local puede decidir que accion tomar, pero necesita un mecanismo fiable y de bajo coste para traducir esa decision en un clic concreto sobre la pantalla. Saccade-1-6M cubre ese hueco con un consumo minimo de recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de grounding especializada (no disponible el detalle arquitectonico exacto); incluye detector de elementos y nombrador de iconos como componentes separados |
| Parametros totales | 6.328.483 (red de grounding); 1,8 M adicionales en el detector de elementos y 2,0 M en el nombrador de iconos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Texto de interfaz en ingles y aleman |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, detector.safetensors, namer.safetensors); OCR en formato PaddlePaddle |

## Arquitectura y entrenamiento

El modelo se compone de tres redes ligeras: una red de grounding principal de 6,3 millones de parametros, un detector de elementos de 1,8 millones y un nombrador de iconos de 2,0 millones. A esto se anade un pipeline OCR basado en PP-OCRv5 mobile (deteccion y reconocimiento, sin modificaciones, Apache-2.0). La receta de inferencia combina OCR a resolucion completa (hasta 512 lineas), nombres de iconos, una segunda vista con colores invertidos y una pasada de zoom 2x, cuyos pesos de mezcla se seleccionaron sobre el split de validacion propio del modelo.

El entrenamiento se realizo integramente desde cero en una unica GPU AMD Radeon RX 7800 XT de 16 GB, en etapas que suman aproximadamente 145.000 pasos. Los datos provienen de GroundCUA (licencia MIT) y OS-Atlas para Windows y web (Apache-2.0). No se emplearon datos de benchmarks ni salidas de modelos comerciales. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Localizacion de elementos de interfaz a partir de una captura de pantalla y una instruccion, devolviendo coordenadas de clic y confianza.
- Procesamiento de capturas a cualquier resolucion, incluidos escritorios de 1440p.
- Manejo de multiples instrucciones sobre una misma captura con coste marginal bajo.
- Reconocimiento de texto visible en la interfaz mediante OCR integrado.
- Deteccion y nombrado de iconos.
- Integracion como herramienta MCP (funciones find_element, click_element, find_in_image) para agentes como Cline, Roo Code, Continue, Goose u OpenCode.
- Soporte de instrucciones en ingles y aleman.
- No realiza razonamiento, generacion de descripciones ni salida de texto OCR.

## Casos de uso

- Agentes de computer-use locales: un LLM de 1 a 14B decide la accion y Saccade traduce la instruccion ("el boton Guardar") en coordenadas de clic, permitiendo automatizacion de escritorio sin depender de servicios en la nube.
- Automatizacion de pruebas de interfaz en Windows y web: el modelo puede localizar elementos por su texto visible para validar que estan presentes y clicables en una captura, integrandose en pipelines de QA.
- Asistentes de accesibilidad: dado que trabaja sobre capturas y texto visible, puede ayudar a localizar controles concretos para usuarios con dificultades motoras que necesiten guiar un clic.
- RPA ligero en aplicaciones de escritorio: sustituye selectores fragiles por localizacion visual basada en el texto del control, con coste de recursos minimo (60 MB en disco).
- Orquestacion de flujos multi-paso en navegador: combinado con un agente, permite secuencias como rellenar un formulario y pulsar "Anmelden", tomando una nueva captura tras cada clic.
- Despliegue en hardware modesto: al ejecutarse en CPU (4-16 s por captura, dominado por el OCR) o en cualquier GPU CUDA/ROCm (1-5 s), es viable en equipos de usuario final sin GPU dedicada.
- Prototipado de agentes con MCP: el comando `saccade mcp` expone las funciones de localizacion como herramientas directamente consumibles por entornos de desarrollo con soporte MCP.

## Benchmarks y rendimiento

Resultados en FoveaBench-Real (split de desarrollo interno, 619 instrucciones sobre pantallas reales de Windows y web, incluidos escritorios 1440p). Metrica: punto de clic dentro de la caja objetivo.

| Estilo de instruccion | Ejemplo | Con asistencia estructural | Solo vision |
|---|---|---|---|
| Literal | `Versionsgeschichte` | 89,1 | 85,7 |
| Guiada | `the 'Diskussion' tab` | 67,6 | 62,0 |
| Funcional | `reload the page` | 24,7 | 24,7 |
| Posicional | `the third tab from the left` | 20,4 | 20,4 |
| Icono | `the gear icon` | 16,0 | 16,0 |
| Elementos pequenos (< 32x32 px) | | 34,7 | 32,7 |
| Global | | 54,8 | 52,5 |

Resultados en FoveaBench-Win (solo vision, benchmarks publicos):

| Categoria | Fuente | Precision |
|---|---|---|
| Windows · Texto | ScreenSpot-v2 | 60,4 |
| Windows · Simbolo | ScreenSpot-v2 | 30,2 |
| Web · Texto | ScreenSpot-v2 | 61,1 |
| Web · Simbolo | ScreenSpot-v2 | 23,6 |
| Tareas web | WebClick (1.639 tareas) | 40,6 |
| Windows uso diario (apps conocidas) | OS-Atlas held-out | 73,1 |
| Elementos pequenos | ScreenSpot-v2 + WebClick | 30,5 |
| Media | | 45,6 |

Segun el autor, queda aproximadamente un punto por detras de Saccade-1-29M en pantallas reales y cinco puntos por detras en los benchmarks publicos, con una quinta parte del tamano.

## Requisitos de hardware

- VRAM estimada: minima; el modelo completo ocupa unos 60 MB en disco incluyendo OCR, por lo que cabe holgadamente en cualquier GPU.
- GPU recomendadas: cualquier GPU CUDA o ROCm; el autor lo entreno en una AMD Radeon RX 7800 XT de 16 GB, pero no requiere esa capacidad.
- Cabe en cualquier GPU de consumo e incluso en CPU.
- Latencia: aproximadamente 1-5 s por captura en GPU y 4-16 s en CPU (mayoritariamente por el OCR).
- Opciones de despliegue: paquete Python `saccade` (pip install desde el repositorio de Fovea), servidor MCP mediante `saccade mcp`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: no disponible de forma agregada; el procesamiento de multiples instrucciones sobre una misma captura tiene coste marginal bajo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saccade-1-6M | 6,3 M (grounding) | No disponible | 54,8 en FoveaBench-Real; 45,6 de media en FoveaBench-Win | Apache-2.0 | Hugging Face, via paquete saccade |
| Saccade-1-29M | 29 M (grounding) | No disponible | ~1 punto mas en pantallas reales y ~5 puntos mas en benchmarks publicos segun el autor | Apache-2.0 | Hugging Face |
| Modelos VLM grandes de computer-use (p. ej. familia Qwen-VL, UI-TARS) | Miles de millones | Decenas de miles de tokens | Superiores en instrucciones no literales; no comparables en coste | Varía | Varía |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Es una vista previa de investigacion: queda muy por debajo de los grandes modelos vision-lenguaje en cualquier tarea que no sea instruccion literal.
- Las instrucciones funcionales ("recargar la pagina"), posicionales ("la tercera pestana por la izquierda") e iconos descritos por su aspecto suelen fallar (precisiones del 16-25 %).
- El valor de confianza es orientativo y no esta calibrado; debe tomarse una nueva captura tras cada clic.
- No sustituye a un VLM: no razona, no genera descripciones ni devuelve texto OCR.
- Ambito limitado a aplicaciones de Windows y paginas web; no soporta macOS, escritorios Linux ni interfaces moviles.
- No debe usarse para clics irreversibles o criticos para la seguridad sin un paso de confirmacion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion de coordenadas en elementos no presentes o mal descritos; no documentado explicitamente.
- Uso comercial permitido por Apache-2.0, pero conviene verificar las licencias de los datos de entrenamiento (GroundCUA MIT, OS-Atlas Apache-2.0) y del OCR PP-OCRv5 (Apache-2.0).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kuba-Dev/saccade-1-6m
- Modelo hermano Saccade-1-29M: https://huggingface.co/Kuba-Dev/saccade-1-29m
- Repositorio del proyecto Fovea: https://github.com/TimGasch/fovea
- Documentacion de entrenamiento: https://github.com/TimGasch/fovea/blob/main/training/README.md
- Dataset FoveaBench-Real: https://huggingface.co/datasets/Kuba-Dev/foveabench-real
