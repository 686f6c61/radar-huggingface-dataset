# ambitionmagician/drbrentallenjensen-marine-geology

## Resumen

Marine Geology Specialist es un modelo de generacion de texto especializado en geologia marina, publicado por el investigador independiente Dr. Brent Allen Jensen bajo el sello Radical Blueprinting Research. Se distribuye como un unico archivo GGUF cuantizado en Q4_K_M (aproximadamente 1,9 GB) y se presenta como una demostracion gratuita de un kit mayor de pago ("Pro kit") que anadiria un modelo especialista mas grande junto a una biblioteca de referencia consultable.

El modelo parte de HuggingFaceTB.SmolLM3-3B (3.075.098.624 parametros), sobre el que el autor ha fusionado un adaptador especializado en geologia marina y posteriormente ha cuantizado a GGUF. Su propuesta de valor es el despliegue completamente local y sin conexion: preguntas sobre fondos oceanicos, sedimentos, costas y formas del relieve submarino, ejecutables en hardware convencional mediante Ollama o cualquier runner compatible con llama.cpp.

Es relevante ahora por su enfoque de "especialista pequeno y offline" frente a los modelos generalistas de gran tamano: el autor reporta una mejora de +0,6983 en F1 medio de conjuntos de tokens sobre el modelo base en su examen retenido de geologia marina, aunque el propio autor advierte que se trata de ejercicios plantillados dentro de la distribucion de entrenamiento y no de una garantia de uso en campo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B), adaptador especializado fusionado |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica variante publicada en el repositorio) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base HuggingFaceTB.SmolLM3-3B, un transformer decoder-only de aproximadamente 3.075 millones de parametros. Sobre ese modelo el autor indica haber fusionado (merged) un adaptador especializado en geologia marina y, a continuacion, haber cuantizado el resultado a GGUF con el esquema Q4_K_M, lo que explica el tamano de repositorio de 1,9 GB.

No se especifican en la informacion disponible el numero de tokens de entrenamiento del adaptador, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detalla el metodo de ajuste (por ejemplo, LoRA o QLoRA) ni hiperparametros. El unico dato de evaluacion aportado por el autor es un "sealed exam receipt" con un delta de +0,6983 en F1 medio de conjuntos de tokens sobre el modelo base en un examen retenido de geologia marina, compuesto por ejercicios plantillados dentro de la distribucion de entrenamiento; el propio autor califica ese resultado como una puntuacion de ejercicios y no como garantia de campo.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dominio marino: fondos oceanicos, sedimentos, costas y formas del relieve submarino.
- Explicacion de conceptos con distintos niveles de profundidad, a peticion del usuario.
- Comparacion de opciones tecnicas (por ejemplo, alternativas en el diseno de un estudio costero o portuario).
- Resolucion guiada de ejemplos paso a paso dentro del dominio especializado.
- Generacion de preguntas tipo cuestionario para autoevaluacion y preparacion de examenes.
- Redaccion de borradores de preguntas para consultar a un experto humano.
- Ejecucion completamente local y offline, sin cuenta ni servicios en la nube.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) y con runners compatibles con llama.cpp, ademas de disponibilidad en Ollama.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso formal, modo de pensamiento, vision ni audio.

## Casos de uso

- Estudio preliminar de playas o puertos: el modelo sirve para planificar un estudio costero o portuario redactando objetivos, variables a medir y preguntas de investigacion que despues se validaran en campo.
- Lectura y contextualizacion de cartografia del fondo marino: ayuda a interpretar que representan las formas del relieve submarino y que procesos sedimentarios pueden explicarlas.
- Formacion y autoaprendizaje: funciona como companero de estudio generando explicaciones simples de conceptos de geologia marina y cuestionarios de repaso antes de un examen.
- Preparacion de una campana de muestreo o sondeo: se puede usar para listar consideraciones previas, comparar metodos y anticipar preguntas para el responsable de la campana.
- Apoyo en campo sin conectividad: al ser GGUF cuantizado de 1,9 GB y ejecutarse en Ollama, es viable en un portatil en una embarcacion, en un aeropuerto o en cualquier zona sin cobertura.
- Generacion de material docente: borradores de preguntas de examen, resumenes y ejemplos trabajados para cursos introductorios de geologia marina o ciencias del mar.
- Triage de dudas antes de consultar a un especialista: se le pide un borrador de preguntas concretas que el usuario llevara a un geologo marino o a la autoridad competente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de evaluacion es la metrica propia del autor:

