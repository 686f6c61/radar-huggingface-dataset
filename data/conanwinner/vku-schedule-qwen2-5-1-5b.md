# conanWinner/vku-schedule-qwen2.5-1.5b

## Resumen

VKU Schedule – Qwen2.5-1.5B es un ajuste fino del modelo Qwen/Qwen2.5-1.5B-Instruct desarrollado por el usuario conanWinner, orientado a una tarea muy concreta: convertir peticiones de horario académico escritas en vietnamita por estudiantes de la universidad VKU en objetos JSON v2 estructurados, que después consume un motor automático de generación de horarios. No es un modelo de propósito general, sino un componente especializado de un pipeline de planificación, entrenado para emitir exclusivamente un objeto JSON válido sin explicaciones ni formato Markdown.

El modelo parte de la arquitectura transformer decoder-only de Qwen2.5 en su variante de 1.500 millones de parámetros (1.543.714.304 pesos reales en safetensors), con un ajuste LoRA de rango 32 fusionado en los pesos base. La especialización es deliberadamente estrecha: un único idioma de entrada (vietnamita), un dominio cerrado (restricciones de horario: sesiones, días, profesores, aulas, relaciones de orden entre asignaturas) y un formato de salida fijo (JSON v2). La licencia Apache 2.0 heredada del modelo base permite uso comercial sin restricciones adicionales.

Su relevancia práctica reside en que demuestra un patrón habitual en producción: usar un modelo pequeño y barato (capaz de ejecutarse en una GPU de consumo) para una tarea de extracción estructurada, reservando modelos mayores para tareas abiertas. El autor publica métricas internas de validación (76 % de acierto exacto de conjunto en 50 frases de test, Atom F1 de 0,936) y una latencia medida de 4,7 segundos en una GTX 1650, lo que sitúa al modelo en el rango de viabilidad para uso interactivo o por lotes en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste LoRA r=32 fusionado en los pesos base |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-1.5B-Instruct; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible en la model card; el autor entrena y publica en fp16 y menciona `dtype="auto"` en el ejemplo de uso |
| Idiomas soportados | vietnamita (vi) para la tarea objetivo; el modelo base Qwen2.5 es multilingüe, pero el ajuste está orientado solo a vietnamita |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del instructivo Qwen2.5-1.5B, un transformer decoder-only denso con atención causal estándar. El entrenamiento se realizó con LoRA de rango 32, tasa de aprendizaje 0,0001, 3 épocas y precisión fp16, y los adaptadores se fusionaron posteriormente en el modelo base, de modo que el repositorio contiene pesos completos listos para inferencia directa sin cargar adaptadores adicionales. No se documenta uso de RLHF ni DPO; el objetivo es una imitación de formato y extracción de restricciones, no una alineación conversacional general.

Los datos de entrenamiento son frases sintéticas generadas por script a partir de un libro de trabajo con 38 tipos de restricciones, complementadas con reescrituras realizadas por un LLM. La versión `main` (R4) añade frases reescritas, tecnolecto juvenil vietnamita (teencode), abreviaturas de nombres de asignaturas y nombres sin diacríticos. El conjunto de datos de entrenamiento no se publica y, según el autor, las frases gold de test no se usaron para generarlo. La innovación técnica destacable no está en la arquitectura sino en el contrato de salida: el modelo debe emitir un único objeto JSON v2 con claves `prefer`, `avoid`, `limit`, `relation`, `scope`, `level` y `unsupported`, copiando literalmente nombres de asignaturas y profesores tal como los escribe el estudiante (la normalización contra el catálogo se delega a la aplicación posterior).

## Capacidades

