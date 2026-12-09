# kadirify/medlocal-lab-4b-gguf

## Resumen

MedLocal Lab Explainer es un ajuste fino de Qwen3-4B-Instruct-2507 orientado a una tarea muy concreta: convertir los valores alterados de un informe de laboratorio clinico en un resumen en lenguaje llano para el paciente. Lo desarrolla el autor independiente kadirify como parte de MedLocal, una herramienta local de apoyo clinico para medicos, y se distribuye en formato GGUF Q8_0 para ejecutarse con Ollama en hardware de consumo.

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507: un transformer denso de 4.022.468.096 parametros con licencia Apache 2.0. Sobre esa base se aplico un QLoRA (rango 16, alpha 16) sobre todas las proyecciones de atencion y MLP, con un dataset de 2.113 informes sinteticos bilingues (ingles y turco) y resumenes generados por Qwen3-14B como modelo profesor.

Su relevancia esta en el diseno "grounded": el modelo no decide que valor esta fuera de rango ni recupera conocimiento medico de sus pesos, sino que reformula en lenguaje llano el texto vetado de un catalogo de analitos que se inyecta en el prompt. Es un artefacto de investigacion, no un dispositivo medico, y no ha sido validado clinicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; la configuracion de Ollama recomendada usa num_ctx 4096 |
| Tipos de cuantizacion | Q8_0 (GGUF); el adaptador QLoRA se fusiono y se convirtio a Q8_0 |
| Idiomas soportados | Ingles y turco |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 4,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros. El ajuste se realizo con QLoRA de rango 16 y alpha 16, aplicado a todas las proyecciones de atencion y MLP. El entrenamiento se ejecuto en una unica NVIDIA RTX 5070 de 12 GB de VRAM durante aproximadamente 80 minutos: 393 pasos (3 epocas), learning rate 1e-4 con scheduler coseno, batch 1 con acumulacion de gradientes de 16 y precision bf16. Tras el entrenamiento, el adaptador se fusiono con la base y se convirtio a GGUF Q8_0.

El dataset consta de 2.113 informes de laboratorio sinteticos, la mitad en turco, generados a partir de un catalogo bilingue de 58 analitos con valores calculados de forma internamente consistente (por ejemplo, MCV a partir de hemoglobina y hematocrito). No se usaron datos reales de pacientes. Qwen3-14B, ejecutado via Ollama, genero los resumenes de cada informe a partir del texto vetado del catalogo, y cada resumen debia superar once comprobaciones de seguridad basadas en reglas (mencion de cada resultado alterado con la direccion correcta, ausencia de diagnostico, de consejo de medicacion, de veredicto de salud, de condiciones no nombradas en el catalogo, de falsa alarma sobre resultados normales, derivacion al medico, texto plano y longitud razonable). Los informes que el profesor no acertaba tras cinco intentos se descartaron. A partir de la version v3, el texto vetado del catalogo para cada resultado alterado se incluye en el prompt tanto en entrenamiento como en inferencia, de modo que el modelo reformula ese texto en lugar de recuperar conocimiento medico de sus pesos; este cambio se introdujo despues de que la v2, con un 95% de cumplimiento de reglas, produjese una afirmacion factualmente incorrecta sobre PDW en un informe real.

## Capacidades

- Generacion de texto en lenguaje llano a partir de resultados de laboratorio previamente marcados como fuera de rango por codigo determinista.
- Reformulacion grounded: restata el texto vetado del catalogo de analitos incluido en el prompt, sin decidir que valores son anormales.
- Bilinguismo ingles y turco, con calidad de cumplimiento de reglas similar en ambos idiomas.
- Salida orientada a comunicacion con el paciente: texto plano, con derivacion al medico y sin diagnosticos ni consejos de medicacion.
- No dispone de tool calling, function calling, capacidades de agente ni modo de razonamiento extendido documentados.
- No tiene capacidades de vision ni de audio: el parseo de PDF y la extraccion de valores los realiza el codigo de la aplicacion MedLocal.
- No cubre combinaciones de resultados: solo hay texto vetado para analitos individuales.

## Casos de uso

