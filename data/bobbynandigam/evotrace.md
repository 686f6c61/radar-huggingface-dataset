# bobbynandigam/EvoTrace

## Resumen

EvoTrace es un conjunto de adaptadores LoRA de investigación publicados por el usuario bobbynandigam sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Su objetivo declarado es estudiar la "transferencia de recuperación verificada" en agentes de IA: es decir, si un modelo pequeño ajustado con datos sintéticos puede corregir acciones fallidas de herramientas (tool calling) a partir de la traza de error y del estado previo. El repositorio incluye tres adaptadores independientes, correspondientes a las semillas 17, 42 y 2026, cada uno con 1.089.536 parámetros entrenables.

El modelo no es un modelo fundacional nuevo, sino un ajuste PEFT de bajo rango sobre un transformer decoder-only de 1.500 millones de parámetros con una ventana de contexto de 32.768 tokens (característica heredada de Qwen2.5-1.5B-Instruct). El entrenamiento se realizó con datos sintéticos generados a partir de un piloto de fallos inyectados en ediciones de API simuladas, parches de literales aritméticos y escrituras de ficheros temporales. Los resultados publicados por el autor son preliminares y el propio autor advierte que no permiten establecer transferencia de recuperación ni fiabilidad en producción.

Su relevancia es metodológica: documenta de forma transparente un experimento de ajuste LoRA para corrección de acciones en agentes, con resultados por semilla, código reproducible y advertencias explícitas sobre confusores (atajos de formato y de tarea). Es un artefacto de investigación, no un modelo listo para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con adaptadores LoRA (PEFT) |
| Parametros totales | 1.089.536 parámetros por adaptador LoRA (sobre un base de ~1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible en la model card; el ejemplo usa `torch_dtype="auto"` y safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible como licencia propia; el repositorio reproduce la licencia Apache 2.0 de Qwen para el base. Los adaptadores se declaran modificaciones experimentales independientes |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); el base se carga por separado desde Qwen/Qwen2.5-1.5B-Instruct (revisión 989aa7980e4cf806f80c7fef2b1adb7bc71aa306) |

## Arquitectura y entrenamiento

La arquitectura efectiva es la del modelo base Qwen2.5-1.5B-Instruct: un transformer decoder-only con atención completa, 1.500 millones de parámetros y contexto de 32.768 tokens. Sobre él se aplican adaptadores LoRA de rango 8 y alpha 16, sin dropout, restringidos a las proyecciones query y value. Cada adaptador tiene 1.089.536 parámetros entrenables. El repositorio contiene tres adaptadores (semillas 17, 42 y 2026) que deben cargarse de uno en uno; los pesos base y el tokenizador se descargan aparte.

El entrenamiento se realizó sobre un piloto sintético que cubre ocho tipos de fallo inyectados: ediciones de API simuladas, parches de literales aritméticos y escrituras de ficheros temporales. Los casos de desajuste de esquema (schema mismatch) y estado obsoleto (stale state) se mantuvieron fuera del entrenamiento como holdout. Se cuarentenaron plantillas compartidas y se reservaron datos de referencia. Cada ejecución usó 100 ejemplos, 2.981 tokens supervisados, 100 pasos de AdamW con tasa de aprendizaje 0,0002. La política de grafo ordenaba candidatos verificados mediante cobertura de instalaciones (facility-location) sobre rutas tipadas, con cuotas de longitud de finalización emparejadas. No se usaron datos "Adaption-enhanced" en estos checkpoints.

## Capacidades

- Generación de texto en inglés y corrección de acciones de herramientas a partir de una traza de error y un estado previo, devolviendo un array JSON de acciones corregidas.
- Soporte de tool calling en el sentido de reparación de llamadas fallidas (el adaptador está entrenado específicamente para este dominio).
- Razonamiento de un paso sobre trazas de error; no hay evidencia publicada de razonamiento multi-paso ni de planificación de agentes.
- Capacidad multilingüe limitada al inglés (etiqueta `en` en el repositorio).
- No se documentan capacidades de visión, audio, modo de pensamiento (thinking mode) ni decodificación especulativa.
- El ejemplo de la model card usa decodificación greedy; el piloto muestreó con temperatura 0,7.

## Casos de uso

- Investigación reproducible sobre corrección de acciones en agentes: el repositorio permite cargar un adaptador concreto (semilla 17, 42 o 2026) y reproducir el experimento de holdout con el código y los datos publicados, útil para estudiar atajos de formato y confusores.
- Evaluación de metodologías LoRA de bajo rango: con 1.089.536 parámetros entrenables y rango 8 sobre proyecciones query/value, sirve como caso de estudio de ajuste eficiente en parámetros sobre un modelo de 1,5B.
- Generación de datos sintéticos de fallos: el pipeline de fallos inyectados (ediciones de API, parches de literales aritméticos, escrituras temporales) puede reutilizarse para construir conjuntos de entrenamiento de corrección de herramientas.
- Diagnóstico de sobreajuste a plantillas: el autor documenta que la selección por grafo superó al azar verificado en 22,3 puntos en el holdout pero quedó 20,0 puntos por debajo en el diagnóstico de familia vista, lo que convierte al modelo en una herramienta para detectar atajos de formato.
- Prototipado de validadores de esquema en pipelines de agentes: el adaptador puede generar acciones corregidas en un entorno aislado para probar validadores de esquema, permisos y estado resultante antes de conectar herramientas reales.
- Estudio de retención de capacidades: los seis probes de retención incluidos permiten medir si el ajuste LoRA degrada capacidades generales del base, aunque el autor advierte que no bastan para establecer preservación.

