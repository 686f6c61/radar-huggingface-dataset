# loom-fun/Qwen-Qwen4-35B-A3B-loom

## Resumen

Qwen-Qwen4-35B-A3B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `Qwen4-35B-A3B-Q4_K_M.gguf`, publicado por el usuario loom-fun. No se trata de un modelo entrenado desde cero, sino de una distribucion empaquetada del modelo base Qwen4-35B-A3B en cuantizacion Q4_K_M, optimizada para ejecutarse sobre GPUs AMD mediante el runtime loom-serve del ecosistema Loom (asociado a ROCm). El paquete esta pensado especificamente para el AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la AMD Radeon AI PRO R9700 (gfx1201, 32 GB).

El modelo subyacente es un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, segun se deduce de la nomenclatura "35B-A3B". Soporta entrada image-text-to-text (vision) y decodificacion especulativa mediante MTP (multi-token prediction). El paquete anade mejoras de rendimiento frente a llama.cpp: en Strix Halo alcanza 96 tok/s en decodificacion de prompt corto (+94 % frente al mejor llama.cpp) y 2.882 tok/s en prefill de 1k (+225 %).

Su relevancia actual radica en que ofrece una via de despliegue de alto rendimiento para modelos MoE grandes en hardware AMD consumer y profesional, con decodificacion especulativa integrada y una ventana de contexto nativa de 1.048.576 tokens (aunque el paquete limita el servicio a 262.144 tokens por peticion en la R9700).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con vision (image-text-to-text) y MTP para decodificacion especulativa |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 1.048.576 tokens nativos; el paquete sirve hasta 262.144 tokens por peticion en R9700 |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete incluye preset de servicio |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M), empaquetado como programas `.loom` y `model.json` |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B activos por token, lo que permite un coste de computo por token comparable a un modelo denso de 3B mientras se dispone de la capacidad representacional de 35B. El modelo incorpora una torre de vision para entrada image-text-to-text y soporta decodificacion especulativa mediante MTP (multi-token prediction), con una tasa de aceptacion de tokens redactados del 68 % en el benchmark de un solo flujo y del 65 % en el escenario de 4 flujos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card del paquete se centra en el despliegue y no en el entrenamiento del modelo base. La innovacion tecnica destacable de este paquete es el runtime loom-serve, que incluye espera activa de finalizacion de GPU (`completion_spin_ns=4294967295`), presets de memoria por GPU, pool de memoria elastico (`--pool_backing=elastic`) y una compuerta de drafting que decide dinamicamente si aplicar decodificacion especulativa segun la carga.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto muy largo (hasta 262.144 tokens por peticion en R9700; 1.048.576 nativos).
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que habilita tareas de vision-lenguaje.
- Decodificacion especulativa con MTP para acelerar la generacion (68 % de tokens redactados aceptados en un flujo).
- Modo thinking opcional, controlable mediante `chat_template_kwargs` con `enable_thinking` (desactivado por defecto en el ejemplo de la model card).
- Servicio multi-flujo: el benchmark reporta 4 flujos concurrentes con 201,2 tok/s agregados en Strix Halo.
- Compatibilidad con la API OpenAI (`/v1/chat/completions`) a traves de loom-serve.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional de contexto largo: el modelo puede mantener conversaciones multi-turno con documentos extensos gracias a su ventana nativa de 1.048.576 tokens (limitada a 262.144 por peticion en R9700), adecuado para analisis de contratos, informes o bases de codigo completas.
- Analisis de documentos con imagenes: al ser image-text-to-text, permite extraer informacion de capturas, graficos o formularios combinados con texto, en flujos de digitalizacion y auditoria documental.
- Despliegue en estaciones de trabajo AMD: el paquete esta optimizado para Strix Halo y R9700, por lo que encaja en entornos con hardware AMD donde no se dispone de GPUs NVIDIA, ofreciendo 96 tok/s de decodificacion en Strix Halo.
- Servicio de inferencia multi-usuario: con 4 flujos concurrentes y 201,2 tok/s agregados en Strix Halo, es viable para equipos pequenos que necesiten un endpoint compatible con OpenAI sin infraestructura de datacenter.
- Generacion aumentada por recuperacion (RAG): el prefill de 2.882-3.271 tok/s en documentos de 1k-8k permite inyectar contexto recuperado de forma rapida antes de la generacion.
- Prototipado de agentes con vision: la combinacion de contexto largo, vision y modo thinking opcional permite construir agentes que razonan sobre capturas de pantalla o documentos escaneados.
- Evaluacion comparativa de motores de inferencia: el paquete incluye benchmarks reproducibles frente a llama.cpp ROCm y Vulkan, util para equipos que evaluan runtimes en hardware AMD.

## Benchmarks y rendimiento

Los datos proceden de la model card y comparan Loom frente al mejor llama.cpp (ROCm b1397 y Vulkan b12973) y frente a Gufo (UD-Q4_K_XL) en Strix Halo a 85 W.

