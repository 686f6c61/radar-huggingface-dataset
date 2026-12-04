# Mauznemo/SoulX-Singer-SVC-ONNX

## Resumen

SoulX-Singer-SVC-ONNX es una conversión al formato ONNX del modelo SoulX-Singer-SVC, desarrollado originalmente por Soul AI Lab. Se trata de un modelo de conversión de voz cantada (singing voice conversion, SVC) de tipo zero-shot: toma una grabación vocal y la vuelve a cantar con la voz de una breve grabación de referencia, preservando melodía, ritmo y letra. La conversión la ha realizado el usuario Mauznemo para su integración en la aplicación Polar Studio.

El modelo se distribuye como un conjunto de componentes ONNX desacoplados: un transformador de flow matching de 22 capas tipo Llama (`svc-dit.onnx`), una capa de condicionamiento (`svc-frontend.onnx`) que proyecta estados del encoder de Whisper base y 361 bins de tono a 1024 dimensiones, y un vocoder reutilizado de otra conversión previa. El contenido fonético se extrae con el encoder de Whisper base y el tono (F0) con cualquier extractor sobre una rejilla de 50 Hz, como RMVPE o SwiftF0.

Es relevante porque ofrece una implementación portable (CUDA, WebGPU y CPU con ONNX Runtime) de un modelo de conversión de voz cantada zero-shot, con pesos en fp16 y licencia Apache 2.0, lo que facilita su integración en aplicaciones de escritorio y web sin depender del stack de PyTorch original. El repositorio ocupa 0,9 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador de flow matching (22 capas tipo Llama) con frontend de condicionamiento y vocoder separado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa secuencias de frames de audio) |
| Tipos de cuantizacion | Pesos fp16, entradas y salidas fp32 en el transformador; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`svc-dit.onnx`, `svc-frontend.onnx`) |

## Arquitectura y entrenamiento

La arquitectura combina varios componentes. El núcleo es un transformador de flow matching de 22 capas tipo Llama que opera sobre representaciones mel de 128 bandas y recibe condicionamiento de 1024 dimensiones. El frontend toma los estados del encoder de Whisper base (512 dimensiones de contenido) junto con 361 bins de tono (F0 cuantizado en bins de 20 cents) y los proyecta a 1024 dimensiones. El vocoder procede del checkpoint original de SoulX-Singer y es idéntico en el checkpoint SVC, reutilizado de la conversión `pacoloco71/SoulX-Singer-ONNX`. El contenido fonético se obtiene con el encoder de Whisper base y el tono con un extractor F0 sobre la rejilla de 50 Hz de los frames.

La inferencia sigue el script `soulxsinger_svc.py` del proyecto original: el espectrograma mel normalizado del prompt (24 kHz, hop 480, 128 bandas) se usa como prefijo de la entrada `x`, con classifier-free guidance de escala 3 reescalado por 0,75 y 16 o 32 pasos de Euler. La conversión ONNX reproduce el modelo PyTorch de los autores con precisión fp16 (diferencia máxima de 0,007 en los flujos en torno a 1). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; la model card no los detalla.

## Capacidades

- Conversión de voz cantada zero-shot: reproduce una grabación vocal con la voz de una referencia corta manteniendo melodía, ritmo y palabras.
- Extracción de contenido fonético mediante el encoder de Whisper base.
- Modelado de tono (F0) con 361 bins cuantizados en pasos de 20 cents.
- Generación de audio a 24 kHz con vocoder integrado.
- Ejecución en CUDA, WebGPU y CPU mediante ONNX Runtime.
- Control de la generación mediante classifier-free guidance y número de pasos de Euler (16 o 32).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada distinto al canto.

## Casos de uso

- Producción musical asistida: sustituir la voz de una maqueta por la de un cantante de referencia para explorar arreglos antes de la grabación definitiva, gracias a la preservación de melodía y ritmo.
- Doblaje de canciones: adaptar una interpretación vocal a la tesitura o timbre de otro intérprete manteniendo la letra original.
- Creación de contenido para redes: generar versiones de una misma canción con distintas voces de referencia de forma rápida, usando el modelo en local vía ONNX Runtime.
- Investigación en síntesis de voz: servir de base reproducible para experimentos de conversión de voz cantada al estar disponible en formato ONNX y con licencia permisiva.
- Integración en aplicaciones de escritorio o web: el soporte de WebGPU y CPU permite desplegar la conversión dentro de apps como Polar Studio sin servidor GPU dedicado.
- Prototipado de demos interactivas: el tamaño de 0,9 GB y la ejecución en CPU facilitan probar el modelo en entornos con recursos limitados antes de escalar a producción.
- Educación y divulgación: demostrar técnicas de flow matching y conversión de voz en talleres, respetando las restricciones de consentimiento indicadas por los autores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el transformador ONNX coincide con el modelo PyTorch original hasta precisión fp16 (diferencia máxima de 0,007 en los flujos).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el transformador usa pesos fp16 y entradas fp32, y el repositorio completo ocupa 0,9 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no se especifican; el modelo funciona en CUDA, WebGPU y CPU con ONNX Runtime.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos unos pocos GB de VRAM, aunque no se publica una cifra exacta.
- Opciones de despliegue: ONNX Runtime (CUDA, WebGPU, CPU); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| SoulX-Singer-SVC-ONNX | SVC zero-shot (flow matching) | no disponible | no disponible | Apache 2.0 | ONNX |
| Soul-AILab/SoulX-Singer (original) | SVC zero-shot (PyTorch) | no disponible | no disponible | Apache 2.0 | PyTorch |
| pacoloco71/SoulX-Singer-ONNX | Conversión ONNX del modelo base | no disponible | no disponible | no disponible | ONNX |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo se han convertido a ONNX el transformador y el frontend; el vocoder, el encoder de contenido y el extractor de tono deben obtenerse por separado de otros repositorios.
- El modelo está pensado para investigación, educación y aplicaciones legítimas como la síntesis de canto personalizada; los autores piden respetar la propiedad intelectual, la privacidad y el consentimiento.
- No debe usarse para suplantar a personas sin autorización ni para crear audio engañoso.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones de idioma; la información multilingüe no está disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los ficheros `LICENSE` y `NOTICE` del repositorio original.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia comunitaria de su robustez en producción.
- El rendimiento depende de la calidad del extractor F0 y del encoder de Whisper base empleados, que no forman parte del paquete convertido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mauznemo/SoulX-Singer-SVC-ONNX
- Modelo base: https://huggingface.co/Soul-AILab/SoulX-Singer
- Repositorio GitHub del proyecto original: https://github.com/Soul-AILab/SoulX-Singer
- Vocoder ONNX reutilizado: https://huggingface.co/pacoloco71/SoulX-Singer-ONNX
- Encoder de Whisper base: https://huggingface.co/onnx-community/whisper-base_timestamped
- Extractor F0 alternativo SwiftF0: https://github.com/lars76/swift-f0
