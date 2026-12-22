# mlboydaisuke/Swooplet-Omni-2B-LiteRT

## Resumen

Swooplet-Omni-2B-LiteRT es una conversión a LiteRT-LM del modelo Swooplet-Omni-2B de kareemgameel, publicada por mlboydaisuke. Se trata de un modelo any-to-any de 2.000 millones de parámetros orientado a computer-use y GUI grounding: recibe una orden escrita o hablada junto con una lista numerada de elementos de pantalla o una captura, y devuelve la acción a ejecutar (por ejemplo `key save`, `click 007` o `click 810 327`), además de texto corto para teclear.

El interés de esta versión concreta es el formato de despliegue: un único archivo `.litertlm` de 3,2 GB con pesos en 8 bits, contexto de 4.096 tokens, entrada de imagen fija a 1024 × 576 o audio WAV mono a 16 kHz, y salida exclusivamente de texto. Está pensado para ejecutarse en CPU, y el autor lo ha verificado en Linux x86-64 y en el SoC de un Samsung Galaxy S26, lo que lo sitúa en el nicho de agentes de interfaz que corren en local sin GPU.

La relevancia actual es doble: por un lado, demuestra que un modelo de grounding de interfaz de 2B puede caber en un archivo portátil para móvil y escritorio; por otro, la licencia LFM Open License v1.0 impone un límite comercial relevante (empresas con ingresos anuales de 10 millones de dólares o más no tienen licencia de uso comercial).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal any-to-any; conversión LiteRT-LM) |
| Parametros totales | 2B (según nombre del modelo; no se detalla desglose) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | 8 bits (int8) para los pesos del modelo de lenguaje |
| Idiomas soportados | Inglés (en) |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | `.litertlm` (LiteRT-LM, archivo único de 3,2 GB) |

Otros datos de la ficha: pipeline `any-to-any`, librería `litert-lm`, entrada de imagen a 1024 × 576 y audio WAV mono 16 kHz 16 bits, salida de texto. Repositorio de 3,2 GB, con scripts `swooplet_litert.py` (3,9 kB) y `run_litert.py` (4,1 kB).

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base Swooplet-Omni-2B en la información proporcionada: no se especifica si es un transformer denso, híbrido o si emplea mecanismos de atención lineal, ni se documentan el número de tokens de entrenamiento, la composición del dataset o si hubo fases de RLHF/DPO. Lo que sí se documenta es la interfaz multimodal: el modelo acepta una lista numerada de elementos de pantalla en texto, una captura de imagen redimensionada a 1024 × 576, o audio de 16 kHz, y produce una acción textual en un espacio de coordenadas normalizado de 0 a 999, que la aplicación convierte a píxeles de la captura original.

