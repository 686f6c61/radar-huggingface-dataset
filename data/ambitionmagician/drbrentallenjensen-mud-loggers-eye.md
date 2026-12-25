# ambitionmagician/drbrentallenjensen-mud-loggers-eye

## Resumen

Mud Logger's Eye Specialist es un modelo de lenguaje de 3.075 millones de parámetros (3,075B) derivado de HuggingFaceTB/SmolLM3-3B, especializado en el dominio de mud logging (registro de lodos de perforación), evaluación de cuttings y detección de hidrocarburos en perforación petrolera. Lo publica el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador `ambitionmagician/drbrentallenjensen-mud-loggers-eye`.

El modelo consiste en un adaptador especialista fusionado sobre SmolLM3-3B y cuantizado a GGUF Q4_K_M (1,9 GB), pensado para ejecutarse íntegramente en local, sin nube ni cuenta, en hardware modesto. Su propósito declarado es servir como herramienta de estudio y consulta en campo: explicar conceptos, comparar opciones, recorrer ejemplos y preparar preguntas para expertos.

Es relevante ahora porque demuestra un caso de uso vertical de bajo coste: adaptar un modelo base pequeño y abierto (Apache-2.0) a un nicho técnico especializado con distribución lista para Ollama y llama.cpp, priorizando la portabilidad offline sobre el rendimiento bruto. Se trata explícitamente de una demo gratuita; el autor comercializa por separado un kit "Pro" con un especialista mayor y biblioteca de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de SmolLM3-3B, con adaptador especialista fusionado); detalles internos de la arquitectura base no disponibles |
| Parametros totales | 3.075.098.624 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B de HuggingFaceTB y aplica un adaptador especialista en el dominio de mud logging, que posteriormente se fusiona con la base y se cuantiza a GGUF Q4_K_M. No se han publicado datos sobre el tamaño del dataset de adaptación, su composición, ni sobre si se emplearon técnicas como RLHF, DPO o SFT.

El autor reporta una medida de evaluación propia: un delta de +0,6640 de F1 sobre conjuntos de tokens (mean token-set F1) respecto al modelo base en un examen interno de "Mud Logger's Eye" con ejercicios plantillados en distribución. El propio autor advierte que esta puntuación de entrenamiento/prueba no constituye una garantía de rendimiento en campo.

## Capacidades

- Generacion de texto conversacional en ingles, con pipeline `text-generation`.
- Explicacion de conceptos de mud logging, cuttings y evaluacion de shows.
- Comparacion de opciones tecnicas y recorrido de ejemplos resueltos.
- Generacion de preguntas de estudio y simulacion de examenes.
- Redaccion de preguntas para consultar a un experto humano.
- Ejecucion completamente offline en hardware convencional.
- Capacidades multilingues: solo ingles.
- No se documentan capacidades de tool calling, function calling, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Formacion de nuevos operarios: el modelo actua como companero de estudio para explicar que es una descripcion de cuttings y que observar en un mud log, con respuestas enfocadas y sin conexion.
- Consulta en campo sin internet: al ejecutarse en GGUF con Ollama o llama.cpp, permite resolver dudas en sondeos, aviones o ubicaciones remotas donde no hay red.
- Preparacion de examenes tecnicos: genera quizzes y preguntas de repaso sobre conceptos de registro de lodos antes de una evaluacion.
- Redaccion de preguntas para especialistas: ayuda a un tecnico a formular preguntas precisas antes de consultar a un experto humano o a un supervisor de sitio.
- Comparacion de alternativas: sirve para contrastar dos enfoques de evaluacion de shows o dos interpretaciones de un registro, como punto de partida para la revision humana.
- Entrenamiento de personal junior en lectura de mud log: recorrer ejemplos paso a paso para entender que senales vigilar.
- Borrador de documentacion interna: generar explicaciones introductorias o glosarios de dominio que luego se revisan contra fuentes primarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento reportado es el delta de +0,6640 mean token-set F1 sobre el modelo base en el examen interno del autor, que no es comparable con benchmarks publicos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en Q4_K_M (fichero de 1,9 GB mas overhead de contexto y runtime).
- Cabe en GPU de consumo: si, en cualquier GPU con 4 GB o mas de VRAM (por ejemplo GTX 1650, RTX 3050, RTX 3060, RTX 4060, RTX 4090); tambien en CPU.
- GPU recomendadas: no requiere GPU de datacenter; A100 o H100 no aportan ventaja practica para un modelo de este tamano.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-mud-loggers-eye`), llama.cpp y cualquier runtime compatible con GGUF; etiquetado como compatible con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mud Logger's Eye Specialist | 3,075B | no disponible | delta +0,6640 F1 en examen interno del autor frente a SmolLM3-3B | Apache-2.0 | GGUF en Hugging Face y Ollama |
| SmolLM3-3B (modelo base) | 3,075B | no disponible en esta ficha | referencia base del delta anterior | Apache-2.0 | Hugging Face |
| Otros especialistas GGUF de 3B en Ollama | variable | variable | no disponible | variable | Ollama |

No se dispone de datos publicos comparables de benchmarks para este modelo frente a alternativas de la misma categoria; la comparacion se limita al modelo base declarado y a la disponibilidad de distribucion.

## Limitaciones y advertencias

- Modelo pequeno (3,075B): el propio autor advierte que puede ser fluido pero incorrecto; el riesgo de alucinacion es relevante en un dominio tecnico.
- Solo ingles: no soporta castellano ni otros idiomas.
- Evaluacion limitada: el unico dato de rendimiento es un examen interno con ejercicios plantillados en distribucion, no una garantia de comportamiento en campo.
- No sustituye el juicio profesional: no debe usarse como sustituto de criterio profesional licenciado, normativa vigente ni procedimientos de sitio.
- Longitud de contexto no documentada: limita el diseno de conversaciones o documentos largos.
- Licencia Apache-2.0: permite uso comercial, pero el autor ofrece un kit "Pro" de pago, por lo que conviene verificar la procedencia de los datos de entrenamiento y el alcance del adaptador.
- Descargas y traccion bajas (156 descargas, 0 likes en el momento de la consulta): comunidad reducida y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-mud-loggers-eye
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-mud-loggers-eye
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
