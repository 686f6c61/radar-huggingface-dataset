# aioas/orderpatch-4b-GGUF

## Resumen

OrderPatch-4B GGUF es la distribucion cuantizada en formato GGUF del modelo OrderPatch-4B, un ajuste fino (adaptacion LoRA fusionada) sobre Qwen3.5-4B orientado a la comprension y edicion de pedidos (order understanding). Lo publica el usuario aioas y esta pensado para ejecutarse de forma totalmente offline en un portatil convencional mediante llama.cpp u Ollama, sin necesidad de conexion a internet.

El modelo base tiene 4.205.751.296 parametros en pesos completos (aproximadamente 4,2 mil millones) y hereda la arquitectura transformer de Qwen3.5-4B. Se distribuye unicamente en dos cuantizaciones (Q8_0 y Q6_K) porque, segun el autor, Q4_K_M degrada notablemente el rendimiento (pierde nueve respuestas en su conjunto de evaluacion). El modelo esta especializado en una tarea acotada: proponer ediciones de pedidos que despues deben validarse con comprobaciones deterministas y aprobacion humana.

Su relevancia practica reside en el enfoque de despliegue: un modelo de 4B cuantizado a 3,5-4,5 GB que cabe en cualquier portatil moderno, con soporte multilingue para ingles y cinco idiomas de la India (hindi, kannada, tamil, telugu y marati), y con una politica de seguridad explicita que impide escrituras automaticas sin revision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-4B; detalles finos no disponibles) |
| Parametros totales | 4.205.751.296 (pesos completos segun metadatos del Hub) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (4,5 GB) y Q6_K (3,5 GB); Q4_K_M descartado por el autor |
| Idiomas soportados | Ingles (en), hindi (hi), kannada (kn), tamil (ta), telugu (te), marati (mr) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer denso de aproximadamente 4,2 mil millones de parametros. Sobre esa base se aplico una adaptacion LoRA identificada por el autor como "merge 7+10 adapter", que se fusiono en los pesos del modelo base antes de cuantizar con llama.cpp. No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion destacable no esta en la arquitectura sino en el flujo de uso: el modelo solo propone una edicion de pedido, y esa propuesta debe pasar por las comprobaciones deterministas de OrderPatch (`python -m orderpatch`, incluidas en el repositorio del modelo principal) y por la aprobacion de una persona antes de cualquier escritura. Este diseno de "modelo como proponente, sistema como verificador" reduce el riesgo de alucinacion en un dominio transaccional. El autor documenta tambien una evaluacion propia sobre 40 casos nuevos: Q8_0 acierta 36/40 (igual que el modelo completo) y Q6_K acierta 35/40.

## Capacidades

- Generacion de texto conversacional en ingles y cinco idiomas de la India.
- Comprension de pedidos y propuesta de ediciones sobre ellos (tarea principal del ajuste).
- Razonamiento multi-turno dentro de una conversacion (etiqueta `conversational` en el Hub).
- Ejecucion offline: no requiere conexion a internet en tiempo de inferencia.
- Integracion con llama.cpp y Ollama mediante archivos GGUF.
- Compatibilidad con endpoints estilo API (etiqueta `endpoints_compatible`).
- No se documentan capacidades de vision, audio, tool calling nativo ni modo de razonamiento extendido.

## Casos de uso

- Edicion asistida de pedidos en comercio electronico: el modelo recibe el pedido en lenguaje natural o estructurado y propone la modificacion (cambio de cantidad, direccion o articulo); la propuesta se valida con las comprobaciones de OrderPatch y la aprueba un operador antes de escribir en el sistema.
- Atencion al cliente en tiendas con poca conectividad: al ejecutarse offline en un portatil, permite gestionar conversaciones de modificacion de pedidos en puntos de venta o almacenes sin red estable.
- Despliegue en el borde (edge) para mercados de la India: el soporte de hindi, kannada, tamil, telugu y marati permite atender clientes en su idioma en dispositivos modestos con Q6_K (3,5 GB).
- Prototipado rapido de flujos de revision humana: al ser un GGUF ligero, se puede integrar en un pipeline local que muestre la propuesta del modelo y exija confirmacion antes de aplicar cambios.
- Evaluacion de calidad de adaptaciones LoRA: el modelo sirve como referencia cuantizada para comparar el comportamiento del adaptador fusionado frente al modelo completo en una tarea concreta (36/40 frente a 36/40 en Q8_0).
- Demos y pruebas en portatiles sin GPU dedicada: llama-server o Ollama permiten levantar un servidor local de inferencia con un solo archivo de 3,5-4,5 GB.

## Benchmarks y rendimiento

El autor publica una evaluacion propia sobre 40 casos nuevos de edicion de pedidos:

| Modelo / cuantizacion | Tamano | Aciertos sobre 40 casos |
|---|---:|---:|
| OrderPatch-4B completo | No disponible | 36/40 |
| orderpatch-Q8_0.gguf | 4,5 GB | 36/40 |
| orderpatch-Q6_K.gguf | 3,5 GB | 35/40 |
| Q4_K_M | No disponible | Descartado (pierde 9 respuestas) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5 GB con Q8_0 y 3,5-4 GB con Q6_K, mas el overhead de contexto y del servidor de inferencia.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090); tambien funciona en CPU.
- Cabe en GPU consumer: si, en tarjetas de 6-8 GB o superiores; en CPU es viable gracias al tamano reducido de los GGUF.
- Opciones de despliegue: llama.cpp (`llama-server -m orderpatch-Q8_0.gguf`) y Ollama (`ollama create orderpatch -f Modelfile` tras renombrar el archivo a `orderpatch.gguf`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OrderPatch-4B GGUF (Q8_0 / Q6_K) | 4,2 B | No disponible | 36/40 y 35/40 en 40 casos propios | Apache-2.0 | GGUF en Hugging Face |
| OrderPatch-4B (modelo completo) | 4,2 B | No disponible | 36/40 en 40 casos propios | Apache-2.0 | Pesos completos en Hugging Face |
| Qwen3.5-4B (base) | 4,2 B | No disponible | No evaluado en la tarea de pedidos | Apache-2.0 (segun el autor) | Disponible como modelo base |

No se dispone de datos comparativos con otros modelos especializados en comprension de pedidos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo propone ediciones de pedidos; no debe ejecutar escrituras por si mismo. El flujo recomendado exige pasar la respuesta por las comprobaciones de OrderPatch y la aprobacion humana.
- Riesgo de alucinacion inherente a un modelo de 4B: la evaluacion del autor muestra 4 fallos de 40 casos incluso con Q8_0, por lo que la verificacion determinista es imprescindible.
- La cuantizacion Q4_K_M degrada gravemente el rendimiento (pierde nueve respuestas), por lo que no se ofrece; no se recomienda generar cuantizaciones mas agresivas sin reevaluar.
- Longitud de contexto no documentada; no se debe asumir una ventana amplia para pedidos muy largos.
- El soporte multilingue se limita a ingles y cinco idiomas de la India; no hay datos sobre calidad por idioma.
- La licencia es Apache-2.0, igual que el modelo base Qwen3.5-4B, pero el autor advierte de que la adaptacion no ha confirmado por escrito sus terminos de exportacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una publicacion reciente y sin validacion externa de la comunidad.
- No se documentan capacidades de tool calling nativo ni de agentes multi-paso.

## Enlaces

- Repositorio GGUF: https://huggingface.co/aioas/orderpatch-4b-GGUF
- Modelo base OrderPatch-4B: https://huggingface.co/aioas/orderpatch-4b
- Modelo base original Qwen3.5-4B: no disponible como enlace en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
