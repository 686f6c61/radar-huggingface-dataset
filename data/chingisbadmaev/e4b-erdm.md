# chingisbadmaev/e4b-erdm

## Resumen

`e4b-erdm` es un ajuste fino (finetune) del modelo `google/gemma-4-E4B-it` desarrollado por el usuario chingisbadmaev, especializado en traduccion bidireccional ingles-ruso de mensajes de atencion al cliente. El ambito cubre temas concretos del dominio: recargas de saldo, retiradas de fondos, reembolsos, verificacion de identidad, apuestas deportivas y bonos de juego. El modelo se distribuye como un unico checkpoint con los pesos LoRA ya fusionados, de modo que no requiere cargar adaptadores por separado.

El checkpoint tiene 7.996.156.490 parametros (aproximadamente 8.000 millones) en formato safetensors, con un tamano de repositorio de 32,0 GB y un archivo de pesos de unos 16 GB en BF16. La ventana de contexto operativa recomendada es de 4096 tokens en total (entrada mas salida), de los cuales se reservan 1024 para la traduccion, dejando unos 3072 tokens para el prompt del sistema, la plantilla de chat y el mensaje a traducir. El modelo hereda la arquitectura multimodal de la familia Gemma 4, aunque el perfil de despliegue documentado desactiva explicitamente las entradas de imagen, audio y video.

Su relevancia practica es acotada pero clara: es un modelo pequeno (8B) con un dominio muy definido, pensado para desplegarse en un entorno de soporte al cliente con vLLM y baja latencia, usando decodificacion determinista (`temperature=0.0`) y un prompt estatico fijo (`P1.json`) que fija el comportamiento de traduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de la familia Gemma 4 (heredada de `google/gemma-4-E4B-it`); detalles internos no disponibles |
| Parametros totales | 7.996.156.490 (aproximadamente 8B) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens en total (entrada + salida); 3072 tokens utiles de entrada con reserva de 1024 para la respuesta |
| Tipos de cuantizacion | no disponible (el despliegue documentado usa BF16) |
| Idiomas soportados | ingles (en) y ruso (ru) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un finetune de `google/gemma-4-E4B-it`, por lo que hereda la arquitectura transformer multimodal de la familia Gemma 4. El autor indica que los pesos LoRA estan ya fusionados en el checkpoint, de forma que un unico modelo sirve para ambas direcciones de traduccion (EN a RU y RU a EN) sin cambiar de adaptador. El pipeline declarado en el Hub es `translation`, con etiquetas adicionales de `text-generation` y `customer-support`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla la arquitectura interna mas alla de la herencia de Gemma 4. Como innovacion operativa destacable, el autor proporciona un prompt de sistema estatico (`P1.json`) y una funcion auxiliar (`messages()` en `reference.py`) que construye el par de mensajes `system` + `user` requerido, junto con una configuracion de generacion determinista y tokens de parada especificos (token 1 para `<eos>` y token 106 para `<turn|>`).

## Capacidades

