# LoyalAI/Pack-of-Pups

## Resumen

Pack of Pups es un modelo de lenguaje de tipo mixture of experts (MoE) con pesos ternarios desarrollado por LoyalAI, derivado mediante fine-tuning de Qwen/Qwen4-35B-A3B. Cuenta con 35.000 millones de parametros totales, de los cuales aproximadamente 3.000 millones se activan por token, distribuidos en 40 capas con 256 expertos por capa (8 activados por token mas un experto compartido). Su rasgo diferencial es que todos los pesos de los expertos se almacenan en ternario (-1, 0, +1), lo que reduce el modelo completo a 16,05 GB en disco frente a los 111,04 GB de la version en 16 bits.

El modelo esta orientado a asistentes personales y despliegue local: sigue instrucciones, invoca herramientas, razona antes de responder y ejecuta tareas multi-paso. Incluye una tabla de consulta ("Engram") de 20.500 millones de entradas que puede residir en SSD. La revision actual actualiza 22 proyecciones de atencion para corregir rechazos en preguntas de historia factual, manteniendo el resto de la estructura.

Su relevancia radica en demostrar que un MoE de 35B puede comprimirse 6,9 veces con pesos ternarios conservando en promedio el 92 % del rendimiento del modelo base en tareas de agentes, herramientas e instrucciones, lo que lo hace viable en hardware de consumo y en entornos con VRAM limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE, 40 capas, 256 expertos por capa, 8 activados por token + 1 experto compartido; pesos ternarios (-1, 0, +1) |
| Parametros totales | 35.000 millones (32.200 millones en expertos + tabla Engram de 20.500 millones de entradas adicionales) |
| Parametros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | 131.072 tokens (segun la configuracion de vLLM del autor) |
| Tipos de cuantizacion | Ternario nativo en expertos y tabla Engram; atencion y capas compartidas mayoritariamente en 8 bits; requiere "unpack" a bf16 para servir con vLLM |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repositorio de 16,0 GB) con script `unpack.py` para convertir a carpeta bf16 estandar |

## Arquitectura y entrenamiento

Pack of Pups hereda la arquitectura Qwen4-35B-A3B: un transformer MoE con 40 capas, cada una con 256 expertos pequenos ("pups") y un experto compartido que procesa todos los tokens. El router selecciona 8 expertos distintos por token y por capa, de modo que el modelo activa unos 3.000 millones de parametros de los 35.000 millones totales. Todos los pesos de los expertos se almacenan en ternario (-1, 0, +1), lo que reduce los 32.200 millones de pesos expertos a 8,71 GB. La atencion y las capas compartidas se guardan mayoritariamente en 8 bits (2,92 GB). Adicionalmente, el modelo incorpora una tabla de consulta denominada Engram con 20.500 millones de entradas ternarias (4,42 GB), que puede mantenerse en SSD.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que la revision actual actualiza 22 proyecciones de atencion para corregir rechazos ante preguntas de historia factual, sin modificar los expertos ternarios, la tabla Engram, el tokenizer ni el diseno de ficheros. El modelo base es Qwen/Qwen4-35B-A3B (Apache 2.0) y se han eliminado las partes de vision. El despliegue recomendado usa vLLM 0.35.0 con los parsers `qwen3_coder` para tool calling y `qwen3` para razonamiento.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento activado por defecto (etiquetas think); puede desactivarse mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Tool calling y function calling con soporte nativo en vLLM (`--enable-auto-tool-choice`, parser `qwen3_coder`).
- Ejecucion de tareas multi-paso y uso de agentes (evaluado en τ²-bench, τ³-bench y BFCL v4).
- Seguimiento de instrucciones (IFEval, IFBench).
- Razonamiento sobre historias largas (MuSR).
- Generacion de codigo (MBPP+).
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).
- Entrada y salida exclusivamente de texto; las partes de vision del modelo base fueron eliminadas.

## Casos de uso

- Asistente personal local: el modelo cabe en 16,05 GB en disco y activa solo unos 3.000 millones de parametros por token, lo que permite ejecutarlo en un equipo domestico con GPU de consumo y mantener conversaciones multi-turno con hasta 131.072 tokens de contexto.
- Atencion al cliente automatizada con herramientas: con tool calling nativo y un 78,8 en τ²-bench, puede gestionar conversaciones donde debe consultar APIs (estado de pedidos, saldos, reservas) y encadenar varias llamadas antes de responder.
- Agentes de automatizacion de tareas administrativas: su puntuacion de 71,9 en τ³-bench (incluyendo banca) lo hace adecuado para flujos de varios pasos donde el modelo debe decidir que herramienta invocar en cada turno.
- Generacion de codigo asistida en entornos con recursos limitados: con 65,3 en MBPP+ y soporte de tool calling, puede integrarse en pipelines de CI/CD o en editores locales para autocompletar y corregir codigo sin depender de la nube.
- Razonamiento sobre documentos largos: la ventana de 131.072 tokens y el resultado de 63,3 en MuSR permiten resumir o responder preguntas sobre informes extensos, contratos o historiales.
- Despliegue en servidores con una sola GPU: la model card indica que se sirve con vLLM 0.35.0 en una H200 tras desempaquetar a bf16, lo que simplifica la infraestructura frente a modelos de 35B en precision completa.
- Prototipado de asistentes con razonamiento explicito: el modo thinking activado por defecto permite inspeccionar el razonamiento intermedio en tareas de planificacion antes de dar la respuesta final.

