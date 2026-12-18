# maxoven/decomp-validators-qwen3.5-4b

## Resumen

Los validadores de descomposiciones en microservicios son una familia de clasificadores de secuencia de 4.000 millones de parametros, obtenidos por ajuste fino con LoRA sobre Qwen3.5-4B y sobre el checkpoint OpenJev, publicados por el autor maxoven como artefacto de su tesis de master en la LUT University. Resuelven un paso concreto de una migracion de monolito a microservicios: decidir si una clase Java pertenece a un microservicio dado y cual de los servicios candidatos encaja mejor con ella.

El repositorio contiene cuatro variantes en formato `transformers` (pesos fusionados en bfloat16, 9,1 GB cada una) que se usan como verificadores NLI con tres etiquetas (contradiccion, implicacion, neutral). La relevancia practica esta en que sustituyen a un LLM generativo en la fase de validacion de una descomposicion: el modelo puntua cada par (clase, servicio) de forma determinista, calibrada y sin generacion de texto, con una precision superior al 92 % en la tarea binaria y un top-1 del 93,3 % en la tarea de eleccion.

El contexto de aplicacion es el proyecto `decomp-verify`, una herramienta de linea de comandos que asigna clases de un proyecto Java a una lista de microservicios definida por el usuario, con una confianza por clase. La arquitectura base es Qwen3.5-4B; la longitud de contexto nativa del modelo base no se detalla en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-4B) con cabeza de clasificacion de secuencia de 3 clases |
| Parametros totales | Aproximadamente 4.000 millones (modelo base Qwen3.5-4B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos publicados estan en bfloat16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato `transformers`, LoRA fusionada, bfloat16, 9,1 GB por variante) |

## Arquitectura y entrenamiento

Cada variante es un clasificador de secuencia derivado de un modelo causal de 4B al que se le anade una cabeza de tres clases (0 = contradiccion, 1 = implicacion, 2 = neutral). El ajuste se hace con LoRA de rango 16, alpha 32 y dropout 0,05 sobre las proyecciones de atencion y MLP, con la cabeza entrenada por completo, tasa de aprendizaje 1e-4, schedule coseno, una epoca y semilla 0, sobre una unica NVIDIA GH200. En las variantes `-v2` la cabeza se inicializa de nuevo (fresh 3-way head); en las variantes sobre OpenJev se parte del checkpoint `qwen3.5-4b-nli-v5`.

Los datos son pares (clase, servicio) extraidos de proyectos Java de codigo abierto, donde cada modulo de build con fuentes propias cuenta como un servicio. El primer conjunto comprende 33 proyectos seleccionados del dataset de d'Aragona et al. (MSR 2024, CC BY 4.0), con 8.415 pares; el segundo anade 120 proyectos localizados con la API de busqueda de GitHub (Java, licencia reconocida, al menos 30 estrellas), hasta 48.046 pares de 153 proyectos, 28 de ellos reservados para validacion. Cada par genera tres filas: la pregunta si/no con ambas hipotesis y una pregunta de eleccion; en las variantes `-v2` las opciones de la pregunta de eleccion se formulan de tres maneras distintas (nombre del servicio, "The X microservice.", nombre con clases miembro). Ninguna de las diez aplicaciones de test esta en los datos de entrenamiento. El primero de los conjuntos requirio 758 pasos (unos 40 minutos) y el segundo 4.218 pasos (unas 4 horas), conservandose el paso con mejor puntuacion de validacion (2.400 para `openjev4b-lora-v2` y 2.800 para `qwen4b-lora-v2`).

El formato de entrada es `Premise: {premise}\nHypothesis: {hypothesis}` con padding a la derecha y lectura de la clase en el ultimo token no de relleno. La premisa describe el microservicio candidato (nombre, clases miembro, el resto de servicios) y aporta el esqueleto de la clase (nombre, anotaciones, campos y firmas de metodos) con el nombre de paquete eliminado. La probabilidad de una opcion se obtiene normalizando P(implicacion) sobre las opciones, igual que en OpenJev.

## Capacidades

