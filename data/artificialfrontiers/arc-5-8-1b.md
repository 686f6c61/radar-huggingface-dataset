# ArtificialFrontiers/Arc-5.8-1B

## Resumen

Arc-5.8-1B es un modelo de lenguaje de 1.236 millones de parametros publicado por ArtificialFrontiers en Hugging Face, derivado del modelo base `saidutta69/Llama-3.2-1B-Instruct-heretic`, que a su vez parte de la familia Llama 3.2 1B Instruct de Meta. Se distribuye en formato GGUF con una cuantizacion Q4_K_M de aproximadamente 770 MB, orientado a ejecucion local en equipos con poca memoria RAM y a flujos de trabajo de terminal.

La model card lo describe como un modelo ligero y directo enfocado en respuestas tecnicas concisas, programacion, redes, ciencia y llamadas a herramientas estructuradas, con etiquetas declaradas de ciberseguridad y IA local. Su relevancia practica radica en su huella reducida: cabe en CPU y en GPU de consumo, lo que permite desplegarlo en entornos sin acelerador dedicado.

El modelo hereda la arquitectura de Llama 3.2 1B Instruct (transformer denso) y se presenta como base no alineada ("heretic") para investigacion local y pruebas autorizadas. La informacion disponible sobre entrenamiento, benchmarks y datos de evaluacion es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Llama 3.2 1B Instruct) |
| Parametros totales | 1.235.814.432 (aprox. 1,2 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (principal); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 0,8 GB |
| Modelo base | saidutta69/Llama-3.2-1B-Instruct-heretic |
| Fecha de publicacion | 2026-12-28 |

## Arquitectura y entrenamiento

El modelo es un transformer denso derivado de Llama 3.2 1B Instruct a traves del modelo intermedio `saidutta69/Llama-3.2-1B-Instruct-heretic`. La model card indica que se trata de una base abierta no alineada ("unaligned heretic"), lo que sugiere un ajuste fino orientado a reducir las restricciones de rechazo del modelo original; sin embargo, no se detallan los datos de entrenamiento, el numero de tokens utilizados, la composicion del dataset ni si se empleo RLHF, DPO u otra tecnica de alineacion.

La informacion disponible no describe innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal u otras optimizaciones. El modelo se distribuye principalmente como GGUF Q4_K_M, pensado para inferencia local con llama.cpp, Ollama y LM Studio.

## Capacidades

- Generacion de texto conversacional en ingles y respuestas tecnicas concisas.
- Programacion y asistencia de codigo, segun las etiquetas y la model card.
- Conocimiento y tareas de redes, ciberseguridad (pruebas autorizadas) y ciencia, segun la model card.
- Llamadas a herramientas estructuradas (tool calling) declaradas en la model card.
- Compatibilidad con endpoints y entornos de ejecucion local (llama.cpp, Ollama, LM Studio).
- Soporte multilingue: solo ingles declarado.

## Casos de uso

- Asistencia de codigo en terminal: el modelo puede responder consultas de programacion y generar fragmentos de codigo dentro de flujos de trabajo en linea de comandos, aprovechando su baja huella de memoria para integrarse en editores o scripts locales.
- Pruebas de seguridad autorizadas: las etiquetas y la model card lo orientan a tareas de ciberseguridad y redes, por lo que puede emplearse en laboratorios locales para generar explicaciones o scripts en entornos controlados.
- Automatizacion con tool calling en local: su soporte declarado de llamadas a herramientas permite conectarlo a funciones locales en pipelines de automatizacion de bajo coste.
- Educacion y apoyo al estudio: respuestas concisas sobre ciencia y tecnologia en un modelo ejecutable en portatiles sin GPU dedicada.
- Prototipado rapido de agentes: el tamano reducido permite experimentar con flujos multi-paso y orquestacion de herramientas en entornos de desarrollo sin necesidad de infraestructura cloud.
- Investigacion sobre alineacion y comportamiento: al derivar de una base "heretic", puede servir para estudiar respuestas sin alineacion estandar en entornos de investigacion controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 770 MB con cuantizacion Q4_K_M; es ejecutable en CPU con RAM minima.
- GPU recomendadas: no se especifican; por tamano es compatible con cualquier GPU de consumo (por ejemplo, RTX 3060, RTX 4060 o superiores) y con GPU de datacenter (A100, H100) sin necesidad de estas ultimas.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna por su tamano inferior a 1 GB en Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio, segun la model card; compatible con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Arc-5.8-1B | 1,2 B | No disponible | Apache 2.0 | Hugging Face, GGUF | Derivado de Llama 3.2 1B Instruct via base heretic |
| Llama 3.2 1B Instruct | 1,2 B | 128k (segun documentacion publica de Meta) | Llama 3.2 Community License | Hugging Face, GGUF | Modelo original alineado de Meta |
| saidutta69/Llama-3.2-1B-Instruct-heretic | 1,2 B | No disponible | No disponible en la informacion | Hugging Face | Modelo base intermedio del que deriva Arc-5.8-1B |

La comparativa con otros modelos de 1B no puede completarse con datos de la informacion proporcionada; los datos de contexto de Llama 3.2 1B Instruct corresponden a documentacion publica de Meta y no a la ficha del modelo.

## Limitaciones y advertencias

- Modelo derivado de una base "heretic" no alineada: puede producir respuestas sin las salvaguardas habituales, con mayor riesgo en contenido sensible o de seguridad.
- Riesgo de alucinacion elevado por su tamano reducido (1,2 B) y por la ausencia de datos de evaluacion publicados.
- Idioma limitado al ingles; no se declara soporte de castellano ni de otros idiomas.
- Longitud de contexto no disponible; no se debe asumir la ventana de 128k de Llama 3.2 1B sin verificacion en el modelo base.
- Licencia Apache 2.0 declarada, pero el modelo base heretic podria tener condiciones propias no detalladas; conviene revisar la licencia del modelo base antes de uso comercial.
- Uso en ciberseguridad restringido a pruebas autorizadas; la model card lo indica expresamente.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: modelo muy reciente y sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ArtificialFrontiers/Arc-5.8-1B
- Modelo base: https://huggingface.co/saidutta69/Llama-3.2-1B-Instruct-heretic
