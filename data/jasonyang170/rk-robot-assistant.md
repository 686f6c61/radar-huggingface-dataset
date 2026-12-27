# JasonYANG170/rk-robot-assistant

## Resumen

RK Robot Assistant es un asistente robótico multimodal offline orientado a las placas Rockchip RK3588 y RK3576, desarrollado por JasonYANG170. Toma como entrada una frase en mandarín y una imagen (por ejemplo, una escena capturada con cámara) y produce como salida una respuesta hablada en chino junto con un plan de acciones acotado a las partes robóticas configuradas (cabeza y/o brazo). Se distribuye como modelos cuantizados RKLLM con acentos en inferencia local sobre NPU.

El sistema se construye sobre Qwen/Qwen3-VL-4B-Instruct, del que se reutiliza el codificador visual congelado (exportado a RKNN en FP16) y al que se aplica un QLoRA sobre la parte lingüística con 156 muestras sintéticas imagen-texto durante 2 épocas, actualizando 3.276.800 parámetros LoRA. El resultado se fusiona y se cuantiza con RKLLM 2.0.0 en dos variantes por chip: W8A8 con 3 núcleos NPU para RK3588 y W4A16 con agrupación 128 y 2 núcleos NPU para RK3576.

Su relevancia radica en que enseña una receta reproducible de extremo a extremo para asistentes robóticos en el borde: vecino STT (Zipformer 14M INT8 en CPU), VLM cuantizado en NPU, TTS (Matcha chino con vocodificador Vocos), y una capa de validación de acciones que restringe las salidas a JSON con rutas válidas. Es un proyecto experimental: los pesos están exportados y verificados, pero la inferencia en NPU sobre placa física aún no se ha validado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3-VL-4B-Instruct (transformer multimodal visión-lenguaje) con LoRA en la parte lingüística; codificador visual congelado exportado a RKNN FP16 |
| Parámetros totales | 4B (modelo base Qwen3-VL-4B-Instruct) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | RKLLM 2.0.0: W8A8 (RK3588, 3 núcleos NPU) y W4A16 con grupo 128 (RK3576, 2 núcleos NPU); LoRA en NF4 para pruebas en máquina de desarrollo |
| Idiomas soportados | Chino (zh); reconocimiento y síntesis de voz en mandarín |
| Licencia | no disponible |
| Formato de pesos | Pesos RKLLM dentro de archivos ZIP (RK3588-Robot-4B.zip, 5,86 GB; RK3576-Robot-4B.zip, 3,99 GB); adaptador LoRA en safetensors (13,1 MB); codificador visual en RKNN |

## Arquitectura y entrenamiento

El modelo es un adaptador del Qwen3-VL-4B-Instruct. Para la parte de visión se utiliza el codificador visual del modelo base, congelado y exportado a RKNN en FP16, operando sobre una única imagen de 448 × 448 RGB. La parte de lenguaje se ajusta con QLoRA en NF4 usando el currículo descrito en la model card: 156 instrucciones sintéticas de imagen + texto, 2 épocas y 3.276.800 parámetros LoRA actualizados. El adaptador resultante se fusiona con la base y se cuantiza con RKLLM 2.0.0 en dos configuraciones específicas por chip (W8A8 para RK3588 y W4A16 con grupo 128 para RK3576).

El pipeline completo no es monolítico: el reconocimiento de voz en mandarín se realiza en CPU con un Zipformer de 14M en INT8 sobre PCM16 mono a 16 kHz; la comprensión instrucción+imagen y la selección de acción corren en el modelo cuantizado; la síntesis de voz usa Matcha en chino (voz femenina) con vocodificador Vocos en CPU. Además, hay una capa determinista que valida la salida JSON del modelo (campos `say`, `action`) contra la configuración de partes (`shared/modules.json`) y produce la lista de `targets`, descartando acciones no habilitadas o JSON inválidos con código de salida 2.

## Capacidades

- Comprensión multimodal de instrucciones en mandarín combinando una frase y una imagen (por ejemplo, localizar un objeto y determinar su orientación).
- Generación de respuesta hablada en chino y un plan de acciones estructurado en JSON con `say` y `action`.
- Selección de acciones limitada a las partes configuradas: cabeza (asentir, negar, girar a izquierda/derecha, centrar) y brazo (saludar, volver a reposo).
- Mapeo determinista de la acción del modelo a objetivos (`head.right`, `head.nod`, `arm.wave`, etc.) validados contra el fichero de módulos.
- Detección de "detener" con bypass del LLM: si se reconoce una frase corta de parada, genera una petición de parada para todas las partes configuradas.
- Reconocimiento de voz y síntesis de voz en mandarín integrados en el paquete de despliegue.
- Modo de inferencia persistente del modelo en memoria mediante la opción `--persistent` de `talk.py` (no permite interrumpir durante la inferencia o la reproducción).
- Nativo para placas Rockchip RK3588 y RK3576 (RKNPU), con librerías, dependencias Python offline y muestras incluidas en los ZIP.

