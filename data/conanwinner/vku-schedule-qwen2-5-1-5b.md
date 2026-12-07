# conanWinner/vku-schedule-qwen2.5-1.5b

## Resumen

El modelo `conanWinner/vku-schedule-qwen2.5-1.5b` es un ajuste fino supervisado de Qwen2.5-1.5B-Instruct, desarrollado por el usuario conanWinner, orientado a una única tarea: convertir peticiones en vietnamita de horarios académicos de estudiantes en objetos JSON estructurados que alimentan un motor de planificación automática. El modelo resuelve el problema de traducción de lenguaje natural a restricciones formales (preferencias, evitaciones, límites y relaciones entre asignaturas) en el contexto de la Universidad de VKU.

Técnicamente se trata de un transformer decoder-only de la familia Qwen2, con 1.543.714.304 parámetros y una ventana de contexto heredada del modelo base (32.768 tokens en Qwen2.5-1.5B-Instruct, aunque no se documenta explícitamente en la model card). El ajuste se realizó con LoRA de rango 32, learning rate 0,0001, 3 épocas y precisión fp16, con los adaptadores fusionados en el modelo final. La licencia es Apache 2.0 y el idioma declarado es exclusivamente vietnamita.

Su relevancia radica en el enfoque: un modelo pequeño (1.5B) especializado en salida estructurada JSON con esquema versionado, con métricas de exactitud reportadas sobre conjuntos gold y una comparativa interna con otras cuatro variantes del mismo proyecto (Qwen3-0.6B, Qwen2.5-0.5B, Qwen3.5-0.8B y ViT5-base). Es un caso representativo de destilación de tareas acotadas sobre modelos compactos desplegables en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino LoRA r=32 fusionado |
| Parámetros totales | 1.543.714.304 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantización | fp16 (2.944 MB), fp32 para CPU, GGUF 8-bit en repo separado (1.570 MB) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con atención causal estándar. Sobre esa base se aplicó un ajuste fino supervisado con LoRA de rango 32, learning rate 0,0001, 3 épocas y precisión fp16, con los adaptadores posteriormente fusionados en los pesos del modelo. No se documenta el uso de RLHF, DPO ni ninguna técnica de alineación adicional más allá del ajuste supervisado.

Los datos de entrenamiento no se publican: la model card indica que se compone de peticiones sintéticas generadas por script cubriendo 38 tipos de restricciones, junto con reformulaciones escritas por un LLM y, en la versión R4, frases con teencode, abreviaturas de asignaturas y nombres sin diacríticos. El conjunto de test gold no se empleó para generar datos de entrenamiento. La innovación principal no es arquitectónica sino de diseño de tarea: un esquema JSON v2 con campos `prefer`, `avoid`, `limit`, `relation`, `scope`, `level` y `unsupported`, donde las expresiones no representables se copian literalmente en `unsupported` para su tratamiento posterior. La decodificación es greedy con parada en el token de fin de turno, configurada en `generation_config.json`.

## Capacidades

- Generación de JSON estructurado a partir de lenguaje natural en vietnamita, con esquema versionado (`version: "2.0"`).
- Extracción de restricciones de horario: preferencias y evitaciones por sesión, día, profesor, zona u hora.
- Codificación de límites cuantitativos: número de días, asignaturas por día, sesiones consecutivas.
- Codificación de relaciones de orden entre asignaturas (`relation: before`).
- Aplicación de ámbito (`scope`) a una restricción concreta, limitándola a un día o asignatura.
- Asignación de niveles de obligatoriedad (`must`, `high`).
- Preservación literal de nombres de asignaturas y profesores tal como los escribe el estudiante, incluyendo abreviaturas y formas sin diacríticos.
- Manejo de entradas ruidosas: teencode, nombres truncados y variantes sin tildes.
- Capacidad de marcar explícitamente entradas fuera de esquema en el campo `unsupported`.
- No soporta tool calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (el chat template se invoca con `enable_thinking=False`).
- Multilingüismo limitado al vietnamita; no se declaran otras lenguas.

## Casos de uso

- Planificación automática de horarios universitarios: el modelo actúa como capa de traducción entre la petición libre del estudiante y el motor de restricciones, permitiendo que el sistema de matrícula genere horarios personalizados sin interfaz de formularios.
- Asistente conversacional de matrícula: integrado en un chatbot, el estudiante describe sus preferencias en lenguaje natural ("quiero mañanas, sin sábados") y el modelo devuelve el JSON que alimenta el planificador en la misma sesión.
- Normalización de entradas ruidosas en producción: gracias al entrenamiento con teencode y nombres sin diacríticos (88% de acierto directo, 95% tras normalizar teencode), es adecuado para formularios donde los estudiantes escriben rápido y con abreviaturas.
- Preprocesado en pipelines de backend: el modelo se puede desplegar como microservicio que recibe texto y devuelve JSON validable con esquema, desacoplado del motor de planificación.
- Despliegue en hardware de bajo coste: con pesos fp16 de 2.944 MB o GGUF de 1.570 MB, cabe en GPU de consumo (probado en GTX 1650 de 4 GB) y en CPU (11,4 s por petición con llama-cpp-python en un i5-11400H), lo que permite ejecutarlo en portátiles o servidores modestos.
- Detección de peticiones no soportadas: el campo `unsupported` permite identificar solicitudes que el planificador no puede modelar (por ejemplo, exigir aulas con aire acondicionado) y derivarlas a gestión manual.
- Generación de datos de prueba para el planificador: al producir JSON válidos de forma masiva, sirve para poblar tests de integración del motor de horarios con casos realistas.
- Sustitución de reglas heurísticas: en lugar de mantener expresiones regulares frágiles para interpretar peticiones, se usa el modelo como extractor semántico con validación posterior por esquema.

