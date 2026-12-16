# brainfish/motorprint

## Resumen

motorprint es un detector de bots frente a humanos que se ejecuta íntegramente en el navegador, desarrollado por Brainfish AI (autor: Ajain Vivek). No es un modelo de lenguaje: es un clasificador tabular de muy pequeño tamaño que analiza la dinámica del puntero, los clics, el desplazamiento y la escritura (velocidad, jerk, curvatura, ritmo temporal) y devuelve una puntuación de bot entre 0 y 1 para cada ventana de 3 segundos. Su relevancia radica en que permite señalización antifraude en el cliente sin servidor, sin llamadas de red y sin LLM, con un coste de descarga de unos 5,8 KB comprimidos con gzip.

La arquitectura es un perceptrón multicapa (MLP) de 38 entradas → 32 → 16 → 1 con activación ReLU y salida sigmoide, con 1.793 parámetros totales (1.744 pesos y 49 sesgos), de los cuales solo 349 pesos son distintos de cero tras una poda del 80 %. Los pesos se almacenan en int8 simétrico con una escala float por fila de salida, codificados en base64 dentro de una especificación JSON que ejecuta un runtime de TypeScript de unas 50 líneas. La decisión final aplica una media móvil exponencial (α = 0,35) sobre los log-odds de cada ventana y marca `isBot` si la puntuación suavizada alcanza 0,704 o si se dispara alguna señal de procedencia.