- Clasificacion NLI de tres clases (contradiccion, implicacion, neutral) sobre pares premisa-hipotesis en ingles.
- Verificacion binaria si/no de si una clase Java pertenece a un microservicio concreto.
- Eleccion entre varios microservicios candidatos para una clase dada (tarea de seleccion con top-1).
- Asignacion completa de las clases de un proyecto Java a una lista de servicios mediante `decomp-verify assign`, con confianza por clase y deteccion de clases dudosas.
- Puntuacion calibrada: el error de calibracion esperado (ECE) de las mejores variantes esta entre 0,044 y 0,068.
- Inferencia determinista sin generacion de texto, lo que permite ejecutar la validacion sin un LLM en el bucle.
- No dispone de tool calling, modo de razonamiento, vision, audio ni capacidades de agente; es un clasificador, no un generador.

## Casos de uso

- Validacion de una descomposicion propuesta por un LLM: tras pedir a un modelo generativo un reparto de clases en microservicios, este clasificador puntua cada par (clase, servicio) y marca las asignaciones con baja confianza para revision humana.
- Planificacion de migraciones de monolito a microservicios: `decomp-verify assign` recorre las clases de un proyecto Java y las reparte entre los servicios definidos en `services.json`, dando una propuesta inicial revisable.
- Auditoria de arquitecturas existentes: dado un conjunto de servicios con sus clases conocidas, el modelo comprueba si las clases restantes encajan mejor en otro servicio, lo que senala posibles fronteras mal trazadas.
- Integracion en pipelines de CI: la inferencia es una clasificacion de secuencia corta y determinista, por lo que puede ejecutarse como paso de validacion arquitectonica en cada pull request, con umbrales de confianza configurables.
- Investigacion sobre verificacion de salidas de LLM: el artefacto incluye los datos de entrenamiento, los logs y los resultados de la tesis, lo que permite reproducir la comparacion entre un verificador pequeno calibrado y un LLM generativo.
- Clasificacion de codigo con etiquetas semanticas: el mismo formato premisa-hipotesis admite otras tareas de clasificacion de fragmentos de codigo Java (por ejemplo, asignar clases a modulos o paquetes) siempre que se reformule la hipotesis.
- Filtrado previo en herramientas de refactorizacion: antes de mover una clase entre modulos, el modelo puede estimar la probabilidad de que pertenezca al modulo destino y evitar cambios con poca evidencia.

## Benchmarks y rendimiento

Evaluacion sobre diez aplicaciones Java con descomposicion de referencia hecha por personas (cuatro de Wang et al., ASE 2024 y seis de Su et al., ASE 2026), solo esqueleto y paquete oculto. Preguntas individuales: 6.758 pares si/no y 1.091 tareas de eleccion (las opciones listan las clases miembro de cada servicio de referencia).

| Modelo | AUROC | Accuracy | F1 | ECE | Choice top-1 |
|---|---|---|---|---|---|
| OpenJev 4B as released | 0,955 | 0,899 | 0,775 | 0,091 | 0,895 |
| `openjev4b-lora` | 0,971 | 0,911 | 0,801 | 0,068 | 0,897 |
| `qwen4b-lora` | 0,975 | 0,937 | 0,844 | 0,044 | 0,326 |
| `openjev4b-lora-v2` | 0,952 | 0,858 | 0,715 | 0,128 | 0,919 |
| `qwen4b-lora-v2` | 0,975 | 0,922 | 0,813 | 0,065 | 0,933 |

Asignacion completa con `decomp-verify assign`, proporcion de clases que acaban en un servicio de referencia (1.091 clases; con tres clases conocidas por servicio, 949 clases restantes):

| Modelo | Servicios dados solo por nombre | Tres clases conocidas por servicio |
|---|---|---|
| OpenJev 4B as released | 0,778 | 0,763 |
| Qwen3.5-4B sin ajuste (respuesta leida de los logits) | 0,796 | 0,838 |
| `openjev4b-lora` | 0,801 | 0,821 |
| `qwen4b-lora` | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |

