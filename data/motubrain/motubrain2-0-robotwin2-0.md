# Motubrain/Motubrain2.0-robotwin2.0

## Resumen

Motubrain2.0-robotwin2.0 es un modelo de política robótica (visión-lenguaje-acción) desarrollado por Motubrain para el benchmark de manipulación bimanual RoboTwin 2.0. Se trata del estudiante DMD (Distribution Matching Distillation) en el paso 1.000, destilado a partir de un profesor de 10.000 pasos, y está diseñado para controlar un robot ALOHA AgileX de doble brazo en simulación mediante instrucciones en lenguaje natural y observaciones RGB multi-cámara. El modelo resuelve el problema de generar trayectorias de acción de alta frecuencia a partir de observaciones visuales y texto, con un enfoque de destilación que reduce el coste de muestreo a cuatro pasos de consistencia.

La arquitectura combina un transformer de difusión (DiT) para acciones y vídeo con un VAE de vídeo Wan2.2-TI2V-5B, un codificador de texto congelado t5gemma-9b-9b-prefixlm-it y un backbone de geometría multi-vista DA3-LARGE-1.1. El checkpoint liberado contiene 19.524.181.095 parámetros y ocupa 39 GB en el repositorio, lo que refleja un modelo de gran tamaño orientado a inferencia en GPU de gama alta.

Es relevante ahora porque demuestra que la destilación DMD puede superar al profesor en éxito medio (87,33% frente a 85,48%) en 50 tareas bimanuales, con evaluación en escenas limpias y aleatorizadas. La licencia CC BY-NC-SA 4.0 restringe el uso comercial, y el modelo está pensado exclusivamente para el entorno de simulación RoboTwin 2.0 con el contrato de E/S documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (DiT) para acciones y vídeo, con VAE de vídeo Wan2.2-TI2V-5B, codificador de texto t5gemma-9b-9b-prefixlm-it y backbone de geometría DA3-LARGE-1.1 |
| Parametros totales | 19.524.181.095 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16 según la model card) |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un estudiante DMD destilado de un profesor de 10.000 pasos, entrenado sobre demostraciones limpias del benchmark RoboTwin 2.0. La política nativa produce acciones DiT de 24 × 55 (con 20 de 55 canales activos) y latentes de vídeo predichos, además de una salida decodificada de 24 × 16 canales que corresponde a posición XYZ, cuaternión XYZW y valor de pinza por brazo. La inferencia utiliza CMSolver con 4 pasos de consistencia, CFG desactivado y caché DiT desactivada, con desplazamientos temporales de 6,0 para vídeo y 1,0 para acción, y denoising conjunto de vídeo y acción.

La arquitectura integra un VAE de vídeo Wan2.2-TI2V-5B (ligeramente adaptado durante el entrenamiento y cargado vía Diffusers en inferencia) para codificar fotogramas de cámara y decodificar latentes de vídeo, un codificador de texto congelado t5gemma-9b-9b-prefixlm-it para las instrucciones, y un backbone congelado DA3-LARGE-1.1 para extraer características de geometría multi-vista. La ventana de vídeo es de 13 fotogramas con tasa de downsample de 6 y dos acciones por fotograma de vídeo. El modelo usa el espacio canónico de 55 dimensiones con solo dos poses EEF y pinzas activas (20 dimensiones), con EEF relativo a cámara en rot6d internamente y pinzas absolutas. Se emplean estadísticas de cuantiles (0,01/0,99, épsilon 0,001, recorte [-5, 5]) del archivo `rw_n2_q1.json`. El orden de cámaras es `cam_high`, `cam_left_wrist`, `cam_right_wrist`.

## Capacidades

- Generación de acciones de control bimanual para un robot ALOHA AgileX en simulación RoboTwin 2.0, con salida decodificada de 24 × 16 (posición, cuaternión y pinza por brazo).
- Procesamiento de observaciones RGB multi-cámara (cabeza, muñeca izquierda y muñeca derecha) junto con estado del robot de 16 dimensiones y transformación cámara-cabeza a base de 4 × 4.
- Interpretación de instrucciones de tarea en texto plano mediante el codificador t5gemma-9b-9b-prefixlm-it.
- Predicción de latentes de vídeo además de acciones, lo que permite modelar la dinámica visual futura.
- Ejecución en modo de control de efector final (EEF) del simulador, con máscara booleana `decoded_valid` que indica la validez de cada acción decodificada.
- Muestreo rápido con 4 pasos de consistencia (DMD), sin CFG ni caché DiT.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo thinking.

## Casos de uso

