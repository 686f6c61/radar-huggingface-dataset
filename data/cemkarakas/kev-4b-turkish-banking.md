# cemkarakas/kev-4b-turkish-banking

## Resumen

Kev-4B Turkish Banking es un ajuste fino sobre el modelo base `jaredpalmer/kev-4b` desarrollado por el usuario `cemkarakas`. Se trata de un modelo de decisión ("system-one") para texto en turco orientado al dominio bancario y financiero: no genera texto ni mantiene conversaciones, sino que responde con probabilidades a preguntas formuladas por el integrador sobre un mensaje de cliente. El integrador define las preguntas y las opciones, y el modelo devuelve la distribución de probabilidad sobre las alternativas.

El modelo resuelve tres tipos de tarea: clasificación de opciones múltiples (por ejemplo, tema del mensaje), clasificación binaria sí/no y puntuación ordinal (por ejemplo, nivel de urgencia). Con 4B de parámetros totales y un repositorio de 0,2 GB en formato safetensors con cuantización aplicada en el empaquetado (el repositorio incluye un fichero `head.pt` con la cabecera de clasificación que debe cargarse mediante el framework Kev, no sólo con PEFT).

Es relevante porque demuestra una aproximación a la clasificación de intenciones bancarias en turco con etiquetado probabilístico calibrado y con un consumo de recursos inferior al de modelos generativos de mayor tamaño (12B), manteniendo un rendimiento competitivo en benchmarks específicos del dominio. Su licencia Apache-2.0 y su naturaleza abierta lo hacen apto para despliegues comerciales, aunque el ecosistema de ejecución (Kev) está todavía poco maduro.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con cabecera de clasificación para preguntas de decisión (basada en `jaredpalmer/kev-4b`, a su vez derivada de Qwen3.5-4B-Base) |
| Parametros totales | 4B (modelo base); el tamaño del repositorio publicado es de 0,2 GB, lo que indica pesos cuantizados |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen3.5-4B-Base suele soportar contexto largo, pero no se especifica en la model card) |
| Tipos de cuantizacion | No disponible en detalle; el repositorio safetensors pesa 0,2 GB, lo que implica cuantización (previsiblemente 4 bits o inferior), pero no se declara el esquema exacto |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors + `head.pt` (cabecera de decisión específica del framework Kev) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de 4B de parámetros basado en `jaredpalmer/kev-4b`, que según la model card deriva de Qwen3.5-4B-Base. Sobre esa base, el autor ha realizado un ajuste fino con LoRA (capas LoRA más la cabecera) a una tasa de aprendizaje de 2e-5, en un único "pase" de entrenamiento (transición). La inferencia no es generativa en el sentido usual: el modelo recibe un mensaje de cliente y un conjunto de preguntas definidas por el usuario, y devuelve distribuciones de probabilidad sobre las opciones, binarias (sí/no) o escalas ordinales. La cabecera que produce esas respuestas vive en `head.pt`, por lo que no basta con cargar el modelo vía PEFT.

El conjunto de entrenamiento contiene 19.872 preguntas repartidas en 7.277 registros. Los datos provienen de tres fuentes: 7.667 preguntas sobre mensajes bancarios sintéticos generados y etiquetados por Gemma 4 12B (solo se retuvieron las respuestas coincidentes en dos lecturas independientes), y 10.290 preguntas con etiquetado humano provenientes de Multi3NLU++ en turco (CC BY 4.0) y Banking77 (PolyAI, CC BY 4.0, traducido por Gemma). No se menciona RLHF ni DPO. La calibración de probabilidades se corrige con un ajuste de temperatura: con la configuración por defecto el error de calibración (ECE) del base es 10,8, y con un único ajuste de temperatura baja a 1,1; el modelo ajustado reporta ECE de 1,5.

## Capacidades