| Evaluacion | Modelo | Resultado | Notas |
|---|---|---|---|
| Examen retenido de geologia marina (F1 medio de conjuntos de tokens) | Marine Geology Specialist (adaptador fusionado, GGUF Q4_K_M) | +0,6983 sobre el modelo base | Ejercicios plantillados dentro de la distribucion de entrenamiento; no es una garantia de campo |

## Requisitos de hardware

- VRAM estimada para inferencia: unos 1,9 GB solo para los pesos en Q4_K_M; en la practica se necesitan aproximadamente 2,5-3,5 GB de memoria considerando contexto y overhead, segun la longitud de contexto configurada en el runner.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (por ejemplo, GTX 1650 de 4 GB en adelante, RTX 3050, RTX 4060, RTX 4090). Tambien funciona en CPU.
- GPU de centro de datos (A100, H100) no son necesarias para este modelo; su uso solo tendria sentido para servir muchas peticiones concurrentes.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-marine-geology`), llama.cpp y cualquier runner compatible con GGUF; el repositorio incluye la etiqueta `endpoints_compatible`. No se documenta soporte de vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|---|
| Marine Geology Specialist (este modelo) | 3.075.098.624 | no disponible | GGUF Q4_K_M | Apache-2.0 | Especialista en geologia marina, en ingles | Hugging Face y Ollama |
| HuggingFaceTB.SmolLM3-3B (modelo base) | 3.075.098.624 | no disponible en la informacion proporcionada | safetensors y GGUF (variantes del proyecto base) | Apache-2.0 | Modelo generalista multilingue | Hugging Face |
| Alternativas especializadas en geologia marina | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Las alternativas comparables de la misma categoria (especialistas pequenos de dominio en formato GGUF) no estan identificadas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de demostracion de 3B parametros: el propio autor advierte que puede ser fluido y estar equivocado; recomienda verificar cualquier dato critico frente a fuentes primarias.
- Riesgo de alucinacion relevante en un dominio tecnico con consecuencias regulatorias y de seguridad; no debe sustituir el juicio de un profesional habilitado, la normativa vigente ni los procedimientos de obra o campana.
- La evaluacion reportada (+0,6983 de F1 medio de conjuntos de tokens) proviene de ejercicios plantillados dentro de la distribucion de entrenamiento y no constituye una medida de generalizacion fuera del dominio ni de campo.
- Idioma: solo ingles; no se documenta soporte de castellano ni de otros idiomas, por lo que las respuestas en espanol pueden degradarse.
- Longitud de contexto: no documentada en la informacion disponible; conviene limitar la longitud de las conversaciones o fijar un valor conservador en el runner.
- Cuantizacion: solo se publica Q4_K_M, lo que introduce perdida de calidad respecto al modelo en precision completa; no hay variantes Q8_0, F16 ni otras.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion, pero persisten las obligaciones de la licencia del modelo base y la necesidad de incluir el aviso de licencia.
- Sin soporte documentado de tool calling, agentes, vision ni audio, lo que descarta su uso en pipelines que requieran esas capacidades.
- El repositorio procede de un investigador independiente con 141 descargas y 0 likes en el momento de la consulta: se recomienda auditar el archivo GGUF antes de desplegarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-marine-geology
- Demo en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-marine-geology
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
