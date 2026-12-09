# ACERobotics/Kairos3.2-WAM-14B-Base

## Resumen

Kairos3.2-WAM-14B-Base es un modelo fundacional de tipo world-action model (WAM) desarrollado por ACERobotics, orientado a robótica encarnada (embodied AI). A diferencia de un VLA convencional, el modelo combina un generador de vídeo latente con un generador de acciones físicas que se desruidan conjuntamente, de modo que aprende simultáneamente la dinámica visual del entorno y la política de control del robot. El repositorio contiene únicamente los pesos base preentrenados, pensados como punto de partida para post-entrenamiento en un robot concreto.

El eje de diseño es la *steerability*: un agente de alto nivel puede emitir instrucciones a cualquier granularidad (movimiento atómico, subtarea o meta de largo horizonte) y el modelo las ejecuta sobre distintas morfologías, desde manipuladores de un brazo hasta manos diestras y humanoides de cuerpo completo. Para ello comparte un espacio unificado de acción de 256 dimensiones (OmniUAS) entre manos humanas, brazos, manos diestras y humanoides.

La relevancia actual radica en su escala de preentrenamiento (200 000 horas de vídeo egocéntrico y 2 290 millones de instrucciones multigranularidad) y en su licencia Apache 2.0, que permite uso comercial. La arquitectura Latent2Real reparte el cómputo entre un Video DiT de 4 050 millones de parámetros y un Action DiT de 1 240 millones; el total real de pesos en safetensors asciende a 5 293 294 880 parámetros, ya que el text encoder (Qwen3.5-9B) y el VAE de vídeo (Wan2.2) se descargan por separado y permanecen congelados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Latent2Real: Video DiT (4,05B) + Action DiT (1,24B) con co-denoising latente-acción; text encoder Qwen3.5-9B y VAE Wan2.2 congelados |
| Parametros totales | 5 293 294 880 (pesos safetensors del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32, 1 917 tensores, EMA de preentrenamiento) |

## Arquitectura y entrenamiento

Latent2Real es una arquitectura de dos difusiones acopladas: un Video DiT de 4 050 millones de parámetros predice el siguiente fotograma en el espacio latente del VAE Wan2.2, mientras un Action DiT de 1 240 millones de parámetros genera la acción física. Ambos se desruidan de forma conjunta, de manera que la representación visual y la acción se condicionan mutuamente durante el entrenamiento. El modelo opera con predicción de vídeo a un paso y con una máscara de entrada sobre el espacio unificado de acción (UAS input mask); el fichero de pesos registra los switches de entrenamiento y las configuraciones del repositorio de código los aplican automáticamente en inferencia.

El preentrenamiento se realizó sobre 200 000 horas de vídeo egocéntrico y 2 290 millones de instrucciones de granularidad múltiple. El espacio OmniUAS de 256 dimensiones unifica las acciones de manos humanas, brazos, manos diestras y humanoides, lo que permite transferir entre morfologías. El text encoder Qwen3.5-9B y el VAE Wan2.2 no forman parte del entrenamiento (están congelados) y se descargan de sus autores originales. No se especifican en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de acciones motoras para manipuladores de un brazo, doble brazo, efector final, manos diestras y humanoides de cuerpo completo.
- World modeling: predicción de vídeo latente del entorno como señal auxiliar de la política.
- Ejecución de instrucciones a granularidad variable: movimiento atómico, subtarea o meta de largo horizonte.
- Interfaz de agente estándar (`kairos.agent`) para pilotar el robot desde un agente de alto nivel.
- Post-entrenamiento sobre datasets en formato LeRobot v2.x.
- Despliegue mediante `kairos.inference.policy.KairosPolicy`.
- Capacidades multilingües: no disponible.
- Tool calling, function calling o thinking mode: no disponible.

## Casos de uso

