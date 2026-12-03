# conanWinner/vku-schedule-qwen3-0.6b

## Resumen

VKU Schedule – Qwen3-0.6B es un ajuste fino supervisado de Qwen/Qwen3-0.6B desarrollado por el usuario conanWinner para una tarea muy concreta: convertir peticiones de horario académico escritas en vietnamita por estudiantes de la universidad VKU en un objeto JSON estructurado (esquema "v2") consumible por un motor de planificación automática. No es un modelo de propósito general, sino un componente especializado de un pipeline mayor: el modelo recibe lenguaje natural y devuelve restricciones tipadas (`prefer`, `avoid`, `limit`, `relation`, `scope`, `level`) o, cuando no puede representarlas, el texto literal en el campo `unsupported`.

El modelo parte de la arquitectura transformer densa de Qwen3-0.6B, con 596.049.920 parámetros reales según los pesos en safetensors, y se ha entrenado mediante LoRA con rango 32 fusionado en los pesos base, learning rate 0,0002, 3 épocas y precisión fp16. La ventana de contexto heredada del modelo base no se documenta en la model card; el autor solo especifica `max_new_tokens=640` para la generación.

Su relevancia es práctica: demuestra que un modelo de menos de 600 millones de parámetros, ejecutable en una GPU de consumo tan modesta como una GTX 1650, puede alcanzar un 84 % de exactitud set-exact en un conjunto de test de 50 frases gold y un 96,2 % en un test amplio de 2.867 frases, con una latencia de 4,4 segundos por petición. Es un caso de estudio de destilación de una tarea de parsing semántico a JSON mediante ajuste fino pequeño y datos sintéticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen3), ajuste fino con LoRA r=32 fusionado |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Qwen3-0.6B) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 2,4 GB) |

## Arquitectura y entrenamiento

El modelo es un decoder-only transformer denso de la familia Qwen3, con 0,6 mil millones de parámetros, sobre el que se aplicó un ajuste fino supervisado con LoRA de rango 32 que posteriormente se fusionó en los pesos base. El entrenamiento usó learning rate 0,0002, 3 épocas y precisión fp16. No se documenta el número de tokens de entrenamiento ni la composición exacta del dataset, aunque el autor indica que se generó a partir de un workbook con 38 tipos de restricciones, frases naturales producidas por script y frases reescritas por un LLM; la ronda R4 añadió frases con teencode, abreviaturas de nombres de asignaturas y nombres sin diacríticos. Los datos de entrenamiento no se publican.

La innovación técnica no está en la arquitectura sino en el diseño de la tarea y del esquema de salida: el modelo se entrena para devolver exclusivamente un objeto JSON válido, sin markdown ni explicaciones, con decodificación greedy y parada en el token `<|im_end|>` declarada en `generation_config.json`. Se desactiva el modo de razonamiento del modelo base mediante `enable_thinking=False`. La model card recomienda validar la salida contra un esquema y disponer de un plan de contingencia ante JSON malformado, aunque señala que los fallos de formato son poco frecuentes.

## Capacidades

- Conversión de lenguaje natural vietnamita a JSON estructurado con esquema "v2" para restricciones de horario académico.
- Generación de restricciones tipadas: `prefer` y `avoid` sobre sesión, día, profesor, zona u hora; `limit` sobre número de días, asignaturas por día o sesiones consecutivas; `relation` de orden entre asignaturas; `scope` para acotar una restricción a un día o asignatura; `level` con valores `must` o `high`.
- Gestión explícita de lo no representable: las peticiones fuera del esquema se copian literalmente en el array `unsupported`.
- Preservación literal de nombres de asignaturas y profesores tal como los escribe el estudiante, incluyendo abreviaturas, teencode y formas sin diacríticos; la normalización contra el catálogo queda para la aplicación downstream.
- Salida determinista en modo greedy, adecuada para parsing reproducible.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento; el modo thinking del modelo base se desactiva explícitamente.

## Casos de uso

- Motor de planificación académica en VKU: el modelo actúa como primera etapa de un pipeline que transforma la petición del estudiante en restricciones JSON que un solver de horarios consume directamente, evitando construir una interfaz de formularios rígidos.
- Asistente conversacional de matrícula: integrado en un chatbot, permite que el estudiante exprese sus preferencias en lenguaje coloquial ("quiero clases por la mañana, sin sábados") y el sistema las traduzca a parámetros del planificador sin intervención manual.
- Normalización de peticiones en lote: dado un conjunto de solicitudes recogidas por formulario libre, el modelo las convierte masivamente a JSON para su análisis estadístico o para alimentar un planificador centralizado.
- Detección de restricciones no soportadas: el campo `unsupported` permite enrutar a un humano o a un formulario de ampliación aquellas peticiones que el esquema no cubre (por ejemplo, requisitos de infraestructura del aula), mejorando la trazabilidad del sistema.
- Despliegue en infraestructura modesta: con 0,6 mil millones de parámetros y 4,4 segundos de latencia en una GTX 1650, es viable ejecutarlo en el portátil de un laboratorio o en una CPU con suficiente memoria, sin depender de APIs externas.
- Prototipado de parsing semántico a JSON en otros dominios: el esquema y el enfoque de datos sintéticos con 38 tipos de restricciones sirven de plantilla para tareas análogas (reservas, configuración de productos, filtros de búsqueda) con modelos pequeños.
- Evaluación comparativa interna: al existir cinco variantes del mismo proyecto entrenadas con los mismos datos y receta (Qwen3-0.6B, Qwen2.5-0.5B, Qwen2.5-1.5B, Qwen3.5-0.8B y ViT5-base), permite medir el efecto del tamaño y la familia de modelo en una tarea de extracción estructurada.