- Evaluación de políticas bimanuales en RoboTwin 2.0: el modelo se usa como política de referencia para medir éxito en 50 tareas con 100 episodios por tarea en escenas limpias y aleatorizadas, aprovechando su contrato de E/S documentado y las estadísticas de normalización incluidas.
- Investigación en destilación DMD para robótica: sirve como estudiante de 4 pasos para comparar con el profesor de 10.000 pasos y estudiar la brecha de rendimiento entre muestreo lento y rápido en tareas de manipulación.
- Control de robot ALOHA AgileX en simulación: se integra en el bucle del simulador usando el modo de control de efector final, con observaciones de tres cámaras y estado de 16 dimensiones, para generar trayectorias de 24 pasos.
- Estudio de condicionamiento geométrico multi-vista: al usar el backbone DA3-LARGE-1.1, permite analizar cómo las características de geometría afectan a la precisión de las acciones en escenas con oclusión.
- Generación de datos sintéticos de trayectorias: las acciones decodificadas y los latentes de vídeo predichos pueden emplearse para aumentar datasets de manipulación en simulación antes de transferir a entornos reales.
- Benchmarking de infraestructura de inferencia: con 39 GB de pesos BF16, sirve para medir requisitos de VRAM, latencia y throughput en GPUs de 80 GB en configuraciones de una política por GPU.
- Análisis de robustez ante aleatorización: la evaluación separada en escenas limpias y aleatorizadas permite estudiar la sensibilidad del modelo a cambios de iluminación, texturas y posiciones iniciales.

## Benchmarks y rendimiento

| Política | Escenas limpias | Escenas aleatorizadas | Éxito medio |
|---|---:|---:|---:|
| Motubrain 2.0 teacher | 90,66% | 80,30% | 85,48% |
| Estudiante DMD de 4 pasos liberado | 91,50% | 83,16% | 87,33% |

La evaluación se realizó con 100 episodios por tarea en 50 tareas bimanuales, con semilla inicial 100000 por tarea y avance a la siguiente semilla cuando el experto rechaza la inicialización. Una ejecución anterior con 50 episodios por tarea alcanzó 92,16% (2304/2500) en escenas limpias y 83,08% (2077/2500) en aleatorizadas. No se han publicado resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos DiT en BF16 ocupan aproximadamente 39 GB, por lo que se necesita una GPU con al menos 40 GB de memoria; la model card no declara una VRAM mínima medida.
- GPU recomendadas: A100 80 GB, H100 80 GB o similares de 80 GB. Las GPUs de 24 GB y 32 GB no pueden alojar este despliegue.
- No cabe en GPUs de consumo como RTX 4090 (24 GB) ni en RTX A6000 (48 GB) según el tamaño de pesos indicado; el muestreo de 4 pasos no reduce la residencia del modelo.
- Opciones de despliegue: CLI de inferencia de Motubrain con `--model`, usando CMSolver con 4 pasos, CFG desactivado y caché DiT desactivada. No se documentan soportes de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El lanzador de evaluación independiente usa una política completa por GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Motubrain2.0-robotwin2.0 (estudiante DMD 4 pasos) | 19.524.181.095 | no disponible | 87,33% éxito medio en RoboTwin 2.0 | CC BY-NC-SA 4.0 | Hugging Face |
| Motubrain 2.0 teacher (10k pasos) | no disponible | no disponible | 85,48% éxito medio en RoboTwin 2.0 | no disponible | Referenciado en la model card, no liberado en este repo |
| Otros modelos de política robótica para RoboTwin 2.0 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- El modelo está diseñado exclusivamente para el simulador RoboTwin 2.0 con el embodiment ALOHA AgileX; no se documenta su transferencia a robots reales.
- Los resultados reportados son del checkpoint y no una reproducción de extremo a extremo del bundle de código independiente; la model card advierte sobre inspeccionar excepciones de reset y flags de finalización.
- El ruido de difusión no está fijado por defecto en la evaluación, lo que puede introducir variabilidad entre ejecuciones.
- Riesgo de alucinación en la generación de acciones no validado fuera de las 50 tareas del benchmark; no se documentan sesgos conocidos.
- Idiomas soportados no disponibles; el codificador de texto es t5gemma, pero no se especifica cobertura lingüística para las instrucciones.
- Componentes de terceros con licencias propias: Wan2.2-TI2V-5B (Apache 2.0), t5gemma-9b-9b-prefixlm-it (Google Gemma Terms of Use) y DA3-LARGE-1.1 (código Apache 2.0, pesos CC BY-NC 4.0), lo que puede imponer restricciones adicionales.
- El tamaño de 39 GB en BF16 impide el despliegue en GPUs de 24 GB y 32 GB, limitando su uso en entornos de investigación con hardware modesto.
- No se documentan capacidades de tool calling, agentes ni contexto largo, por lo que no debe asumirse su uso fuera del contrato de E/S descrito.

## Enlaces

- [Hugging Face: Motubrain/Motubrain2.0-robotwin2.0](https://huggingface.co/Motubrain/Motubrain2.0-robotwin2.0)
- [Guía de RoboTwin 2.0 en GitHub](https://github.com/shengshu-ai/Motubrain-2.0/blob/main/docs/benchmarks/robotwin.md)
- [Protocolo de evaluación completo](https://github.com/shengshu-ai/Motubrain-2.0/blob/main/docs/benchmarks/evaluation.md#robotwin-20)
- [Licencia CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode)
- [Wan2.2-TI2V-5B (Apache 2.0)](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers#license-agreement)
- [Términos de uso de Google Gemma](https://ai.google.dev/gemma/terms)
- [DA3-LARGE-1.1 (Depth-Anything-3)](https://github.com/ByteDance-Seed/Depth-Anything-3/blob/main/LICENSE)
