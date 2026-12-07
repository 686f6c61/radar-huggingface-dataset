# MayoIsJS/i-wanna-be-the-tiny-ko

## Resumen

i-wanna-be-the-tiny-ko es un modelo de lenguaje de 136,3 millones de parametros desarrollado por el usuario independiente MayoIsJS y publicado bajo licencia Apache 2.0. Se trata de un experimento de preentrenamiento a pequena escala cuyo objetivo declarado es responder a la pregunta de hasta donde se puede llegar entrenando un modelo desde cero unicamente con datos abiertos y hardware domestico. El modelo esta especializado en coreano y no dispone de ajuste por instrucciones ni de alineacion posterior.

Arquitectonicamente es un transformer denso de tipo Llama, con pesos en formato safetensors y un repositorio de apenas 0,3 GB. El autor advierte explicitamente en la model card de que el modelo fue creado por un no experto por curiosidad y que no deben esperarse buenas prestaciones, lo que lo situa en la categoria de modelos educativos o de investigacion mas que de produccion.

Su relevancia actual es acotada pero util: documenta de forma transparente un pipeline completo de preentrenamiento en coreano con mezcla de web, PDF, libros de texto, codigo y datos sinteticos, y sirve como referencia reproducible para quien quiera experimentar con modelos de menos de 200 millones de parametros en un solo equipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Llama |
| Parametros totales | 136.336.000 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama, un transformer decoder-only denso con atencion causal estandar. Con 136 millones de parametros se situa en el rango de los modelos pequenos orientados a experimentacion y a despliegue en hardware limitado. No se han publicado detalles sobre numero de capas, dimensiones ocultas, numero de cabezas de atencion ni vocabulario, por lo que esos datos deben considerarse no disponibles.

El preentrenamiento se realizo sobre una mezcla de cinco corpus abiertos en coreano, muestreados proporcionalmente al tamano del componente web: fineweb-2-edu-korean (web), finepdfs-edu (PDF), korean-textbooks-edu (sintetico con filtrado adicional), python-edu-cleaned (codigo) y Cosmopedia-ko-synth (sintetico orientado a logica). Se aplicaron 3 epocas con un learning rate de 2e-4, scheduler WSD con 2 por ciento de warmup y 10 por ciento de decay hasta un minimo de 0, batch efectivo de 16 (2 por dispositivo x 8 pasos de acumulacion) y empaquetado de secuencias mediante bfd_split. El autor estima un volumen de entrenamiento de aproximadamente 17 mil millones de tokens, calculado a partir del numero final de pasos, con la salvedad de que el empaquetado no garantiza el relleno completo de todos los tokens de padding. No se menciona RLHF, DPO ni ninguna fase de ajuste por instrucciones.

## Capacidades

- Generacion de texto en coreano: continuacion de texto y modelado de lenguaje causal sobre prompts en coreano.
- Codigo: el corpus incluye python-edu-cleaned, por lo que el modelo ha visto codigo Python, aunque sin validacion de calidad en generacion.
- Razonamiento basico: la inclusion de Cosmopedia-ko-synth (orientada a logica) busca reforzar este tipo de contenido, sin datos que confirmen su eficacia.
- Dominio educativo: entrenado parcialmente con libros de texto y material educativo filtrado.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al coreano; no se declara soporte de otros idiomas.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion sobre preentrenamiento a pequena escala: sirve como punto de partida reproducible para estudiar el efecto de mezclas de datos coreanos en modelos de 136 millones de parametros, ya que el autor documenta datasets, hiperparametros y regimen de entrenamiento.
- Generacion de texto en coreano en entornos con recursos minimos: el modelo ocupa 0,3 GB en safetensors, por lo que puede cargarse en CPU o en GPUs de gama baja para tareas de continuacion de texto y pruebas de concepto.
- Fine-tuning experimental en coreano: al ser un modelo base sin alineacion, es adecuado como inicializacion para ajuste supervisado en tareas concretas de clasificacion o generacion en coreano.
- Aprendizaje y docencia: permite ilustrar de forma practica el ciclo completo de preentrenamiento (tokenizacion, empaquetado, scheduler WSD) en un curso o taller sin necesidad de infraestructura grande.
- Filtrado y puntuacion de texto coreano: puede emplearse como modelo de lenguaje para calcular perplejidad y filtrar corpus en pipelines de curacion de datos, un uso habitual de modelos pequenos.
- Prototipado de asistentes conversacionales en coreano con expectativas ajustadas: util para validar interfaces y flujos antes de migrar a un modelo mayor, dado su bajo coste de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32 los 136,3 millones de parametros suponen aproximadamente 0,55 GB; en fp16 unos 0,27 GB; en cuantizacion de 8 bits alrededor de 0,14 GB y en 4 bits unos 0,07 GB, sin contar memoria de activaciones ni cache KV.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente todas las GPU de consumo modernas e incluso en placas integradas.
- Opciones de despliegue: transformers con safetensors como formato nativo; llama.cpp u Ollama requeririan conversion previa a GGUF, no publicada por el autor; vLLM y TGI son viables pero desproporcionados para este tamano.
- Latencia y throughput: no disponibles; por el tamano del modelo se espera una latencia muy baja en GPU y aceptable en CPU, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| i-wanna-be-the-tiny-ko | 136,3 M | no disponible | coreano | Apache 2.0 | Hugging Face |
| Alternativas comparables de menos de 200 M en coreano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables identificados en la informacion proporcionada que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo fue creado por un no experto y que no deben esperarse buenas prestaciones; no es apto para produccion sin validacion exhaustiva.
- No ha recibido ajuste por instrucciones ni alineacion (RLHF/DPO), por lo que no sigue instrucciones de forma fiable y puede generar contenido inapropiado o incoherente.
- Riesgo elevado de alucinacion y de texto gramaticalmente plausible pero factualmente incorrecto, especialmente por el peso de datos sinteticos en el corpus.
- Limitacion idiomatica: solo se declara coreano; el rendimiento en castellano u otros idiomas no esta soportado ni evaluado.
- Longitud de contexto no documentada, lo que impide planificar usos con entradas largas.
- Volumen de entrenamiento modesto (aproximadamente 17 mil millones de tokens, cifra estimada por el autor) y solo 3 epocas, insuficiente para competir con modelos base de mayor escala.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero el autor no ofrece garantias de ningun tipo sobre el comportamiento del modelo.
- Ausencia de benchmarks publicados: cualquier decision de adopcion debe basarse en evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MayoIsJS/i-wanna-be-the-tiny-ko
- Dataset minpeter/fineweb-2-edu-korean: https://huggingface.co/datasets/minpeter/fineweb-2-edu-korean
- Dataset HuggingFaceFW/finepdfs-edu: https://huggingface.co/datasets/HuggingFaceFW/finepdfs-edu
- Dataset devngho/korean-textbooks-edu: https://huggingface.co/datasets/devngho/korean-textbooks-edu
- Dataset Avelina/python-edu-cleaned: https://huggingface.co/datasets/Avelina/python-edu-cleaned
- Dataset KORMo-Team/Cosmopedia-ko-synth: https://huggingface.co/datasets/KORMo-Team/Cosmopedia-ko-synth