- Extracción de restricciones de horario desde lenguaje natural vietnamita y serialización a JSON v2 con esquema fijo.
- Codificación de restricciones de preferencia y evitación sobre sesión (mañana/tarde), día de la semana, profesor, zona y franja horaria.
- Restricciones cuantitativas (`limit`): número máximo de días, asignaturas por día o sesiones consecutivas.
- Relaciones de orden entre asignaturas (`relation: before`).
- Ámbito de aplicación de una restricción (`scope`) limitado a un día o a una asignatura concreta.
- Niveles de prioridad (`must`, `high`) sobre las restricciones emitidas.
- Canal explícito de elementos no representables: las peticiones fuera del esquema se copian literalmente en el array `unsupported` en lugar de inventar una codificación.
- Manejo de entrada ruidosa: tecnolecto, abreviaturas de asignaturas y nombres de profesor sin diacríticos o incompletos, con copia literal del texto del estudiante.
- Salida determinista: decodificación greedy configurada en `generation_config.json`, con parada en el token de fin de turno de Qwen.
- No soporta tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido; el ejemplo de uso desactiva explícitamente el modo thinking del chat template.

## Casos de uso

- Planificación automática de horarios universitarios: el modelo actúa como primera etapa de un pipeline que transforma la petición libre del estudiante en restricciones JSON que consume un solver; su formato de salida fijo elimina la necesidad de parsear lenguaje natural en el motor de planificación.
- Asistente conversacional de matrícula: integrado en un chatbot de la universidad, permite que el estudiante exprese sus preferencias en lenguaje coloquial y el sistema las traduzca a parámetros operativos antes de mostrar propuestas de horario.
- Normalización de peticiones en lote: procesamiento por lotes de formularios o correos de estudiantes para extraer restricciones estructuradas antes de una campaña de asignación de plazas, con la ventaja de que el modelo cabe en una GPU de consumo.
- Enrutado de peticiones no soportadas: el array `unsupported` permite derivar a un humano o a un formulario las solicitudes que el esquema no cubre (por ejemplo, requisitos de infraestructura del aula), lo que facilita un flujo de escalado controlado.
- Prototipado rápido de sistemas de restricciones: al ser un modelo pequeño con licencia Apache 2.0, sirve como referencia para equipos que quieran replicar el patrón de extracción estructurada en otros dominios (reservas, citas, logística) antes de invertir en modelos mayores.
- Validación de esquemas en CI: el JSON de salida se puede validar con un esquema y usarse en pruebas automatizadas del motor de horarios, con casos de regresión construidos a partir de las frases gold del propio autor.
- Despliegue en entornos con hardware limitado: con 1.500 millones de parámetros y fp16, el modelo se ejecuta en tarjetas de gama media y baja, lo que permite ofrecer el servicio sin infraestructura de centro de datos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (ronda R4). Las cifras de acierto se calculan tras un postprocesado del JSON (corte tras el primer objeto y normalización de valores) y "correcto" significa que el objeto JSON completo coincide con la referencia.

| Metrica | Resultado |
|---|---|
| Gold dev (30 frases), acierto exacto | 80 % |
| Gold test (50 frases), acierto exacto | 76 % |
| Intervalo de confianza al 95 % (test) | 64–88 % |
| Frases largas de test resueltas | 12/19 |
| Atom F1 (test) | 0,936 |
| Test de 2.867 frases, exactitud de conjunto (set-exact) | 0,950 |
| Frases con tecnolecto, abreviaturas y nombres sin diacríticos (40 frases), entrada directa | 88 % |
| Mismas 40 frases, tras normalizar tecnolecto a texto plano | 95 % |
| Latencia (GTX 1650, medida en la ronda R2) | 4,7 s |

El propio autor advierte que el conjunto de 50 frases de test es pequeño (de ahí el intervalo amplio) y que las dos cifras sobre frases ruidosas son optimistas porque parte de sus errores se revisaron antes de construir los datos de R4. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 4 y 6 GB según longitud de contexto y lote.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,6 GB de pesos; en 4 bits, alrededor de 0,9 GB. El autor no publica versiones GGUF ni cuantizadas, por lo que habría que generarlas.
- GPU de consumo: cabe con holgura en una GTX 1650 (el autor midió 4,7 s de latencia), RTX 3060, RTX 4060, RTX 4090 y similares; también en GPUs integradas con suficiente memoria compartida, aunque con mayor latencia.
- GPU de centro de datos: A100, H100 y L40S sobredimensionadas para este modelo; su uso tendría sentido solo para servir muchos flujos concurrentes con vLLM o TGI.
- Opciones de despliegue: transformers con `device_map="auto"` (ejemplo oficial de la model card), vLLM o TGI para serving con batching continuo, llama.cpp u Ollama tras convertir los pesos a GGUF (no se proporcionan conversiones oficiales).
- Latencia y throughput: 4,7 s por petición en GTX 1650 con decodificación greedy y hasta 640 tokens nuevos; en GPUs modernas la latencia debería reducirse de forma sustancial, aunque no se publican cifras.

