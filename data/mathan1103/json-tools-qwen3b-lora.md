# Mathan1103/json-tools-qwen3b-lora

## Resumen

json-tools-qwen3b-lora es un adaptador LoRA de PEFT desarrollado por Mathan1103 sobre el modelo base Qwen2.5-3B-Instruct. Su proposito es convertir mensajes de atencion al cliente de comercio electronico en acciones estructuradas en JSON: crear un pedido, actualizar una direccion, cancelar o rastrear un envio, solicitar un reembolso, abrir un ticket de soporte, derivar a un agente humano o pedir informacion faltante. No es un modelo generalista, sino un componente especializado para enrutamiento de APIs en sistemas de soporte automatizado.

El repositorio de Hugging Face contiene unicamente el adaptador (119.801.528 bytes en `adapter_model.safetensors`), los ficheros del tokenizer y una plantilla de chat. No incluye pesos fusionados ni una version GGUF lista para ejecutar. El adaptador emplea rango 16, alpha 32, dropout 0,05 y actua sobre las proyecciones de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `up_proj`, `gate_proj`, `down_proj`).

La relevancia de esta ficha es acotada: se trata de un adaptador de nicho, con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y con un conjunto de datos sintetico. Resulta util como referencia tecnica de como estructurar un enrutador JSON sobre un modelo de 3B, pero no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA de PEFT |
| Parametros totales | Aproximadamente 3.090 millones (modelo base Qwen2.5-3B-Instruct); el adaptador ocupa unos 120 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No declarada en el adaptador; la evaluacion se realizo con 4.096 tokens y se recomienda un minimo de 4.096 |
| Tipos de cuantizacion | El adaptador se distribuye en Safetensors (sin cuantizar); la evaluacion se hizo con base Q8_0 en GGUF y adaptador convertido a GGUF Q8_0 |
| Idiomas soportados | Ingles (segun el dataset del proyecto); el modelo base Qwen2.5 soporta multiples idiomas |
| Licencia | No declarada para el adaptador; el modelo base figura como `other` en Hugging Face |
| Formato de pesos | Safetensors (adaptador PEFT); conversion GGUF posible via llama.cpp |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B-Instruct, un transformer decoder-only con atencion causal estandar, RoPE y las optimizaciones habituales de la familia Qwen2.5 (SwiGLU en el MLP, RMSNorm). El LoRA tiene rango 16, alpha 32 y dropout 0,05, y se inyecta en las siete proyecciones lineales principales del bloque transformer. La configuracion PEFT corresponde a la version 0.21.3.

El entrenamiento reportado es QLoRA, aunque el repositorio no documenta optimizador, tasa de aprendizaje, tamano de lote, numero de epocas, longitud de secuencia ni los ajustes de cuantizacion usados. El conjunto de datos del proyecto consta de 1.000 ejemplos de entrenamiento, 150 de validacion y 500 de test, generados de forma sintetica y validados contra esquema, cubriendo siete herramientas, peticiones multiaccion, casos de informacion faltante y mensajes fuera de alcance. El repositorio no confirma que el adaptador subido se entrenase exactamente con esos ficheros.

## Capacidades

- Generacion de JSON estructurado a partir de mensajes de texto libre de clientes de comercio electronico.
- Seleccion y ordenacion de herramientas (tool routing) entre siete acciones predefinidas.
- Manejo de peticiones multiaccion en una sola respuesta.
- Deteccion de informacion requerida faltante y generacion de peticiones de aclaracion.
- Clasificacion de derivacion a agente humano con campos `reason` y `urgency`.
- Devolucion de una lista de acciones vacia para peticiones fuera de alcance.
- Cumplimiento de esquema JSON verificable mediante `schemas.validate()`.
- No soporta de forma declarada vision, audio, tool calling generico ni modo de razonamiento extendido; sus capacidades se limitan al enrutamiento JSON descrito.

## Casos de uso

- Enrutamiento de tickets de soporte: el adaptador recibe el mensaje del cliente y emite un JSON con la accion (`create_order`, `track_order`, `cancel_order`, etc.) que el backend traduce a llamadas de API. Es adecuado porque el formato de salida es fijo y validable.
- Aclaracion de informacion faltante: cuando el cliente omite el numero de pedido o la direccion, el modelo genera una peticion de aclaracion en lugar de inventar datos, gracias a los ejemplos de informacion faltante del dataset.
- Derivacion a agente humano: clasifica mensajes que requieren intervencion manual y rellena `reason` y `urgency`; conviene revisar estos campos porque son el punto mas debil segun la evaluacion del autor.
- Procesamiento por lotes de correos de soporte: al ser un modelo de 3B, puede ejecutarse en CPU con llama.cpp y procesar colas de mensajes sin GPU dedicada.
- Preclasificacion en pipelines de CI/CD de agentes conversacionales: sirve como primer filtro antes de un modelo mayor, reduciendo coste por token en el enrutamiento inicial.
- Prototipado de esquemas de accion: util para validar el diseno de un schema JSON de acciones de soporte antes de entrenar un modelo mayor o fusionar el adaptador.
- Filtrado de peticiones fuera de alcance: devuelve lista vacia ante mensajes que no corresponden a ninguna herramienta, evitando que el backend ejecute acciones no solicitadas.

