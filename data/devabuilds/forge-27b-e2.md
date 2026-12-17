# devabuilds/forge-27B-E2

## Resumen

forge-27B-E2 es un adaptador de decisión sobre el modelo base torchcast-ai/torchcast-decision-31b, publicado por el usuario devabuilds bajo licencia Apache 2.0. No es un modelo generativo al uso: devuelve probabilidades sobre un conjunto de opciones, respuestas binarias o valoraciones ordinales, sin generar justificación textual. Su propósito es servir como cabecera de clasificación y toma de decisiones en tareas donde se necesita una distribución de probabilidad calibrada sobre alternativas, no texto libre.

Técnicamente, el decodificador contiene 26.810.761.472 parámetros, incluyendo una readout restringida, y se obtiene a partir del modelo padre eliminando los bloques originales con índices [37, 38, 44, 45, 46, 47, 48, 50] (contados desde cero). En tiempo de carga se pliegan 10.379.264 coeficientes de adaptador de rango 16 en pesos BF16, sin rama de inferencia separada. El motor final almacena 26.810.761.475 valores, incluyendo temperaturas ajustadas y parámetros opcionales de matcher.

Su relevancia es limitada pero específica: cubre un nicho de modelos de decisión offline con interfaz JSON Lines, soporte multilingüe declarado en las etiquetas y una política de decisión explícita (un ganador binario no empatado recibe al menos 0,801 de probabilidad por defecto). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB, lo que sugiere que los pesos no están alojados en el propio repositorio o no son accesibles públicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador transformer derivado de torchcast-decision-31b con adaptador de rango 16 plegado en BF16; bloques eliminados [37, 38, 44, 45, 46, 47, 48, 50] |
| Parametros totales | 26.810.761.472 (26,8 B) en el decodificador, incluyendo la readout restringida |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (el renderer del padre trunca entradas superiores) |
| Tipos de cuantizacion | No disponible (el adaptador se pliega en BF16; no se documentan cuantizaciones GGUF/INT8/INT4) |
| Idiomas soportados | Multilingüe segun etiquetas del repo; lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint PyTorch con loader propio (no es un checkpoint PEFT estandar); requiere el repositorio padre fijado a la revision 9f59dd971a096d7082690a5cda5aa63561473fc9 |

## Arquitectura y entrenamiento

El modelo es un decodificador transformer con una readout restringida que produce distribuciones sobre opciones, respuestas binarias o escalas ordinales. No genera texto libre ni razonamiento. Sobre el modelo padre torchcast-decision-31b se aplica un adaptador de rango 16 con 10.379.264 coeficientes que se pliegan en los pesos BF16 en tiempo de carga, de modo que en inferencia no existe una rama adicional. El loader verifica el padre y el adaptador antes de aplicar las actualizaciones, y el motor final almacena 26.810.761.475 valores incluyendo temperaturas ajustadas y parámetros opcionales de matcher.

El entrenamiento de la actualización seleccionada usó 2.048 ejemplos de una ejecución con semilla 541. La pérdida emparejada compara cambios en las probabilidades de decisión y en los objetivos cuando cambia la evidencia. Cuando se empleó supervisión de estado intermedio, esta se elimina en inferencia. La selección y el ajuste de temperaturas usan partes distintas de un conjunto de desarrollo. Las fuentes de entrenamiento incluyen material escrito filtrado de DecisionBank, decisiones sintéticas, MASSIVE, Amazon Shopping Queries y ejemplos de entrenamiento de When2Call. El repositorio no incluye esos datasets.

## Capacidades

- Clasificación y toma de decisiones: devuelve probabilidades sobre un conjunto de opciones definido por el usuario (tipo `choice`), respuestas binarias y valoraciones ordinales.
- Interfaz JSON Lines: entrada con `state` y `question` (con `type`, `instructions` y `criteria`), salida con forecasts brutos, probabilidades entregadas y recuento de tokens.
- Política de decisión explícita: por defecto, un ganador binario no empatado recibe al menos 0,801 de probabilidad; puede desactivarse con `--forecast` o `commit=False` para obtener probabilidades sin proyectar.
- Soporte multilingüe declarado en las etiquetas del repositorio, aunque sin lista de idiomas publicada.
- Ejecución offline tras descargar el repositorio y el padre fijado por revisión, con verificación de integridad mediante SHA256SUMS.
- CUDA graphs habilitados para peticiones cortas, desactivables con `--eager`.
- No genera justificación textual ni razonamiento paso a paso.
- No soporta tool calling ni function calling de forma documentada.
- No soporta agentes multi-paso de forma nativa; el propio autor indica usar una petición cada vez.
- Límite de 26 opciones por petición; más de 26 requiere grupos solapados y pasadas adicionales.

## Casos de uso

