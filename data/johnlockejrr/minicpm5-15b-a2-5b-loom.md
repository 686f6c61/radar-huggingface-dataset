# johnlockejrr/MiniCPM5-15B-A2.5B-loom

## Resumen

MiniCPM5-15B-A2.5B-loom es un paquete de despliegue para el modelo MiniCPM5-15B-A2.5B de OpenBMB, empaquetado por el usuario johnlockejrr para el runtime Loom sobre hardware AMD Strix Halo. No se trata de un modelo nuevo ni de un fine-tuning: es una distribucion del GGUF oficial (cuantizacion Q4_K_M sin modificar) junto con los programas Loom generados para ejecutarlo de forma nativa en la GPU integrada Radeon 8060S mediante hrx-loom 0.3.0.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 28 capas, 15.000 millones de parametros totales y 2.500 millones activos por token, con enrutamiento top-16 mas un experto compartido y atencion con compuertas (gated attention). El paquete sirve el modelo con una ventana de contexto efectiva de 65.536 tokens por peticion, aunque el modelo nativo admite hasta 524.288, y esta pensado exclusivamente para generacion de texto.

Su relevancia es acotada pero concreta: demuestra la viabilidad de ejecutar un MoE de 15B en una APU de consumo (Ryzen AI MAX+ 395) con un runtime alternativo a llama.cpp, alcanzando 105 tok/s en decodificacion con prompt corto y 3.227 tok/s de prefill en documentos de 1k tokens. Es material de interes para quien investigue inferencia local en hardware AMD o el ecosistema Loom, no para quien busque un modelo listo para produccion en GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (28 capas, top-16 + experto compartido, gated attention) |
| Parametros totales | 15B |
| Parametros activos | 2,5B por token |
| Longitud de contexto | 524.288 nativo; 65.536 servidos por este paquete |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (arch `minicpm5_moe`, requiere llama.cpp >= b12847); empaquetado como programas Loom (`program/*.loom`, `weights.loom`) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer con mezcla de expertos de 28 capas. Cada token activa 16 expertos mas un experto compartido (esquema top-16 + shared), lo que resulta en 2,5B parametros activos sobre un total de 15B. Emplea atencion con compuertas (gated attention), un mecanismo que modula la salida de la atencion mediante una compuerta aprendida. El modelo es exclusivamente de texto.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens procesados, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. El paquete Loom en si no modifica los pesos: reutiliza el GGUF oficial Q4_K_M y genera programas especificos para la arquitectura `minicpm5_moe` orientados a la GPU gfx1151 de Strix Halo. La innovacion tecnica del paquete es el propio runtime Loom (hrx-system), que compila kernels para ROCm y ofrece espera activa de finalizacion en GPU (`completion_spin_ns`) y pool de memoria fijo (`pool_backing=fixed`). No incluye decodificacion especulativa ni decodificacion especulativa con draft model.

## Capacidades

- Generacion de texto conversacional multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento (thinking) activado por defecto; se desactiva con `chat_template_kwargs: {"enable_thinking": false}`. No soporta niveles configurables de esfuerzo de razonamiento.
- Procesamiento de documentos largos: hasta 65.536 tokens por peticion en este paquete.
- Concurrencia de hasta 4 peticiones simultaneas.
- Salida maxima de 4.096 tokens por respuesta (limite del preset `max_tokens`).
- Sin soporte de tool calling ni function calling: la model card indica explicitamente que el formato XML de herramientas de MiniCPM5 no esta conectado (`call_format` solo chat) y marca la funcion como no aplicable.
- Sin soporte de vision ni audio.
- Sin decodificacion especulativa.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en APU AMD: ejecutar un MoE de 15B en un Ryzen AI MAX+ 395 con GPU integrada Radeon 8060S, sin GPU dedicada, usando el runtime Loom. Es el escenario para el que se construyo el paquete.
- Evaluacion comparativa de runtimes: medir el rendimiento de Loom frente a la linea base roofline de Strix Halo (228 GB/s de ancho de banda, 44 TFLOP/s sostenidos a 85 W) para estudiar la eficiencia de kernels ROCm en hardware integrado.
- Procesamiento de documentos largos en local: con 65.536 tokens de contexto por peticion, permite resumir o analizar contratos, informes o transcripciones extensas sin salir del equipo.
- Asistente conversacional de escritorio: la API compatible con OpenAI permite conectarlo a clientes existentes (interfaces de chat, plugins de editor) apuntando a `http://127.0.0.1:8080`.
- Prototipado de pipelines de razonamiento: el modo thinking permite generar cadenas de razonamiento para tareas de analisis, desactivandolo cuando se prioriza latencia.
- Banco de pruebas de cuantizacion Q4_K_M en MoE: estudiar el impacto de la cuantizacion de 4 bits en un modelo con 16 expertos activos por token sobre hardware de memoria unificada.
- Servicio ligero multiusuario: con 4 peticiones concurrentes y 172 tok/s agregados, adecuado para un equipo pequeno o uso personal compartido.

