# LazareA/qwen3-0.6b-support-triage-lora

## Resumen

El modelo `LazareA/qwen3-0.6b-support-triage-lora` es un adaptador LoRA sobre el modelo base Qwen/Qwen3-0.6B, desarrollado por el usuario LazareA. Su funcion es leer un mensaje de atencion al cliente y devolver un registro JSON de enrutamiento (triage) con tres campos: categoria, intent y numero de pedido. Cubre 11 categorias y 27 intents, y copia el numero de pedido exactamente del mensaje original o devuelve `null` si no aparece. El objetivo es demostrar que un modelo local de 0,6 mil millones de parametros, ajustado con LoRA, puede igualar o superar a una API comercial (Gemini 3 Flash) en una tarea de extraccion estructurada, con coste marginal cero y latencia controlada.

El adaptador se entreno con Unsloth y TRL sobre una GPU T4 gratuita de Colab, con rango 16, una epoca y 8.000 ejemplos del dataset Bitext de atencion al cliente. El repositorio incluye un informe tecnico, codigo de evaluacion y una version GGUF de 4 bits (Q4_K_M, 396 MB) para Ollama y llama.cpp, lo que permite ejecutarlo en un Mac de 8 GB. La relevancia actual reside en su enfoque empirico: compara el ajuste fino local frente a una API frontier con metricas exactas, un juez LLM ciego, latencia y coste por cada 1.000 peticiones.

El modelo esta pensado como componente de un pipeline de triage, no como asistente conversacional general. El autor advierte explicitamente que la salida debe validarse en produccion (JSON parseable, etiquetas conocidas y numero de pedido presente en el mensaje) antes de enrutar automaticamente; en caso contrario, el mensaje debe derivarse a una persona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | 16-bit (adaptador original); GGUF Q4_K_M en repositorio separado |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA); GGUF en el repositorio `qwen3-0.6b-support-triage-GGUF` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-0.6B, un transformer decoder-only de la familia Qwen3. El ajuste se realizo con LoRA de rango 16 durante una sola epoca sobre 8.000 ejemplos del dataset Bitext Customer Support LLM Chatbot Training Dataset. El entrenamiento se ejecuto en una GPU T4 gratuita de Colab usando Unsloth para acelerar el proceso y TRL para el bucle de entrenamiento supervisado. No se menciona RLHF ni DPO; se trata de un ajuste supervisado de instrucciones con formato de prompt plano.

El prompt de inferencia es deliberadamente simple y no usa la plantilla de chat: `### Message\n<mensaje>\n### Record\n`. La salida esperada es un objeto JSON de una linea con las claves `category`, `intent` y `order_number`. El modelo se evaluo con decodificacion determinista (`do_sample=False`, `max_new_tokens=48`). El repositorio incluye un esquema de validacion (`triage/schema.py`) que comprueba que el JSON parsea, que las etiquetas pertenecen al conjunto conocido y que el numero de pedido aparece literalmente en el mensaje de entrada.

## Capacidades

- Extraccion de informacion estructurada: genera un registro JSON con categoria, intent y numero de pedido a partir de texto libre.
- Clasificacion en 11 categorias y 27 intents predefinidos del dominio de atencion al cliente.
- Copia literal de numeros de pedido con formato tipo `PX300127`, o `null` cuando no existe.
- Salida JSON valida en el 100% de los casos medidos en el conjunto de test retenido y en el conjunto escrito a mano.
- Generacion de texto en ingles; no se documenta soporte multilingue.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.
- No se documenta modo de razonamiento explicito ni etiquetas think en la informacion disponible.

## Casos de uso

- Triage automatizado de tickets de soporte: el modelo lee el mensaje del cliente y emite un JSON que un sistema de ticketing (Zendesk, Freshdesk, etc.) puede usar para asignar categoria, intent y pedido sin intervencion humana, con validacion previa del esquema.
- Enrutamiento a colas especializadas: la categoria e intent permiten dirigir el ticket al equipo de reembolsos, envios o cuenta, reduciendo el tiempo de primera respuesta.
- Extraccion de numeros de pedido para integraciones: el campo `order_number` se puede usar para consultar el estado del pedido en un ERP o sistema logistico, siempre que el validador confirme que el numero aparece en el mensaje.
- Clasificacion previa a un LLM mayor: usar este modelo de 0,6B como filtro barato y enviar solo los casos ambiguos o de baja confianza a un modelo mayor o a un humano, reduciendo coste por peticion.
- Despliegue en el borde o en portatiles: la version GGUF Q4_K_M (396 MB) corre en Ollama sobre un Mac de 8 GB con latencia de 203 ms por peticion, adecuada para demos, prototipos o entornos sin GPU.
- Evaluacion de pipelines de extraccion: el repositorio incluye un juez LLM ciego y metricas exactas que sirven como referencia para comparar alternativas (clasificadores clasicos, APIs comerciales) en la misma tarea.
- Procesamiento por lotes de correos o formularios historicos: al ser local y sin coste de API, permite reprocesar grandes volumenes de mensajes para poblar un data warehouse de incidencias.