El proyecto se publica bajo licencia MIT y se apoya en una combinación poco habitual de datos humanos reales (seis conjuntos de investigación abiertos) y sesiones de bots generadas con Playwright, además de una técnica de "programación en espacio de pesos" para escribir a mano algunas unidades de la red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP 38 → 32 → 16 → 1, ReLU, salida sigmoide |
| Parametros totales | 1.793 (1.744 pesos + 49 sesgos); 349 pesos no nulos (80 % podados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de 3 segundos de eventos de entrada (38 características por ventana) |
| Tipos de cuantizacion | int8 simétrico con una escala float por fila de salida; pesos en base64 dentro de un JSON |
| Idiomas soportados | no disponible (modelo independiente del idioma; procesa eventos de entrada, no texto) |
| Licencia | MIT |
| Formato de pesos | especificación JSON (`model/motorprint-model.json`) y módulo TypeScript (`model/weights.ts`); no hay exportación ONNX, PyTorch ni safetensors |
| Tamano | especificación del modelo 4.488 B (1.763 B con gzip); biblioteca completa con modelo ~5,8 KB con gzip |
| Umbral de decision | 0,704 sobre log-odds suavizados con EMA (α = 0,35) |
| Senales de procedencia | `teleportClick`, `pressure0`, `keylessInsert` (calculadas en el grabador, no por la red) |
| Pipeline | tabular-classification |

## Arquitectura y entrenamiento

La red es un MLP de tres capas ocultas muy pequeño: 38 características de entrada por ventana de 3 segundos, 32 y 16 unidades ocultas con ReLU y una neurona de salida con sigmoide. Dos de las 38 características (`click_offset` y `wheel_dy_cv`) están desactivadas. Los pesos se cuantizan a int8 simétrico con una escala float por fila de salida y se serializan en base64 dentro de un JSON; el runtime que los interpreta (`createModel` en la biblioteca TypeScript) ocupa unas 50 líneas. El modelo no se distribuye en ONNX, PyTorch ni safetensors.

Parte de la red se escribió directamente en el espacio de pesos siguiendo el enfoque de "weight-space programming" (Takehi, Teoh, Zhang y Khattab, MIT CSAIL, noviembre de 2026): la unidad G (ronda 1) y las unidades B, W y R (ronda 2) se definieron a mano en lugar de entrenarse por gradiente. Los datos de entrenamiento humanos provienen de seis conjuntos de investigación abiertos (AdSERP, Freihaut & Göritz MouseTask, DUX, Bogazici/BOUN mouse dynamics, KeyRecs y el benchmark de pulsaciones de CMU): 421 usuarios y 5.657 sesiones, con partición por usuario 70/15/15 (268/74/79 usuarios). Los bots de entrenamiento son 460 sesiones de Playwright en cinco estilos (teleport, linear, eased, bezier y eventos DOM). Los datos brutos no se redistribuyen en el repositorio.

## Capacidades

- Clasificación binaria de automatización por ventana de 3 segundos, con puntuación continua de 0 a 1.
- Análisis de dinámica de ratón: velocidad, jerk, curvatura y ritmo temporal del puntero.
- Análisis de dinámica de teclado: ritmo y patrones de pulsación.
- Detección de señales de procedencia: `teleportClick`, `pressure0` y `keylessInsert`, calculadas en el grabador.
- Suavizado temporal mediante EMA (α = 0,35) sobre los log-odds de ventanas sucesivas, con umbral configurable (0,704 por defecto).
- Modo "solo movimiento" (`useSignals: false`) para entornos donde las señales de procedencia no son fiables (Safari, Firefox, lápices, escritorio remoto, dictado).
- Puntuación offline de sesiones grabadas mediante `scoreEvents(events)`.
- Integración con React mediante el hook `useBotScore()`.
- Ejecución local en la pestaña: sin servidor, sin LLM y sin llamadas de red.
- No es un modelo de lenguaje: no genera texto, no razona, no hace tool calling ni procesa visión o audio.

## Casos de uso

- Señalización antifraude en formularios web: el detector puntúa la interacción del usuario en tiempo real y entrega una puntuación de riesgo al motor de reglas del backend, que decide si aplicar verificación adicional. Al ejecutarse en el cliente, no añade latencia de red ni coste de servidor.
- Protección de registros y creación de cuentas: detectar sesiones automatizadas con Playwright o Selenium antes de emitir credenciales, usando la puntuación suavizada y las señales de procedencia como indicios combinados.
- Mitigación de scraping y abuso de API en el navegador: marcar sesiones con patrones de movimiento lineales, teleport o bezier típicos de scripts, con la ventaja de que el modelo ocupa ~5,8 KB gzip y no requiere infraestructura.
- Detección de fraude en compras o reservas: analizar el ritmo de escritura y el movimiento del puntero durante el checkout para elevar el riesgo de sesiones sospechosas antes de confirmar la transacción.
- Analítica de calidad de tráfico: clasificar sesiones grabadas offline con `scoreEvents` para auditar campañas, medir proporción de tráfico automatizado o validar experimentos.
- Sistemas de confianza adaptativa: usar la puntuación como una señal más en un motor de riesgo que ajusta el nivel de fricción (captcha, verificación por correo, límites) en función del riesgo acumulado.
- Investigación en biometría conductual: reutilizar el pipeline de extracción de características y el modelo como línea base reproducible para estudiar dinámica de ratón y teclado en entornos web.

## Benchmarks y rendimiento

El repositorio incluye tablas de la ronda 3 (`results/round3-RESULTS.md`, `results/round3-combined.{md,json}`), un JSON de línea base entrenada por gradiente (`results/bench-eval-pre-wsp2-baseline.json`), un estudio de huella de replay (`results/replay-fingerprint.json`) y métricas de velocidad (`results/speed.json`). El benchmark se describe como "10 herramientas estándar con sus valores por defecto sobre una página de prueba de cuatro tareas", con un conjunto A de 300 sesiones por herramienta y un conjunto B regrabado con señales de procedencia. Sin embargo, en la información proporcionada no se incluyen los valores numéricos de esas tablas, por lo que no se pueden reproducir aquí.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en CPU dentro del navegador y no requiere GPU.
- GPU recomendadas: no aplica (no hay inferencia en GPU).
- Cabe en cualquier dispositivo con un navegador moderno: el paquete completo con modelo ocupa ~5,8 KB con gzip y la especificación del modelo 1.763 B con gzip.
- Despliegue: biblioteca TypeScript `motorprint` instalada desde GitHub (no publicada aún en npm; se compila con `npm run build:lib`), con integración React mediante `motorprint/react`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: el repositorio incluye `results/speed.json` con latencia, tamaños y memoria, pero los valores concretos no están en la información disponible. La inferencia se ejecuta cada 500 ms por defecto (`intervalMs`) sobre ventanas de 3 segundos.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de detección de bots en navegador con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El propio autor advierte que motorprint es "una señal para un motor de riesgo, no una barrera": nunca debe bloquearse a una persona basándose solo en su puntuación.
- Riesgo de falsos positivos en usuarios con dispositivos de entrada atípicos (lápices, escritorio remoto, dictado) o navegadores donde las señales de procedencia no están verificadas (Safari, Firefox); en esos casos se recomienda el modo `useSignals: false`.
- Las señales de procedencia (`teleportClick`, `pressure0`, `keylessInsert`) se calculan en el grabador y no por la red, por lo que su fiabilidad depende del entorno del cliente.
- El modelo está entrenado con 460 sesiones de Playwright en cinco estilos; bots con patrones de movimiento distintos o más sofisticados pueden evadirlo.
- Los datos de entrenamiento humanos provienen de conjuntos de investigación que no redistribuye el repositorio y cuyos autores no respaldan motorprint.
- La ventana de análisis es de 3 segundos y el umbral de decisión (0,704) está fijado por el entrenamiento; cambiarlo requiere recalibrar.
- La biblioteca no está publicada en npm, lo que complica su integración en producción.
- Licencia MIT: permite uso comercial, pero conviene citar el trabajo y revisar las licencias de los conjuntos de datos de origen (cinco CC BY 4.0; CMU con cita obligatoria).
- No hay exportación a ONNX, PyTorch ni safetensors, lo que limita su uso fuera del runtime TypeScript incluido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brainfish/motorprint
- Repositorio del modelo (referenciado en la model card): https://huggingface.co/brainfish/motorprint-bot-detection
- Demo en vivo: https://motorprint.brainfish.ai
- Space de demostración: https://huggingface.co/spaces/brainfish/motorprint-bot-detection-demo
- Código fuente: https://github.com/brainfish-ai/motorprint (commit `e5b3709`, rama `feat/real-human-data`, PR #1)
- Paper: `paper/motorprint.pdf` en el repositorio del modelo, *motorprint: A 6 KB On-Device Bot Detector for the Browser, Built with Weight-Space Programming and Input Provenance Signals* (Ajain Vivek, Brainfish AI, 2026)
- Referencia sobre weight-space programming: https://rikiyat.github.io/blog/weight-space-programming/
