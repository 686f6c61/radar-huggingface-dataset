# mlboydaisuke/Sico-GUI-9B-LiteRT

## Resumen

Sico-GUI-9B LiteRT es una conversión cuantizada a LiteRT-LM del modelo Sico-GUI-9B de Microsoft, un agente visual especializado en interfaces gráficas de Android. El modelo recibe una tarea en lenguaje natural y una captura de pantalla, y responde con una única acción ejecutable (clic en unas coordenadas, escritura de texto, desplazamiento, navegación atrás, etc.) en formato JSON con etiquetas tool_call. Está pensado para ejecutarse en dispositivos móviles mediante el runtime LiteRT de Google AI Edge.

La conversión ha sido realizada por el usuario mlboydaisuke con la herramienta hf-to-litertlm a partir de la revisión `8c59be47` del modelo original, con pesos en 8 bits y un contexto máximo de 4.096 tokens. El modelo base Sico-GUI-9B deriva de Qwen/Qwen3.5-9B (9.000 millones de parámetros) y se distribuye bajo licencia MIT, heredando también las condiciones de Apache-2.0 del modelo Qwen subyacente.

Su relevancia radica en que demuestra la viabilidad de ejecutar agentes GUI multimodales en hardware sin GPU dedicada: en las pruebas publicadas por el autor, el archivo de 10,1 GB acierta 32 de 40 objetivos en ScreenSpot-v2 sobre CPU x86-64, y 34 de 40 con el modo de razonamiento activado, igualando prácticamente al modelo original en float32 con la misma resolución de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language) derivado de Qwen/Qwen3.5-9B, con encoder de imagen y decodificador de texto; posiciones rotatorias de tres ejes para tokens de imagen |
| Parametros totales | 9B (modelo base Sico-GUI-9B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (entrada y salida combinadas) |
| Tipos de cuantizacion | Pesos int8 (8 bits); en CPU, LiteRT-LM cuantiza además las activaciones a 8 bits en tiempo de ejecución |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT (modelo original); uso sujeto también a Apache-2.0 por Qwen/Qwen3.5-9B |
| Formato de pesos | LiteRT-LM (`.litertlm`, archivo único de 10,1 GB) |

## Arquitectura y entrenamiento

El modelo es una conversión del Sico-GUI-9B original, que a su vez es un fine-tuning de Qwen/Qwen3.5-9B. La arquitectura conserva el diseño multimodal del original: un encoder de imagen que procesa la captura de pantalla (redimensionada de forma fija a 640 × 1408 píxeles) y un decodificador de lenguaje que genera la respuesta con la acción. Los tokens de imagen reciben posiciones rotatorias de tres ejes, igual que en el modelo original.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens utilizados ni si hubo fases de RLHF o DPO en el modelo base. La conversión a LiteRT-LM se realizó con la herramienta hf-to-litertlm (commit `ae1cf2e`) sobre la revisión `8c59be47` del modelo original, con cuantización de pesos a 8 bits. El autor indica que la velocidad de inferencia sigue en proceso de optimización.

## Capacidades

- Agente GUI para Android: dado un objetivo y una captura de pantalla, devuelve una acción concreta (clic, escritura de texto, desplazamiento, navegación atrás, arrastre) en JSON con etiquetas tool_call.
- Comprensión de imagen: procesa capturas de pantalla de móvil y responde preguntas sobre su contenido.
- Modo de razonamiento opcional (`--think`): el modelo razona antes de emitir la acción, igual que el arnés original de Sico.
- Historial de pasos: admite resúmenes de pasos anteriores mediante `--history` para encadenar decisiones.
- Coordenadas duales: devuelve la posición en la escala 0–1000 del modelo original y en píxeles de la captura del usuario (`coordinate_px`).
- Soporte de tool calling mediante etiquetas tool_call en la salida.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Automatización de pruebas de interfaz en Android: el modelo puede interpretar capturas de pantalla de una app bajo prueba y sugerir la siguiente acción (clic, scroll, escritura) para validar flujos de usuario en un emulador, sin necesidad de scripts frágiles basados en selectores.
- Asistentes de accesibilidad en dispositivo: integrado en una app Android, permite a usuarios con dificultades motoras ejecutar tareas guiadas ("activar Wi-Fi", "cambiar el formato de grabación") traduciendo instrucciones en lenguaje natural a acciones táctiles concretas.
- Agentes móviles de un solo paso en pipelines de automatización: el script `sico_litert.py` expone una interfaz de línea de comandos que recibe captura y tarea y devuelve la acción en JSON, lo que permite integrarlo en orquestadores que ejecuten la acción en un dispositivo real o emulado.
- Investigación en agentes GUI: el modelo sirve como referencia cuantizada para reproducir experimentos de ScreenSpot-v2 en CPU sin GPU, con resultados casi idénticos al modelo original en float32 (32/40 frente a 35/40).
- Prototipado de asistentes de navegación en aplicaciones: permite construir demos que respondan a instrucciones como "abre los ajustes de sonido" generando las coordenadas de clic sobre la captura actual.
- Evaluación comparativa de runtimes: útil para medir el impacto de la cuantización int8 y del runtime LiteRT frente a PyTorch float32 en tareas de grounding visual, con el conjunto ScreenSpot-v2 como referencia.
- Automatización de tareas repetitivas en dispositivos de prueba: con `--history` y `--think`, el modelo puede encadenar pasos supervisados por un arnés externo que ejecute cada acción y capture la nueva pantalla.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 40 capturas de Android de ScreenSpot-v2 (20 objetivos de texto y 20 de icono), con greedy decoding y capturas guardadas previamente como JPEG calidad 85:

| Configuración | Aciertos (dentro de la caja objetivo) |
|---|---|
| Este archivo (int8, CPU) | 32 de 40 |
| Este archivo con `--think` (CPU) | 34 de 40 |
| Original float32 (PyTorch) con thinking, captura redimensionada a 640 × 1408 | 34 de 40 |
| Original float32 con thinking, captura a tamaño original | 35 de 40 |

En GPU de Apple M4 Max, con las herramientas de verificación del conversor sobre LiteRT-LM 0.20.1, el archivo acertó 8 de 8 preguntas cortas de texto. En 9 preguntas sobre tres fotos corrientes, todas las respuestas comenzaron con el mismo token que el original y coincidieron una mediana de 36 tokens; 2 de las 9 fueron idénticas durante los primeros 48 tokens.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo pesa 10,1 GB; en CPU se necesita al menos esa cantidad de memoria disponible más el overhead del runtime LiteRT-LM.
- GPU recomendadas: no se especifican GPU dedicadas; el autor verificó el modelo en CPU x86-64 con Linux y en la GPU de un Apple M4 Max.
- Cabe en GPU de consumo: no hay datos publicados sobre RTX 4090 u otras GPU de consumo; el tamaño de 10,1 GB en int8 cabría teóricamente en GPUs con 12 GB o más de VRAM, pero no está verificado.
- Opciones de despliegue: LiteRT-LM 0.20.1 (runtime oficial de Google AI Edge), con el script `sico_litert.py` incluido en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que la velocidad sigue en proceso de optimización.
- Nota: en CPU, LiteRT-LM cuantiza las activaciones a 8 bits en tiempo de ejecución además de usar pesos int8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-9B LiteRT (este) | 9B | 4.096 tokens | LiteRT-LM int8 | MIT + Apache-2.0 (Qwen) | Hugging Face, 7 descargas |
| Sico-GUI-9B (original, Microsoft) | 9B | No disponible en la información | PyTorch float32 | MIT + Apache-2.0 (Qwen) | Hugging Face |
| Qwen/Qwen3.5-9B | 9B | No disponible en la información | Safetensors | Apache-2.0 | Hugging Face |

El modelo original en float32 obtiene 35 de 40 aciertos en ScreenSpot-v2 frente a 32 de 40 de esta conversión int8 (34 de 40 con thinking en ambos casos con la misma resolución de entrada). Qwen3.5-9B es el modelo base generalista, sin fine-tuning para agentes GUI. No se dispone de datos de otros agentes GUI comparables en la información proporcionada.

## Limitaciones y advertencias

- La captura de pantalla se redimensiona de forma fija a 640 × 1408 píxeles; capturas con otra proporción se deforman, lo que puede degradar la precisión del grounding.
- El contexto está limitado a 4.096 tokens combinando entrada y salida; una captura y una tarea sin pasos previos consumen unos 2.070 tokens de entrada, de los cuales 880 corresponden a la imagen.
- Solo se han verificado pasos individuales, no tareas completas ejecutadas en un teléfono Android real.
- Cada paso requiere una conversación nueva: `sico_litert.py` carga un motor nuevo por paso. En versiones de LiteRT-LM anteriores a 0.20.0 existía un problema de estado residual entre conversaciones (issue #3165), corregido en 0.20.0.
- En GPU de Apple M4 Max las respuestas no se verificaron más allá de los primeros 48 tokens.
- El modelo solo soporta inglés; no hay capacidades multilingües documentadas.
- Riesgo de alucinación de coordenadas o acciones: el grounding depende de la calidad de la captura y del prompt; el autor recomienda ejecutarlo en dispositivos de prueba o emuladores sin cuentas reales y supervisar su comportamiento.
- El script no ejecuta las acciones en el dispositivo: solo imprime la acción, que debe ser aplicada por la app del usuario.
- Restricciones de licencia: MIT para el modelo y los prompts, pero el uso está sujeto también a Apache-2.0 por Qwen/Qwen3.5-9B; conviene revisar ambas licencias antes de uso comercial.
- El repositorio tiene muy pocas descargas (7) y ningún "like", lo que indica que es una conversión reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Sico-GUI-9B-LiteRT
- Modelo base Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio Sico: https://github.com/microsoft/Sico
- Herramienta de conversión hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Issue de LiteRT-LM #3165: https://github.com/google-ai-edge/LiteRT-LM/issues/3165
- Dataset ScreenSpot-v2: https://huggingface.co/datasets/OS-Copilot/ScreenSpot-v2