## Benchmarks y rendimiento

Resultados publicados por el autor para la ronda R4:

| Metrica | Resultado |
|---|---|
| Gold dev (30 frases) | 90 % |
| Gold test (50 frases) | 84 % (IC 95 %: 74–94 %) |
| Frases largas en test | 16/19 |
| Atom F1 | 0,970 |
| Test amplio (2.867 frases, set-exact) | 0,962 |
| Frases con teencode, abreviaturas y sin diacríticos (40 frases), entrada original | 88 % |
| Mismas 40 frases, tras normalizar teencode | 92 % |
| Latencia por petición (GTX 1650, medida en R2) | 4,4 s |

El autor advierte que el conjunto de 40 frases con teencode es pequeño y que parte de sus errores se examinaron antes de generar los datos de R4, por lo que las cifras del 88 % y 92 % son optimistas. La exactitud "set-exact" exige que el JSON completo coincida tras aplicar postprocesado (recorte tras el primer JSON y normalización de valores). No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica cabe holgadamente en GPUs con 4 GB o más.
- En cuantización de 8 bits o 4 bits (no publicada por el autor, pero aplicable con herramientas estándar) el modelo ocuparía del orden de 600 MB o 300 MB de pesos, respectivamente.
- GPU recomendadas: cualquier GPU de consumo con al menos 4 GB de VRAM; el autor reporta mediciones en una GTX 1650. Para mayor throughput, RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3050, RTX 4060 y superiores; también es viable en CPU para cargas de baja concurrencia.
- Opciones de despliegue: transformers (ejemplo oficial de la model card con `device_map="auto"` y `dtype="auto"`), vLLM, TGI y llama.cpp/Ollama previa conversión a GGUF, aunque el autor no publica pesos cuantizados.
- Latencia y throughput: 4,4 segundos por petición en GTX 1650 con generación greedy y hasta 640 tokens nuevos; el throughput no se documenta, pero al ser un modelo de 0,6B el cuello de botella será la longitud de la salida JSON más que el coste por token.

## Comparativa con modelos similares

El propio autor publica cuatro variantes adicionales del mismo proyecto, entrenadas con los mismos datos y receta, lo que constituye la comparación más directa disponible:

| Modelo | Parametros | Contexto | Resultado en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| conanWinner/vku-schedule-qwen3-0.6b | 596 M | no disponible | 84 % gold test, 0,962 set-exact en 2.867 frases | Apache 2.0 | Hugging Face |
| conanWinner/vku-schedule-qwen2.5-0.5b | no disponible | no disponible | no disponible en la informacion | no disponible | Hugging Face |
| conanWinner/vku-schedule-qwen2.5-1.5b | no disponible | no disponible | no disponible en la informacion | no disponible | Hugging Face |
| conanWinner/vku-schedule-qwen3.5-0.8b | no disponible | no disponible | no disponible en la informacion | no disponible | Hugging Face |
| conanWinner/vku-schedule-vit5-base | no disponible | no disponible | no disponible en la informacion | no disponible | Hugging Face |

No se dispone de resultados numéricos de las otras cuatro variantes en la información proporcionada, por lo que no es posible establecer un ranking de rendimiento entre ellas.

## Limitaciones y advertencias

- Ámbito restringido: el modelo solo está pensado para el contexto de planificación de horarios de VKU (nombres de asignaturas, zonas, sesiones, franjas). Las peticiones fuera de ese dominio pueden producir JSON incorrecto.
- Errores conocidos: los fallos más frecuentes son omitir restricciones referidas a una asignatura concreta en frases largas y delimitar mal el contenido del campo `unsupported`.
- Riesgo de alucinación: puede inventar restricciones o valores no presentes en la petición original, especialmente en entradas ambiguas o muy alejadas de la distribución de entrenamiento.
- Formato de salida: aunque los JSON malformados son poco frecuentes, la model card recomienda validar contra un esquema y prever una ruta de recuperación en producción.
- Datos de entrenamiento no publicados, lo que impide auditar sesgos o cobertura; el conjunto de evaluación gold es pequeño (50 frases) y el intervalo de confianza del 84 % es amplio (74–94 %).
- Idioma: únicamente vietnamita; no se documenta soporte para otros idiomas.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el modelo base Qwen3-0.6B conserva sus propios términos, que deben verificarse por separado.
- El modo de razonamiento del modelo base está desactivado por diseño; no debe esperarse capacidad de pensamiento multi-paso ni de tool calling.
- La latencia de 4,4 segundos está medida en una GTX 1650 y en la ronda R2, no en la versión R4 actual; el rendimiento puede variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/conanWinner/vku-schedule-qwen3-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Variante Qwen2.5-0.5B del mismo proyecto: https://huggingface.co/conanWinner/vku-schedule-qwen2.5-0.5b
- Variante Qwen2.5-1.5B del mismo proyecto: https://huggingface.co/conanWinner/vku-schedule-qwen2.5-1.5b
- Variante Qwen3.5-0.8B del mismo proyecto: https://huggingface.co/conanWinner/vku-schedule-qwen3.5-0.8b
- Variante ViT5-base del mismo proyecto: https://huggingface.co/conanWinner/vku-schedule-vit5-base