## Benchmarks y rendimiento

Los resultados corresponden al primer checkpoint; el autor indica que no se han repetido tras la actualizacion de factuality. La comparativa es frente a Qwen 4 35B en 16 bits, evaluados en las mismas pruebas.

| Capacidad | Benchmark | Pack of Pups | Qwen 4 35B | Porcentaje conservado |
|---|---|---:|---:|---:|
| Resolucion de problemas del usuario | τ²-bench | 78,8 | 79,9 | 99 % |
| Completado de tareas | τ³-bench (incluye banca) | 71,9 | 77,8 | 92 % |
| Herramientas y memoria | BFCL v4 (global) | 67,2 | 70,4 | 96 % |
| Seguimiento de instrucciones | IFEval | 80,0 | 87,1 | 92 % |
| Seguimiento de instrucciones (reglas nuevas) | IFBench | 41,0 | 53,0 | 77 % |
| Razonamiento sobre historias largas | MuSR | 63,3 | 66,4 | 95 % |
| Escritura de codigo | MBPP+ | 65,3 | 70,9 | 92 % |
| Media conservada | | | | 92 % |

La media se calcula sobre estas siete pruebas y excluye matematicas.

## Requisitos de hardware

- Almacenamiento: 16,05 GB para la descarga completa (tokenizer y plantilla de chat incluidos). El desempaquetado a bf16 requiere unos 112 GB adicionales de disco.
- VRAM en inferencia tras desempaquetar a bf16: no se especifica una cifra exacta; el autor sirve el modelo con vLLM en una unica H200. El peso bf16 ocupa aproximadamente 111 GB, por lo que se necesita una GPU con al menos ese orden de memoria o configuracion multi-GPU.
- GPU recomendadas: H200 (configuracion validada por el autor). Otras GPU de gran memoria (A100 80 GB, H100 80 GB) no estan confirmadas en la informacion disponible.
- GPU de consumo: no se documenta un camino de despliegue en GPU de consumo; el unico flujo descrito es el desempaquetado a bf16 y el servicio con vLLM.
- Opciones de despliegue: vLLM 0.35.0 con `--hf-overrides '{"architectures":["Qwen4ExpForConditionalGeneration"]}'`, `--language-model-only`, `--max-model-len 131072`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder` y `--reasoning-parser qwen3`. API compatible con OpenAI en `http://127.0.0.1:8000/v1`. No se mencionan llama.cpp, Ollama ni TGI.
- Parametros de muestreo recomendados: temperature 1.0, top-p 0.95, top-k 20, min-p 0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media de las 7 pruebas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pack of Pups | 35B totales / ~3B activos, pesos ternarios | 131.072 | 92 % del modelo base | Apache 2.0 | Hugging Face (LoyalAI/Pack-of-Pups) |
| Qwen4-35B-A3B (16 bits) | 35B totales / ~3B activos | No disponible en la informacion | Referencia (100 %) | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo puede dar fechas, cifras y atribuciones incorrectas; las afirmaciones concretas deben verificarse contra fuentes fiables.
- Los benchmarks corresponden al primer checkpoint y no se han repetido tras la actualizacion de factuality, por lo que los numeros publicados pueden no reflejar el comportamiento actual.
- La mayor caida respecto al modelo base se da en IFBench (77 % conservado), lo que sugiere menor robustez ante reglas de instruccion nuevas.
- Los pesos ternarios implican una perdida de precision intrinseca; la media conservada del 92 % oculta variaciones por tarea.
- El flujo de despliegue exige desempaquetar a bf16 (unos 112 GB de disco extra) y servir con vLLM; no hay soporte documentado para llama.cpp, Ollama u otras herramientas de cuantizacion.
- Las partes de vision del modelo base fueron eliminadas: no hay capacidad multimodal.
- Los idiomas soportados no estan documentados.
- La tabla Engram anade 20.500 millones de entradas ternarias (4,42 GB) que pueden residir en SSD, lo que introduce dependencia de almacenamiento durante la inferencia.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribucion y el aviso de licencia; el modelo base Qwen4-35B-A3B tambien es Apache 2.0.
- El modelo tiene un uso muy limitado en el repositorio (9 descargas, 5 likes en el momento de la consulta), por lo que no hay evidencia comunitaria extensa de su comportamiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LoyalAI/Pack-of-Pups
- Pagina del proyecto: https://loyal.ai/packofpups
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- τ²-bench: https://github.com/sierra-research/tau2-bench/tree/v0.2.0
- τ³-bench: https://github.com/sierra-research/tau2-bench/tree/v1.0.1
- BFCL v4 (leaderboard): https://gorilla.cs.berkeley.edu/leaderboard.html