## Comparativa con modelos similares

El autor mantiene una familia de cinco modelos entrenados con los mismos datos y receta, lo que permite una comparación directa dentro del mismo proyecto.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| vku-schedule-qwen2.5-1.5b (este) | 1.543.714.304 | no disponible | Apache 2.0 | 76 % exacto en test, Atom F1 0,936 |
| vku-schedule-qwen2.5-0.5b | ~0,5 B | no disponible | Apache 2.0 | Misma receta, menor coste y presumiblemente menor precisión; sin métricas en la información disponible |
| vku-schedule-qwen3-0.6b | ~0,6 B | no disponible | Apache 2.0 | Variante sobre Qwen3; sin métricas en la información disponible |
| vku-schedule-qwen3.5-0.8b | ~0,8 B | no disponible | Apache 2.0 | Variante sobre Qwen3.5; sin métricas en la información disponible |
| vku-schedule-vit5-base | ~0,2 B (encoder-decoder) | no disponible | no disponible | Enfoque seq2seq alternativo; sin métricas en la información disponible |

Frente a alternativas genéricas de extracción estructurada (por ejemplo, un Qwen2.5-1.5B-Instruct sin ajustar con prompt e instrucciones de esquema), este modelo ofrece un formato de salida más estable y un manejo explícito del canal `unsupported`, a costa de perder generalidad y quedar atado al dominio VKU. No se dispone de comparaciones numéricas con esos modelos genéricos en la información proporcionada.

## Limitaciones y advertencias

- Dominio cerrado: solo cubre el contexto de horarios de VKU (asignaturas, zonas, sesiones, franjas); las frases fuera de ese ámbito pueden producir JSON incorrecto.
- Idioma único: está entrenado para vietnamita; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Errores conocidos: omisión de restricciones por asignatura en frases largas y delimitación imprecisa del array `unsupported`.
- Riesgo de alucinación de restricciones: al ser un modelo generativo, puede emitir claves o valores plausibles pero no presentes en la petición; el autor recomienda validar el JSON contra un esquema y disponer de un plan de contingencia cuando el JSON esté malformado.
- Métricas con muestra pequeña: el test gold tiene 50 frases y el intervalo de confianza es amplio (64–88 %); las cifras de frases ruidosas (88 % y 95 %) son optimistas según el propio autor.
- Datos de entrenamiento no publicados: no es posible auditar la composición exacta del corpus sintético ni reproducir el entrenamiento.
- Normalización delegada: el modelo copia literalmente nombres de asignaturas y profesores; el mapeo al catálogo oficial debe hacerlo la aplicación, lo que introduce un punto de fallo adicional.
- Contexto no documentado: la model card no confirma la longitud de contexto efectiva del ajuste; conviene asumir la del modelo base y probar con peticiones representativas.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct conserva su propia licencia; conviene revisar sus términos antes de redistribuir.
- Sin soporte de tool calling ni de agentes: no debe usarse como orquestador de herramientas ni como modelo conversacional general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/conanWinner/vku-schedule-qwen2.5-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Variante Qwen3-0.6B: https://huggingface.co/conanWinner/vku-schedule-qwen3-0.6b
- Variante Qwen2.5-0.5B: https://huggingface.co/conanWinner/vku-schedule-qwen2.5-0.5b
- Variante Qwen3.5-0.8B: https://huggingface.co/conanWinner/vku-schedule-qwen3.5-0.8b
- Variante ViT5-base: https://huggingface.co/conanWinner/vku-schedule-vit5-base
