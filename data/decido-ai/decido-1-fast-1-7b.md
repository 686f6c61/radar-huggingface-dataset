# decido-ai/decido-1-fast-1.7b

## Resumen
Decido-1-Fast (1.7B) es un modelo de decisión calibrada desarrollado por decido-ai, un fine-tune completo de Qwen3-1.7B entrenado por destilación para imitar a Decido-1 (26B MoE). Su función no es la generación libre de texto, sino responder preguntas estructuradas sobre un documento: clasificaciones sí/no, elección entre opciones y escalas ordenadas, devolviendo distribuciones de probabilidad calibradas. Se distribuye con la librería `decido-ai`, que expone una API Python, CLI y servidor HTTP compatible con el formato Jev 1.13.

El modelo resuelve el problema del enrutado y la clasificación con incertidumbre cuantificada en entornos con recursos limitados: según el autor, produce decisiones calibradas a partir de un documento en 0,64 s sobre CPU de portátil (M4 Pro) con aproximadamente 8 GB de RAM, usando el GGUF Q8_0 incluido. Frente a su modelo profesor (Decido-1, 85,38 de media en seis grupos) obtiene 73,01 en CPU, lo que lo sitúa como la opción intermedia de la familia entre Decido-1-Ultra (62,16) y Decido-1 (85,38).

