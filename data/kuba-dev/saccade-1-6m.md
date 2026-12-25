# Kuba-Dev/saccade-1-6m

## Resumen

Saccade-1-6M es un modelo especializado en GUI grounding desarrollado por Kuba-Dev dentro del proyecto Fovea. Con 6,3 millones de parámetros en su red principal, recibe una captura de pantalla y una instrucción en lenguaje natural, y devuelve las coordenadas (x, y) del punto donde hacer clic, junto con una puntuación de confianza. No es un modelo de propósito general: es una herramienta de percepción visual diseñada para complementar modelos de lenguaje locales pequeños (1-14B) que, por sí solos, no pueden interactuar con interfaces gráficas.

El modelo combina una red de grounding de 6,3M parámetros, un detector de elementos de 1,8M y un nombrar de iconos de 2,0M, todo entrenado desde cero (salvo el OCR PP-OCRv5). Con un tamaño en disco de aproximadamente 60 MB, puede ejecutarse tanto en GPU CUDA/ROCm (1-5 segundos por captura) como solo en CPU (4-16 segundos, principalmente por el OCR). Su relevancia actual radica en habilitar capacidades de computer-use y agentes GUI en entornos de recursos limitados, distribuyéndose con licencia Apache-2.0 y soporte nativo MCP.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de grounding visual con detector de elementos e icon namer; no disponible el detalle interno (transformer/CNN) |
| Parametros totales | 6,3M (red de grounding) + 1,8M (detector) + 2,0M (namer) ≈ 10,1M en total |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (entrada: captura de pantalla de cualquier resolución + instrucción) |
| Tipos de cuantizacion | No disponible (repo en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (texto de instrucción y texto de UI en inglés y alemán) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch), ONNX, más modelos OCR PP-OCRv5 |

## Arquitectura y entrenamiento

Saccade-1-6M se compone de tres módulos especializados: una red de grounding de 6,3M parámetros que localiza el punto de clic, un detector de elementos de 1,8M (detector.safetensors) y un nombrar de iconos de 2,0M (namer.safetensors con vocabulario namer_vocab.json). El pipeline de inferencia incluye OCR a resolución completa (hasta 512 líneas), nombres de iconos, una segunda vista con colores invertidos y una pasada de zoom 2x; los pesos de mezcla de esta receta se seleccionaron sobre el conjunto de validación propio del modelo, no sobre benchmarks. En el repositorio se incluye el OCR PP-OCRv5 mobile (detección y reconocimiento, PaddlePaddle, Apache-2.0, sin modificaciones).

El entrenamiento se realizó desde cero en una única AMD Radeon RX 7800 XT (16 GB) en etapas que suman aproximadamente 145.000 pasos. Los datos de entrenamiento provienen de GroundCUA (licencia MIT) y OS-Atlas Windows + web (Apache-2.0), sin datos de benchmarks ni salidas de modelos comerciales. Las instrucciones de FoveaBench-Real fueron redactadas por Claude (Anthropic) y se usan únicamente para evaluación, nunca para entrenamiento.

## Capacidades

- GUI grounding visual: dado un screenshot y una instrucción (texto visible o descripción de icono), devuelve coordenadas (x, y) en píxeles de la captura y un valor de confianza.
- Procesamiento de múltiples instrucciones sobre una misma captura con coste marginal bajo.
- Soporte de texto visible en interfaces en inglés y alemán.
- Integración como herramienta para agentes GUI mediante MCP: expone las herramientas `find_element`, `click_element` y `find_in_image`.
- Compatible con agentes como Cline, Roo Code, Continue, Goose u OpenCode.
- Ejecución en Windows y páginas web (plataformas soportadas).
- Capacidad de "structure assist": incorpora nombres de elementos desde Windows UI Automation o el árbol de accesibilidad del navegador leídos en vivo en la máquina del usuario, para mejorar la precisión.
- No realiza razonamiento, subtítulos ni salida OCR como tal; su único cometido es localizar elementos.

## Casos de uso

- Agentes GUI locales con modelos pequeños: un LLM de 1-14B ejecutado con Ollama o llama.cpp puede delegar en Saccade-1-6M la localización de elementos para completar tareas de automatización de escritorio, aprovechando su bajo consumo de memoria (~60 MB).
- Automatización de aplicaciones Windows: localizar botones o pestañas por su texto visible (por ejemplo, "Anmelden" o "the 'Save' button") para construir scripts de RPA ligeros que funcionan sobre interfaces cambiantes.
- Interacción con páginas web accesibles: usando el árbol de accesibilidad del navegador como "structure assist", el modelo alcanza un 89,1 de precisión en instrucciones literales sobre entornos reales.
- Integración en flujos MCP: conectar el modelo como servidor MCP (`saccade mcp`) a asistentes de programación para que puedan inspeccionar capturas y señalar elementos en la pantalla durante una sesión de depuración.
- Automatización de pruebas de UI: localizar campos de búsqueda, pestañas o botones en capturas de prueba para validar que elementos críticos están presentes y son clicables.
- Despliegue en entornos sin GPU: el modelo funciona solo en CPU (4-16 segundos por captura, dominado por el OCR), lo que permite usarlo en máquinas modestas o contenedores de CI sin acelerador.
- Prototipado de asistentes de escritorio para tareas repetitivas en Windows, usando instrucciones que citen texto visible o describan iconos.

