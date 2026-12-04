# Kuba-Dev/saccade-1-29m

## Resumen

Saccade-1-29M es un modelo especializado en GUI grounding desarrollado por Kuba-Dev dentro del proyecto Fovea. No es un modelo de lenguaje general, sino una red neuronal de visión de 28,9 millones de parámetros entrenada desde cero para una única tarea: recibir una captura de pantalla y una instrucción en texto, y devolver las coordenadas (x, y) del punto donde se debe hacer clic, junto con una puntuación de confianza. Está pensado para ejecutarse junto a modelos de lenguaje locales de entre 1B y 14B parámetros, aportándoles la capacidad de interactuar con la interfaz gráfica.

El modelo se distribuye con dos componentes auxiliares: un detector de elementos de 1,8M de parámetros y un nombrar de iconos de 2,0M, además de un pipeline OCR basado en PP-OCRv5 mobile. Su relevancia radica en que resuelve el problema del "computer use" en entornos locales y con recursos limitados, sin depender de modelos de visión-lenguaje de gran tamaño. Admite capturas de cualquier resolución y texto de interfaz en inglés y alemán.

La licencia es Apache-2.0 y el repositorio ocupa 0,2 GB. Se trata de una vista previa de investigación, publicada en diciembre de 2026, con 24 descargas y sin likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red de grounding visual especializada (no transformer de lenguaje general); pipeline con detector de elementos, nombrar de iconos y OCR PP-OCRv5 |
| Parámetros totales | 28.929.763 (red de grounding) + 1,8M detector + 2,0M nombrar |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés y alemán (texto de interfaz); no disponible para otros idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, detector.safetensors, namer.safetensors); OCR en formato PaddlePaddle |
| Entrada | Captura de pantalla (cualquier resolución) + instrucción en texto |
| Salida | Punto de clic (x, y) en píxeles + confianza |
| Plataformas | Aplicaciones de Windows y páginas web |

## Arquitectura y entrenamiento

El modelo es una red de grounding entrenada íntegramente desde cero, sin pesos preentrenados, salvo el componente OCR (PP-OCRv5 mobile, sin modificar). Se entrenó en una única GPU AMD Radeon RX 7800 XT de 16 GB, creciendo por etapas a partir del modelo Saccade-1-6M, con aproximadamente 45.000 pasos en el preset de 29M. La receta de inferencia combina OCR a resolución completa (hasta 512 líneas), nombres de iconos, una segunda vista con colores invertidos y una pasada de zoom 2×, cuyos pesos de mezcla se seleccionaron sobre el split de validación del propio modelo, no sobre un benchmark.

Los datos de entrenamiento provienen de GroundCUA (licencia MIT) y OS-Atlas para Windows y web (Apache-2.0), complementados con plantillas de frases escritas por el autor. No se usaron datos de benchmarks ni salidas de modelos comerciales. El modelo no incorpora RLHF ni DPO; es un especialista supervisado de tarea única.

## Capacidades

- GUI grounding: localiza el punto de clic a partir de una captura y una instrucción que nombre el texto visible o describa un icono.
- Detección de elementos de interfaz y nombrado de iconos mediante componentes auxiliares.
- OCR integrado (PP-OCRv5 mobile) para leer texto en pantalla.
- Soporte de instrucciones en inglés y alemán sobre texto de interfaz.
- Integración como herramienta MCP para agentes como Cline, Roo Code, Continue, Goose u OpenCode.
- Funcionamiento con capturas de cualquier resolución, incluidos escritorios 1440p.
- No realiza razonamiento, descripciones ni salida de OCR como texto; es exclusivamente un localizador.

## Casos de uso

- Automatización de escritorio en Windows: un agente local puede encadenar captura, localización y clic para tareas repetitivas, usando el modelo como herramienta de grounding vía MCP.
- Asistencia a modelos pequeños en local: un LLM de 1B a 14B ejecutado en Ollama o LM Studio delega en Saccade la localización de botones y pestañas, compensando su falta de visión.
- Testing de interfaces web: integrado en pipelines de CI/CD para verificar que los elementos con texto literal son localizables tras cambios de UI.
- Navegación guiada por voz o texto: traducir instrucciones como "pulsa Guardar" en coordenadas concretas para sistemas de accesibilidad.
- Rellenado de formularios: localizar campos por su etiqueta visible y devolver coordenadas para que otro componente introduzca datos.
- Automatización de aplicaciones de escritorio conocidas: con estructura asistida (UI Automation de Windows o árbol de accesibilidad del navegador) alcanza el 81,2 % en aplicaciones del día a día del conjunto retenido de OS-Atlas.