## Casos de uso

- Demo de asistente robótico sobre RK3588/RK3576: integrar voz, cámara y una capa de acciones en una placa SBC para validar el pipeline completo con muestras incluidas (`trials.py`) antes de conectar hardware real.
- Consulta visual anclada a un escenario: "¿dónde está la pelota roja?", devolviendo una respuesta hablada en chino y, si la configuración con la parte correspondiente está habilitada, un objetivo como `head.right`.
- Control de cabeza o brazo en robots de bajo coste: el modelo decide entre asentir, girar la cabeza, saludar o volver a reposo según la instrucción, y la capa de validación impide comandos que no existen en la configuración de piezas.
- Kiosco o juguete educativo offline en chino: pipeline local sin dependencias de red ni nube (STT, VLM y TTS en placa), con la única descarga previa de los ficheros de Matcha (≈77,2 MB).
- Investigación en cuantización de VLMs para NPU Rockchip: reutilizar el paquete de entrenamiento (LoRA, scripts y registro) para reproducir la receta QLoRA + RKLLM 2.0.0 y comparar W8A8 frente a W4A16.
- Prototipado de asistentes con módulo de seguridad a bajo nivel: el patrón de "frase de parada que pasa por delante del LLM" sirve de base para integraciones reales de control robótico, combinándolo con los enclavamientos físicos que el propio autor aconseja.
- Banco de pruebas para desarrollo de skills: la interfaz JSON `say`/`action` permite sustituir el backend del modelo por reglas o cambiar de VLM manteniendo intacto el mapeo a partes y motores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card sí incluye evaluaciones de tarea específicas:

| Prueba | Resultado |
|---|---|
| 54 muestras sintéticas parafraseadas, base NF4 + LoRA | 52 con acción correcta; 37 con acción y respuesta coincidentes carácter a carácter; los 2 fallos fueron seleccionar una acción de cabeza inexistente y no detectar la orden de parada |
| 7 casos de voz sintética (6 pasan por el modelo y 1 por la regla de parada) | Todos superan comprobaciones de transcripción, objetivo de acción y señal no silenciosa |
| Carga de librerías en emulación ARM64 | Ambos paquetes cargan las librerías y rechazan una placa incompatible |
| Inferencia real en NPU sobre placa física | No verificada (tanto los pesos como los checksums están preparados, pero la ejecución en placa no se ha validado) |

## Requisitos de hardware