## Benchmarks y rendimiento

Conjunto de test retenido (mensajes del dataset publico no usados en entrenamiento):

| Sistema | Tamano | Registro completo correcto | JSON valido | Nota del juez (1-5) | Latencia por mensaje | Coste por 1.000 peticiones |
|---|---|---|---|---|---|---|
| SmolLM2-135M, solo instrucciones | 135M | 0,0% (n=100) | 0,0% | 1,00 (n=100) | 480 ms (CPU, por lotes) | 0 $ API (+ ~0,0067 $ computo) |
| SmolLM2-135M, instrucciones + 8 ejemplos | 135M | 8,0% (n=100) | 100,0% | 2,99 (n=100) | 865 ms (CPU, por lotes) | 0 $ API (+ ~0,0120 $ computo) |
| SmolLM2-135M ajustado (LoRA, repo original) | 135M | 97,4% (n=1000) | 99,9% | 4,98 (n=100) | 766 ms (CPU, 1 peticion) | 0 $ API (+ ~0,0106 $ computo) |
| Qwen3-0.6B, solo instrucciones | 0,6B | 12,0% (n=100) | 100,0% | 3,03 (n=100) | 143 ms (GPU T4, por lotes) | 0 $ API (+ ~0,0140 $ computo) |
| Qwen3-0.6B ajustado (LoRA, Unsloth) | 0,6B | 99,7% (n=1000) | 100,0% | 5,00 (n=100) | 837 ms (GPU T4, 16-bit, 1 peticion) | 0 $ API (+ ~0,0814 $ computo) |
| Qwen3-0.6B ajustado, GGUF 4-bit en Ollama (Mac) | 0,6B (Q4_K_M, 396 MB) | 99,5% (n=200) | 100,0% | no disponible | 203 ms (Mac 8 GB, GPU Apple Metal, Ollama 4-bit, 1 peticion); 222 ms solo CPU | 0 $ API (+ ~0,0028 $ computo) |
| TF-IDF + regresion logistica + regex | no disponible | 95,5% (n=1000) | 100,0% | 4,95 (n=100) | 0,01 ms (CPU) | 0 $ API (+ ~0,0000 $ computo) |
| Gemini 3 Flash (API), solo instrucciones | grande (no revelado) | 94,0% (n=200) | 100,0% | 4,94 (n=100) | 2227 ms (API, nivel gratuito, 1 peticion) | 1,01 $ API (252 tokens entrada + 294 salida por peticion) |

Conjunto escrito a mano (60 mensajes con estilo distinto, `evals/challenge.jsonl`):

| Sistema | Registro completo correcto | Intent correcto | Numero de pedido encontrado | JSON valido |
|---|---|---|---|---|
| SmolLM2-135M, solo instrucciones | 0,0% | 0,0% | 0,0% | 0,0% |
| SmolLM2-135M, instrucciones + 8 ejemplos | 1,7% | 16,7% | 6,2% | 98,3% |
| SmolLM2-135M ajustado (LoRA, repo original) | 65,0% | 66,7% | 93,8% | 100,0% |
| Qwen3-0.6B, solo instrucciones | 13,3% | 26,7% | 68,8% | 100,0% |
| Qwen3-0.6B ajustado (LoRA, Unsloth) | 81,7% | 81,7% | 100,0% | 100,0% |
| Qwen3-0.6B ajustado, GGUF 4-bit en Ollama (Mac) | 83,3% | 83,3% | 100,0% | 100,0% |
| TF-IDF + regresion logistica + regex | 71,7% | 73,3% | 100,0% | 100,0% |
| Gemini 3 Flash (API), solo instrucciones | 88,3% | 98,3% | 68,8% | 100,0% |

Calibracion del juez (gemini-3.5-flash-lite, 100 mensajes de test, 700 salidas evaluadas): una nota de 4-5 coincide con un registro exactamente correcto el 94,6% de las veces (kappa de Cohen 0,886); nota media 4,98 cuando el registro es exacto y 2,21 cuando es incorrecto; 2 registros exactos recibieron notas de 1-3 y 36 registros incorrectos recibieron notas de 4-5.

