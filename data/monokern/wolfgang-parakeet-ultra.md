# monokern/wolfgang-parakeet-ultra

## Resumen

`monokern/wolfgang-parakeet-ultra` es un repositorio espejo que contiene los ficheros Core ML del modelo de reconocimiento de voz Parakeet Ultra, publicados por monokern para que la aplicacion de escritorio Wolfgang (transcripcion de audio local en macOS) descargue siempre la misma version verificada del modelo. No es un modelo propio: el modelo original es `moondream/parakeet-ultra`, un entrenamiento adicional sobre `parakeet-tdt-0.6b-v3` de NVIDIA, y la conversion a Core ML la realiza Fluid Inference.

El paquete pesa 0,6 GB e incluye unicamente artefactos convertidos a Core ML, con etiquetas que indican soporte para Apple Silicon. Su interes practico ahora es acotado: sirve para reproducir la ruta de inferencia local de Wolfgang sin depender de que el repositorio upstream cambie de version, ya que la copia esta fijada al commit `95eaa59a39d4394f047a4dc5cce480388a60d1b6` de `FluidInference/parakeet-ultra-coreml`.

La model card no documenta arquitectura, numero de parametros, contexto, idiomas ni evaluaciones. Todo lo relativo al modelo subyacente debe consultarse en la model card de `moondream/parakeet-ultra`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base: `moondream/parakeet-ultra`; origen `parakeet-tdt-0.6b-v3` de NVIDIA) |
| Parametros totales | No disponible (el identificador del modelo de origen sugiere 0,6 B, sin confirmacion en la informacion disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye en formato Core ML; no se detalla precision) |
| Idiomas soportados | No disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML, orientado a Apple Silicon |

## Arquitectura y entrenamiento

La informacion disponible unicamente indica la cadena de procedencia: el modelo base es `moondream/parakeet-ultra`, descrito por el autor como un entrenamiento adicional de `parakeet-tdt-0.6b-v3` de NVIDIA. Posteriormente Fluid Inference realizo la conversion a Core ML y monokern replica los ficheros sin modificarlos.

No se detallan datos de entrenamiento, tokens, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones tecnicas del modelo. La unica capa propia de este repositorio es el empaquetado y la fijacion de version para su consumo por la aplicacion Wolfgang.

## Capacidades

- Reconocimiento de voz (speech recognition) segun las etiquetas del repositorio; no se detallan tareas adicionales.
- Transcripcion local de audio en macOS mediante Core ML y Apple Silicon.
- Empaquetado determinista: la aplicacion descarga una version fija y verificable del modelo.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion local en la aplicacion Wolfgang: el repositorio se usa como fuente de los ficheros Core ML que la app descarga; al estar fijado a un commit, garantiza que la experiencia probada no cambie por actualizaciones upstream.
- Aplicaciones macOS con requisitos de privacidad: la inferencia se ejecuta en el equipo con Core ML, sin enviar audio a servidores externos.
- Entornos sin conectividad o con conectividad restringida: los pesos se almacenan en disco y se cargan localmente tras la primera descarga.
- Pipelines de transcripcion reproducibles: investigadores que necesitan reproducir resultados con una version concreta del modelo pueden referenciar este repositorio en lugar del original.
- Prototipado de funciones de dictado o toma de notas en macOS sobre Apple Silicon, aprovechando la integracion nativa de Core ML.
- Comparacion de la ruta Core ML frente a la ruta original: permite evaluar diferencias de rendimiento y fidelidad entre el paquete convertido por Fluid Inference y el modelo `moondream/parakeet-ultra`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 0,6 GB, por lo que el almacenamiento necesario en disco ronda esa cifra.
- Plataforma objetivo: macOS sobre Apple Silicon (etiqueta `apple-silicon`); no se documenta soporte para otras plataformas ni para CUDA/ROCm.
- VRAM unificada estimada: no disponible en la informacion proporcionada; no se especifica la precision de los ficheros Core ML.
- GPU recomendadas: no disponible; el repositorio esta orientado a chips de Apple, no a GPU dedicadas tipo A100, H100 o RTX 4090.
- Opciones de despliegue: Core ML en macOS; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `monokern/wolfgang-parakeet-ultra` | No disponible | No disponible | CC BY 4.0 | Core ML | Copia sin modificar de `FluidInference/parakeet-ultra-coreml` |
| `moondream/parakeet-ultra` | No disponible | No disponible | No disponible en la informacion proporcionada | No disponible | Modelo base declarado |
| `parakeet-tdt-0.6b-v3` (NVIDIA) | No disponible | No disponible | No disponible en la informacion proporcionada | No disponible | Origen del modelo segun la model card |
| `FluidInference/parakeet-ultra-coreml` | No disponible | No disponible | No disponible en la informacion proporcionada | Core ML | Repositorio upstream de la conversion |

No hay datos de rendimiento ni de parametros suficientes para comparar numericamente los modelos de la tabla.

## Limitaciones y advertencias

- El repositorio es un espejo: no incorpora mejoras ni correcciones propias y depende por completo del modelo upstream.
- La informacion disponible es muy escasa; arquitectura, idiomas, contexto y metricas no estan documentados, por lo que no conviene asumir capacidades no declaradas.
- Uso restringido en la practica a macOS con Apple Silicon por el formato Core ML; fuera de ese entorno los ficheros no son directamente utilizables.
- Riesgo de alucinacion o errores de transcripcion: no hay evaluaciones publicadas en la informacion disponible que permitan acotar la tasa de error.
- Licencia CC BY 4.0: permite uso comercial y modificaciones, pero exige atribucion a Moondream, NVIDIA y Fluid Inference segun corresponda, e indicar si se han introducido cambios.
- Al ser una copia fijada, actualizar a una version mas reciente del modelo requiere cambiar de repositorio o de commit de forma explicita.
- No se documentan sesgos conocidos, pero tampoco se documentan medidas de mitigacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/monokern/wolfgang-parakeet-ultra
- Modelo base: https://huggingface.co/moondream/parakeet-ultra
- Conversion Core ML upstream: https://huggingface.co/FluidInference/parakeet-ultra-coreml
- Aplicacion Wolfgang: https://monokern.app/wolfgang-transcription
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
