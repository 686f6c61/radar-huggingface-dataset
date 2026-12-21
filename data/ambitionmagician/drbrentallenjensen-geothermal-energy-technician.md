# ambitionmagician/drbrentallenjensen-geothermal-energy-technician

## Resumen
`ambitionmagician/drbrentallenjensen-geothermal-energy-technician` es un modelo especializado de generacion de texto en ingles, afinado a partir de `HuggingFaceTB/SmolLM3-3B` (3B parametros, familia SmolLM3 de Hugging Face), orientado a preguntas y explicaciones sobre energia geotermica: calor terrestre, pozos y reservorios, bombas de calor, generacion electrica, uso directo, conceptos de perforacion, matematicas de porcentajes y tasas, mantenimiento y seguridad. Lo publica el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) como demostracion gratuita de una linea de kits "Pro" de pago.

El modelo se distribuye como GGUF cuantizado en Q4_K_M (aproximadamente 1,9 GB), lo que permite ejecutarlo en hardware de consumo y de forma totalmente offline mediante Ollama o cualquier runner compatible con llama.cpp. Su interes practico reside en que ilustra el patron de "especialista pequeno + adaptador fusionado + cuantizacion agresiva" para nichos tecnicos, con un caso de uso claro (estudio, repaso y formulacion de preguntas para profesionales) y sin dependencia de nube ni de cuentas.

La propia model card es transparente sobre sus limites: es un modelo de demostracion, puede ser fluido y a la vez incorrecto, y su mejora medida en un examen sintetico refleja aprendizaje de plantillas y ejercicios, no dominio real de la materia. No hay datos publicados de arquitectura interna, datos de entrenamiento, longitud de contexto ni benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B; detalles internos no disponibles) |
| Parametros totales | 3B (heredados del modelo base SmolLM3-3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento
El modelo parte de `HuggingFaceTB/SmolLM3-3B`, un transformer decoder-only de 3.000 millones de parametros de la familia SmolLM3 de Hugging Face. Sobre esa base se aplico un adaptador especializado en energia geotermica que, segun la model card, se fusiono en los pesos del modelo base y posteriormente se cuantizo a GGUF Q4_K_M. No se especifican en la informacion disponible el tipo de adaptador (LoRA, QLoRA u otro), la libreria de entrenamiento, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La unica evidencia cuantitativa de entrenamiento es el "sealed exam receipt" declarado por el autor: sobre un examen retenido de 160 preguntas de Geothermal Energy Technician, la F1 media por conjunto de tokens pasa de 0,3310 en la base a 0,9484 en el modelo afinado, con un delta de +0,6174 (umbral declarado de delta >= +0,05). El propio autor advierte que los ejercicios sinteticos son plantillados y que 58 de las 160 preguntas selladas reaparecen literalmente en el conjunto de entrenamiento ("concept cycle"), ademas de repetirse plantillas de respuesta; por tanto, el delta demuestra aprendizaje de plantillas y ejercicios, no dominio real de la materia. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, modo thinking, etc.).

## Capacidades
- Generacion de texto en ingles con foco tematico en energia geotermica: calor terrestre, pozos y reservorios, bombas de calor, generacion electrica y uso directo.
- Explicaciones conceptuales de nivel divulgativo y de estudio: explicar una idea de forma sencilla, comparar dos opciones tecnicas.
- Resolucion de problemas aritmeticos basicos de energia, porcentajes y tasas, segun la model card.
- Soporte de estudio: recorrer ejemplos resueltos, hacer cuestionarios de repaso y ayudar a redactar preguntas para consultar a un profesional cualificado.
- Contenido de mantenimiento y seguridad en el dominio geotermico, con caracter orientativo.
- Ejecucion offline en hardware de consumo mediante GGUF y Ollama.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso explicito, vision, audio ni modo thinking.
- Capacidad multilingue no disponible: solo ingles declarado.

