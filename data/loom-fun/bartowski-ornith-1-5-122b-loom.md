# loom-fun/bartowski-Ornith-1.5-122B-loom

## Resumen

Ornith-1.5-122B-loom es un paquete de despliegue en formato Loom (ficheros `.loom` y una tarjeta `model.json`) generado por el usuario loom-fun a partir del checkpoint GGUF sin modificar `bartowski/Ornith-1.5-122B-GGUF`, en su cuantizacion Q4_K_M. No es un modelo nuevo ni un fine-tuning: es un empaquetado optimizado para ejecutar el modelo original sobre GPUs integradas AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) mediante el motor `loom-serve` del ecosistema Loom (repositorio ROCm/hrx-system). El modelo subyacente, Ornith-1.5-122B, es un modelo multimodal de 122 mil millones de parametros con capacidades de vision (pipeline `image-text-to-text`), desarrollado por ornith-ai.

La relevancia de este paquete es fundamentalmente de rendimiento e infraestructura: la model card reporta que `loom-serve` supera a llama.cpp (ROCm y Vulkan) entre un 112 % y un 174 % en decodificacion y entre un 98 % y un 131 % en prefill sobre el mismo hardware y el mismo GGUF, alcanzando hasta el 80 % del limite roofline teorico del Strix Halo. Incorpora decodificacion especulativa mediante el drafter DFlash2 (`kaivoss/Ornith-1.5-122B-DFlash2-GGUF`) con una tasa de aceptacion del 85 % de tokens propuestos.

El paquete esta pensado para desarrolladores que quieran servir un modelo de 122B en hardware consumer AMD de memoria unificada, no en GPUs discretas: la propia tarjeta advierte que no cabe en una AMD Radeon AI PRO R9700 de 32 GB, ya que requiere unos 82 GB. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Ornith-1.5-122B; el paquete es un artefacto de despliegue Loom sobre GGUF) |
| Parametros totales | 122B (segun el nombre del checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 65 536 tokens en las pruebas de llama.cpp; 32k medidos en decodificacion y prefill; limite maximo del modelo no disponible |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M, dividido en 2 shards) empaquetado como programa `.loom` + `model.json`; compatible con `loom-serve` y Lemonade |
| Capacidades multimodales | vision / image-text-to-text |
| Decodificacion especulativa | si, drafter DFlash2 (Q4_K_M); 85 % de tokens aceptados |
| Cabecera MTP | presente en el modelo, no soportada aun por Loom (expertos NextN q4_0) |
| Memoria requerida | ~82 GB |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), 228 GB/s, 44 TFLOP/s sostenidos a 85 W |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Ornith-1.5-122B (no se detalla si es un transformer denso, un MoE o un hibrido, ni el numero de tokens de entrenamiento, la composicion del dataset o si hubo RLHF/DPO). Lo que si se documenta es que el checkpoint contiene una cabecera MTP (multi-token prediction) con expertos NextN en q4_0, lo que sugiere una arquitectura con componentes MoE y prediccion multi-token, aunque Loom todavia no soporta esa cabecera.

