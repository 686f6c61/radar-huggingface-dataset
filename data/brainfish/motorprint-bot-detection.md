# brainfish/motorprint-bot-detection

## Resumen

motorprint es un detector de bots orientado al navegador que funciona íntegramente en el dispositivo (on-device), desarrollado por Brainfish AI (autor: Ajain Vivek). A diferencia de los enfoques basados en modelos de lenguaje o servicios en la nube, motorprint analiza la dinámica del comportamiento humano en el navegador —movimiento del puntero, clics, desplazamiento y ritmo de tecleo— y puntúa cada ventana de 3 segundos con una red neuronal int8 muy pequeña, devolviendo una puntuación de bot entre 0 y 1.

El modelo es una MLP de 1.793 parámetros (38 → 32 → 16 → 1, con ReLU y salida sigmoide) que ocupa unos 4,5 KB en JSON (aproximadamente 5,8 KB gzip junto con la librería). No requiere servidor, ni llamadas de red, ni un LLM: se ejecuta dentro de la pestaña del navegador mediante un runtime TypeScript de unas 50 líneas. Su relevancia actual radica en que ofrece una alternativa ligera y privada para la detección de automatización en el cliente, pensada como señal para un motor de riesgo y no como barrera de bloqueo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP 38 → 32 → 16 → 1, activación ReLU, salida sigmoide |
| Parametros totales | 1.793 (1.744 pesos + 49 sesgos); 349 pesos no nulos (80 % podados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo tabular por ventana; ventana de 3 s, `windowMs` = 3000) |
| Tipos de cuantizacion | int8 simétrico, una escala float por fila de salida; pesos en base64 dentro de un JSON |
| Idiomas soportados | No disponible (no procesa texto natural; entrada numérica de eventos) |
| Licencia | MIT |
| Formato de pesos | JSON `ModelSpec` (no hay exportación ONNX, PyTorch ni safetensors) |

## Arquitectura y entrenamiento

El modelo es una red neuronal multicapa (MLP) de tres capas ocultas con 38 características de entrada por ventana de 3 segundos de eventos del navegador (dos características, `click_offset` y `wheel_dy_cv`, están desactivadas). La decisión final se toma aplicando una media móvil exponencial (EMA, α = 0,35) sobre los log-odds de cada ventana; se marca `isBot` si la puntuación suavizada es ≥ 0,704 o si se dispara alguna señal de procedencia. Parte de las unidades (G en la ronda 1; B, W y R en la ronda 2) se escribieron directamente en el espacio de pesos siguiendo el enfoque de *Weight-Space Programming* (Takehi, Teoh, Zhang y Khattab, MIT CSAIL, noviembre de 2026). Las señales de procedencia (`teleportClick`, `pressure0`, `keylessInsert`) se calculan en el grabador, no en la red.

El entrenamiento combina datos humanos reales y sesiones de bots. Los humanos provienen de seis conjuntos de datos de investigación con licencia abierta: 421 usuarios y 5.657 sesiones (AdSERP, Freihaut & Göritz MouseTask, DUX, Bogazici mouse dynamics, KeyRecs y el benchmark de tecleo de CMU; cinco con CC BY 4.0 y CMU con uso libre citando la fuente). La partición se hizo por usuario en 70/15/15 (268 / 74 / 79 usuarios). Los bots de entrenamiento son 460 sesiones de Playwright en cinco estilos (teleport, linear, eased, bezier y eventos DOM). Los datos brutos no se redistribuyen en el repositorio.

## Capacidades

- Clasificación tabular de comportamiento para detección de bots en el navegador.
- Extracción de características de dinámica del puntero, clics, desplazamiento y tecleo (velocidad, jerk, curvatura, ritmo temporal).
- Puntuación por ventana de 3 segundos con suavizado EMA y umbral configurable (0,704 por defecto).
- Señales de procedencia adicionales: `teleportClick`, `pressure0` y `keylessInsert`.
- Ejecución on-device sin red, sin servidor y sin LLM; inferencia en el propio navegador.
- Integración mediante librería TypeScript (`createBotDetector`, `createModel`, `extractFeatures`, `scoreEvents`) y hook de React `useBotScore`.
- Modo solo movimiento (`useSignals: false`) para audiencias con Safari, Firefox, lápices, escritorio remoto o dictado.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades multilingües.

## Casos de uso