La conversión a LiteRT-LM sí está descrita con precisión. Se empaquetan pesos int8 del modelo de lenguaje, un proyector de imagen y un proyector de audio en un único `.litertlm`, con contexto de 4.096 tokens. La decodificación usada en las comprobaciones es greedy. El autor advierte de una restricción de la versión 0.18.1 de LiteRT-LM: el estado de conversación puede persistir entre llamadas sobre el mismo engine (issue #3165), por lo que los scripts cargan un engine nuevo por comando y cierran cada conversación antes que su engine mediante bloques `with`. No se convirtió la parte de síntesis de voz, de modo que el modelo no genera audio.

## Capacidades

- GUI grounding: dado un listado numerado de controles de pantalla, devuelve acciones como `click 007`, `set 005 on` o `key save`.
- Localización por coordenadas: con captura de imagen, devuelve pares de coordenadas en escala 0–999 (por ejemplo `click 810 327`), que la app traduce a píxeles.
- Entrada de voz: acepta un comando hablado en WAV mono 16 kHz 16 bits y lo combina con la lista de elementos para producir la acción.
- Generación de texto corto para tecleo: la orden `write` produce contenido breve línea a línea (por ejemplo una lista de la compra en tres líneas).
- Manejo de peticiones de control: el modelo puede responder con solicitudes como `look` o `next`, que la aplicación debe interpretar según la model card original.
- Multimodalidad any-to-any de entrada: texto, imagen y audio; salida únicamente de texto.
- No soporta salida de voz (TTS) en esta conversión.
- No se documenta soporte de tool calling genérico, agentes multi-paso autónomos ni capacidades multilingües más allá del inglés.

## Casos de uso

- Automatización de escritorio en local: un agente de escritorio en Linux x86-64 puede enviar la lista de controles de la ventana activa y la orden del usuario al modelo, recibir `click 007` y ejecutar el clic mediante una librería de automatización. Es adecuado porque el modelo cabe en 3,2 GB y corre en CPU sin GPU.
- Asistente de voz para móvil: en un dispositivo Android como el Galaxy S26, la app graba el comando en WAV mono 16 kHz, lo pasa junto con la lista de controles y obtiene la acción. El autor verificó esta ruta en la CPU del Galaxy S26 con resultados idénticos al original en cinco de seis prompts.
- Accesibilidad por voz: usuarios con dificultad motora pueden dictar órdenes que el modelo traduce en acciones concretas sobre controles numerados, con confirmación humana para acciones difíciles de deshacer.
- Relleno de formularios y tecleo asistido: la orden `write` genera texto breve (listas, cadenas cortas) que la app inserta en el campo activo, útil para dictado estructurado.
- Agentes de navegador con supervisión: integrado en un bucle donde la app captura la pantalla, redimensiona a 1024 × 576, consulta al modelo y ejecuta la acción, con intervención humana en páginas no confiables.
- Pruebas de interfaz y QA de aplicaciones: el modelo puede actuar como controlador sintético que, dada una lista de controles y una intención, selecciona el elemento correcto, permitiendo generar secuencias de interacción en pipelines de test.
- Prototipado de agentes computer-use en entornos sin GPU: al ser un único archivo LiteRT-LM con dependencias mínimas (`litert-lm==0.18.1`, `pillow`, `huggingface_hub`), sirve para validar flujos de grounding en portátiles y servidores CPU antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Lo que sí se publica es una tabla de comprobaciones funcionales frente al original en llama.cpp (b13368), con seis prompts generados por el `swooplet.py` original y decodificación greedy:

| Comando | Original (llama.cpp) | Linux x86-64 CPU | Galaxy S26 CPU |
|---|---|---|---|
| list "save the file" | `key save` | `key save` | `key save` |
| list "open Firefox" | `click 007` | `click 007` | `click 007` |
| list "turn on dark mode" | `set 005 on` | `set 005 on` | `set 005 on` |
| hear `command.wav` | `set 006 50` | `set 006 50` | `set 006 50` |
| screen `screen.png`, "click the seven button" (primera vista) | `click 810 332` | `click 810 327` | `click 806 327` |
| write "a grocery list of milk, eggs and bread" | milk, eggs, bread en tres líneas | milk, eggs, bread en tres líneas | milk, eggs, bread en tres líneas |

Las diferencias en la tarea de grounding por imagen son de 5 unidades en Linux y de 4 a 5 unidades en el móvil sobre una escala de 0 a 999. En una ejecución separada en un AMD Ryzen 7 5800X el resultado fue `('click', (872, 212))`; en un Intel Xeon E5-2620 v3, `('click', (875, 210))`. No se han publicado cifras de latencia ni de throughput.

## Requisitos de hardware

- VRAM estimada: no aplica en la configuración probada; el archivo pesa 3,2 GB y los scripts ejecutan todo en CPU, por lo que la memoria necesaria es del orden del tamaño del archivo más el estado de contexto (no se da cifra exacta de RAM).
- GPU recomendadas: no disponibles; el autor indica explícitamente que no se probaron GPU ni Mac.
- Cabe en hardware de consumo: sí, al menos en CPU de escritorio (Ryzen 7 5800X, Xeon E5-2620 v3) y en la CPU de un Samsung Galaxy S26.
- Opciones de despliegue: LiteRT-LM 0.18.1 con Python 3.12 en Linux x86-64 (`pip install "litert-lm==0.18.1" pillow huggingface_hub`), mediante los scripts `swooplet_litert.py` y `run_litert.py`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este archivo `.litertlm`.
- Latencia y throughput: no disponibles; el autor señala que la velocidad sigue en ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swooplet-Omni-2B-LiteRT (esta ficha) | 2B | 4.096 | Texto, imagen 1024×576, audio 16 kHz | LFM Open License v1.0 | LiteRT-LM, CPU |
| Swooplet-Omni-2B (original) | 2B | No disponible | Texto, imagen, audio | No disponible en esta ficha | llama.cpp (b13368), pesos 8 bits |

No se dispone de información sobre otros modelos comparables de grounding de interfaz en la documentación proporcionada, por lo que la comparativa se limita al original y a su conversión. La diferencia práctica entre ambos es el formato de despliegue: el original se ejecuta en llama.cpp y esta versión en LiteRT-LM con un archivo único; en las seis comprobaciones publicadas los resultados coinciden salvo desplazamientos de pocas unidades en las coordenadas de la tarea de imagen.

## Limitaciones y advertencias

- Un engine por conversación: LiteRT-LM 0.18.1 puede arrastrar estado entre conversaciones sobre el mismo engine (issue #3165); los scripts cargan un engine nuevo por comando y cierran la conversación antes que el engine. Cualquier integración debe replicar esta regla.
- Capturas de pantalla: solo se implementa la primera vista del original, no el acercamiento. La imagen se redimensiona siempre a 1024 × 576 y solo se probó una captura (la de ejemplo, 1080 × 640) tal cual y reescalada.
- Audio restringido: debe ser WAV mono 16 kHz 16 bits; `swooplet_litert.py hear` rechaza cualquier otro formato, mientras que `run_litert.py` no valida.
- Sin salida de voz: la parte de síntesis de voz no se convirtió; el modelo devuelve solo texto.
- Riesgo de error en acciones: el autor remite a las limitaciones del original y recomienda confirmación humana para acciones difíciles de deshacer y no dejar actuar sin supervisión en páginas no confiables.
- Solo probado en CPU: Linux x86-64 y Samsung Galaxy S26; GPU y Mac no se han probado.
- Licencia: LFM Open License v1.0 restringe el uso comercial a empresas con ingresos anuales inferiores a 10 millones de dólares; por encima de ese umbral no hay licencia comercial.
- Idioma: solo inglés; no se documenta soporte de otros idiomas.
- Contexto corto: 4.096 tokens limita el tamaño de la lista de controles y del historial que se puede pasar en cada consulta.
- Madurez: el repositorio tiene 6 descargas y 0 likes, y el propio autor indica que la velocidad sigue en ajuste; no hay benchmarks estándar publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/Swooplet-Omni-2B-LiteRT
- Modelo base: https://huggingface.co/kareemgameel/Swooplet-Omni-2B
- Sección de acciones y formato de prompt del original: https://huggingface.co/kareemgameel/Swooplet-Omni-2B#what-it-gets
- Limitaciones del original: https://huggingface.co/kareemgameel/Swooplet-Omni-2B#limits
- Licencia en el repositorio: https://huggingface.co/mlboydaisuke/Swooplet-Omni-2B-LiteRT/blob/main/LICENSE
- Archivo de pesos: https://huggingface.co/mlboydaisuke/Swooplet-Omni-2B-LiteRT/blob/main/Swooplet-Omni-2B_int8.litertlm
- Script `swooplet_litert.py`: https://huggingface.co/mlboydaisuke/Swooplet-Omni-2B-LiteRT/blob/main/swooplet_litert.py
- Script `run_litert.py`: https://huggingface.co/mlboydaisuke/Swooplet-Omni-2B-LiteRT/blob/main/run_litert.py
- Issue de LiteRT-LM sobre estado entre conversaciones: https://github.com/google-ai-edge/LiteRT-LM/issues/3165