Coste de referencia: gemini-3-flash-preview a 0,5 $ por millon de tokens de entrada y 3,0 $ por millon de salida (consultado el 2026-11-19; los tokens de razonamiento se facturan como salida). El computo local se estima a 0,05 $/h en una maquina pequena o portatil y 0,35 $/h en una GPU T4 en la nube, multiplicado por el tiempo medido por mensaje, sin paralelismo.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en 16-bit sobre Qwen3-0.6B requiere aproximadamente 1,5-2 GB de VRAM (pesos del modelo base mas adaptador); la version GGUF Q4_K_M ocupa 396 MB en disco y puede ejecutarse en CPU o GPU integrada.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o GPU de datacenter (T4, A100, H100) para la version 16-bit; la T4 es suficiente segun las mediciones del autor.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 2 GB de VRAM; la version GGUF funciona en un Mac de 8 GB con GPU Apple (Metal) y tambien solo con CPU.
- Opciones de despliegue: transformers + peft (con `merge_and_unload`), Ollama y llama.cpp mediante el repositorio GGUF, y vLLM o TGI si se fusiona el adaptador en el modelo base.
- Latencia y throughput medidos: 837 ms por peticion en T4 con 16-bit y una peticion; 203 ms por peticion en Mac de 8 GB con Ollama 4-bit y GPU Metal; 222 ms solo CPU; 143 ms por lotes en T4 para el modelo base sin ajustar. No se documenta throughput agregado con paralelismo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Registro correcto (test retenido) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B + LoRA (este modelo) | 0,6B | no disponible | 99,7% (n=1000) | Apache 2.0 | Hugging Face (adaptador + GGUF) |
| SmolLM2-135M ajustado (repo original) | 135M | no disponible | 97,4% (n=1000) | no disponible en la informacion | Hugging Face |
| Gemini 3 Flash (API) | grande (no revelado) | no disponible | 94,0% (n=200) | propietaria | API de pago |
| TF-IDF + regresion logistica + regex | no aplica | no aplica | 95,5% (n=1000) | no disponible en la informacion | codigo local |

En el conjunto escrito a mano, mas realista, el orden cambia: Gemini 3 Flash obtiene 88,3% de registros correctos, este modelo 81,7% (83,3% en GGUF), el clasificador TF-IDF 71,7% y SmolLM2-135M ajustado 65,0%. El modelo destaca por combinar precision alta en datos del mismo dominio, coste marginal cero y despliegue local, mientras que la API comercial mantiene ventaja en mensajes fuera de distribucion.

## Limitaciones y advertencias

- Los datos de entrenamiento son generados por plantilla, por lo que la precision en el conjunto retenido (99,7%) es optimista; el conjunto escrito a mano de 60 mensajes (81,7%) es la cifra mas realista.
- No existe etiqueta "otro": los mensajes fuera de dominio se asignan al intent mas cercano, lo que puede producir enrutamientos incorrectos.
- Solo ingles; no se documenta soporte de otros idiomas.
- Solo se admite un numero de pedido por mensaje.
- Entrenado con una sola semilla; no se documenta variabilidad entre ejecuciones.
- Riesgo de alucinacion en el campo `order_number` si no se valida contra el mensaje original; el autor exige comprobar que el numero aparece literalmente en la entrada.
- El prompt debe ser el formato plano documentado, no la plantilla de chat de Qwen3; usar la plantilla puede degradar la salida.
- En produccion es obligatorio validar el JSON, las etiquetas y el numero de pedido antes de enrutar; si falla, derivar a una persona.
- Licencia Apache 2.0 permite uso comercial, pero el dataset Bitext subyacente tiene licencia CDLA-Sharing-1.0, lo que conviene revisar si se redistribuyen datos derivados.
- El juez LLM no es perfecto: el 5,4% de las notas 4-5 correspondieron a registros incorrectos y 36 registros erroneos recibieron notas altas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LazareA/qwen3-0.6b-support-triage-lora
- Version GGUF Q4_K_M: https://huggingface.co/LazareA/qwen3-0.6b-support-triage-GGUF
- Codigo, evaluacion y salidas crudas: https://github.com/lazareaya/llm-finetune-vs-api
- Informe tecnico (PDF): https://huggingface.co/LazareA/qwen3-0.6b-support-triage-lora/blob/main/report.pdf
- Informe tecnico (Markdown): https://huggingface.co/LazareA/qwen3-0.6b-support-triage-lora/blob/main/report.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio de referencia: https://github.com/BelAnas/small-llm-lora-finetune
- Unsloth: https://github.com/unslothai/unsloth
- Dataset Bitext: https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset
- Precios de Gemini: https://aistudio.google.com/docs/pricing