## Benchmarks y rendimiento

FoveaBench-Real (split interno de desarrollo: 619 instrucciones sobre pantallas reales de Windows y web, incluidos escritorios 1440p):

| Estilo | Ejemplo | Con structure assist | Solo visión |
|---|---|---|---|
| Literal | `Versionsgeschichte` | 89,1 | 85,7 |
| Guiado | `the 'Diskussion' tab` | 67,6 | 62,0 |
| Funcional | `reload the page` | 24,7 | 24,7 |
| Posicional | `the third tab from the left` | 20,4 | 20,4 |
| Icono | `the gear icon` | 16,0 | 16,0 |
| Elementos pequeños (< 32×32 px) | | 34,7 | 32,7 |
| Total | | 54,8 | 52,5 |

FoveaBench-Win (solo visión, benchmarks públicos):

| Categoría | Fuente | Precisión |
|---|---|---|
| Windows · Texto | ScreenSpot-v2 | 60,4 |
| Windows · Símbolo | ScreenSpot-v2 | 30,2 |
| Web · Texto | ScreenSpot-v2 | 61,1 |
| Web · Símbolo | ScreenSpot-v2 | 23,6 |
| Tareas web | WebClick (1.639 tareas) | 40,6 |
| Windows cotidiano (apps conocidas) | OS-Atlas held-out | 73,1 |
| Elementos pequeños | ScreenSpot-v2 + WebClick | 30,5 |
| Media | | 45,6 |

La métrica empleada es que el punto de clic quede dentro de la caja del objetivo. Frente a Saccade-1-29M, Saccade-1-6M queda aproximadamente un punto por detrás en pantallas reales y cinco puntos por detrás en los benchmarks públicos, con una quinta parte del tamaño.

## Requisitos de hardware

- VRAM: al tratarse de un modelo de ~10M parámetros en total (incluyendo detector, namer y OCR), el uso de memoria es muy bajo; el repo pesa 0,1 GB en disco. No se publican cifras exactas de VRAM; con este tamaño cabe en cualquier GPU moderna, incluso en las de gama de entrada.
- GPU recomendadas: el autor entrenó en una AMD Radeon RX 7800 XT (16 GB); para inferencia basta una GPU CUDA/ROCm con memoria muy reducida (se estima 1-2 GB en el peor caso con el OCR, aunque no se documenta).
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con CUDA o ROCm; también funciona solo en CPU.
- Despliegue: la librería oficial `saccade` (instalable vía `pip install "saccade[mcp] @ git+https://github.com/TimGasch/fovea"`), con soporte MCP. No se documentan integraciones con vLLM, llama.cpp u Ollama (se mencionan como entorno donde residen los agentes que consumen el modelo, no como runtime del propio Saccade).
- Latencia: en GPU CUDA/ROCm, aproximadamente 1-5 segundos por captura; en CPU, 4-16 segundos (dominado por OCR). No se publica throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento FoveaBench-Real | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saccade-1-6M | ~10M totales (6,3M grounding) | Captura de pantalla + instrucción | 54,8 (con assist) / 52,5 (solo visión) | Apache-2.0 | Hugging Face |
| Saccade-1-29M | no disponible en la información | Captura + instrucción | ~1 punto mejor en pantallas reales, ~5 en benchmarks públicos | Apache-2.0 | Hugging Face |
| Modelos VLM generales | no disponible | no disponible | No comparable directamente (referencia cualitativa: "muy por encima en instrucciones no literales") | no disponible | no disponible |

## Limitaciones y advertencias

- Es una vista previa de investigación: queda muy por debajo de modelos visión-lenguaje grandes en todo excepto en instrucciones literales.
- Las instrucciones que describen iconos por su apariencia, las instrucciones funcionales ("reload the page") y las posicionales ("the third tab from the left") suelen fallar, con precisiones de 16-25.
- La confianza devuelta no está calibrada; debe tratarse solo como orientación aproximada. Se recomienda tomar una nueva captura tras cada clic.
- No es un sustituto de un VLM: no hace razonamiento, ni subtítulos, ni devuelve texto OCR.
- Solo cubre aplicaciones de escritorio de Windows y páginas web; macOS, Linux y UIs móviles están fuera de alcance.
- Los clics irreversibles o críticos para la seguridad no deben ejecutarse sin un paso de confirmación.
- Los elementos pequeños (<32×32 px) tienen una precisión baja (alrededor del 30-35%).
- Aunque el modelo acepta instrucciones en inglés y alemán, la portada del modelo solo declara inglés como idioma soportado; el autor no documenta otras lenguas.
- La receta de inferencia (OCR, inversión de color, zoom) se seleccionó sobre el split de validación del propio modelo, no sobre benchmarks, lo que puede introducir sesgo de selección.

## Enlaces

- Hugging Face: https://huggingface.co/Kuba-Dev/saccade-1-6m
- Proyecto Fovea (GitHub): https://github.com/TimGasch/fovea
- Receta de entrenamiento: https://github.com/TimGasch/fovea/blob/main/training/README.md
- Modelo hermano: https://huggingface.co/Kuba-Dev/saccade-1-29m
- Dataset de evaluación: https://huggingface.co/datasets/Kuba-Dev/foveabench-real