- Clasificación de intenciones en lenguaje natural turco mediante preguntas de opción múltiple definidas por el usuario (por ejemplo, tema del mensaje: tarjeta, crédito, transferencia, otros).
- Respuestas binarias sí/no probabilísticas a preguntas personalizadas sobre el mensaje (por ejemplo, si el cliente pide cancelar algo).
- Puntuación ordinal (escala 0-3 o similar) para urgencia, complejidad u otras dimensiones definidas por el integrador.
- Inferencia probabilística calibrada (ECE bajo en el benchmark bancario), útil para umbrales y enrutamiento.
- No genera texto libre ni mantiene conversaciones multi-turno: es un modelo de decisión "system-one".
- Soporte de la interfaz API Kev (`/v1/systemone`) con los tipos de pregunta `choice`, `noul` (sí/no) y `score`.
- Idiomas: únicamente turco; no declara capacidades multilingües.
- No se declara soporte de tool calling, uso de agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Enrutamiento de tickets en atención al cliente bancaria: el modelo clasifica el mensaje entrante en un conjunto cerrado de categorías (tarjeta, crédito, transferencia, cuenta, otros) y devuelve la probabilidad de cada una, permitiendo enrutar al equipo correspondiente cuando la probabilidad supera un umbral y derivar a revisión humana en caso contrario.
- Detección de solicitudes de cancelación o bloqueo: preguntas binarias como "¿el cliente quiere cancelar o bloquear algo?" con probabilidad calibrada, adecuadas para disparar flujos automáticos de bloqueo de tarjeta dados los resultados reportados (0,995 y 0,998 en ejemplos de la model card).
- Priorización por urgencia: preguntas de escala ordinal ("urgencia", 0-3) para ordenar la cola de mensajes y asignar SLAs, gracias a la puntuación ordinal probabilística y a un tiempo de inferencia de aproximadamente 1,1 s por mensaje con unas 9 preguntas en una NVIDIA A40.
- Clasificación de intención bancaria sobre datos públicos: Medicare de perfil Banking77-TR (88,7% de acierto y 10 opciones por mensaje), útil para validar pipelines de clasificación en turco sin reentrenar desde cero.
- Extracción de señales para fraude y disputas: preguntas tipo "¿menciona un cargo no reconocido?" y "¿pide reembolso?" combinadas con el tipo de producto, para generar campos estructurados de un formulario de disputa a partir de texto libre.
- Enriquecimiento de pipelines de moderación o triaje en fintech: clasificación de mensajes de usuario en canales de chat y correo electrónico con formato de pregunta configurable, permitiendo al integrador adaptar las categorías sin reentrenar el modelo.
- Evaluación de modelos y cuantización en entornos con GPU de gama media: su tamaño (4B, 0,2 GB publicados) permite desplegarlo en hardware más modesto que un 12B generativo, sensiblemente relevante cuando el volumen de mensajes es alto y la latencia debe ser de ~1 s.

## Benchmarks y rendimiento

Resultados reportados en la model card (precisión en porcentaje; todos los modelos responden a las mismas preguntas):

| Modelo | Tamaño | Examen bancario | General, 20 dominios | Banking77-TR | Bancario etiquetado humano | Tiempo por mensaje |
|---|---|---|---|---|---|---|
| Gemma 4 12B (modelo que etiqueta) | 12B | 85,7 | 87,6 | 79,7 | 85,9 | 3,7 s |
| Este modelo | 4B | 82,6 | 83,8 | 88,7 | 90,1 | 1,1 s |
| Kev-9B | 9B | 81,4 | 83,8 | 83,7 | 73,7 | 1,7 s |
| Kev-4B (antes del ajuste) | 4B | 81,0 | 82,2 | 83,1 | 73,7 | 1,1 s |
| karar | 169M | 63,4 | 57,6 | 81,2 | 66,8 | 0,16 s |
| Kev-0.8B | 0,8B | 52,0 | 54,9 | 71,9 | 65,1 | 0,32 s |
| ufakzeka-karar | 182M | 51,6 | 54,2 | 53,7 | 63,6 | 0,24 s |
| laya-tr-karar | 322M | 46,7 | 51,3 | 52,2 | 61,7 | 0,09 s |
| laya-multilingual | 322M | 40,6 | 40,2 | 32,5 | 57,4 | 0,04 s |

Por tipo de pregunta en el examen bancario:

| Modelo | Opción múltiple | Sí/no | Ordinal |
|---|---|---|---|
| Este modelo | 86,6 | 80,2 | 73,9 |
| Kev-4B | 86,3 | 78,1 | 68,8 |
| karar | 59,5 | 71,9 | 53,8 |

Detalles adicionales:

- ECE en el examen bancario: 1,5 para este modelo; 10,8 para Kev-4B con configuración predeterminada, y 1,1 para Kev-4B tras un solo ajuste de temperatura. El autor aclara que esta mejora procede del ajuste de temperatura, no del entrenamiento.
- HakemBench v1.0 (puntuación compuesta): 0,674 para este modelo, frente a 0,689 de Kev-4B y 0,708 de Kev-9B; es decir, ligera pérdida en rendimiento generalista.
- El examen bancario usa 199 mensajes (1.592 preguntas) de `erenextlabs/turkish-decision-benchmark`; el resto de dominios usa 10 mensajes por dominio.
- Banking77-TR se evalúa sobre 1.500 mensajes de test de `yeniguno/banking77-tr-expanded` con 10 opciones.
- Bancario etiquetado humano: Multi3NLU++ turco, partición de 6 folds fuera de entrenamiento, 621 mensajes y 2.956 preguntas (media de acierto en opción múltiple y sí/no).
- Latencia medida en NVIDIA A40, mediana de 50 mensajes bancarios, media de 9 preguntas por mensaje.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio publicado pesa 0,2 GB en safetensors (indica cuantización baja); para inferencia en FP16 serían necesarios aproximadamente 8 GB para los pesos de 4B más overhead, y en cuantización 4 bits del orden de 2-3 GB, pero la model card no proporciona cifras verificadas.
- GPU recomendadas: NVIDIA A40 es la plataforma en la que se midieron los tiempos (1,1 s por mensaje con unas 9 preguntas). No se documentan pruebas en otras GPU.
- Compatibilidad con GPU de consumo: plausible en tarjetas con al menos 8 GB de VRAM si se carga en cuantización, aunque no está confirmado en la documentación.
- Opciones de despliegue: el flujo oficial usa el framework Kev (`uv sync --extra serve` y `python -m kev.serve --run cemkarakas/kev-4b-turkish-banking --port 8009`). No se declara soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible; además, la cabecera `head.pt` impide cargar el modelo sólo con PEFT estándar.
- Latencia y throughput: ~1,1 s por mensaje (mediana de 50 mensajes, ~9 preguntas cada uno) en NVIDIA A40. No se reporta throughput en mensajes/s ni latencia en otros hardwares.
- Requisitos de entorno: Python 3.12 o 3.13, gestor `uv`, y descarga del modelo base Qwen3.5-4B-Base en la primera ejecución.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Licencia | Disponibilidad | Rendimiento en examen bancario | Tiempo por mensaje |
|---|---|---|---|---|---|---|
| Este modelo (Kev-4B Turkish Banking) | 4B | No disponible | Apache-2.0 | Hugging Face (`cemkarakas/kev-4b-turkish-banking`) | 82,6 (y 90,1 en etiquetado humano) | 1,1 s |
| Kev-4B base | 4B | No disponible | Apache-2.0 | Hugging Face (`jaredpalmer/kev-4b`) | 81,0 (73,7 en etiquetado humano) | 1,1 s |
| Kev-9B | 9B | No disponible | Apache-2.0 (según el autor) | Hugging Face | 81,4 (73,7 en etiquetado humano) | 1,7 s |
| Gemma 4 12B | 12B | No disponible | No declarada en esta ficha | Modelo grande de referencia | 85,7 (85,9 en etiquetado humano) | 3,7 s |
| karar | 169M | No disponible | No disponible | Hugging Face | 63,4 (66,8 en etiquetado humano) | 0,16 s |

El ajuste turco de 4B supera a su base en todos los ejes específicos (examen bancario, Banking77-TR y bancario etiquetado humano) y empata en rendimiento general con Kev-9B (83,8 frente a 83,8), con la mitad de tamaño y menor latencia. En HakemBench, sin embargo, el 9B sigue siendo superior (0,708 frente a 0,674).

## Limitaciones y advertencias

- Es un modelo de decisión, no generativo: no produce texto libre ni diálogos; cualquier uso que requiera generación debe combinarse con otro modelo.
- Sólo soporta turco; no se han validado prestaciones en otros idiomas.
- La longitud máxima de contexto no está documentada, lo que limita el diseño de pipelines con entradas largas.
- Depende del framework Kev (clonación de un commit concreto `d65de5ccbbee0e19db341bc7b1dcf2b8aca55784`), lo que introduce riesgo de mantenimiento y de rotura de API.
- La cabecera de clasificación (`head.pt`) impide usar el modelo con carga estándar PEFT y complica la interoperación con herramientas como vLLM, llama.cpp u Ollama.
- Calibración: aunque el ECE del modelo es 1,5, la ventaja en calibración frente a Kev-4B se obtiene con un simple ajuste de temperatura (ECE 1,1), por lo que no debe interpretarse como una mejora intrínseca del entrenamiento.
- Parte del entrenamiento usa datos sintéticos etiquetados por Gemma 4 12B (7.667 preguntas), con el sesgo y los errores potenciales del modelo etiquetador, aun con filtrado por doble coincidencia.
- Pérdida de rendimiento generalista en HakemBench (0,674 frente a 0,689 del base), por lo que no es adecuado para tareas fuera del dominio bancario.
- Riesgo de alucinación no aplica en el mismo sentido que en modelos generativos, pero sí existe riesgo de probabilidades mal calibradas en distribuciones fuera de la distribución de entrenamiento; no se han publicado pruebas de robustez frente a entradas adversarias o ruido.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta y pocos días desde su publicación (creado el 2026-12-27): madurez y soporte comunitario limitados.
- Licencia Apache-2.0 en los pesos del ajuste; las condiciones de los datasets subyacentes (CC BY 4.0 en Banking77 y Multi3NLU++) exigen atribución en cualquier redistribución de los datos, aunque no se extienden necesariamente a los pesos.
- No se declaran evaluaciones de sesgo de género, etnia ni socioeconómico en el dominio bancario turco.

## Enlaces

- Hugging Face: https://huggingface.co/cemkarakas/kev-4b-turkish-banking
- Modelo base: https://huggingface.co/jaredpalmer/kev-4b
- Repositorio del framework Kev: https://github.com/jaredpalmer/kev
- Documentación de `uv`: https://docs.astral.sh/uv/
- Datasets citados: https://huggingface.co/datasets/PolyAI/banking77, https://huggingface.co/datasets/uoe-nlp/multi3-nlu, https://huggingface.co/datasets/cisimcik/turkish-decisions-max-19k
- Benchmark de decisión en turco: https://huggingface.co/datasets/erenextlabs/turkish-decision-benchmark
- Banking77-TR expandido: https://huggingface.co/datasets/yeniguno/banking77-tr-expanded
- HakemBench: https://github.com/ufakai/hakembench
