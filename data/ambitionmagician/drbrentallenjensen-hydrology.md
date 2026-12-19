# ambitionmagician/drbrentallenjensen-hydrology

## Resumen

Hydrology Specialist (Demo) es un modelo de lenguaje especializado en hidrologia, desarrollado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). Se trata de un fine-tune del modelo base HuggingFaceTB/SmolLM3-3B de 3.000 millones de parametros, al que se le ha fusionado un adaptador especializado en hidrologia y se ha cuantizado en formato GGUF Q4_K_M (aproximadamente 1,9 GB).

El modelo resuelve la necesidad de consultas tecnicas sobre movimiento de agua en superficie y subsuelo (escorrentia, acuiferos, pozos, drenaje, inundaciones) en entornos sin conexion a internet, pensado para uso de campo, estudio o preparacion de examenes. Su relevancia radica en que es un modelo pequeno y ejecutable en hardware convencional, con una licencia permisiva Apache-2.0 y distribuible via Ollama o llama.cpp.

Es un modelo demo, no una version de produccion: el propio autor lo describe como un asistente de estudio y referencia, no un sustituto de juicio profesional licenciado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM3-3B) |
| Parametros totales | 3.000 millones (base SmolLM3-3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (aproximadamente 1,9 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB/SmolLM3-3B, un transformer de 3.000 millones de parametros desarrollado por Hugging Face. Sobre esta base se ha entrenado un adaptador especializado en hidrologia que posteriormente se fusiona con los pesos del modelo base y se cuantiza en GGUF Q4_K_M.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor reporta una metrica propia: un incremento de +0,6597 en F1 medio por conjunto de tokens (mean token-set F1) sobre el modelo base en un examen de hidrologia de retencion (held-out), compuesto por ejercicios plantilla dentro de la distribucion. El propio autor advierte que esta puntuacion de simulacro no garantiza el rendimiento en campo.

## Capacidades

- Generacion de texto en ingles orientada a temas de hidrologia.
- Explicacion de conceptos de escorrentia, acuiferos, pozos y drenaje.
- Comparacion de opciones tecnicas y desarrollo de ejemplos resueltos paso a paso.
- Generacion de preguntas para examenes o para consultar a un experto real.
- Ejecucion completamente offline en hardware convencional.
- No se ha documentado soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Estudio y preparacion de examenes de hidrologia: el modelo puede generar preguntas tipo, resolver ejercicios paso a paso y explicar conceptos de forma simplificada, util como companero de estudio offline.
- Consulta de campo sin conexion: al ejecutarse localmente en formato GGUF, permite consultar conceptos sobre escorrentia, pozos o drenaje en ubicaciones sin acceso a internet, como obras o zonas rurales.
- Estimacion preliminar de escorrentia: puede orientar sobre metodologias y factores a considerar, siempre como punto de partida y no como calculo definitivo.
- Comprension de acuiferos y pozos: ayuda a explicar el funcionamiento de un pozo o un acuifero y a formular preguntas tecnicas para un especialista.
- Planificacion de drenaje y cuestiones de inundaciones: sirve para contrastar opciones y estructurar preguntas antes de consultar normativa o procedimientos del sitio.
- Generacion de borradores de preguntas para expertos: el modelo puede redactar listas de preguntas tecnicas que un profesional o un estudiante llevaria a una consulta real.
- Apoyo educativo en aula o autoformacion: permite explicar ideas de forma sencilla y adaptada a distintos niveles de conocimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato reportado por el autor es:

| Metrica | Valor | Notas |
|---|---|---|
| Delta mean token-set F1 vs. base | +0,6597 | Examen de hidrologia held-out, ejercicios plantilla in-distribution |

El autor advierte explicitamente que esta puntuacion de simulacro no constituye una garantia de rendimiento en campo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,9 GB para el archivo GGUF Q4_K_M, con overhead adicional segun el runner (en torno a 2-3 GB en total).
- Cabe en GPU consumer: si, en tarjetas con 4 GB de VRAM o mas (por ejemplo, GTX 1650, RTX 3050, RTX 4060). Tambien puede ejecutarse en CPU.
- GPU recomendadas: no requiere GPU de datacenter; funciona en cualquier GPU consumer moderna y en CPU.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-hydrology`), llama.cpp y cualquier runner compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hydrology Specialist (Demo) | 3B | no disponible | Apache-2.0 | GGUF Q4_K_M | Fine-tune especializado en hidrologia |
| HuggingFaceTB/SmolLM3-3B | 3B | no disponible | Apache-2.0 | safetensors, GGUF | Modelo base generalista |
| Modelos generalistas de 3B (p. ej. Llama 3.2 3B) | 3B | no disponible | Licencia propia | safetensors, GGUF | Uso general, sin especializacion en hidrologia |

La comparativa se limita al modelo base y a alternativas generalistas de tamano similar; no se dispone de datos de benchmarks comparativos publicados.

## Limitaciones y advertencias

- Es un modelo demo pequeno: el propio autor advierte que "puede ser fluido y estar equivocado".
- Riesgo de alucinacion: cualquier dato critico debe verificarse contra fuentes primarias.
- No sustituye el juicio profesional licenciado, la normativa vigente ni los procedimientos del sitio.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La puntuacion de simulacro reportada (+0,6597 F1) corresponde a ejercicios plantilla in-distribution y no garantiza rendimiento en campo.
- Licencia Apache-2.0: permisiva para uso comercial, pero sin garantias del autor.
- No se documentan capacidades de tool calling, agentes ni vision.
- Descargas y likes en Hugging Face: 0 en el momento de la consulta, lo que indica un modelo sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-hydrology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-hydrology
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