- Manipulación de un solo brazo en entornos de laboratorio: se post-entrena el modelo base con un dataset LeRobot v2.x propio y se despliega con `KairosPolicy` para tareas de pick-and-place, ajustando la política al efector final concreto.
- Control de doble brazo en tareas de ensamblaje: el espacio OmniUAS de 256 dimensiones permite mapear las acciones de ambos brazos sin redefinir la interfaz de acción, lo que simplifica el post-entrenamiento sobre demostraciones bimanuales.
- Operación de manos diestras: el modelo comparte representación de acción entre manos humanas y manos robóticas diestras, lo que facilita el aprendizaje a partir de vídeo egocéntrico humano.
- Control de cuerpo completo de humanoides: la misma política base cubre locomoción y manipulación al estar el espacio de acción unificado para humanoides.
- Agente de alto nivel para planificación de tareas largas: mediante `kairos.agent`, un agente externo emite metas de largo horizonte y el modelo las descompone y ejecuta, útil en entornos de almacén o domésticos.
- Investigación en world models para robótica: el par Video DiT / Action DiT permite estudiar la coherencia entre dinámica visual predicha y acción generada, y evaluar transferencia entre morfologías.
- Evaluación estandarizada en LIBERO: el repositorio de código incluye ejemplos de LIBERO, lo que permite comparar el post-entrenamiento con una referencia pública.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Pesos en FP32 de 21,2 GB en el repositorio; el modelo base completo requiere además el text encoder Qwen3.5-9B y el VAE Wan2.2, que se descargan aparte y elevan el consumo de memoria.
- VRAM estimada para inferencia: no disponible de forma oficial; en FP32 los pesos del repo ya superan los 21 GB, por lo que no cabe en GPUs de consumo de 24 GB sin cuantización.
- GPU recomendadas: no disponible. Por tamaño, se requiere al menos una GPU de 40-80 GB (A100, H100) para cargar los pesos base en FP32 junto con los componentes congelados.
- Cabe en GPU de consumo: no disponible; con los pesos publicados en FP32 no es viable en RTX 4090 (24 GB) sin conversión a precisión reducida.
- Opciones de despliegue: `kairos.inference.policy.KairosPolicy` y `kairos.agent` del repositorio de código; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kairos3.2-WAM-14B-Base | 5,29B en repo (Video DiT 4,05B + Action DiT 1,24B) | no disponible | World-action model con co-denoising latente-acción | Apache 2.0 | Hugging Face |
| Alternativas VLA de código abierto | no disponible | no disponible | Vision-language-action | no disponible | no disponible |
| Alternativas world model para robótica | no disponible | no disponible | Predicción de vídeo / dinámica | no disponible | no disponible |

No se dispone en la información proporcionada de datos de parámetros, contexto, rendimiento ni licencia de modelos comparables de la misma categoría, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- El repositorio contiene solo los pesos base; no es un modelo listo para producción sin post-entrenamiento sobre el robot objetivo.
- El fichero de pesos está en FP32 (21,2 GB), lo que limita el despliegue en GPUs de consumo sin conversión previa.
- No se documentan sesgos conocidos, tasas de alucinación ni cobertura idiomática; los idiomas soportados figuran como no disponibles.
- El text encoder (Qwen3.5-9B) y el VAE (Wan2.2) son dependencias externas con sus propias licencias y deben descargarse por separado.
- La longitud de contexto y los tipos de cuantización no están documentados, lo que dificulta planificar despliegues de largo horizonte.
- Aunque la licencia es Apache 2.0, el uso comercial requiere verificar las licencias de los componentes congelados de terceros.
- No se han publicado benchmarks en la información disponible; la evaluación de rendimiento debe hacerse de forma empírica sobre el robot y el dataset propios.

## Enlaces

- Hugging Face: https://huggingface.co/ACERobotics/Kairos3.2-WAM-14B-Base
- Informe técnico (arXiv): https://arxiv.org/abs/2612.00978
- Text encoder Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- VAE Wan2.2: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Repositorio de código Kairos 3.2: no disponible (no se proporciona URL en la información)