| Metrica | Loom | Margen vs mejor llama.cpp | Loom % del roofline | Margen vs Gufo (UD-Q4_K_XL) |
|---|---|---|---|---|
| Decode tok/s, prompt corto | 96,0 | +94 % | 85 % | +15 % |
| Decode tok/s, contexto 2k | 96,3 | +97 % | 78 % | +24 % |
| Decode tok/s, contexto 32k | 87,6 | +97 % | 73 % | +8 % |
| Prefill tok/s, documento 1k | 2.882,6 | +225 % | 38 % | +11 % |
| Prefill tok/s, documento 2k | 3.037,4 | +213 % | 40 % | +8 % |
| Prefill tok/s, documento 8k | 3.271,6 | +222 % | 45 % | +27 % |
| Prefill tok/s, documento 16k | 2.980,6 | +212 % | 41 % | +6 % |
| Prefill tok/s, documento 32k | 2.831,7 | +233 % | 39 % | +1 % |
| 4 flujos, decode agregado tok/s | 201,2 | +73 % | 44 % | +51 % |
| Decodificacion especulativa, tokens aceptados | 68 % | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; los datos anteriores miden exclusivamente rendimiento de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete fija un presupuesto de servicio de 83.000.000.000 bytes (83 GB) en Strix Halo y de 33.800.000.000 bytes (33,8 GB) en R9700.
- GPUs objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- Cabe en GPU consumer: si, en el caso de Strix Halo (APU con memoria unificada) y en la R9700 de 32 GB; no se reportan datos para GPUs consumer discretas tipo RTX 4090.
- Opciones de despliegue: loom-serve (runtime Loom, instalable con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-fun/Qwen-Qwen4-35B-A3B-loom`) y llama.cpp (ROCm y Vulkan) como alternativa medida en los benchmarks.
- Latencia y throughput: 96,0 tok/s de decodificacion en prompt corto y 2.882,6 tok/s de prefill en documento de 1k en Strix Halo; 201,2 tok/s agregados con 4 flujos. En R9700 no se detallan cifras de rendimiento en la informacion disponible.
- Ajustes relevantes: `completion_spin_ns=4294967295` para espera activa de finalizacion de GPU; `--pool_backing=elastic`, `--state_slab_bytes=8mib` y `--weight_slab_bytes=64mib` en R9700.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Strix Halo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Qwen4-35B-A3B-loom (Loom) | 35B totales, 3B activos | 1.048.576 nativos; 262.144 por peticion en R9700 | 96,0 tok/s decode; 2.882,6 tok/s prefill 1k | MIT | Hugging Face (paquete Loom) |
| Qwen4-35B-A3B con llama.cpp ROCm b1397 | 35B totales, 3B activos | mismo modelo base | Inferior en +94 % a +233 % segun metrica | MIT (modelo base) | llama.cpp |
| Qwen4-35B-A3B con llama.cpp Vulkan b12973 | 35B totales, 3B activos | mismo modelo base | Inferior; incluido en el "mejor llama.cpp" | MIT (modelo base) | llama.cpp |
| Gufo (UD-Q4_K_XL) | no disponible | no disponible | Inferior en +1 % a +51 % segun metrica | no disponible | no disponible |

La comparativa se limita a variantes de ejecucion del mismo modelo base y a Gufo, un competidor medido en el mismo benchmark. No se dispone de datos de calidad (benchmarks academicos) para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- El paquete es una distribucion de despliegue, no un modelo entrenado: su calidad depende integramente del checkpoint base Qwen4-35B-A3B-GGUF, sobre el que no se aportan datos de entrenamiento ni evaluaciones de calidad.
- Sesgos conocidos: no disponible; no se documentan sesgos especificos en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo generativo de gran escala, es esperable, pero no hay datos que lo respalden en este paquete.
- Limitaciones de contexto: aunque el contexto nativo es de 1.048.576 tokens, el paquete sirve como maximo 262.144 tokens por peticion en la R9700; en Strix Halo no se especifica el limite de servicio.
- Limitaciones de idioma: no se documentan los idiomas soportados, por lo que no puede garantizarse un rendimiento adecuado en castellano.
- Restricciones de licencia: licencia MIT, lo que permite uso comercial, pero conviene verificar la licencia del modelo base y de los pesos GGUF originales antes de produccion.
- Dependencia de hardware AMD: el paquete esta optimizado para Strix Halo y R9700; en otras GPUs el rendimiento puede diferir y no se garantiza el soporte.
- Los benchmarks comparativos no se midieron en la misma ejecucion para llama.cpp (fechas 2026-12-04 y 2026-12-06), lo que introduce incertidumbre en los margenes reportados.
- El modo thinking esta desactivado por defecto en el ejemplo de la model card; su activacion puede alterar latencia y consumo de tokens.

## Enlaces

- Hugging Face: https://huggingface.co/loom-fun/Qwen-Qwen4-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/loom-fun/Qwen4-35B-A3B-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark llama.cpp (2026-12-04): https://github.com/loom-fun/loom-skills/actions/runs/47272617823
- Run de benchmark llama.cpp (2026-12-06): https://github.com/loom-fun/loom-skills/actions/runs/47603481343
- Run de benchmark Loom (2026-12-06): https://github.com/loom-fun/loom-skills/actions/runs/47667508138/job/146138815522