- Protección de formularios de registro y login: el detector puntúa la interacción del usuario en ventanas de 3 segundos y marca sesiones sospechosas si la puntuación suavizada supera 0,704, sin enviar datos a un servidor.
- Mitigación de scraping y automatización en el cliente: al ejecutarse en la pestaña, identifica sesiones de Playwright en estilos teleport, linear, eased, bezier o DOM y permite alimentar un motor de riesgo con la puntuación.
- Detección de fraude en comercio electrónico: analiza la dinámica de clics y desplazamiento durante el proceso de compra para señalar sesiones automatizadas antes de completar la transacción.
- Validación de encuestas y estudios de investigación: distingue respuestas humanas de bots en paneles online, apoyándose en los datos de dinámica de ratón y tecleo con los que se entrenó.
- Telemetría de seguridad sin fuga de datos: al no requerir red ni servidor, es adecuado para entornos con requisitos de privacidad estrictos donde no se pueden enviar eventos a la nube.
- Señal complementaria en sistemas antifraude existentes: se integra como una puntuación más (0 a 1) en un motor de riesgo, con la recomendación explícita de no bloquear a una persona solo con esta señal.
- Análisis offline de sesiones grabadas: `scoreEvents(events)` permite evaluar sesiones ya registradas para auditoría o ajuste de umbrales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye ficheros de resultados (`results/round3-RESULTS.md`, `results/round3-combined.{md,json}`, `results/bench-eval-pre-wsp2-baseline.json`, `results/speed.json` y `results/replay-fingerprint.json`), pero los valores concretos no aparecen en la información proporcionada. El benchmark descrito evalúa 10 herramientas estándar con sus ajustes por defecto sobre una página de cuatro tareas, con 300 sesiones por herramienta en el conjunto A y un conjunto B regrabado con señales de procedencia.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en CPU dentro del navegador (no requiere GPU).
- GPU recomendadas: no aplica.
- Cabe en cualquier dispositivo con navegador: el modelo pesa 4.488 B (1.763 B gzip) y la librería completa unos 5,8 KB gzip.
- Opciones de despliegue: librería TypeScript `motorprint` (instalación desde GitHub con `npm run build:lib`; no publicada aún en npm), runtime `createModel` de ~50 líneas, hook de React `useBotScore`.
- Latencia y throughput: no disponibles en la información proporcionada (el campo `inferenceMs` está expuesto en `BotScore`, pero no se indican valores).

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría (detección de bots on-device basada en dinámica de entrada) en la información disponible.

## Limitaciones y advertencias

- Es una señal para un motor de riesgo, no una barrera: nunca debe bloquearse a una persona basándose solo en esta puntuación.
- Las señales de procedencia (`teleportClick`, `pressure0`, `keylessInsert`) no están verificadas en Safari, Firefox, lápices, escritorio remoto o dictado; se recomienda `useSignals: false` en esos casos.
- Riesgo de falsos positivos en usuarios con patrones de interacción atípicos (accesibilidad, automatización legítima, dispositivos de entrada especiales).
- El modelo está entrenado con seis conjuntos de datos de investigación y 460 sesiones de Playwright en cinco estilos; su generalización a bots más sofisticados no está documentada.
- La ventana de análisis es de 3 segundos y requiere un mínimo de 4 eventos (`minEvents`); sesiones muy cortas pueden no puntuarse de forma fiable.
- No hay exportación a ONNX, PyTorch ni safetensors; el uso está ligado al runtime TypeScript propietario del repositorio.
- La librería no está publicada en npm; hay que instalarla desde GitHub y compilarla.
- Los datos brutos de entrenamiento no se redistribuyen y los autores de los conjuntos de datos no avalan motorprint.
- Licencia MIT: permite uso comercial, pero debe conservarse el aviso de copyright.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brainfish/motorprint-bot-detection
- Demo en Hugging Face Space: https://huggingface.co/spaces/brainfish/motorprint-bot-detection-demo
- Demo en vivo: https://motorprint.brainfish.ai
- Código en GitHub: https://github.com/brainfish-ai/motorprint (commit `e5b3709`, rama `feat/real-human-data`, PR #1)
- Paper: `paper/motorprint.pdf` — *motorprint: A 6 KB On-Device Bot Detector for the Browser, Built with Weight-Space Programming and Input Provenance Signals* (Ajain Vivek, Brainfish AI, 2026)
- Referencia de Weight-Space Programming: https://rikiyat.github.io/blog/weight-space-programming/
