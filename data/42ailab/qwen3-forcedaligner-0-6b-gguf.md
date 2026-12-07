# 42ailab/Qwen3-ForcedAligner-0.6B-GGUF

## Resumen

Qwen3-ForcedAligner-0.6B-GGUF es una conversión al formato GGUF del modelo Qwen3-ForcedAligner-0.6B, desarrollado originalmente por el equipo Qwen de Alibaba y empaquetado por 42ailab para su ejecución totalmente local. No se trata de un modelo nuevo, sino de una build cuantizada del modelo original, publicada bajo licencia Apache-2.0 y orientada a la plataforma 42model, que funciona en macOS, Windows y Linux sin conexión a la nube.

El modelo resuelve un problema concreto dentro del pipeline de reconocimiento automático del habla: dado un audio y su transcripción, devuelve el instante exacto de inicio y fin de cada carácter o palabra, con una granularidad de 80 milisegundos. Es, por tanto, un modelo de alineación forzada (forced alignment) que complementa a un modelo ASR, no un transcriptor autónomo. Incorpora su propio codificador de audio, por lo que puede emparejarse con cualquier variante de Qwen3-ASR (0.6B o 1.7B) sin necesidad de pesos de alineación específicos por tamaño.

Con 596.180.992 parámetros (aproximadamente 0,6B) y un tamaño de repositorio de 1,9 GB, el modelo está pensado para ejecutarse en hardware de consumo. Su relevancia actual radica en que elimina la dependencia de servicios en la nube para generar subtítulos sincronizados, búsqueda por posición en audio o resaltado palabra a palabra, manteniendo la privacidad del contenido y sin costes por uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con codificador de audio propio y cabeza de clasificación a nivel de palabra (alineación forzada no autorregresiva) |
| Parametros totales | 596.180.992 (≈0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; el repositorio publica ficheros en F16 (aligner-backbone-f16.gguf, aligner-mmproj-f16.gguf) |
| Idiomas soportados | chino (zh) e inglés (en); también lenguajes delimitados por espacios según la model card; japonés y coreano no soportados por ahora |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (backbone y mmproj) más aligner-head.bin para la cabeza de clasificación |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de alineación forzada no autorregresiva: recibe como entrada el audio y su transcripción y, en un único forward pass, produce los tiempos de inicio y fin de cada token o palabra. Integra un codificador de audio independiente (aligner-mmproj) que procesa la señal acústica, un backbone transformer (aligner-backbone) que fusiona la información acústica con la secuencia textual, y una cabeza de clasificación a nivel de palabra (aligner-head) que emite las marcas temporales con granularidad de 80 ms.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo original fue publicado por el equipo Qwen de Alibaba y se documenta en el informe técnico Qwen3-ASR (arXiv:2601.21337). La innovación destacable es su carácter no autorregresivo, que permite resolver la alineación en un solo paso y obtener factores de tiempo real (RTF) muy bajos, además de desacoplar el codificador de audio del modelo ASR empleado.

## Capacidades

- Alineación forzada a nivel de palabra y de carácter: devuelve inicio y fin de cada unidad textual con precisión de 80 ms.
- Generación de marcas temporales para subtítulos SRT/VTT a partir de audio y transcripción.
- Independencia del modelo ASR: funciona con cualquier Qwen3-ASR (0.6B o 1.7B) gracias a su codificador de audio propio.
- Inferencia no autorregresiva en un solo forward pass, con RTF de 0,0063 en Apple M3 Max.
- Soporte verificado de chino e inglés (y lenguajes delimitados por espacios).
- Ejecución 100% local en macOS, Windows y Linux, sin conexión a la nube.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo especializado de alineación, no un LLM conversacional.
- No transcribe por sí mismo; requiere un modelo ASR que aporte la transcripción.

## Casos de uso

- Generación de subtítulos SRT/VTT: el modelo recibe el audio y la transcripción de Qwen3-ASR y emite los tiempos de inicio y fin de cada línea o palabra, listos para incrustar en el fichero de subtítulos con precisión de 80 ms.
- Edición y búsqueda en audio/vídeo: permite localizar el instante exacto en que se pronuncia una frase concreta para cortar un clip o saltar a una posición, usando la transcripción como consulta.
- Resaltado palabra a palabra para accesibilidad y aprendizaje: aplicaciones de lectura guiada o listen-and-read pueden iluminar cada palabra sincronizada con el audio, algo que requiere los timestamps por palabra que este modelo proporciona.
- Transcripción de reuniones con marcas temporales: sobre una grabación multihablante, combinar Qwen3-ASR para el texto y este alineador para anotar cada intervención con su segundo exacto, todo en local.
- Pipelines de subtitulado en producción: integrar el modelo como etapa posterior al ASR en un flujo automatizado, aprovechando su RTF de 0,0063 para procesar horas de audio en minutos en hardware de consumo.
- Herramientas de privacidad para periodismo o investigación: alinear entrevistas o grabaciones sensibles sin subir el audio a servicios en la nube, manteniendo el contenido en la máquina del usuario.
- Sincronización de locuciones para doblaje o audiolibros: obtener los tiempos por palabra para ajustar la locución o generar pistas de texto sincronizado en herramientas de producción.

## Benchmarks y rendimiento

La model card proporciona una comparación punto por punto frente a la implementación de referencia (PyTorch, precisión completa) sobre una grabación de reunión multihablante en chino de 55 segundos, con unas 150 palabras y 300 puntos temporales, ejecutada en un Apple M3 Max:

| Metrica | Resultado |
|---|---|
| Puntos temporales que coinciden exactamente con la referencia | 84,3% |
| Dentro de ±1 frame (80 ms) de la referencia | 98,7% |
| Tokenización exactamente alineada con la referencia | 100% |
| Velocidad de procesamiento (RTF) | 0,0063 (55 s de audio en unos 300 ms) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, algo esperable al tratarse de un modelo especializado de alineación y no de un LLM generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,9 GB en F16; en la práctica, el modelo completo cabe holgadamente en GPUs con 4 GB o más de VRAM, y también puede ejecutarse en CPU.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM; el rendimiento medido en la model card corresponde a un Apple M3 Max (RTF 0,0063), por lo que GPUs de consumo como la RTX 4090 o superiores ofrecerán márgenes amplios.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs de consumo actuales (RTX 3060 en adelante) e incluso en equipos Apple Silicon.
- Opciones de despliegue: empaquetado para la aplicación 42model (recomendado por el autor); al ser GGUF, es compatible con el ecosistema llama.cpp. No se documentan integraciones con vLLM ni TGI en la información disponible.
- Latencia y throughput: RTF de 0,0063 medido en M3 Max, es decir, unas 160 veces más rápido que tiempo real en ese hardware; 55 segundos de audio procesados en aproximadamente 300 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ForcedAligner-0.6B-GGUF (este) | ≈0,6B | no disponible | Alineación forzada GGUF local | Apache-2.0 | Hugging Face, ModelScope, 42model |
| Qwen3-ForcedAligner-0.6B (original) | ≈0,6B | no disponible | Alineación forzada en PyTorch | Apache-2.0 | Hugging Face, ModelScope |
| Qwen3-ASR-0.6B-GGUF | ≈0,6B | no disponible | Transcripción ASR GGUF | Apache-2.0 | Hugging Face (ggml-org) |

La comparación relevante es con el modelo original en PyTorch, del que esta build es una conversión cuantizada con pérdida mínima (98,7% de puntos dentro de ±1 frame), y con Qwen3-ASR, que es complementario y no alternativo: el alineador necesita la transcripción de un ASR para funcionar. No se dispone de datos sobre otros alineadores forzados comparables en la información proporcionada.

## Limitaciones y advertencias

- Requiere un modelo de transcripción: no transcribe por sí mismo; debe usarse junto a Qwen3-ASR u otro ASR que aporte el texto.
- Cobertura lingüística limitada: chino e inglés verificados; japonés y coreano no emiten marcas temporales por palabra (el modelo degrada de forma controlada y prefiere omitirlas antes que dar resultados incorrectos).
- Diferencias numéricas frente a la referencia: el 15,7% de puntos que no coinciden exactamente con la implementación en precisión completa se atribuyen a la diferencia entre media precisión local y precisión completa, no a errores sistemáticos de alineación.
- Riesgo de alucinación: no aplica en el sentido generativo, pero una transcripción incorrecta del ASR puede producir marcas temporales mal alineadas, ya que el modelo asume que el texto de entrada es correcto.
- Licencia Apache-2.0: permite uso comercial, pero el usuario queda sujeto a los términos de la licencia upstream del modelo original de Alibaba.
- Dependencia del ecosistema 42model: el flujo de uso documentado está orientado a su aplicación de escritorio; fuera de ella, la integración requiere manejar manualmente los tres ficheros GGUF/bin y el manifest con los hashes sha256.
- Sesgos: no se documentan sesgos específicos en la información disponible; al ser un modelo de alineación, los sesgos del ASR subyacente condicionan el resultado final.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/42ailab/Qwen3-ForcedAligner-0.6B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B
- Modelo base en ModelScope: https://modelscope.cn/models/Qwen/Qwen3-ForcedAligner-0.6B
- Repositorio en ModelScope: https://modelscope.cn/models/42ailab/Qwen3-ForcedAligner-0.6B-GGUF
- Informe técnico Qwen3-ASR: https://arxiv.org/abs/2601.21337
- Qwen3-ASR-0.6B-GGUF (modelo ASR complementario): https://huggingface.co/ggml-org/Qwen3-ASR-0.6B-GGUF
- Plataforma 42model: https://42model.com
- Sitio del autor: https://42ailab.com
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
