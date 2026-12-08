# cudabenchmarktest/Phosphor

## Resumen

Phosphor es un asistente local multimodal desarrollado por el usuario cudabenchmarktest, distribuido a través de Hugging Face con el identificador `cudabenchmarktest/Phosphor`. Se trata de un modelo de 8.953.803.264 parámetros (aproximadamente 9B) diseñado específicamente para funcionar como un asistente de voz con capacidad de razonamiento, entrada nativa de imágenes y llamada estructurada a herramientas. El modelo se distribuye como un paquete completo que incluye los pesos cuantizados del modelo, el proyector de audio y visión, los pesos de habla en streaming y una voz clonada por defecto.

La propuesta de valor de Phosphor es la integración de un pipeline audio-a-audio completo con capacidades de agente: el modelo puede descubrir herramientas, utilizar sus resultados en llamadas de seguimiento y emitir una respuesta hablada después de un turno de voz comprometido. El catálogo de herramientas cubre shell local, terminal, archivos de workspace, documentos, controles de escritorio, navegador visible, fuentes web, MCP, memoria, delegación, Bluetooth, Wi-Fi e inventario de hardware.

El modelo está optimizado para su despliegue en hardware embebido, concretamente en la plataforma NVIDIA Jetson AGX Orin, donde el harness de producción se ejecutó con una ventana de 32.768 tokens. La relevancia actual de Phosphor reside en su enfoque en asistentes locales con privacidad (excluye la IP pública en las consultas de localización) y en la validación extensiva de su catálogo de 53 herramientas mediante pruebas directas y suites de voz sintetizada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (multimodal con proyectores de audio y visión) |
| Parámetros totales | 8.953.803.264 (~9B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (según evaluación en Jetson AGX Orin) |
| Tipos de cuantización | cuantizado (GGUF incluido en el bundle; niveles específicos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | component-terms (licencia personalizada, ver LICENSE.md) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. Los tags del repositorio indican que se trata de un modelo multimodal con capacidades de visión, tool-use, conversacional y speech-to-speech, con pipeline audio-to-audio. El bundle incluye componentes separados: el modelo cuantizado de 9B, el proyector de audio, el proyector de visión, los pesos de habla en streaming y una voz clonada por defecto que se carga automáticamente.

El modelo incorpora un mecanismo de razonamiento hablado en streaming que utiliza el mismo modelo de habla y voz a tempo normal, 4,5 semitonos más bajo y 12 dB más silencioso, cancelándose cuando la respuesta ordinaria está lista. También implementa un sistema de validación de argumentos estructurados que devuelve errores y resultados de ejecución al modelo para llamadas de seguimiento. No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional con razonamiento de múltiples pasos.
- Entrada nativa de imágenes mediante proyector visual (captura de stills desde cámara conectada).
- Speech-to-speech con streaming de audio y voz clonada.
- Razonamiento hablado en streaming con parámetros de voz configurables (tono y ganancia).
- Llamada estructurada a herramientas con validación de argumentos y manejo de errores.
- Descubrimiento de herramientas y uso de resultados en llamadas de seguimiento.
- Catálogo de 53 herramientas: shell local, terminal, archivos de workspace, documentos, controles de escritorio, navegador visible, fuentes web, MCP, memoria, delegación, Bluetooth, Wi-Fi e inventario de hardware.
- Capacidad de localización aproximada vía navegador (ciudad/región y zona horaria, excluyendo IP pública).
- Aprendizaje de procedimientos de navegador tras dos resultados de herramientas verificados independientemente en turnos separados.
- Soporte de tool calling con receipts nativos por turno.

## Casos de uso

- Asistente de voz local para escritorio Linux: el modelo gestiona turnos de voz con streaming de audio y puede ejecutar comandos de shell o terminal, adecuado para entornos donde la privacidad es prioritaria y se requiere interacción manos libres.
- Automatización de navegador visible: Phosphor puede navegar a páginas, leer snapshots renderizados, hacer clic en enlaces y reportar títulos de destino, útil para tareas de verificación web y extracción de información en tiempo real.
- Control de dispositivos y periféricos: mediante herramientas de Bluetooth, Wi-Fi e inventario de hardware, puede descubrir dispositivos seriales, leer muestras ADC reales y gestionar ownership de periféricos, apropiado para entornos de laboratorio o integración con hardware embebido.
- Asistente con memoria y delegación: puede leer archivos de owner y delegar frases exactas a un modelo residente compartido, útil en arquitecturas multi-agente donde se requiere reparto de tareas.
- Interacción multimodal con cámara: solicita stills a una cámara conectada y procesa los píxeles mediante el proyector visual, adecuado para vigilancia local, inspección visual o asistencia en tiempo real.
- Gestión documental y de workspace: accede a archivos de workspace y documentos, compila regex tipadas y ejecuta comandos con receipts de fallo, apropiado para pipelines de procesamiento de documentos y automatización de tareas de oficina.
- Asistente en hardware embebido (Jetson AGX Orin): el harness de producción se ejecutó con 32.768 tokens de contexto y objetivos de latencia de 900 ms para respuestas normales y 1.200 ms para razonamiento, lo que lo hace viable para despliegues en robótica o edge computing.

## Benchmarks y rendimiento

Los datos disponibles corresponden a evaluaciones del harness en Jetson AGX Orin, no a benchmarks académicos estándar (MMLU, HumanEval, GSM8K). Se presentan los resultados de las pruebas de producción:

| Prueba directa de producción | Resultado observado |
|---|---|
| Chrome visible y escritorio | Navegó a página pública, leyó snapshot renderizado y capturó viewport; handlers de escritorio devolvieron receipts en vivo |
| Localización | JSON vía navegador devolvió ciudad/región aproximada y zona horaria, excluyendo IP pública |
| Herramientas, reintentos y archivos | Ejercitó catálogo, receipt de fallo de shell, compilación de regex tipada, archivos de workspace, documentos, terminal y MCP contra fixtures controlados |
| Memoria y delegación | Leyó archivo de owner; modelo residente compartido devolvió la frase de fixture delegada exacta |
| Sensor y cámara | Encontró dispositivo serial del lector de voltaje y baud rate, verificó manejo de busy, leyó muestras ADC reales y restauró ownership; endpoint de cámara capturó still en vivo |

| Fixture de voz en runtime desplegado | Resultado |
|---|---|
| Respuesta ordinaria sin llamada de settings | Pasó |
| Calculadora y respuesta hablada exacta | Pasó |
| Navegación Chrome visible y título renderizado | Pasó |
| Setting de razonamiento nativo off | Pasó |
| Petición de cámara y respuesta hablada | Pasó |
| Descubrimiento de dispositivo serial | No superó (llamadas exitosas incluyeron `peripheral_inventory`; turno excedió deadline) |
| Setting de razonamiento nativo on | Pasó |
| Fecha local usando ruta de reloj | Pasó |
| Clima actual usando localización y fuente web | Pasó |
| 0.4.9 ganancia de razonamiento y respuesta exacta de calculadora | Pasó |
| 0.4.9 inventario USB serial breve | No superó (llamadas exitosas incluyeron `peripheral_inventory`) |

Métricas de latencia medidas en el servicio en vivo (PCM queueing): objetivo de respuesta normal 900 ms, con un arranque medido de 1.120 ms antes de reproducción; razonamiento con objetivo de 1.200 ms y mediana de arranque de 1.440 ms; se registraron 3 refills de razonamiento. La versión 0.4.8 pasó una verificación directa acotada de las 53 entradas del catálogo y 8 de 9 casos de la suite de voz sintetizada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo de 9B cuantizado en GGUF y el bundle completo ocupan 12,7 GB en el repositorio.
- GPU recomendadas: el harness de producción se validó en NVIDIA Jetson AGX Orin; el instalador detecta la GPU y los dispositivos de audio automáticamente.
- Cabe en GPU consumer: no disponible (no se especifican modelos consumer concretos).
- Opciones de despliegue: harness propio `phosphor-harness` (vía `npx --yes phosphor-harness`), con soporte para descarga manual de pesos vía `hf download` y verificación con SHA256SUMS. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: objetivo de 900 ms para respuesta normal (arranque medido 1.120 ms) y 1.200 ms para razonamiento (mediana de arranque 1.440 ms) en Jetson AGX Orin.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. No disponible.

## Limitaciones y advertencias

- El modelo no superó dos de los nueve casos de la suite de voz: descubrimiento de dispositivo serial e inventario USB serial breve, ambos por exceder el deadline del turno.
- Dos casos de URL hablada fallaron tras malinterpretar el hostname en el puente acústico.
- En el caso de enlace faltante, el modelo reportó correctamente la ausencia del enlace solicitado pero también describió un enlace que la página no contenía (alucinación parcial).
- Licencia `component-terms` personalizada: es imprescindible revisar LICENSE.md antes de cualquier uso comercial, ya que las condiciones no son estándar.
- Idiomas soportados no disponibles: no se puede garantizar soporte multilingüe más allá de lo observado en las pruebas.
- Requiere sesión de escritorio Linux soportada; no se documenta soporte para Windows o macOS.
- El servicio de localización excluye la IP pública, pero el modelo accede a fuentes web y controles de escritorio, lo que implica riesgos de privacidad y seguridad que deben evaluarse en producción.
- El razonamiento hablado en streaming se reproduce a menor volumen y tono, lo que puede afectar a la accesibilidad.
- No se han publicado datos sobre sesgos conocidos ni sobre composición del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/cudabenchmarktest/Phosphor
- Licencia: https://huggingface.co/cudabenchmarktest/Phosphor/blob/main/LICENSE.md
- Phosphor Harness (repositorio): https://github.com/robit-man/phosphor-harness
- Harness source (evaluación 0.4.8): https://github.com/robit-man/phosphor-harness/tree/d345f688cc2b5f03d43bccdbacd82fdfc0f17fa3
- Harness source (workflow 0.4.10): https://github.com/robit-man/phosphor-harness/tree/69bbc198137aa042c222d4967b08e10a940048d8
- Resultados por herramienta y replay: tool-evaluation.json (referenciado en la model card)