## Benchmarks y rendimiento

El autor reporta una evaluacion sobre los 500 ejemplos sinteticos de test con llama.cpp en CPU (Q8_0), sin GPU disponible. El unico dato cuantitativo concreto es el de la clasificacion de derivacion a humano: 3 de 54 ejemplos `single_connect_human_agent` coincidieron exactamente con la salida de referencia, principalmente por discrepancias en `reason` y `urgency`. No se publican cifras agregadas de exact-match, validez de esquema ni F1 por herramienta.

| Metrica | Resultado | Notas |
|---|---|---|
| Exact-match en `single_connect_human_agent` | 3/54 | Principal debilidad identificada por el autor |
| Validez de esquema JSON | No disponible | Se valida con `schemas.validate()` pero no se publica tasa |
| Exact-match global (500 ejemplos) | No disponible | No reportado |
| Prueba restringida (constrained) | 6 ejemplos superados | Smoke test, no ejecucion completa |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 3B en FP16 requiere unos 6 GB; en Q8_0 unos 3,5 GB; en Q4_K_M unos 2 GB. El adaptador anade unos 120 MB en Safetensors o su equivalente GGUF.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para despliegues de mayor concurrencia. Cabe holgadamente en cualquier GPU consumer con 6 GB o mas.
- Cabe en GPU consumer: si, en RTX 3060, RTX 4060, RTX 4070 y superiores con cuantizacion Q8_0 o inferior.
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora`), vLLM con soporte PEFT, TGI y transformers con PEFT. La importacion directa del adaptador Safetensors en Ollama fue rechazada por la version instalada; se requiere conversion a GGUF.
- Latencia y throughput: no disponibles. La evaluacion del autor se ejecuto en CPU con llama.cpp, sin mediciones de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| json-tools-qwen3b-lora | ~3B + LoRA r16 | >=4.096 (recomendado) | Enrutamiento JSON de soporte | No declarada | Adaptador en HF |
| Qwen2.5-3B-Instruct | ~3B | 32.768 tokens (segun modelo base) | Proposito general, instrucciones | `other` (Qwen) | Pesos completos en HF |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32.768 tokens (segun modelo base) | Proposito general, menor coste | `other` (Qwen) | Pesos completos en HF |
| Llama 3.2 3B Instruct | ~3B | 128.000 tokens | Proposito general, instrucciones | Llama 3.2 Community License | Pesos completos en HF |

La comparativa con modelos de proposito general no es directa: el adaptador esta especializado en un schema concreto y no compite en tareas abiertas. Frente al Qwen2.5-3B-Instruct sin adaptar, la ventaja esperada es mayor adherencia al esquema JSON de soporte; frente a modelos mayores, la ventaja es el coste de inferencia en CPU.

## Limitaciones y advertencias

- El dataset de entrenamiento y test es sintetico y generado por plantillas; el rendimiento en lenguaje real de clientes puede diferir notablemente.
- El repositorio no confirma que el adaptador subido se entrenase con los ficheros de datos descritos en la model card.
- El cumplimiento de esquema no garantiza correccion semantica: el modelo puede elegir un enum, una urgencia o una aclaracion incorrectos produciendo JSON valido.
- La clasificacion de derivacion a humano es debil (3/54 exact-match), con errores en `reason` y `urgency`; requiere revision humana.
- No se declara licencia para el adaptador; el modelo base figura como `other`. Antes de uso comercial o redistribucion hay que revisar los terminos del modelo base y anadir terminos explicitos.
- No es un modelo fusionado: requiere el Qwen2.5-3B-Instruct exacto y un runtime compatible con PEFT; no funciona con `ollama run hf.co/...` de forma directa.
- La evaluacion se realizo en CPU con llama.cpp, sin GPU; el rendimiento en GPU no esta medido.
- El modelo no debe usarse para ejecutar compras, reembolsos o cambios de cuenta sin comprobaciones de autorizacion independientes.
- Uso fuera de alcance: preguntas generales, decisiones legales o de seguridad y tratar la salida como instrucciones de confianza.
- Idioma: el dataset disponible es solo en ingles; el comportamiento en castellano no esta evaluado.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Mathan1103/json-tools-qwen3b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Paper o demo: no disponible
