# litert-community/Mage-VL-Cowork

## Resumen

Mage-VL-Cowork es un agente de uso de ordenador (computer-use agent) de 4B de parámetros desarrollado por Microsoft, publicado en su forma original como `microsoft/Mage-VL-Cowork`. El repositorio `litert-community/Mage-VL-Cowork` es una conversión de ese modelo al formato LiteRT-LM (`.litertlm`) realizada por la comunidad mediante la herramienta `hf-to-litertlm`, orientada a inferencia on-device en GPUs de Apple y de dispositivos Android.

El modelo combina un codificador visual de 24 capas con un decodificador de texto Qwen3-4B, y está entrenado para resolver tareas de interacción con interfaces gráficas paso a paso: recibe una captura de pantalla y una instrucción, y devuelve su razonamiento, una línea `Action:` de una frase y una llamada a herramienta `computer_use` con coordenadas normalizadas de 0 a 999. Cada petición procesa una única captura redimensionada a 1920 × 1088 píxeles (2.040 tokens de imagen) dentro de una ventana total de 4.096 tokens.

Su relevancia actual radica en que demuestra que un agente GUI de 4B puede ejecutarse íntegramente en hardware de consumo y en teléfonos de gama alta, con tiempos de respuesta de decenas de segundos por paso, sin depender de servidores. La conversión a LiteRT-LM permite desplegarlo en Mac, iPhone y dispositivos Android con aceleración GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language: codificador visual de 24 capas + decodificador de texto Qwen3-4B (transformer denso) |
| Parametros totales | 4B (decodificador de texto); total del conjunto no disponible |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (incluye prompt de sistema, captura, instrucción, pasos previos y respuesta) |
| Tipos de cuantizacion | Decodificador con pesos int4 (blockwise, 128 por bloque), tabla de embeddings int8, codificador visual y adaptador en fp32 (variante principal) o fp16 (variante `vision-fp16`) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); dos ficheros: 3,80 GB (GPU/GPU) y 3,20 GB (GPU/CPU) |

## Arquitectura y entrenamiento

La arquitectura es un modelo visión-lenguaje compuesto por un codificador visual de 24 capas y un adaptador que proyecta las características visuales al espacio del decodificador de texto Qwen3-4B. La conversión a LiteRT-LM comprime el decodificador a int4 con cuantización por bloques de 128 pesos, mantiene una caché KV de 4.096 tokens y ejecuta las activaciones en fp16 sobre la GPU mediante un camino exacto de rotary position embedding. La tabla de embeddings se almacena en int8. El codificador visual y el adaptador conservan precisión fp32 en la variante principal (declarada para GPU) y fp16 en la variante orientada a la ruta fp16 de XNNPACK.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. El modelo está entrenado específicamente para el formato de salida de agente GUI: razonamiento entre etiquetas think, una línea `Action:` y una llamada a herramienta `<tool_call>` con coordenadas de 0 a 999. El preprocesado de imagen aplica orientación EXIF y redimensiona la captura a 1920 × 1088 con interpolación bicúbica, sin padding.

## Capacidades

- Comprensión de capturas de pantalla de interfaces gráficas y generación de la siguiente acción del agente.
- Razonamiento explícito paso a paso antes de actuar (etiquetas think).
- Generación de llamadas a herramienta en formato `computer_use` con acción, coordenadas normalizadas (0-999) y botón.
- Soporte de acciones de clic y, por extensión del esquema, otras acciones de interacción GUI.
- Gestión de contexto multi-paso: incorpora pasos anteriores como una línea cada uno dentro de la ventana de 4.096 tokens.
- Capacidad monolingüe en inglés.
- Inferencia on-device en GPU de Apple (Metal) y Android, con ruta alternativa de codificador visual en CPU.

## Casos de uso