La innovacion tecnica destacable de este paquete no esta en el entrenamiento sino en la inferencia: `loom-serve` combina decodificacion especulativa con el drafter DFlash2, espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`) que reserva la memoria por adelantado. Segun la metodologia de la model card, las comparativas se hicieron sin barrido de ajustes en ninguno de los dos motores, con los mismos prompts y el mismo GGUF, y los valores son la mediana de 3 sesiones (2 en el caso de 4 streams).

## Capacidades

- Generacion de texto y conversacion multi-turno via API compatible con OpenAI (`/v1/chat/completions`).
- Procesamiento de imagen y texto (`image-text-to-text`), segun el pipeline declarado y la etiqueta `vision`.
- Modo de razonamiento opcional, desactivable mediante `chat_template_kwargs: {"enable_thinking": false}` (etiquetas think en la plantilla de chat).
- Decodificacion especulativa integrada para acelerar la generacion token a token.
- Servicio concurrente: soporta multiples streams (medido con 4 peticiones paralelas).
- Contexto largo: se han medido decodificacion y prefill con contextos de hasta 32k tokens.
- Integracion con Lemonade (`lemonade pull`) y con el cliente `loom-fetch`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio local de un modelo de 122B en un unico equipo Strix Halo: con ~82 GB de memoria unificada y `loom-serve`, un desarrollador puede levantar una API compatible con OpenAI en `127.0.0.1:8080` sin GPU discreta, usando el preset ya empaquetado.
- Procesamiento de documentos largos: el paquete mantiene 19,7 tok/s de decodificacion con 32k tokens de contexto y 791,6 tok/s de prefill en documentos de 32k, lo que lo hace util para resumen y Q&A sobre informes extensos.
- Analisis de imagenes con descripcion textual: al ser un modelo image-text-to-text, puede emplearse para extraer informacion de capturas, diagramas o documentos escaneados dentro de un pipeline local.
- Prototipado de asistentes conversacionales: la API compatible con OpenAI permite conectar clientes existentes sin adaptadores; el modo thinking puede desactivarse para reducir latencia en respuestas simples.
- Evaluacion comparativa de motores de inferencia: el paquete incluye mediciones reproducibles frente a llama.cpp ROCm y Vulkan, util para equipos que deciden que runtime adoptar en hardware AMD.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con licencia MIT, permite procesar datos sensibles sin enviarlos a la nube.
- Servicio multiusuario ligero: con 4 streams concurrentes logra 54,1 tok/s agregados, suficiente para un pequeno equipo interno con cargas moderadas.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), mismo GGUF Q4_K_M, comparado con la mejor variante de llama.cpp (ROCm b1374 o Vulkan b12211):

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 28,0 | +174 % | 80 % |
| Decode tok/s, contexto 2k | 25,4 | +152 % | 75 % |
| Decode tok/s, contexto 32k | 19,7 | +112 % | 61 % |
| Prefill tok/s, documento 1k | 789,1 | +98 % | 31 % |
| Prefill tok/s, documento 2k | 899,4 | +114 % | 35 % |
| Prefill tok/s, documento 8k | 982,8 | +131 % | 41 % |
| Prefill tok/s, documento 16k | 894,3 | +123 % | 41 % |
| Prefill tok/s, documento 32k | 791,6 | +122 % | 42 % |
| 4 streams, decode agregado | 54,1 | +13 % | 49 % |
| Tokens especulativos aceptados | 85 % | n/a | n/a |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 82 GB para el checkpoint Q4_K_M; no cabe en una AMD Radeon AI PRO R9700 de 32 GB, segun advierte la propia model card.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con memoria unificada; el roofline de referencia se calcula a 228 GB/s y 44 TFLOP/s sostenidos a 85 W.
- GPU discretas: no se documenta soporte ni rendimiento en A100, H100 o RTX 4090; el paquete esta generado y medido exclusivamente para el ecosistema AMD Loom.
- Despliegue: `loom-serve` (instalable con `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull loom-fun/bartowski-Ornith-1.5-122B-loom`).
- Opciones de despliegue alternativas: llama.cpp ROCm y llama.cpp Vulkan funcionan con el mismo GGUF, pero con rendimiento entre 2 y 2,7 veces inferior en decodificacion segun las mediciones.
- Throughput: 28 tok/s en decodificacion de prompt corto y hasta 982,8 tok/s de prefill en documentos de 8k; con 4 streams, 54,1 tok/s agregados.
- Nota: el modelo base tambien esta disponible como GGUF suelto en `bartowski/Ornith-1.5-122B-GGUF` para otros runtimes.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros modelos de 122B comparables ni resultados de calidad que permitan una comparacion justa. La unica comparacion documentada es de motor de inferencia (Loom frente a llama.cpp), no de modelo.

## Limitaciones y advertencias

- El paquete esta atado al hardware y al runtime: esta generado para Strix Halo con `loom-serve` 0.3.0 y no se ha validado en otras GPUs; en R9700 de 32 GB directamente no cabe.
- La cabecera MTP del modelo no esta soportada por Loom (expertos NextN q4_0), por lo que se pierde esa via de aceleracion.
- Solo se incluye la cuantizacion Q4_K_M; no hay variantes de menor precision en este paquete para reducir los ~82 GB de requisito.
- Las mediciones comparativas no se hicieron en la misma sesion para ambos motores (llama.cpp el 2026-11-13, Loom el 2026-12-01) y los runners difieren entre sesiones, aunque sean del mismo tipo.
- La model card no documenta sesgos, tasas de alucinacion ni comportamiento multilingue del modelo base; no hay datos para evaluarlos.
- La licencia MIT se declara a nivel de paquete, pero conviene verificar los terminos del checkpoint base Ornith-1.5-122B antes de uso comercial.
- El rendimiento en 4 streams solo mejora un 13 % frente a llama.cpp y alcanza el 49 % del roofline, por lo que la concurrencia alta no es el punto fuerte del paquete.
- El paquete tiene un uso muy bajo en Hugging Face (170 descargas, 0 likes) y fue creado recientemente, por lo que la validacion por la comunidad es escasa.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/loom-fun/bartowski-Ornith-1.5-122B-loom
- Checkpoint base GGUF: https://huggingface.co/bartowski/Ornith-1.5-122B-GGUF
- Drafter especulativo DFlash2: https://huggingface.co/kaivoss/Ornith-1.5-122B-DFlash2-GGUF
- Repositorio del motor Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de medicion de Loom (DevLab Dispatch 46729639960): https://github.com/loom-fun/loom-skills/actions/runs/46729639960
- Run de medicion de llama.cpp (DevLab Dispatch 43392400146): https://github.com/loom-fun/loom-skills/actions/runs/43392400146/job/131775276661