- Traduccion bidireccional EN a RU y RU a EN de mensajes individuales de clientes y operadores.
- Dominio especializado en atencion al cliente: recargas de saldo, retiradas, reembolsos, verificacion, apuestas deportivas y bonos de juego.
- Generacion de texto con decodificacion determinista (`temperature=0.0`, `top_p=1.0` en vLLM; `do_sample=False` en Transformers).
- Soporte de la plantilla de chat de Gemma 4 mediante `tokenizer.apply_chat_template`.
- Compatibilidad con el servidor OpenAI-compatible de vLLM (Chat Completions API).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta soporte de vision, audio ni video en este perfil (el despliegue recomendado los desactiva con `--limit-mm-per-prompt '{"image":0,"audio":0,"video":0}'`).
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Traduccion en tiempo real de conversaciones de soporte: el modelo traduce cada mensaje del cliente o del operador entre ingles y ruso con un prompt fijo (`P1.json`), lo que permite integrarlo en un chat de atencion al cliente con latencia baja gracias a sus 8B de parametros y a la decodificacion determinista.
- Gestion de tickets de reembolso y disputas: el modelo esta entrenado en el vocabulario de reembolsos y verificacion, por lo que mantiene matices como la diferencia entre solicitar un reembolso y recibirlo (ejemplo documentado en `smoke.json`).
- Soporte de apuestas deportivas y bonos: traduccion de consultas sobre historial de apuestas, bonos de juego y movimientos de cuenta, un dominio especifico donde un modelo generalista suele fallar en terminologia.
- Traduccion de mensajes de verificacion de identidad: el modelo puede traducir instrucciones de KYC entre ambos idiomas dentro del flujo de onboarding de una plataforma financiera o de apuestas.
- Integracion en pipelines de backoffice: mediante la API compatible con OpenAI de vLLM, el modelo se puede insertar en un microservicio que traduzca lotes de mensajes historicos o transcripciones para analitica.
- Despliegue en infraestructura propia con control de datos: al ser un checkpoint de 8B en BF16 (unos 16 GB de pesos), se puede servir en una unica GPU con vLLM sin depender de APIs externas, algo relevante para datos de clientes sensibles.
- Traduccion de notificaciones transaccionales: mensajes cortos de recarga, retirada o devolucion que requieren consistencia terminologica entre idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo incluye un conjunto de ejemplos de control (`smoke.json`) con dos traducciones de referencia (EN a RU y RU a EN) y no reporta metricas como BLEU, COMET, MMLU ni evaluaciones comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa unos 16 GB en BF16; el autor recomienda anadir espacio para el cache de contexto y los buffers del motor de inferencia, por lo que se necesita una GPU con al menos 24 GB de VRAM para un despliegue comodo con `--max-model-len 4096`.
- GPU recomendadas: el autor indica que se requiere una GPU con soporte de BF16; no especifica modelos concretos. Por tamano, encajan GPU de datacenter como A100, H100 o L40S, y GPU de consumo de gama alta con 24 GB o mas (por ejemplo, RTX 4090).
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas de VRAM en BF16; con cuantizacion a 8 o 4 bits cabria en tarjetas de 16 GB o menos, aunque el autor no documenta cuantizaciones.
- Opciones de despliegue: vLLM 0.31.0 (version usada por el autor en las pruebas con un adaptador separado), Transformers con soporte de Gemma 4 (verificacion del checkpoint autonomo), y servidor OpenAI-compatible de vLLM. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El autor solo indica que el servidor vLLM se ejecuta en local y que el cliente usa un timeout de 60 segundos por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `chingisbadmaev/e4b-erdm` | ~8B | 4096 tokens | en, ru | no disponible | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| `google/gemma-4-E4B-it` (modelo base) | ~8B | no disponible | multilingue | no disponible | Hugging Face (modelo base oficial) |
| Modelos de traduccion especializados EN-RU | no disponible | no disponible | en, ru | no disponible | no disponible |

El modelo base `google/gemma-4-E4B-it` es la alternativa natural: mismo tamano y misma arquitectura, pero sin el ajuste especifico para terminologia de atencion al cliente. No se dispone de datos de benchmarks que permitan comparar el rendimiento de `e4b-erdm` frente a su base ni frente a otros modelos de traduccion.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta evaluaciones de sesgo.
- Riesgo de alucinacion: el modelo puede producir traducciones fluidas pero incorrectas en matices financieros; el propio autor advierte de que en el ejemplo de control es importante preservar la diferencia entre solicitar un reembolso y recibirlo.
- Limitaciones de contexto: la ventana total es de 4096 tokens y, tras reservar 1024 para la respuesta, solo quedan 3072 tokens para el prompt del sistema, la plantilla de chat y el mensaje. Si se supera el limite, la traduccion puede truncarse (`finish_reason="length"`).
- Limitaciones de idioma: solo cubre ingles y ruso; no soporta otras lenguas.
- Limitaciones de formato: el perfil no admite historia de dialogo, rol del remitente ni glosario dinamico; cada peticion debe contener exactamente dos mensajes (`system` y `user`).
- Restricciones de licencia: la licencia no esta disponible en los metadatos del Hub, por lo que no se puede confirmar si el uso comercial esta permitido.
- Caveat de produccion: el autor recomienda verificar las respuestas de vLLM con los ejemplos de `smoke.json` antes de dirigir trafico real, y fijar una revision concreta (`--revision <SHA>`) para despliegues reproducibles.
- El modelo se publico con 0 descargas y 0 likes, sin evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chingisbadmaev/e4b-erdm
- Prompt estatico `P1.json`: https://huggingface.co/chingisbadmaev/e4b-erdm/blob/main/P1.json
- Script de referencia `reference.py`: https://huggingface.co/chingisbadmaev/e4b-erdm/blob/main/reference.py
- Ejemplos de control `smoke.json`: https://huggingface.co/chingisbadmaev/e4b-erdm/blob/main/smoke.json
- Configuracion de inferencia `inference.json`: https://huggingface.co/chingisbadmaev/e4b-erdm/blob/main/inference.json
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Documentacion de vLLM CLI serve: https://docs.vllm.ai/en/stable/cli/serve/
- Documentacion del servidor OpenAI-compatible de vLLM: https://docs.vllm.ai/en/stable/serving/online_serving/openai_compatible_server/
- Guia de Hugging Face CLI: https://huggingface.co/docs/huggingface_hub/en/guides/cli