- Automatización de tareas de escritorio en Mac: el modelo lee una captura de la pantalla y emite la siguiente acción de clic, lo que permite construir agentes que naveguen por menús y paneles de configuración sin intervención manual, con 10,3 s por paso en un M4 Max.
- Asistentes de accesibilidad en iPhone: al ejecutarse en Metal con 26,16 s por petición desde un iPhone 18 Pro en frío, puede guiar a usuarios con dificultades motoras a través de flujos de interfaz.
- Agentes GUI en Android de gama alta: la variante `vision-fp16` con decodificador en GPU y codificador en CPU funciona en Galaxy S26 (50,75 s por paso), habilitando automatización de tareas en aplicaciones nativas.
- Pruebas automatizadas de interfaces: el modelo puede generar secuencias de clics sobre capturas reales para validar flujos de UI en pipelines de QA, sustituyendo scripts frágiles basados en selectores.
- Soporte remoto asistido: dado que procesa la captura y devuelve la acción con su razonamiento, puede alimentar sistemas que expliquen al usuario qué hacer a continuación en una aplicación concreta.
- Investigación en agentes computer-use: su tamaño de 4B y su formato de salida estructurado lo hacen útil como banco de pruebas para estudiar planificación multi-paso y razonamiento visual en entornos controlados.
- Automatización de tareas repetitivas en aplicaciones de escritorio: con instrucciones en inglés y capturas sucesivas, puede encadenar pasos para completar formularios o cambiar ajustes del sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento proporcionados son tiempos de inferencia medidos por el autor de la conversión:

| Plataforma | Configuración | Tiempo por petición |
|---|---|---|
| Mac M4 Max | GPU (decodificador + visión) | 10,3 s (arranque a salida) |
| Mac M4 Max | CPU | 56-62 s |
| iPhone 18 Pro | GPU Metal, desde frío | 26,16 s (sin creación del motor) |
| iPhone 18 Pro | CPU | 85,36 s |
| Galaxy S26 | GPU decodificador + CPU visión (fp16) | 50,75 s desde frío |
| Galaxy S26 | Todo en CPU | 159,7-182,7 s (arranque en caliente) |
| Pixel 11 Pro | GPU (decodificador + visión) | 106,97 s de media tras 7 min de reposo |
| Pixel 11 Pro | Visión en CPU | 79,83 s desde frío; 151,99-184,28 s en caliente |

Las cuatro configuraciones principales superaron la misma prueba de 120 capturas de pantalla según la model card.

## Requisitos de hardware

- VRAM/almacenamiento: el fichero principal ocupa 3,80 GB y la variante fp16 3,20 GB; la memoria necesaria en ejecución no está especificada, pero debe acomodar pesos int4, embeddings int8, codificador visual fp32/fp16 y caché KV de 4.096 tokens.
- GPU recomendadas: Apple M4 Max (Metal), iPhone 18 Pro, Pixel 11 Pro y Galaxy S26 según las pruebas del autor; no se documentan resultados en A100, H100 ni RTX 4090.
- GPU de consumo: el modelo cabe en hardware móvil de gama alta y en Mac con Apple Silicon; no hay datos sobre GPUs de escritorio NVIDIA.
- Despliegue: exclusivamente mediante LiteRT-LM 0.19.0 (librería `litert-lm`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: entre 10,3 s (M4 Max GPU) y 106,97 s (Pixel 11 Pro GPU) por paso; el throughput no se especifica.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos alternativos comparables, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, el modelo original `microsoft/Mage-VL-Cowork` comparte arquitectura y licencia con esta conversión, diferenciándose únicamente en el formato de pesos (original frente a `.litertlm` cuantizado para LiteRT-LM).

## Limitaciones y advertencias

- Modelo monolingüe en inglés: las instrucciones y el razonamiento están entrenados solo en ese idioma.
- Ventana de contexto de 4.096 tokens que debe acomodar prompt de sistema, captura (2.040 tokens), instrucción, pasos previos y respuesta, lo que limita la longitud del historial de interacción.
- Procesa una única captura por petición redimensionada a 1920 × 1088; capturas de otras proporciones se deforman por el estiramiento sin padding.
- El modelo puede alucinar elementos de interfaz o coordenadas incorrectas; la model card no documenta tasas de error ni sesgos conocidos.
- Restricciones de plataforma: el codificador visual en GPU provoca el cierre del proceso en Galaxy S26, lo que obliga a usar la variante fp16 con visión en CPU en ese dispositivo.
- Los tiempos de inferencia en móviles empeoran notablemente en ejecuciones sucesivas o con arranque en caliente.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan garantías ni condiciones adicionales del modelo base más allá de la licencia indicada.
- No hay información sobre sesgos, robustez frente a capturas adversarias ni comportamiento en producción a gran escala.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Mage-VL-Cowork
- Modelo base: https://huggingface.co/microsoft/Mage-VL-Cowork
- Herramienta de conversión hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Script de ejemplo cowork_step.py: https://github.com/john-rocky/hf-to-litertlm/blob/main/magevlcowork_work/cowork_step.py
- LiteRT-LM (Google AI Edge): https://github.com/google-ai-edge/LiteRT-LM