Es relevante porque cubre un nicho poco habitual: modelos pequeños orientados a toma de decisiones y clasificación calibrada, con soporte nativo para CPU, llama.cpp y despliegue local, bajo licencia Apache 2.0 y con pesos en safetensors y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (fine-tune de Qwen/Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (se cita Q8_0 como formato de referencia en los benchmarks); bf16 para GPU |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento
El modelo parte de Qwen3-1.7B, un transformer decoder-only denso de 1.720.574.976 parámetros, y se somete a un fine-tune completo (no se indica LoRA ni adaptadores parciales) para imitar el comportamiento de Decido-1 (26B-A4B, basado en Gemma-4-26B-A4B). El proceso de entrenamiento descrito es destilación sobre 1 millón de preguntas, etiquetadas la mitad con respuestas gold y la otra mitad con salidas de Decido-1.

La model card no detalla la composición del dataset, el número de tokens de entrenamiento, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones arquitectónicas propias: la aportación diferencial está en el objetivo de entrenamiento (decisiones calibradas con distribución de probabilidad sobre opciones) y en el tratamiento del documento de entrada como dato no confiable, neutralizando cadenas de tokens de control e ignorando instrucciones incrustadas en él. Las etiquetas think de Qwen3 no se mencionan en la model card.

## Capacidades
- Clasificación binaria sí/no mediante preguntas en formato texto plano.
- Elección entre opciones (`{"q": ..., "options": [...]}` o mapa clave-descripción), con devolución de probabilidades por opción.
- Escalas ordenadas (`{"q": ..., "scale": [...]}`) con hasta 10 niveles en el formato Jev `score`.
- Formato wire completo Jev 1.13 mediante `predict({"state": ..., "questions": ...})`: `noul` (sí/no), `choice` con 1 a 255 opciones y `score` con 2 a 10 niveles, con `probabilities`, `confidence` y `legend` en la respuesta.
- Entrada de documento en texto o JSON.
- Tratamiento del documento como dato no confiable: no sigue instrucciones contenidas en él y neutraliza cadenas de tokens de control.
- Calibración explícita de la confianza (métricas Brier y ECE publicadas).
- API Python (`decido`), CLI (`decido run`), servidor HTTP (`decido serve`, `POST /v1/systemone`) y compatibilidad con clientes Jev (`TypeSafeClient`).
- Ejecución en CPU mediante GGUF y llama.cpp, y en GPU con bf16.
- No ofrece generación libre de texto, tool calling, agentes, visión ni audio.

## Casos de uso
- Enrutado de tickets de atención al cliente: se pasa el mensaje del cliente como documento y un conjunto de preguntas (`refund`, `team`, `urgency`) para obtener probabilidades por categoría; el ejemplo de la model card muestra `billing` con 0,94 de probabilidad en un caso de doble cargo, lo que permite automatizar la asignación con umbral de confianza.
- Moderación y triaje de correo entrante: clasificación sí/no de solicitudes (¿pide un reembolso?, ¿es una queja?) y selección de cola con la misma llamada, aprovechando la calibración para derivar a revisión humana los casos con confianza baja.
- Extracción de decisiones en pipelines documentales: sobre contratos, facturas o formularios en JSON, formular preguntas de elección y escala para poblar campos estructurados con probabilidad asociada en lugar de una respuesta determinista.
- Automatización de flujos con pasos discretos: dado el estado del proceso en JSON, seleccionar la siguiente acción entre un conjunto cerrado de opciones (equivalente al rol de los modelos Decido-Web en agentes de navegador, pero para flujos internos).
- Procesamiento en el borde o en portátil sin GPU: con aproximadamente 8 GB de RAM y 0,64 s para un documento de 1.000 tokens con 5 preguntas en CPU M4 Pro, es viable clasificar lotes de documentos en equipos de desarrollo o en servidores sin acelerador.
- Servicio local compatible con clientes Jev existentes: desplegar `decido serve` en el puerto 8080 y apuntar `TypeSafeClient` a `http://127.0.0.1:8080` para sustituir llamadas a un modelo mayor en tareas de decisión con requisitos de latencia estrictos.
- Evaluación de incertidumbre en clasificación sensible: cuando interesa más la probabilidad calibrada que la etiqueta, como en priorización de casos o alertas con umbral configurable.

## Benchmarks y rendimiento
Resultados publicados por el autor en seis grupos de benchmark (puntuación = métrica de tipo accuracy por grupo y media):

| Grupo | Decido-1-Fast CPU (GGUF Q8_0) | Decido-1-Fast GPU (bf16) | Decido-1 CPU | Jev 1.13 (publicado) |
|---|---:|---:|---:|---:|
| JevBench | 72,31 | 70,83 | 87,61 | 87,18 |
| Kev | 71,96 | 71,82 | 84,35 | 85,52 |
| OpenJev (18 tareas) | 62,74 | 62,70 | 78,37 | 72,96 |
| Nimble | 58,87 | 59,22 | 87,23 | 91,84 |
| VitaminC | 84,47 | 84,64 | 86,14 | 78,46 |
| MASSIVE | 87,71 | 87,71 | 88,57 | 87,14 |
| Media de los seis grupos | 73,01 | 72,82 | 85,38 | 83,85 |

Calibración (CPU, GGUF incluido en el repo):

| Comprobación | Brier | Jev 1.13 | ECE | Jev 1.13 |
|---|---:|---:|---:|---:|
| JevBench | 0,350 | 0,181 | 0,023 | 0,032 |
| Kev v4 dev | 0,420 | 0,211 | 0,103 | 0,049 |
| Kev v9 dev | 0,506 | 0,212 | 0,096 | 0,034 |
| VitaminC | 0,232 | no disponible | no disponible | no disponible |

Nota del autor: en CPU se ejecutan cinco grupos en CPU únicamente y OpenJev se evalúa sobre el mismo GGUF con llama.cpp CUDA; una muestra de 300 por tarea en CPU agrega resultados equivalentes. Latencia declarada en M4 Pro con documento de 1.000 tokens y 5 preguntas: 0,64 s en CPU y 0,30 s en GPU de Mac. No se publican MMLU, HumanEval ni GSM8K.

## Requisitos de hardware
- Memoria: aproximadamente 8 GB de RAM en CPU con el GGUF cuantizado (Q8_0) incluido; para decodificación en bf16 en GPU se requiere VRAM para 1,7B parámetros, cifra no detallada por el autor.
- CPU: funciona sin acelerador; latencia de referencia 0,64 s (documento de 1.000 tokens, 5 preguntas) en Apple M4 Pro.
- GPU: no se especifican modelos concretos; el autor usa GPU de Mac para la variante bf16 y llama.cpp CUDA para OpenJev.
- Cabe en GPUs de consumo: con 1,7B parámetros y pesos en safetensors/GGUF, cualquier GPU de consumo con bf16 o cuantización puede alojarlo, aunque no se publican cifras de VRAM por cuantización.
- Despliegue: librería `decido-ai` (macOS Apple Silicon, Linux y Windows; en Intel Mac compila en la primera ejecución), llama.cpp con GGUF, servidor HTTP `decido serve` con API compatible Jev; el paquete extra `decido-ai[server]` añade el soporte de peticiones comprimidas del SDK Jev. La model card marca `inference: false` en los metadatos de la librería transformers.
- Throughput: no disponible más allá de la latencia por consulta indicada.

## Comparativa con modelos similares
| Modelo | Base | Parámetros | Ejecución | Media seis grupos | Licencia | Notas |
|---|---|---|---|---|---|---|
| Decido-1-Fast (1.7B) | Qwen3-1.7B | 1,72B | CPU (~8 GB RAM) y GPU | 73,01 (CPU) | Apache-2.0 | Destilado de Decido-1; 0,64 s en CPU |
| Decido-1 | Gemma-4-26B-A4B | no disponible | CPU (32 GB+) y GPU | 85,38 (CPU) | no disponible | Modelo profesor, 4,1 s en CPU |
| Decido-1-Ultra | Qwen3-0.6B | no disponible | CPU (~4 GB RAM) y GPU | 62,16 (CPU) | no disponible | 0,41 s en CPU |
| Decido-1-Max | Gemma-4-26B-A4B | no disponible | CPU lenta y GPU | 89,23 (GPU) | no disponible | ~11 s por pregunta en GPU |
| Jev 1.13 | no disponible | no disponible | no disponible | 83,85 (publicado) | no disponible | Referencia de comparación del benchmark |

## Limitaciones y advertencias
- Uso específico: el modelo está orientado a decisiones estructuradas y clasificación calibrada; no es sustituible por un modelo de generación libre.
- Solo inglés: el campo de idioma declara únicamente `en`, por lo que el rendimiento en castellano no está validado.
- Longitud de contexto: no se documenta la ventana de contexto; la única referencia empírica es un documento de 1.000 tokens en las mediciones de latencia.
- Calibración irregular: en JevBench el ECE (0,023) mejora al de Jev 1.13 (0,032), pero el Brier es peor (0,350 frente a 0,181); en Kev v4 y v9 dev tanto Brier (0,420 y 0,506) como ECE (0,103 y 0,096) quedan lejos de Jev 1.13. No conviene asumir calibración fiable en dominios Kev.
- Brecha respecto al profesor: pierde 12,37 puntos de media frente a Decido-1 en CPU (73,01 frente a 85,38) y la caída es mayor en Nimble (58,87 frente a 87,23).
- Sesgos: no se publica análisis de sesgos ni composición del dataset de destilación.
- Riesgo en producción: los umbrales de decisión deben calibrarse con datos propios; las respuestas son distribuciones de probabilidad, no etiquetas verificadas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero las licencias de los modelos y datasets implicados en la destilación (Decido-1, Gemma-4) no se detallan en la model card.
- Dependencia del software del autor: el acceso cómodo a los formatos Jev y al servidor depende del paquete `decido-ai` y de `decido-ai[server]`.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/decido-ai/decido-1-fast-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Decido-1 (profesor): https://huggingface.co/decido-ai/decido-1-26b-a4b
- Decido-1-Ultra: https://huggingface.co/decido-ai/decido-1-ultra-0.6b
- Decido-1-Max: https://huggingface.co/decido-ai/decido-1-max-26b-a4b
- Decido-1-Think: https://huggingface.co/decido-ai/decido-1-think-26b-a4b
- Decido-Web 3: https://huggingface.co/decido-ai/decido-web-3
- Decido-Web 3 Fast: https://huggingface.co/decido-ai/decido-web-3-fast
- Decido-Vision v2: https://huggingface.co/decido-ai/decido-vision-v2
- Decido-Vision-1-Fast: https://huggingface.co/decido-ai/decido-vision-1-fast
- Colección Decido 1: https://huggingface.co/collections/decido-ai/decido-1-6aed66fd09af05c057795ca8
- Documentación y playground: https://getdecido.ai
- Paquete Python: https://pypi.org/project/decido-ai/