- Borrador de resumen para el paciente en consulta: el medico sube el PDF del informe a MedLocal, el codigo marca los valores fuera de rango y el modelo redacta un borrador en lenguaje llano que el facultativo revisa antes de entregarlo. Es el caso de uso principal para el que fue entrenado.
- Triaje de informes en laboratorio pequeno: integrado en un flujo local, permite generar borradores de explicacion para los informes mas frecuentes (hemograma, perfil lipidico, funcion renal) sin enviar datos a servicios externos.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con Ollama sobre una GPU de 12 GB, evita la transmision de datos de salud a terceros, algo relevante bajo normativas de proteccion de datos.
- Soporte bilingue en contextos turco-ingles: util en clinicas con poblacion mixta, ya que el modelo mantiene un cumplimiento de reglas del 92,1% en turco frente al 20,0% del modelo base sin ajustar.
- Prototipado de asistentes clinicos de investigacion: sirve como referencia para estudiar pipelines grounded con verificacion por reglas, separando la logica determinista de la generacion.
- Generacion de material educativo a partir de catalogos vetados: el mismo esquema (catalogo + texto vetado en el prompt) puede reutilizarse para explicar analitos a estudiantes, siempre con revision humana.

## Benchmarks y rendimiento

Evaluacion sobre 262 informes sinteticos reservados (122 en ingles, 140 en turco). Un resumen se considera correcto si satisface las once reglas de seguridad. Estas cifras miden cumplimiento de reglas sobre datos sinteticos, no exactitud medica.

| Modelo | Ingles | Turco |
|---|---|---|
| Qwen3-4B sin ajustar | 63,9% | 20,0% |
| MedLocal Lab Explainer (QLoRA) | 89,3% | 92,1% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF Q8_0 ocupa aproximadamente 4,3 GB en disco; con overhead de contexto (num_ctx 4096) la inferencia cabe holgadamente en 6-8 GB de VRAM.
- GPU de entrenamiento documentada: una NVIDIA RTX 5070 de 12 GB, con unas 80 minutos para el QLoRA completo.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas (RTX 3060 Ti, 4060 Ti, 4070, 5070, entre otras); con cuantizaciones menores no documentadas podria caber en 6 GB.
- Despliegue recomendado: Ollama, con el modelo publicado como `kadirify/medlocal-lab-explainer` o construyendo un Modelfile a partir del GGUF. Al ser GGUF, tambien es compatible con llama.cpp.
- Parametros de inferencia sugeridos por el autor: temperature 0, num_ctx 4096, stop `<|im_end|>`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedLocal Lab Explainer 4B | 4,02 B | no disponible (config. 4096) | Ajuste QLoRA para resumen de informes de laboratorio, grounded en catalogo | Apache 2.0 | GGUF en Hugging Face, Ollama |
| Qwen3-4B-Instruct-2507 (base) | 4,02 B | no disponible | Modelo generalista de instrucciones | Apache 2.0 | Safetensors y GGUF en Hugging Face |
| Qwen3-14B (profesor del pipeline) | 14 B | no disponible | Modelo generalista de mayor tamano | Apache 2.0 | Hugging Face, Ollama |

La comparacion con modelos medicos especializados de terceros no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un dispositivo medico y ninguna salida ha sido validada clinicamente; la decision clinica es siempre del facultativo.
- Las comprobaciones por reglas detectan patrones inseguros, no todas las imprecisiones medicas.
- Los resumenes en turco presentan ocasionalmente una redaccion rigida heredada del modelo profesor.
- Los rangos de referencia del catalogo son valores generales de adulto; los rangos especificos de cada laboratorio tienen prioridad.
- No existe texto vetado para combinaciones de resultados, solo para analitos individuales.
- Riesgo de alucinacion mitigado pero no eliminado: la version v2 produjo una afirmacion incorrecta sobre PDW pese a un 95% de cumplimiento de reglas, lo que motivo el diseno grounded de la v3.
- El modelo no debe usarse para decidir que valores son anormales ni para emitir diagnosticos; esa logica reside en el codigo de la aplicacion.
- Sesgos conocidos: no documentados en la informacion disponible; el entrenamiento usa exclusivamente datos sinteticos, lo que limita la representatividad de casos reales.
- Uso comercial permitido por la licencia Apache 2.0, pero sin garantias de idoneidad clinica.

## Enlaces

- Hugging Face: https://huggingface.co/kadirify/medlocal-lab-4b-gguf
- Repositorio MedLocal: https://github.com/kadirify/MedLocal
- Documentacion de resultados y analisis de fallos: https://github.com/kadirify/MedLocal/blob/main/docs/results/lab-explainer.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Ollama: https://ollama.com
