# dlwj/nanovoice-10m

## Resumen

NanoVoice v6 (identificador `dlwj/nanovoice-10m`) es un modelo de síntesis de voz (text-to-speech) bilingüe inglés-chino desarrollado por el usuario dlwj. Su propuesta principal es la eficiencia extrema: un único archivo ONNX cuantizado a Q4 de 18,48 MB que ejecuta inferencia completamente en el navegador mediante WebAssembly, sin servidor ni GPU. El modelo ofrece ocho voces y está pensado para aplicaciones web interactivas donde la latencia y el tamaño del binario son críticos.

La arquitectura combina un modelo de flow matching condicional (CFM) con Self-Reflow en dos pasos y un vocoder Vocos-24k congelado, seguido de una ISTFT FP32 de 1024 puntos ejecutada en tiempo de inferencia. El entrenamiento se realizó sobre el dataset propio `dlwj/nanovoice-enzh-dataset`, con datos en inglés y mandarín. El resultado es un modelo que alcanza 24,2 veces tiempo real con tres hilos en WASM y un tiempo hasta el primer audio inferior a 175 ms por cláusula.

Es relevante ahora porque demuestra que un TTS bilingüe de calidad aceptable puede desplegarse íntegramente en el cliente, eliminando costes de infraestructura y problemas de privacidad. No obstante, el modelo tiene cero descargas y cero likes en el momento de la consulta, y su repo incluye exportaciones históricas que elevan el tamaño total a 26,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching condicional (CFM) con Self-Reflow en 2 pasos + vocoder Vocos-24k congelado + ISTFT FP32 en runtime |
| Parametros totales | no disponible (el nombre "10m" sugiere aproximadamente 10 millones, no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 MatMulNBits (por defecto), INT8 weight-only |
| Idiomas soportados | inglés (en), chino mandarín (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (archivo único `nanovoice10m_q4.onnx` de 17,63 MiB; variante INT8 de 26,36 MiB) |

## Arquitectura y entrenamiento

El modelo se basa en un esquema de flow matching condicional (CFM) con una innovación denominada Self-Reflow guiado por forma de onda. El entrenamiento se divide en dos fases: la fase A entrena en espacio de velocidad acoplado (delta de frecuencia y tiempo), y la fase B destila sobre pares 1-a-1 `(x_0, T(x_0))` con pérdida STFT multi-resolución sobre un vocoder congelado, ponderada a 0,15. Esto permite que la inferencia con solo 2 pasos (`S=2`) iguale la calidad de 4 pasos con un 32 % más de velocidad.

El vocoder es el Vocos-24k preentrenado bajo licencia MIT, mantenido congelado para evitar artefactos metálicos de hop-comb. Se complementa con un grafo ISTFT FP32 de 1024 puntos de tamaño cero en disco, generado en tiempo de ejecución para garantizar una salida de audio exacta en WASM. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz bilingüe inglés y mandarín con ocho voces distintas.
- Ejecución completamente en el navegador mediante WebAssembly, sin dependencia de servidor.
- Cuantización Q4 MatMulNBits que permite un archivo único de 18,48 MB.
- Tiempo hasta el primer audio inferior a 175 ms por cláusula.
- Rendimiento de 24,2 veces tiempo real con 3 hilos y 8,9 veces con 1 hilo en WASM.
- Seguimiento de tono (F0) con error absoluto medio de 5,18 Hz en ambos idiomas.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio de entrada ni modo de pensamiento.

## Casos de uso

- Aplicaciones web de lectura en voz alta: el modelo puede integrarse en un navegador para leer artículos o contenido dinámico en inglés o chino sin enviar texto a un servidor, gracias a su ejecución WASM y su tamaño de 18,48 MB.
- Herramientas de aprendizaje de idiomas: con ocho voces y soporte bilingüe, puede generar pronunciaciones de ejemplo en inglés y mandarín dentro de una aplicación educativa, con latencia inferior a 175 ms por cláusula.
- Asistentes de accesibilidad en el cliente: personas con discapacidad visual pueden usar un lector de pantalla basado en navegador que sintetice texto localmente, sin depender de conexión ni de servicios externos.
- Prototipado rápido de interfaces de voz: desarrolladores pueden probar flujos de conversación con TTS real en demos web estáticas, ya que el modelo corre en WASM y no requiere backend.
- Aplicaciones de privacidad estricta: en entornos donde el texto del usuario no puede salir del dispositivo, el modelo permite generar voz localmente en el navegador sin exponer datos a terceros.
- Contenido educativo interactivo: flashcards o ejercicios de vocabulario pueden incorporar audio generado al vuelo en inglés y chino, como demuestra el modelo hermano `dlwj/lexinanovoice` orientado a flashcards.

## Benchmarks y rendimiento

| Metrica | NanoVoice v6 (Q4, S=2) | Notas |
|---|---:|---|
| Velocidad WASM (3 hilos / 1 hilo) | 24,2× RT / 8,9× RT | TTFA < 175 ms por cláusula |
| Cepstral Peak Prominence (CPP) | 1,0875 | 99,6 % del Vocos Oracle |
| Eco hop-comb (`ceps[256]` p90) | 0,2234 | Umbral limpio < 0,25 |
| Relación pico-valle armónico (PV) | 30,92 dB | Estructura de formantes definida |
| Error absoluto medio de tono (pitch MAE) | 5,18 Hz | Seguimiento de F0 en EN y ZH |

No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible, ya que no son aplicables a un modelo TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el escenario principal, ya que el modelo se ejecuta en CPU mediante WASM en el navegador; el archivo Q4 ocupa 17,63 MiB en disco y se carga en memoria del navegador.
- GPU recomendadas: no aplica para el despliegue WASM; para inferencia ONNX fuera del navegador no se especifican requisitos.
- Cabe en cualquier GPU de consumo e incluso en CPU de navegador; el modelo está diseñado para ejecutarse sin GPU.
- Opciones de despliegue: ONNX Runtime Web (WASM), con soporte de 1 o 3 hilos; también puede ejecutarse con ONNX Runtime en otros entornos, aunque la model card se centra en navegador.
- Latencia y throughput: 24,2× tiempo real con 3 hilos y 8,9× con 1 hilo en WASM; TTFA inferior a 175 ms por cláusula.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|---|
| NanoVoice v6 (`dlwj/nanovoice-10m`) | ~10M (no confirmado) | no disponible | en, zh | Apache 2.0 | ONNX WASM en navegador | 18,48 MB Q4, 8 voces, 24,2× RT |
| `dlwj/lexinanovoice` | no disponible | no disponible | en, zh (presumible) | no disponible | ONNX WASM | Modelo hermano de 15,9 MiB orientado a flashcards |
| Vocos-24k (vocoder base) | no disponible | no disponible | no aplica (vocoder) | MIT | ONNX / PyTorch | Componente congelado dentro de NanoVoice |

No se dispone de datos de benchmarks comparativos con otros modelos TTS de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés y chino mandarín; no hay soporte documentado para otros idiomas.
- El modelo tiene cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.
- No se documentan sesgos conocidos, pero al ser un TTS entrenado con un dataset propio no público en detalle, pueden existir sesgos de voz y prosodia no evaluados.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero la síntesis puede producir artefactos acústicos en entradas fuera de distribución.
- La licencia Apache 2.0 permite uso comercial, pero el vocoder Vocos-24k subyacente es MIT y debe respetarse su atribución.
- El repo incluye exportaciones históricas (`v2/`–`v5/`, `exp016/`–`exp030/`) que elevan el tamaño total a 26,9 GB; solo el archivo Q4 recomendado es ligero.
- No se especifican limitaciones de longitud de contexto ni de número máximo de caracteres por cláusula.
- La calidad se evalúa con métricas cepstrales y de prosodia, no con pruebas subjetivas MOS en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dlwj/nanovoice-10m
- Dataset de entrenamiento: https://huggingface.co/datasets/dlwj/nanovoice-enzh-dataset
- Demo en navegador (Space): https://huggingface.co/spaces/dlwj/pixel32-bilingual
- Modelo hermano orientado a flashcards: https://huggingface.co/dlwj/lexinanovoice
