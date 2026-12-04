# experimentalmachines/Qwen3.5-2B-MobileAgent-v1-GGUF

## Resumen

Qwen3.5-2B-MobileAgent-v1-GGUF es una distribucion en formato GGUF del modelo experimentalmachines/Qwen3.5-2B-MobileAgent-Dev-AndroidControlOnly, un modelo vision-lenguaje de 1.882 millones de parametros especializado en control de interfaces graficas de Android. Lo desarrolla el proyecto ExperimentalMachines, que parte del modelo base Qwen/Qwen3.5-2B y lo ajusta sobre demostraciones grabadas de interaccion con telefonos Android para convertirlo en un agente de GUI movil. La version GGUF esta pensada para ejecutarse con llama.cpp, incluyendo despliegues en dispositivos de recursos limitados.

El modelo resuelve una tarea concreta: dado un objetivo en lenguaje natural y una captura de pantalla del telefono, predecir la siguiente accion sobre la interfaz. No es un modelo de proposito general, sino un componente de investigacion para pipelines de agentes moviles. La relevancia actual viene de la creciente demanda de agentes que operen aplicaciones moviles de forma autonoma y de la posibilidad de ejecutarlos localmente con cuantizacion de 4 bits.

El autor lo marca explicitamente como modelo de desarrollo, conservado unicamente para reproducir resultados, y recomienda sustituirlo por LFM3-VL-2B-MobileAgent. La licencia es Apache-2.0, heredada del modelo base Qwen3.5-2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (hereda la de Qwen3.5-2B; detalles internos no disponibles) |
| Parametros totales | 1.881.825.088 (aproximadamente 1,88 mil millones) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de servicio con `-c 8192`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M para el modelo de lenguaje; F16 para el proyector de vision (mmproj) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (mas un mmproj GGUF para el codificador visual) |

## Arquitectura y entrenamiento

El modelo es un transformer vision-lenguaje que combina un modelo de lenguaje Qwen3.5-2B con un proyector de vision, empaquetado en dos ficheros GGUF: el modelo de lenguaje cuantizado en Q4_K_M y el proyector visual en F16, convertido desde el modelo fusionado. La conversion se hizo con llama.cpp en el commit `cd959bae9`. La parte vision recibe una captura de pantalla por paso y la parte de lenguaje genera la accion correspondiente.

El ajuste se realizo exclusivamente sobre demostraciones grabadas de interaccion con Android; el modelo nunca interactuo con un telefono real durante el entrenamiento. El nombre del modelo base indica que el entrenamiento se limito a control de Android. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de acciones de control de GUI movil a partir de una captura de pantalla y un objetivo en lenguaje natural.
- Comprension de imagenes (image-text-to-text) limitada a capturas de pantalla de Android.
- Razonamiento de un solo paso: una captura por paso, sin memoria mas alla de un historial de texto de 8 pasos.
- Objetivos en ingles unicamente.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes multi-paso: limitado a los 8 pasos de historial de texto descritos por el autor.
- Capacidades especiales (modo thinking, audio, etc.): no disponibles.

## Casos de uso

- Investigacion en agentes de GUI movil: el modelo sirve como referencia reproducible para comparar tecnicas de prediccion de acciones sobre Android, ya que el autor conserva esta version precisamente para reproducir sus evaluaciones.
- Evaluacion de pipelines de vision-lenguaje en llama.cpp: al distribuirse como GGUF con mmproj separado, permite medir latencia y calidad de cuantizacion Q4_K_M en entornos de laboratorio.
- Pruebas de concepto de automatizacion de tareas en Android en entornos controlados (emuladores o dispositivos de prueba sin cuentas reales), prediciendo el siguiente toque o entrada de texto a partir de la pantalla.
- Benchmarking de modelos pequenos de control movil: su tamano de 1,88 mil millones de parametros lo hace util como linea base frente a modelos mayores en tareas de screenshot-to-action.
- Desarrollo de harnesses de evaluacion: el repositorio del proyecto incluye constructores de datos y arneses de benchmark que se pueden reutilizar con este modelo.
- Experimentos de despliegue en el borde: la cuantizacion Q4_K_M permite estudiar el comportamiento del modelo en hardware con recursos limitados, aunque el autor no lo recomienda para uso en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite al repositorio del proyecto (docs/results.md) para consultar los resultados y sus fuentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 1,9 GB, por lo que la cuantizacion Q4_K_M mas el proyector F16 deberia caber holgadamente en GPUs de consumo con 4-6 GB de memoria.
- GPU recomendadas: no disponibles en la informacion; por tamano, cualquier GPU consumer reciente con al menos 4-6 GB de VRAM es candidata.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del repositorio, aunque el autor no lo confirma.
- Opciones de despliegue: llama.cpp mediante `llama-server` con los dos ficheros GGUF y `-c 8192`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-MobileAgent-v1-GGUF (este) | 1,88 mil millones | 8192 (uso recomendado) | Apache-2.0 | Hugging Face, GGUF | Modelo de desarrollo, no recomendado por el autor |
| LFM3-VL-2B-MobileAgent | no disponible | no disponible | no disponible | Hugging Face (experimentalmachines) | Alternativa recomendada por el propio autor en lugar de este modelo |
| Qwen/Qwen3.5-2B | no disponible | no disponible | Apache-2.0 | Hugging Face | Modelo base sin ajuste para control movil |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: el autor advierte explicitamente de que no se debe dejar actuar de forma desatendida en un telefono con cuentas reales, mensajes o pagos.
- Solo acepta objetivos en ingles.
- Una unica captura por paso y sin memoria mas alla de un historial de texto de 8 pasos.
- Entrenado solo con demostraciones grabadas; nunca interactuo con un telefono real durante el entrenamiento, lo que puede limitar su robustez ante estados de interfaz no vistos.
- Modelo de desarrollo conservado para reproducibilidad; el autor recomienda usar LFM3-VL-2B-MobileAgent en su lugar.
- Riesgo de alucinacion en la prediccion de acciones: no disponible de forma cuantificada en la informacion.
- Sesgos conocidos: no disponibles en la informacion.
- Licencia Apache-2.0, que permite uso comercial, pero el estado de desarrollo del modelo desaconseja su uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/Qwen3.5-2B-MobileAgent-v1-GGUF
- Modelo base del GGUF: https://huggingface.co/experimentalmachines/Qwen3.5-2B-MobileAgent-Dev-AndroidControlOnly
- Alternativa recomendada: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Guia de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentacion de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