- Clasificación de tickets de soporte: dada una descripción de estado y un conjunto de criterios (por ejemplo, reembolso frente a cambio), el modelo devuelve la probabilidad de cada categoría. Es adecuado porque su readout está diseñada para distribuciones sobre opciones cerradas y no requiere generar texto.
- Enrutamiento de consultas en atención al cliente: con `question.type` binario o de elección, se puede decidir si una consulta va a un departamento u otro, aprovechando la política de decisión con umbral mínimo de 0,801 para casos binarios no empatados.
- Moderación y etiquetado ordinal: para valoraciones en escala (por ejemplo, gravedad de una incidencia), el modelo produce ratings ordinales, útil en pipelines de triaje donde se necesita una puntuación calibrada y no una explicación.
- Evaluación de evidencia en tareas de razonamiento: la pérdida de entrenamiento compara cambios de probabilidad cuando cambia la evidencia, por lo que el modelo puede usarse para medir si una nueva evidencia desplaza la decisión en un conjunto de opciones.
- Investigación en calibración: al exponer probabilidades brutas (`--forecast`) y probabilidades proyectadas, permite estudiar el efecto de la política de decisión sobre la calibración en conjuntos de desarrollo propios.
- Procesamiento por lotes offline: la interfaz JSON Lines y la ejecución sin red tras la descarga lo hacen adecuado para pipelines batch en entornos sin conectividad, con una petición cada vez.
- Evaluación con harness JevBench: el autor documenta `serve.load(parent_path)` y `run(task)` para usar el adaptador con el harness de evaluación instalado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor advierte explícitamente de que las puntuaciones públicas no pueden establecer un ranking sobre elementos sellados, y que se inspeccionaron ejemplos de evaluación públicos heredados durante el desarrollo.

## Requisitos de hardware

- VRAM estimada: el autor indica como configuración prevista una única GPU de 80 GB o dos GPU de 40 GB. Con 26,8 B parámetros en BF16, el peso ronda los 53,6 GB, más overhead de activaciones y CUDA graphs.
- GPU recomendadas: A100 80 GB, H100 80 GB, o pares de A100/A6000/L40S de 40 GB.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs de 16 GB en BF16 sin cuantización, y no se documentan formatos cuantizados.
- Despliegue: loader propio del repositorio (`serve.py`) con `requirements.txt`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que el tiempo depende del hardware, la longitud y el warm-up, y recomienda una petición cada vez.
- CUDA graphs activados para peticiones cortas; `--eager` para desactivarlos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| forge-27B-E2 | 26,8 B | 16.384 tokens | Decision / clasificacion con probabilidades | Apache 2.0 | Repo con 0 descargas; pesos no alojados (0.0 GB) |
| torchcast-ai/torchcast-decision-31b (padre) | No disponible | No disponible | Decision / clasificacion | No disponible en la informacion | Requerido como dependencia fijada por revision |
| Alternativas de clasificacion tipo encoder (p. ej. familia BERT/RoBERTa) | 0,1-0,4 B tipico | 512 tokens tipico | Clasificacion supervisada | Variable | Ampliamente disponible |

No se dispone de datos de benchmarks ni de comparativas publicadas por el autor frente a otros modelos de decision. La comparativa con encoders clasicos es estructural (tamaño y contexto), no de rendimiento.

## Limitaciones y advertencias

- No genera justificacion ni razonamiento: solo devuelve probabilidades sobre opciones, respuestas binarias o ratings ordinales.
- La politica de decision por defecto (minimo 0,801 para ganador binario no empatado) puede empeorar la calibracion; para probabilidades sin proyectar hay que usar `--forecast` o `commit=False`.
- Entradas superiores a 16.384 tokens se truncan mediante el renderer del padre.
- Mas de 26 opciones requieren grupos solapados y pasadas adicionales.
- Recomendacion de una peticion cada vez; no esta pensado para alto throughput concurrente.
- Las fuentes de entrenamiento contienen errores y su cobertura es desigual (DecisionBank, decisiones sinteticas, MASSIVE, Amazon Shopping Queries, When2Call).
- Se inspeccionaron ejemplos de evaluacion publicos heredados durante el desarrollo; el filtrado no descarta todas las parafrasis ni la exposicion previa a traves del padre.
- El adaptador no es un checkpoint PEFT estandar y requiere el loader propio del repositorio; no funciona con herramientas PEFT genericas.
- Requiere descargar el repositorio padre fijado a una revision concreta y verificar SHA256SUMS; sin el padre el adaptador no es utilizable.
- El repositorio figura con 0.0 GB de tamano y 0 descargas, lo que sugiere que los pesos pueden no estar disponibles publicamente; conviene verificar antes de planificar su uso.
- No se declara afiliacion ni respaldo por parte de los creadores del padre ni de los publicadores de benchmarks.
- Idiomas soportados: solo se declara "multilingual" en las etiquetas, sin lista concreta ni evaluacion por idioma.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/devabuilds/forge-27B-E2
- Modelo padre (revision fijada): https://huggingface.co/torchcast-ai/torchcast-decision-31b/tree/9f59dd971a096d7082690a5cda5aa63561473fc9
- Dataset DecisionBank: https://huggingface.co/datasets/jgeuter/DecisionBank
- Dataset MASSIVE: https://huggingface.co/datasets/AmazonScience/massive
- Dataset Amazon Shopping Queries (ESCI): https://github.com/amazon-science/esci-data
- Dataset When2Call: https://huggingface.co/datasets/nvidia/When2Call
