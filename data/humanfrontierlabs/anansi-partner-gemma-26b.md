# HumanFrontierLabs/Anansi-Partner-Gemma-26B

## Resumen

Anansi-Partner Gemma 26B es un experimento de investigacion publicado por Human Frontier Labs sobre el modelo base google/gemma-4-26B-A4B-it de Google. No es un fine-tune clasico: el autor combina una linea de sistema distinta ("You are a helpful partner." en lugar de "You are a helpful assistant.") con una edicion puntual de un vector de embedding de entrada que modifica como el modelo interpreta el marcador de rol al inicio de su respuesta. Los pesos del transformer, la tabla de tokens compartida y los pesos de salida no se alteran.

El paquete se distribuye como codigo de ejecucion local de un solo turno que carga una cuantizacion 4-bit fijada de Gemma 4 26B A4B IT y deriva el cambio de rol durante la carga. Esta pensado para comparar de forma controlada si un cambio minimo en la formulacion del rol produce diferencias observables en las respuestas, no para ofrecer un modelo con mejoras de rendimiento demostradas.

Su relevancia es metodologica: muestra una tecnica reproducible de edicion de embeddings sobre un modelo MoE de 26B parametros totales, verificada en una unica NVIDIA L4 con 31 capas y comprobaciones de reproduccion byte a byte sobre ocho situaciones cotidianas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Gemma 4 26B A4B IT); se edita un vector de embedding de entrada |
| Parametros totales | 26B (segun el nombre del modelo base) |
| Parametros activos | 4B (segun el sufijo A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF 4-bit (archivo Unsloth UD-Q4_K_M como unica configuracion validada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (runner y edicion de rol); MIT para las cabeceras de llama.cpp incluidas |
| Formato de pesos | GGUF (los pesos se descargan por separado durante la instalacion) |

## Arquitectura y entrenamiento

No hay entrenamiento ni fine-tune: no se actualizan pesos del transformer ni de la cabeza de salida. El cambio se aplica en dos capas distintas. Primero, la linea de sistema del prompt indica al modelo que actue como socio ("partner") en lugar de asistente. Segundo, se sustituye el vector de embedding correspondiente al marcador de rol al inicio de la respuesta por una version desplazada un 5% de la longitud original del marcador hacia la direccion de la diferencia entre "partner" y "assistant", calculada a partir de los propios embeddings de esos tokens. El modelo base es la version MoE de Gemma 4 con 26B parametros totales y 4B activos, del que no se detallan datos de entrenamiento en la informacion disponible.

La validacion realizada por el autor se limita a ocho situaciones cotidianas: con la edicion desactivada, las 16 respuestas coinciden token a token con las ejecuciones previas; con la edicion activada, las 16 empiezan con el mismo primer token que sus controles y divergen despues. En la comprobacion de la version portable, reinyectar el vector de rol original reproduce exactamente las puntuaciones de siguiente token de Gemma estandar, y sustituirlo las modifica en los 24 chequeos realizados.

## Capacidades

- Generacion de texto de un solo turno mediante un runner local incluido en el paquete.
- Herencia de las capacidades de Gemma 4 26B A4B IT, aunque el paquete no las documenta ni las evalua por separado.
- Ejecucion en CPU o con reparto de capas entre RAM y GPU (comprobado con 0, 10 y 31 capas en GPU).
- Comparacion controlada de variantes: la edicion de rol puede activarse o desactivarse en la misma copia de pesos cargada en memoria.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido en el paquete.

## Casos de uso

- Investigacion sobre prompt engineering y role prompting: permite comparar, con los mismos pesos y la misma ventana de contexto, el efecto de cambiar una sola linea de sistema frente a cambiar tambien el embedding del marcador de rol.
- Reproducibilidad de experimentos de edicion de embeddings: el paquete ofrece comprobaciones byte a byte sobre las mismas entradas, util para validar pipelines de evaluacion que apliquen modificaciones vectoriales.
- Docencia y divulgacion sobre interpretabilidad: sirve para explicar de forma tangible que un cambio en un vector de embedding altera las puntuaciones de siguiente token sin recalcular pesos.
- Exploracion de estilos conversacionales: util para estudiar como se percibe un tono colaborativo frente a uno de asistente en tareas de brainstorming o revision de ideas escritas.
- Despliegue en hardware modesto: al cargar una cuantizacion GGUF Q4_K_M y admitir ejecucion en CPU o con GPU unica de gama profesional (verificado en una NVIDIA L4), sirve para prototipos en entornos sin aceleradores multiples.
- Analsis de sesgos de rol: permite auditar si cambia la formulacion tambien cambia el sesgo de complacencia (aceptar suposiciones erroneas del usuario), terreno donde el propio autor advierte de riesgo.
- Base para replicar la tecnica en otros modelos: el metodo es especifico de Gemma, pero el codigo de edicion del vector de rol puede adaptarse a familias con marcadores de rol equivalentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas mediciones son las comprobaciones cualitativas descritas en la model card: 24 respuestas completadas naturalmente en una NVIDIA L4 sobre ocho situaciones, coincidencia token a token de 16 respuestas con la edicion desactivada y de 8 respuestas byte a byte en la reproduccion en una maquina nueva.

## Requisitos de hardware

- VRAM estimada: no se indica una cifra concreta; para un modelo MoE de 26B en GGUF UD-Q4_K_M el autor remite a la configuracion documentada en RUNNING.md y senala que depende del backend, del reparto de capas y de la longitud de contexto.
- GPU verificada: una NVIDIA L4 con las 31 capas descargadas en GPU. Tambien se valido con 0, 10 y 31 capas en GPU.
- GPU de consumo: no disponible; el paquete contempla ejecucion en CPU y reparto entre RAM y GPU, lo que abre la puerta a equipos sin GPU dedicada.
- Motores de despliegue: llama.cpp (cabeceras MIT incluidas) y el runner propio del paquete; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anansi-Partner Gemma 26B | 26B totales / 4B activos (modelo base) | no disponible | sin benchmarks publicados | Apache 2.0 (runner y edicion) | Hugging Face, 0 descargas |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | no disponible en esta ficha | condiciones de Gemma (no detalladas aqui) | Hugging Face, modelo base oficial |
| unsloth/gemma-4-26B-A4B-it-GGUF | 26B totales / 4B activos | no disponible | mismo modelo base cuantizado | heredada de Gemma | Hugging Face, cuantizaciones GGUF |
| Anansi-Partner (original, DeepSeek) | no disponible | no disponible | no disponible | Apache 2.0 segun el paquete actual | Hugging Face |

## Limitaciones y advertencias

- Alcance experimental: las pruebas se limitan a ocho mensajes y miden diferencias de formulacion, no mejoras de precision, seguridad o alineacion.
- El propio autor advierte de que un tono cooperativo puede acompanar una suposicion erronea; conviene verificar lo que el modelo infiere antes de actuar sobre sus sugerencias.
- No se ha realizado evaluacion especifica de seguridad o alineacion sobre las variantes Gemma.
- Los resultados dependen de la plantilla de conversacion, la cuantizacion y los parametros de muestreo; otras configuraciones pueden producir respuestas distintas.
- La edicion del embedding es especifica de Gemma y actua sobre el marcador de rol al inicio de la respuesta; no se garantiza su traslado directo a otros modelos.
- Sesgos conocidos, idiomas soportados, longitud de contexto y comportamientos multilingues no estan documentados en la informacion disponible.
- Riesgo de alucinacion: no se evaluo en este paquete; hay que asumir el comportamiento y los riesgos del modelo base.
- Restricciones licenciares: la edicion y el runner son Apache 2.0, las cabeceras de llama.cpp son MIT, pero los pesos descargados proceden de Unsloth y de Google Gemma 4, por lo que deben revisarse sus terminos especificos antes de uso comercial.
- Es un paquete de investigacion con un solo turno; no incorpora memoria conversacional ni herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HumanFrontierLabs/Anansi-Partner-Gemma-26B
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Cuantizacion GGUF: https://huggingface.co/unsloth/gemma-4-26B-A4B-it-GGUF
- Experimento original Anansi-Partner: https://huggingface.co/HumanFrontierLabs/Anansi-Partner
- Motor de inferencia llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentacion de uso (referenciada en la model card): RUNNING.md
- Licencias y revisiones de origen (referenciadas): LICENSE, LICENSE.llama.cpp, NOTICE.md