El resto de filas de la segunda tabla no aparece en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 9 GB de memoria para los pesos en bfloat16, segun indica la model card; el entrenamiento se realizo en una NVIDIA GH200.
- GPU recomendadas: cualquier GPU con al menos 9-10 GB de VRAM util. Una RTX 4090 (24 GB) o una A100/H100 permiten ejecutar holgadamente la inferencia y procesar lotes mayores.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090). No se documentan variantes cuantizadas para GPUs de 8 GB o menos.
- Opciones de despliegue: la model card documenta `transformers` (`AutoModelForSequenceClassification` con `subfolder`) y la herramienta `decomp-verify` con el extra `[assign]`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un clasificador de secuencia, las rutas de servidor de generacion no son directamente aplicables.
- Latencia y throughput: no disponibles. Se conoce el coste de entrenamiento (758 pasos en unos 40 minutos y 4.218 pasos en unas 4 horas sobre una GH200), no el de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (si/no) | Choice top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `qwen4b-lora-v2` | ~4B | No disponible | 0,922 | 0,933 | Apache-2.0 | Hugging Face, carpeta del repo |
| `openjev4b-lora-v2` | ~4B | No disponible | 0,858 | 0,919 | MIT (checkpoint base) | Hugging Face, carpeta del repo |
| `qwen4b-lora` | ~4B | No disponible | 0,937 | 0,326 | Apache-2.0 | Hugging Face, carpeta del repo |
| `openjev4b-lora` | ~4B | No disponible | 0,911 | 0,897 | MIT (checkpoint base) | Hugging Face, carpeta del repo |
| OpenJev 4B as released | ~4B | No disponible | 0,899 | 0,895 | MIT | Hugging Face (`AlexWortega/openjev`) |
| Qwen3.5-4B sin ajuste | ~4B | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face (`Qwen/Qwen3.5-4B`) |

La comparativa se limita a las variantes del propio repositorio y a sus modelos base, porque la informacion disponible no incluye otros verificadores de descomposiciones. El dato mas llamativo es la caida de `qwen4b-lora` en la tarea de eleccion (top-1 de 0,326 frente a 0,933 de la variante `-v2`), que la model card atribuye a que falla cuando las opciones son largas; la version `-v2`, entrenada con opciones de tres formulaciones distintas, corrige ese comportamiento.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo solo se ha entrenado y evaluado en la tarea de asignar clases Java a microservicios; fuera de ese formato premisa-hipotesis su comportamiento no esta caracterizado.
- Solo ingles: el campo `language` declara unicamente `en`, y las plantillas de hipotesis estan en ingles.
- Riesgo de alucinacion bajo en sentido generativo (no produce texto libre), pero puede emitir asignaciones erroneas con confianza alta; la model card recomienda usar la confianza por clase y revisar las clases marcadas como dudosas.
- `qwen4b-lora` (primera version) falla cuando las opciones de la pregunta de eleccion son largas; para la asignacion por defecto se recomienda `qwen4b-lora-v2`.
- La variante `openjev4b-lora-v2` tiene peor calibracion (ECE 0,128) y peor F1 (0,715) que las demas, aunque mantiene un top-1 alto en eleccion (0,919).
- Dependencia de la calidad de la premisa: el resultado depende del esqueleto de la clase y de la descripcion de los servicios; con servicios definidos solo por nombre el rendimiento baja (0,778-0,801 frente a 0,821-0,838 con tres clases conocidas).
- El codigo fuente de los proyectos de entrenamiento no se distribuye en el repositorio, aunque los datos derivados y los logs si.
- Licencia Apache-2.0 en el repositorio; las variantes basadas en OpenJev heredan las condiciones del checkpoint MIT de origen.
- El repositorio ocupa 36,3 GB porque contiene las cuatro variantes completas; hay que descargar solo la carpeta necesaria mediante `subfolder`.
- El numero de descargas y de likes es cero en el momento de la consulta, lo que indica que es un artefacto de tesis sin adopcion contrastada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxoven/decomp-validators-qwen3.5-4b
- Codigo, datos y resultados de los experimentos: https://github.com/Maxoven/decomp-verify
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base OpenJev: https://huggingface.co/AlexWortega/openjev