## Casos de uso
- Repaso de examenes y cursos tecnicos: el modelo puede generar preguntas tipo test y explicaciones de conceptos geotermicos para estudiantes de formacion profesional o grados tecnicos, aprovechando su ajuste especifico en el dominio y su ejecucion local sin coste por consulta.
- Formacion de tecnicos de campo en modo offline: al caber en un portatil o en un equipo modesto con la cuantizacion Q4_K_M de 1,9 GB, puede usarse en obra, en avion o en zonas sin cobertura para consultar definiciones y procedimientos generales.
- Preparacion de preguntas para un especialista: el modelo ayuda a redactar cuestionarios estructurados que el usuario llevara a un ingeniero o instalador cualificado, lo que reduce el riesgo de depender de sus respuestas como si fueran diseno de ingenieria.
- Apoyo a la docencia y materiales divulgativos: generacion de borradores de explicaciones, comparativas entre uso directo y generacion electrica, y ejemplos numericos de energia y tasas que el docente revisa antes de publicar.
- Comparacion de alternativas de climatizacion geotermica: el modelo puede esbozar pros y contras entre bombas de calor geotermicas y otras opciones, siempre como punto de partida para una evaluacion profesional.
- Entrenamiento de tecnicos en seguridad y mantenimiento: simulacion de preguntas y escenarios de repaso sobre mantenimiento y seguridad, con la advertencia explicita de que no sustituye los protocolos de seguridad, permisos ni la supervision cualificada.
- Prototipado de asistentes de nicho: sirve como referencia tecnica para desarrolladores que quieran replicar el patron (base SmolLM3-3B + adaptador fusionado + GGUF Q4_K_M) en otros dominios verticales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de evaluacion es el examen interno del autor:

| Evaluacion | Base (SmolLM3-3B) | Modelo afinado | Delta |
|---|---|---|---|
| Examen retenido Geothermal Energy Technician (160 preguntas), F1 medio por conjunto de tokens | 0,3310 | 0,9484 | +0,6174 |

Advertencia del autor: 58 de las 160 preguntas selladas reaparecen literalmente en el conjunto de entrenamiento y las plantillas de respuesta se repiten, por lo que la cifra mide aprendizaje de plantillas y ejercicios, no dominio real de la materia.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,9 GB de pesos en Q4_K_M; con overhead de contexto y runtime, del orden de 2,5 a 3,5 GB segun la longitud de contexto y el backend (estimacion, no dato publicado).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; tarjetas como RTX 3050, RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo sobradamente, aunque el modelo esta pensado para equipos modestos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con 4 GB o mas de VRAM; tambien en CPU con llama.cpp, con velocidades de generacion reducidas pero funcionales para un modelo de 3B.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-geothermal-energy-technician`), llama.cpp y cualquier runner compatible con GGUF. No se documenta despliegue con vLLM ni TGI, ya que solo se publica GGUF.
- Latencia y throughput estimados: no disponibles. No hay mediciones publicadas de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-geothermal-energy-technician | 3B | No disponible | Especialista en energia geotermica (en) | Apache-2.0 | GGUF en Hugging Face y Ollama |
| HuggingFaceTB/SmolLM3-3B (modelo base) | 3B | No disponible en la informacion proporcionada | Modelo generalista multilingue | Apache-2.0 | Pesos en Hugging Face |
| Otros especialistas GGUF de 3B en Hugging Face | 1B-3B | Variable, no disponible | Nichos diversos | Variable | GGUF en Hugging Face |

El modelo se diferencia del base SmolLM3-3B por el ajuste de dominio y por la cuantizacion Q4_K_M lista para uso offline; frente a otros especialistas GGUF de tamano similar, su rasgo distintivo es la documentacion explicita de un examen interno y de sus caveats, aunque no hay benchmarks estandar que permitan comparar rendimiento de forma objetiva.

## Limitaciones y advertencias
- Riesgo de alucinacion: el propio autor advierte que es un modelo pequeno que "puede ser fluido y a la vez incorrecto"; cualquier dato critico debe verificarse contra fuentes primarias.
- No es una herramienta de diseno de ingenieria ni de instruccion de perforacion: es una ayuda de estudio; deben seguirse siempre la seguridad del emplazamiento, los permisos y la supervision cualificada.
- Evaluacion inflada por fuga de datos: 58 de 160 preguntas del examen sellado aparecen literalmente en entrenamiento y las plantillas de respuesta se repiten, por lo que la F1 de 0,9484 no debe interpretarse como dominio real de la materia.
- Idioma: solo ingles; no hay soporte multilingue declarado, por lo que su uso en castellano no esta garantizado.
- Contexto: no se publica la longitud de contexto; no debe asumirse una ventana larga para conversaciones multi-turno extensas.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion, pero el modelo base y el adaptador pueden estar sujetos a las condiciones de Hugging Face y del autor; no se documentan restricciones adicionales.
- Modelo de demostracion: el autor lo presenta como demo gratuita de una linea de kits "Pro" de pago; no hay garantia de mantenimiento, actualizaciones ni soporte.
- Sin soporte documentado de tool calling, agentes, vision ni audio, lo que limita su integracion en pipelines automatizados complejos.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion independiente.

## Enlaces
- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-geothermal-energy-technician
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-geothermal-energy-technician
- Kits "Pro" del autor (Gumroad): https://drbrentallenjensen.gumroad.com
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