## Benchmarks y rendimiento

FoveaBench-Real (split interno de desarrollo: 619 instrucciones sobre pantallas reales de Windows y web, incluidos escritorios 1440p):

| Estilo | Ejemplo | Con asistencia de estructura | Solo visión |
|---|---|---|---|
| Literal | `Versionsgeschichte` | 91,2 | 85,7 |
| Guiado | `the 'Diskussion' tab` | 66,7 | 61,1 |
| Funcional | `reload the page` | 28,0 | 29,0 |
| Posicional | `the third tab from the left` | 20,4 | 20,4 |
| Icono | `the gear icon` | 14,5 | 16,0 |
| Elementos pequeños (< 32×32 px) | — | 33,3 | 32,7 |
| Total | — | 55,6 | 53,0 |

FoveaBench-Win (solo visión, benchmarks públicos):

| Categoría | Fuente | Precisión |
|---|---|---|
| Windows · Texto | ScreenSpot-v2 | 64,6 |
| Windows · Símbolo | ScreenSpot-v2 | 33,3 |
| Web · Texto | ScreenSpot-v2 | 65,4 |
| Web · Símbolo | ScreenSpot-v2 | 29,1 |
| Tareas web | WebClick (1.639 tareas) | 43,7 |
| Windows cotidiano (apps conocidas) | OS-Atlas retenido | 81,2 |
| Elementos pequeños | ScreenSpot-v2 + WebClick | 35,9 |
| Media | — | 50,5 |

La métrica es el punto de clic dentro de la caja objetivo. La asistencia de estructura proviene de UI Automation de Windows o del árbol de accesibilidad del navegador, leídos en vivo en la máquina del usuario.

## Requisitos de hardware

- VRAM estimada: muy baja; el modelo completo (grounding + detector + nombrar + OCR) cabe holgadamente en GPUs consumer de 4-8 GB.
- Entrenado en una AMD Radeon RX 7800 XT de 16 GB, lo que indica que la inferencia es viable en hardware de gama media.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante); también CPU para uso interactivo dado el reducido tamaño.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más.
- Despliegue: paquete `saccade` vía pip, con modo MCP (`saccade --model Kuba-Dev/saccade-1-29m mcp`); compatible con agentes que consuman MCP.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saccade-1-29M | 28,9M (+ auxiliares) | GUI grounding especializado | No disponible | Apache-2.0 | Hugging Face |
| Saccade-1-6M | ~6M | GUI grounding especializado | No disponible | Apache-2.0 | Hugging Face (mismo autor) |
| Modelos VLM grandes (p. ej. Qwen-VL, GPT-4V) | Miles de millones | Visión-lenguaje general con grounding | Variable | Variable | Según proveedor |

El autor indica que Saccade-1-6M es 5× más pequeño y solo alrededor de un punto peor en pantallas reales (cinco puntos en benchmarks públicos), por lo que recomienda probarlo primero. Frente a los VLM grandes, Saccade no razona ni describe, pero ofrece grounding dedicado con una huella de recursos mínima. No se dispone de datos de benchmarks comparativos directos con otros modelos de grounding en la información proporcionada.

## Limitaciones y advertencias

- Vista previa de investigación: queda muy por debajo de los grandes modelos visión-lenguaje en todo excepto en instrucciones literales.
- Los iconos descritos por su apariencia, las instrucciones funcionales y las posicionales suelen fallar (precisión entre 14,5 y 28,0 en FoveaBench-Real).
- El valor de `confidence` es una guía aproximada, no calibrada.
- No sustituye a un VLM: no razona, no genera descripciones ni devuelve texto OCR.
- Solo cubre aplicaciones de Windows y páginas web; no soporta macOS, Linux de escritorio ni interfaces móviles.
- No debe usarse para clics irreversibles o críticos para la seguridad sin un paso de confirmación.
- Es necesario tomar una nueva captura después de cada clic.
- Los benchmarks internos (FoveaBench-Real) fueron redactados por Claude y se usan solo para evaluación, nunca para entrenamiento; los pesos de mezcla de la receta de inferencia se ajustaron sobre validación propia, lo que puede introducir sesgo de selección.
- Idiomas limitados a inglés y alemán en el texto de interfaz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kuba-Dev/saccade-1-29m
- Modelo hermano Saccade-1-6M: https://huggingface.co/Kuba-Dev/saccade-1-6m
- Repositorio del proyecto Fovea: https://github.com/TimGasch/fovea
- Documentación de entrenamiento: https://github.com/TimGasch/fovea/blob/main/training/README.md
- Dataset FoveaBench-Real: https://huggingface.co/datasets/Kuba-Dev/foveabench-real