## Benchmarks y rendimiento

Resultados reportados en la model card para la versión R4 (exactitud de JSON completo tras postprocesado):

| Métrica | Valor |
|---|---|
| Gold dev (30 preguntas) | 80% |
| Gold test (50 preguntas) | 76% |
| Intervalo de confianza al 95% (test) | 64–88% |
| Preguntas largas de test | 12/19 correctas |
| Atom F1 | 0,936 |
| Test ampliado (2.867 preguntas, set-exact) | 0,950 |
| Conjunto propio con teencode y abreviaturas (40 preguntas) | 88% directo / 95% tras normalizar teencode |

Rendimiento de inferencia medido por el autor:

| Configuración | Latencia |
|---|---|
| GPU (GTX 1650 4 GB), transformers fp16 | 3,8 s por pregunta |
| GPU (GTX 1650), medición en versión R2 | 4,7 s por pregunta |
| CPU (i5-11400H, 6 hilos), GGUF 8-bit con llama-cpp-python | 11,4 s por pregunta |
| CPU, transformers fp32 (referencia Qwen3-0.6B) | 16,5 s por pregunta |

Comparativa interna del proyecto (mismos datos y receta): Qwen3-0.6B, Qwen2.5-0.5B, Qwen2.5-1.5B, Qwen3.5-0.8B y ViT5-base. La model card no ofrece la tabla comparativa desglosada por modelo, solo los enlaces.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 3 GB para pesos (2.944 MB) más overhead de activaciones y caché KV; viable en GPU de 4 GB.
- VRAM estimada en fp32: aproximadamente 6 GB para pesos.
- GGUF 8-bit: 1.570 MB, ejecutable en CPU sin GPU.
- GPU probada por el autor: GTX 1650 de 4 GB.
- GPU recomendadas por rango de memoria: cualquier GPU consumer con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, RTX 4090) para fp16; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, desde 4 GB en fp16 y desde menos con cuantizaciones GGUF de menor precisión.
- Opciones de despliegue: transformers con `device_map="auto"`, llama-cpp-python con el repo GGUF, y por tamaño es compatible con vLLM, TGI y Ollama, aunque el autor solo documenta transformers y llama-cpp-python.
- Latencia: 3,8 s por pregunta en GTX 1650 fp16; 11,4 s por pregunta en CPU con GGUF 8-bit; 16,5 s por pregunta en CPU con transformers fp32 (dato de referencia del Qwen3-0.6B del mismo proyecto).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| vku-schedule-qwen2.5-1.5b | 1,54B | no disponible | Apache 2.0 | JSON de horarios VKU (vi) | HF, repo GGUF separado |
| vku-schedule-qwen2.5-0.5b | ~0,5B | no disponible | Apache 2.0 | Misma tarea, misma receta | HF |
| vku-schedule-qwen3-0.6b | ~0,6B | no disponible | Apache 2.0 | Misma tarea, misma receta | HF |
| vku-schedule-qwen3.5-0.8b | ~0,8B | no disponible | Apache 2.0 | Misma tarea, misma receta | HF |
| vku-schedule-vit5-base | ~0,2B (encoder-decoder) | no disponible | Apache 2.0 | Misma tarea, arquitectura distinta | HF |

La model card no publica la tabla de resultados comparativos entre estas cinco variantes, solo los enlaces a cada repositorio. No se dispone de comparación con modelos externos al proyecto en la información proporcionada.

## Limitaciones y advertencias

- Ámbito restringido: entrenado exclusivamente para el contexto de horarios de VKU (nombres de asignaturas, zonas, sesiones, franjas). Peticiones fuera de ese dominio pueden producir JSON incorrecto.
- Error más frecuente: omisión de restricciones por asignatura en preguntas largas, y delimitación imprecisa del campo `unsupported`.
- El conjunto de test gold tiene solo 50 preguntas, lo que produce un intervalo de confianza amplio (64–88%); las métricas deben tomarse con cautela.
- Los resultados del conjunto propio con teencode (88%/95%) son optimistas según el propio autor, porque parte de sus errores se revisaron antes de generar los datos de R4.
- Riesgo de alucinación en el sentido de inventar restricciones o completar campos no presentes en la petición; el autor recomienda validar siempre el JSON contra esquema y tener un plan de contingencia para JSON malformado.
- Idioma único: vietnamita. No hay soporte declarado para castellano ni otras lenguas.
- Datos de entrenamiento no publicados; no es posible auditar la composición del corpus ni los sesgos introducidos por las reformulaciones del LLM.
- Sesgos específicos no documentados; al ser un ajuste sobre Qwen2.5, puede heredar sesgos del modelo base, pero no se han evaluado.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el rendimiento en dominios distintos al de VKU recae en el integrador.
- El modelo no soporta tool calling ni agentes; cualquier orquestación debe implementarse fuera del modelo.
- La ventana de contexto no se documenta en la model card; se asume la del base, pero conviene verificarla antes de enviar entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/conanWinner/vku-schedule-qwen2.5-1.5b
- Versión GGUF 8-bit: https://huggingface.co/conanWinner/vku-schedule-qwen2.5-1.5b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Variante Qwen3-0.6B del mismo proyecto: https://huggingface.co/conanWinner/vku-schedule-qwen3-0.6b
- Variante Qwen2.5-0.5B del mismo proyecto: https://huggingface.co/conanWinner/vku-schedule-qwen2.5-0.5b
- Variante Qwen3.5-0.8B del mismo proyecto: https://huggingface.co/conanWinner/vku-schedule-qwen3.5-0.8b
- Variante ViT5-base del mismo proyecto: https://huggingface.co/conanWinner/vku-schedule-vit5-base