## Benchmarks y rendimiento

Resultados publicados por el autor en el holdout controlado del piloto (dos familias de 50 casos cada una):

| Adaptador (semilla) | Éxito al primer intento | Éxito en tres intentos |
|---|---:|---:|
| Raíz del repositorio (17) | 71% | 82% |
| seed-42 | 82% | 85% |
| seed-2026 | 87% | 91% |

Datos adicionales del informe: la media de tres semillas fue del 80%; un parser escrito a mano que ignoraba los errores resolvió las 100 tareas del holdout; la selección por grafo superó al azar verificado en 22,3 puntos porcentuales en tres semillas (prueba de sign-flip bilateral emparejada, p = 0,25); en el diagnóstico de familia vista, la selección por grafo quedó 20,0 puntos por debajo del azar. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Qwen2.5-1.5B-Instruct en fp16 ocupa aproximadamente 3 GB de pesos; en cuantización de 4 bits, alrededor de 1 GB. Los adaptadores LoRA añaden unos 4 MB en fp32 (1.089.536 parámetros). La VRAM total depende de la longitud de contexto y del tamaño de lote; no hay cifras publicadas por el autor.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para el base en fp16 con contexto moderado; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles. No hay requisitos específicos documentados.
- Cabe en GPU de consumo: sí, el base de 1,5B en fp16 o 4 bits cabe en GPUs de consumo con 6-8 GB o más.
- Opciones de despliegue: el ejemplo oficial usa `transformers==4.49.0`, `peft==0.14.0`, `accelerate==1.4.0` y `torch`, con `PeftModel.from_pretrained` y `device_map="auto"`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador PEFT sobre safetensors, la ruta soportada es transformers + PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EvoTrace (adaptador LoRA sobre Qwen2.5-1.5B-Instruct) | 1,09M entrenables sobre ~1,5B | 32.768 | Corrección de acciones de herramientas con datos sintéticos | No disponible (base Apache 2.0) | Hugging Face, 0 descargas, 1 like |
| Qwen2.5-1.5B-Instruct (base) | ~1,5B | 32.768 | Instrucciones generales y tool calling | Apache 2.0 | Hugging Face, ampliamente usado |
| Adaptadores LoRA de corrección de tool calling (genéricos) | Variable | Depende del base | Reparación de llamadas | Depende del base | No disponible comparativa concreta |

No se dispone de comparativas publicadas frente a otros adaptadores de corrección de acciones en la información proporcionada.

## Limitaciones y advertencias

- Los resultados son preliminares: el propio autor indica que no pueden establecer transferencia de recuperación. La media de tres semillas (80%) procede de un piloto de 100 ejemplos y el p-valor de la comparación con azar verificado es 0,25, no significativo.
- Confusores conocidos: atajos de formato y de tarea confunden el resultado del holdout; en el diagnóstico de familia vista la selección por grafo rindió 20,0 puntos por debajo del azar.
- Un parser escrito a mano que ignoraba los errores resolvió las 100 tareas del holdout, lo que sugiere que la tarea puede resolverse sin razonamiento real.
- Los seis probes de retención no bastan para establecer preservación de capacidades generales del base.
- Riesgo de alucinación y de acciones incorrectas: el autor recomienda tratar las acciones generadas como no confiables y validar esquema, permisos y estado resultante en un entorno aislado; nunca conectar los adaptadores directamente a herramientas de producción.
- Idioma: solo inglés.
- Licencia: no hay licencia propia declarada para los adaptadores; el repositorio reproduce la Apache 2.0 de Qwen para el base. El uso comercial de los adaptadores no está explícitamente autorizado.
- Estado del repositorio: 0 descargas y 1 like; tamaño del repo 0.0 GB; creado y actualizado el 2026-12-17. No hay evidencia de mantenimiento ni de validación externa.
- Carga: solo se debe cargar un adaptador a la vez; los pesos base y el tokenizador son independientes.

## Enlaces

- Hugging Face: https://huggingface.co/bobbynandigam/EvoTrace
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Código fuente: https://github.com/bobby-nandigam/EvoTrace
- Informe intermedio: https://github.com/bobby-nandigam/EvoTrace/blob/main/paper/main.md
- Resultados por semilla: https://github.com/bobby-nandigam/EvoTrace/blob/main/results/seeds.csv