## Benchmarks y rendimiento

Rendimiento medido con Loom 0.3.0 el 2026-12-04 en AMD Ryzen AI MAX+ 395 con Radeon 8060S, Pop!_OS 24.04, thinking desactivado, espera activa y sin drafting. Contexto servido: 65.536 tokens.

| Metrica | Loom | Roofline | % del roofline |
|---|---|---|---|
| Decodificacion tok/s, prompt corto | 105,3 | 144,8 | 73 % |
| Decodificacion tok/s, contexto 2k | 90,7 | 139,7 | 65 % |
| Decodificacion tok/s, contexto 32k | 43,4 | 91,5 | 47 % |
| Prefill tok/s, documento 1k | 3.227,4 | 9.312,2 | 35 % |
| Prefill tok/s, documento 2k | 3.231,8 | 8.879,2 | 36 % |
| Prefill tok/s, documento 8k | 2.779,2 | 6.942,3 | 40 % |
| Prefill tok/s, documento 16k | 2.179,7 | 5.378,1 | 41 % |
| Prefill tok/s, documento 32k | 1.519,1 | 3.707,4 | 41 % |
| 4 streams, decodificacion agregada tok/s | 172,0 | 569,7 | 30 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card indica que no hay comparacion con llama.cpp en este paquete (rebench solo con Loom).

## Requisitos de hardware

- Hardware objetivo: AMD Strix Halo (gfx1151), en concreto Ryzen AI MAX+ 395 con Radeon 8060S. Memoria unificada, no VRAM dedicada; el roofline asume 228 GB/s de ancho de banda.
- VRAM estimada: no disponible de forma explicita; el GGUF Q4_K_M de un modelo de 15B ocupa del orden de 9-10 GB, pero la cifra exacta no consta en la informacion proporcionada.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este paquete, que genera programas para el backend ROCm/gfx1151 de Loom.
- Consumer GPU: no aplica en el sentido habitual; el paquete esta pensado para la GPU integrada de una APU, no para tarjetas graficas de consumo.
- Despliegue: exclusivamente mediante hrx-loom 0.3.0 (`pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch`, `loom-serve`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este paquete, aunque el GGUF base si es compatible con llama.cpp >= b12847.
- Latencia y throughput: 105,3 tok/s de decodificacion con prompt corto, 43,4 tok/s a 32k de contexto, 172 tok/s agregados con 4 streams concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Runtime de este paquete |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-loom (este) | 15B | 2,5B | 65.536 servidos (524.288 nativo) | Apache 2.0 | Loom 0.3.0, Strix Halo |
| openbmb/MiniCPM5-15B-A2.5B-GGUF (base) | 15B | 2,5B | 524.288 nativo | Apache 2.0 | llama.cpp >= b12847, multiplataforma |
| openbmb/MiniCPM5-15B-A2.5B (pesos originales) | 15B | 2,5B | 524.288 nativo | Apache 2.0 | safetensors, ecosistema Transformers/vLLM |

La comparacion con modelos de otros desarrolladores (por ejemplo, MoE de tamano similar de Mistral, Qwen o DeepSeek) no esta disponible en la informacion proporcionada. La diferencia practica frente al GGUF base es el runtime: este paquete restringe el contexto servido a 65.536 tokens y elimina el soporte de tool calling, a cambio de kernels nativos para gfx1151 y metricas de rendimiento especificas de esa plataforma.

## Limitaciones y advertencias

- Sin evidencia de correccion frente a llama.cpp: las puertas `golden`, `compare`, `consistency`, `sampling` y `logits` figuran como "no evidence". Solo `kernel_tests` paso (65/65). No hay garantia documentada de que la salida coincida con la referencia de llama.cpp.
- Tool calling no funcional: el formato XML de herramientas de MiniCPM5 no esta conectado; cualquier flujo de agentes o function calling fallara.
- Contexto recortado: el paquete sirve 65.536 tokens frente a los 524.288 nativos del modelo, una reduccion del 87,5 %.
- Salida limitada a 4.096 tokens por respuesta.
- Dependencia de un runtime joven y de un unico autor: hrx-loom 0.3.0 y el paquete tienen 0 descargas y 1 like en el momento de la consulta; no hay historial de mantenimiento.
- Solo hardware AMD Strix Halo: no es portable a NVIDIA ni a otras GPU sin regenerar los programas Loom.
- Sin datos sobre sesgos, riesgo de alucinacion o comportamiento multilingue del modelo base en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evidencia de correccion hace desaconsejable su uso en produccion sin validacion propia.
- La fecha de creacion del repositorio (2026-12-03) y la de las mediciones (2026-12-04) son coherentes entre si, pero el paquete es muy reciente y no ha sido auditado por terceros.

## Enlaces

- Repositorio del paquete: https://huggingface.co/johnlockejrr/MiniCPM5-15B-A2.5B-loom
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- GGUF oficial: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF
- Runtime hrx-loom: https://github.com/ROCm/hrx-system