- Inferencia en placa objetivo: NPU integrada de Rockchip RK3588 (3 núcleos con el paquete W8A8) o RK3576 (2 núcleos con el paquete W4A16). Requiere driver RKNPU, Linux de 64 bits, CPython 3.10–3.12 con `venv`/`pip`, glibc ≥ 2.29, `libstdc++6` con `GLIBCXX_3.4.26`, `libgomp1` y `zlib1g`. En RK3588 se necesita un sistema de ficheros que soporte ficheros mayores de 4 GiB (ZIP64).
- Almacenamiento: los paquetes comprimidos son de 5,86 GB (RK3588) y 3,99 GB (RK3576); el repo completo ocupa 10 GB. El consumo de RAM en ejecución no está medido ("运行所需内存尚未实测").
- Voz: `arecord`/`aplay` (ALSA) para grabación y reproducción; FFmpeg con V4L2 para capturar la cámara; TTS adicional de ≈77,2 MB descargado aparte.
- En máquina de desarrollo: la base Qwen3-VL-4B-Instruct en NF4 más el adaptador LoRA es suficiente para pruebas, pero el autor no publica VRAM concreta.
- Despliegue: scripts propio del repo (`install.sh`, `run.py`, `talk.py`, `trials.py`) sobre RKLLM 2.0.0; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles como números medidos. El `trials.py` permite registrar tiempos por caso, lo que indica que la medición está prevista como paso siguiente.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa cuantitativa frente a otros asistentes robóticos sobre Rockchip. Como referencia cualitativa, el proyecto se apoya directamente en el modelo base:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RK Robot Assistant (este repo) | 4B (base Qwen3-VL-4B-Instruct) | no disponible | no disponible | HF: pesos RKLLM en ZIP por chip + LoRA en `adapter/` |
| Qwen3-VL-4B-Instruct (base) | 4B | no disponible | la del modelo base en Hugging Face | HF: Qwen/Qwen3-VL-4B-Instruct |
| Otros asistentes robóticos en RK3588/RK3576 | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Proyecto experimental: los dos paquetes exportados tienen checksums verificados, pero la inferencia en NPU sobre placa física no se ha validado. No usar como sistema de control en producción sin validación propia.
- No hay control motor real: la salida es solo un plan de acciones (`targets`), sin trayectorias articulares, políticas de agarre ni cualquier otra estrategia de manipulación.
- Volumen de entrenamiento muy pequeño: solo 156 muestras sintéticas y 2 épocas, con 2 fallos en 54 pruebas; generalización limitada a las expresiones de la configuración y a las partes habilitadas.
- Seguridad: el autor advierte de que el reconocimiento de voz puede fallar tanto por falso positivo como por falso negativo; un equipo real debe incorporar parada de emergencia, límites y protección contra colisiones independientes del software.
- Despliegue monolítico por chip: hay un paquete por placa y no se puede intercambiar en caliente; la model card indica rechazo al cargar en una placa de tipo incorrecto.
- No hay interrupción por voz ni barge-in; cada turno se ejecuta hasta terminar. La opción `--persistent` acelera el arranque pero no cambia esa restricción.
- Idioma: el sistema está diseñado solo para chino (mandarín), tanto en entrada como en salida; no hay soporte multilingüe.
- Licencia no declarada en la información disponible: antes de un uso comercial hay que consultar la licencia del repositorio y la del modelo base Qwen3-VL-4B-Instruct.
- El TTS requiere una descarga adicional de unos 77,2 MB desde un repo upstream de Hugging Face; sin ese paso solo funciona en modo texto o imagen con respuesta textual.
- El tamaño de memoria necesaria en placa no está medido; los 3,99–5,86 GB de los ZIP no reflejan la huella de ejecución.
- El uso de la etiqueta `inference: false` en la metadata del repo indica que la inferencia no es la vía estándar de transformers; hay que usar el flujo de los scripts incluidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JasonYANG170/rk-robot-assistant
- Modelo base Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct (revisión usada: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct/tree/ebb281ec70b05090aa6165b016eac8ec08e71b17)
- Paquete RK3588 (ZIP): https://huggingface.co/JasonYANG170/rk-robot-assistant/resolve/main/packages/RK3588-Robot-4B.zip?download=true (SHA-256: https://huggingface.co/JasonYANG170/rk-robot-assistant/resolve/main/packages/RK3588-Robot-4B.zip.sha256)
- Paquete RK3576 (ZIP): https://huggingface.co/JasonYANG170/rk-robot-assistant/resolve/main/packages/RK3576-Robot-4B.zip?download=true (SHA-256: https://huggingface.co/JasonYANG170/rk-robot-assistant/resolve/main/packages/RK3576-Robot-4B.zip.sha256)
- Paquete de entrenamiento (ZIP): https://huggingface.co/JasonYANG170/rk-robot-assistant/resolve/main/packages/Robot-4B-Training-LoRA.zip?download=true (SHA-256: https://huggingface.co/JasonYANG170/rk-robot-assistant/resolve/main/packages/Robot-4B-Training-LoRA.zip.sha256)
- Adaptador LoRA en safetensors: https://huggingface.co/JasonYANG170/rk-robot-assistant/tree/main/adapter
- Demo HTML con 7 casos de voz (descarga): https://huggingface.co/JasonYANG170/rk-robot-assistant/resolve/main/docs/demo.html?download=true
- Imagen de prueba usada en los casos 5 y 6: https://huggingface.co/JasonYANG170/rk-robot-assistant/blob/main/shared/demo/right.png
- Validación de acciones: https://huggingface.co/JasonYANG170/rk-robot-assistant/blob/main/shared/robot.py
- Configuración de módulos: https://huggingface.co/JasonYANG170/rk-robot-assistant/blob/main/shared/modules.json
- Guía de entrenamiento y exportación: https://huggingface.co/JasonYANG170/rk-robot-assistant/blob/main/training/README.md
- Documentación del adaptador: https://huggingface.co/JasonYANG170/rk-robot-assistant/blob/main/training/ADAPTER.md
- Evaluación por caso de acción: https://huggingface.co/JasonYANG170/rk-robot-assistant/blob/main/evaluation/review.json
- Registro de casos de voz: https://huggingface.co/JasonYANG170/rk-robot-assistant/blob/main/evaluation/result.json
- Métricas de entrenamiento: https://huggingface.co/JasonYANG170/rk-robot-assistant/blob/main/evaluation/metrics.json
- Modelo Matcha de TTS en chino (upstream): https://huggingface.co/csukuangfj/matcha-icefall-zh-baker/tree/abf1af1c3de4b00bedd20a3ef21467334bac55f6
