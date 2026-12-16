# eaddario/Nanbeige4.3-3B-JQK

## Resumen

Nanbeige4.3-3B-JQK es una cuantizacion GGUF experimental del modelo Nanbeige4.3-3B, un modelo de lenguaje compacto de 3B parametros no de embedding (4.169.800.704 parametros totales segun los metadatos del Hub) desarrollado por Nanbeige y cuantizado por el usuario eaddario. El modelo base emplea una arquitectura Looped Transformer y esta orientado a tareas agenticas: programacion, uso de herramientas, trabajo de oficina profesional, investigacion profunda y razonamiento. Segun la model card, supera a todas las lineas base de hasta 4B y lidera en conjunto frente a modelos de 9B-15B.

La relevancia de esta ficha concreta reside en el metodo de cuantizacion: el autor aplica una tecnica propia denominada "degrade-one Delta-KL", que asigna un presupuesto global de bits por peso (bpw) o de tamano de fichero midiendo la distorsion KL de cada tensor de forma individual, cuantizando un tensor cada vez mientras el resto permanece en precision original. Ademas, introduce los tipos de cuantizacion propuestos IQ_NL (PR #27322 de llama.cpp) y JQ_K (PR #30715), que por ahora solo pueden generarse y usarse con el fork del autor.

El resultado es una familia de GGUF experimentales pensados para entornos con recursos limitados (escritorio, portatil, movil, edge), con licencia Apache 2.0 y soporte declarado unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (modelo base Nanbeige4.3-3B) |
| Parametros totales | 4.169.800.704 (metadatos del Hub); 3B no de embedding segun la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con IQ_NL y JQ_K; sonda de medicion q2_K (o q4_0 si la longitud de fila no es multiplo de 256) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un Looped Transformer de 3B parametros no de embedding construido sobre Nanbeige4.2-3B. Segun la model card del modelo original, su entrenamiento incorpora On-Policy Distillation (OPD) desde Nanbeige4.3-33B entre las fases de SFT y RL: combina alineacion densa a nivel de token con ponderacion de recompensa a nivel de respuesta, y centra la curacion de datos en turnos criticos, dificiles y propensos a error donde el profesor destaca y el estudiante aun falla. El modelo soporta un modo Non-Thinking rapido para flujos locales.

La cuantizacion de esta ficha es un proceso posterior y experimental. El autor extiende la asignacion `--target-bpw/--target-size` con "degrade-one Delta-KL": la herramienta `llama-imatrix --dkl-probe` recoge un imatrix y despues mide un tensor cuantizable cada vez, cuantizandolo, des-cuantizandolo a precision original y comparando las distribuciones de probabilidad del siguiente token con las del modelo sin modificar. Los tensores sin tipo de sonda adecuado se omiten y quedan sin sondear. El imatrix de calibracion proviene del dataset eaddario/imatrix-calibration.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y resolucion de problemas, con modo Non-Thinking rapido y presumiblemente modo de razonamiento extendido (la model card del modelo base menciona "reasoning").
- Programacion y generacion de codigo.
- Uso de herramientas (tool use) y comportamiento agentico, con generalizacion declarada entre distintos harness de agentes.
- Trabajo de oficina profesional y tareas de investigacion profunda.
- Capacidades multilingues: limitadas al ingles segun el campo `language` del modelo.
- No se declaran capacidades de vision, audio ni tool calling explicito en la informacion disponible.

## Casos de uso

- Asistentes de codigo en local: el modelo base esta orientado a programacion y uso de herramientas, y esta cuantizacion reduce el tamano para ejecutarse en portatiles y equipos de escritorio con GPU de gama media.
- Agentes autonomos en entornos con recursos limitados: la model card del base declara generalizacion entre harness de agentes, lo que permite integrarlo en pipelines de agentes en edge o movil.
- Automatizacion de tareas de oficina: generacion de documentos, resumenes y flujos de trabajo profesionales en ingles, aprovechando el modo Non-Thinking para respuestas rapidas.
- Investigacion profunda asistida: el modelo base cubre deep research; la version cuantizada permite desplegarlo en estaciones de trabajo sin GPU de datacenter.
- Experimentacion en cuantizacion: este repositorio sirve como banco de pruebas para comparar la distorsion KL de IQ_NL y JQ_K frente a cuantizaciones estandar (Bartowski, Unsloth, ISTA DAS Lab) en un modelo de 3B.
- Despliegue en dispositivos edge: el foco declarado del autor es la inferencia en hardware commodity (moviles, edge devices), donde un GGUF de bajo bpw con presupuesto de tamano ajustado es directamente aplicable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta cuantizacion concreta. La model card del modelo base menciona comparativas frente a lineas base de hasta 4B y modelos de 9B-15B, pero no se incluyen cifras numericas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repo ocupa 58.2 GB en total porque contiene multiples variantes GGUF con distintos presupuestos de bpw y tamano. Un GGUF de 3B en cuantizacion baja (Q2-Q4) cabria tipicamente en 2-4 GB de VRAM, pero el dato concreto por fichero no esta en la informacion disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada; el autor enfoca el trabajo en hardware commodity (escritorio, portatil, movil, edge).
- Compatibilidad con GPU de consumo: previsiblemente si para variantes de bajo bpw, aunque no se especifica que tarjetas concretas.
- Opciones de despliegue: llama.cpp mediante el fork del autor (obligatorio para IQ_NL y JQ_K); no se menciona soporte en vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nanbeige4.3-3B-JQK (esta ficha) | 4.169.800.704 totales (3B no de embedding) | no disponible | Apache 2.0 | GGUF experimental, requiere fork de llama.cpp |
| Nanbeige4.3-3B (base) | 3B no de embedding | no disponible | Apache 2.0 | Pesos originales en Hugging Face |
| Nanbeige4.3-33B | 33B (aproximado por nombre) | no disponible | no disponible | Hugging Face |
| Cuantizaciones de Bartowski / Unsloth / ISTA DAS Lab del mismo base | 3B | no disponible | Apache 2.0 (heredada) | GGUF estandar, compatible con llama.cpp mainline |

La ventaja diferencial de esta version es el metodo de asignacion por distorsion KL y los tipos IQ_NL/JQ_K; su desventaja es la dependencia de un fork y su caracter experimental.

## Limitaciones y advertencias

- Cuantizacion experimental: el propio autor advierte de que estas versiones son experimentales y que IQ_NL y JQ_K solo funcionan con su fork de llama.cpp.
- Idiomas: solo ingles declarado; no hay soporte verificado de espanol ni de otros idiomas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a un modelo de 3B; no se aportan evaluaciones especificas.
- Licencia: Apache 2.0, permisiva para uso comercial, pero el metodo de cuantizacion y los tipos nuevos dependen de un fork no mainline, lo que puede afectar al soporte a largo plazo.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar cargas de trabajo de contexto largo.
- Repo de 58.2 GB: contiene muchas variantes; hay que seleccionar el fichero GGUF concreto segun el presupuesto de bpw deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eaddario/Nanbeige4.3-3B-JQK
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo profesor (33B): https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Dataset de calibracion: https://huggingface.co/datasets/eaddario/imatrix-calibration
- Informe tecnico del modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/blob/main/report.pdf
- Organizacion Nanbeige en GitHub: https://github.com/Nanbeige/
- Paper referenciado (arxiv): https://arxiv.org/abs/2311.12022
- PR de llama.cpp para IQ_NL: https://github.com/ggml-org/llama.cpp/pull/27322
- PR de llama.cpp para JQ_K: https://github.com/ggml-org/llama.cpp/pull/30715
- Fork de llama.cpp del autor: enlace no disponible en la informacion proporcionada (referenciado como [fork] en la model card)
