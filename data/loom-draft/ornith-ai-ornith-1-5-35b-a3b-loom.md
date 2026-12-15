# loom-draft/ornith-ai-Ornith-1.5-35B-A3B-loom

## Resumen

`loom-draft/ornith-ai-Ornith-1.5-35B-A3B-loom` es un paquete de despliegue para el runtime AMD Loom (`.loom` programs y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `ornith-ai/Ornith-1.5-35B-A3B-GGUF`, en concreto el fichero `Ornith-1.5-35B-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y se ha generado con la herramienta `loom-port` (commit `40c6eb6cf9`), sin intervencion de un LLM en el bucle de generacion.

El modelo subyacente, `Ornith-1.5-35B-A3B`, es un modelo de tipo Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura `35B-A3B`. El paquete Loom expone una API compatible con OpenAI (`/v1/chat/completions`) con una ventana de contexto de 40.960 tokens por peticion, concurrencia de 1 peticion simultanea y un maximo de 4.096 tokens de salida definido en el preset.

Su relevancia es acotada pero tecnica: es un artefacto experimental ("draft runtime") orientado a GPUs AMD Strix Halo (gfx1151), que permite servir el GGUF Q4_K_M mediante `loom-serve` o Lemonade. No obstante, la propia tarjeta advierte de que las versiones publicadas de `hrx-loom 0.3.0` y Lemonade todavia no pueden servir estos programas, y de que las mediciones de rendimiento y las puertas de correccion aun no se han vuelto a medir, por lo que el repositorio no contiene evidencia empirica publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base de tipo MoE, segun nomenclatura `35B-A3B`) |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | 3B (segun nombre del modelo base) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (checkpoint GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `weights.loom` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base `ornith-ai/Ornith-1.5-35B-A3B`. Por la nomenclatura `35B-A3B` se deduce una arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y unos 3.000 millones activos por token, pero no se han publicado en esta ficha datos sobre el numero de expertos, el mecanismo de enrutamiento, la atencion (estandar, lineal o hibrida) ni la dimension de las capas.

Tampoco hay informacion sobre el entrenamiento: numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineacion. El paquete Loom en si no modifica los pesos: genera programas `.loom` a partir del GGUF original mediante `loom-port`, una herramienta de traduccion sin LLM en el bucle. La tarjeta menciona que el modelo upstream soporta entrada de imagen, aunque Loom no la implementa.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Maximo de 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "no determinado" en la tarjeta.
- Razonamiento / modo thinking: estado "no determinado".
- Razonamiento con esfuerzo configurable (reasoning effort): no aplicable.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la tiene).
- Entrada/salida de audio: no aplicable.
- Muestreo (sampling): estado "no determinado".

## Casos de uso

- Servicio local de chat en GPU AMD Strix Halo: el paquete esta disenado para `loom-serve` sobre `amdgpu://` en gfx1151, exponiendo un endpoint compatible con OpenAI para integrarse en clientes existentes sin cambios de codigo.
- Evaluacion de la cadena de herramientas Loom: util para probar `loom-port`, `loom-fetch` y `loom-serve` con un modelo MoE de 35B en cuantizacion Q4_K_M, comparando la salida frente a llama.cpp en las puertas de correccion descritas en la tarjeta.
- Procesamiento de documentos largos de hasta 40.960 tokens: la ventana de contexto permite tareas de resumen, extraccion o preguntas y respuestas sobre documentos extensos en una sola peticion, aunque la concurrencia de 1 limita el throughput.
- Generacion de texto por lotes en entornos de un solo usuario: el preset con `--pool_backing=fixed` y `completion_spin_ns=4294967295` esta pensado para minimizar latencia en cargas secuenciales, no para servir a multiples clientes.
- Integracion en Lemonade: el flujo `lemonade pull loom-draft/ornith-ai-Ornith-1.5-35B-A3B-loom` permite incorporar el modelo a un servidor local de inferencia, una vez que la version de `hrx-loom` incluya la revision necesaria.
- Banco de pruebas de inferencia en hardware AMD: el paquete sirve como caso de estudio para medir rendimiento y correccion de Loom frente a llama.cpp en GPUs de memoria unificada como Strix Halo, aunque las mediciones aun no estan publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible. El checkpoint es Q4_K_M de un modelo de 35B, lo que en la practica requiere del orden de 20-25 GB solo para pesos, pero la informacion proporcionada no incluye una cifra medida.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; es el unico dispositivo mencionado en la tarjeta.
- GPU recomendadas: no disponible para NVIDIA u otras marcas; el paquete esta generado contra ROCm/hrx-system y el backend `amdgpu://`.
- Cabe en GPU de consumo: no disponible; no se menciona compatibilidad con RTX 4090 ni similares.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete y Lemonade (`lemonade pull loom-draft/ornith-ai-Ornith-1.5-35B-A3B-loom`). La tarjeta advierte de que las versiones publicadas de `hrx-loom 0.3.0` y Lemonade no pueden servir estos programas todavia y recomienda compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port`.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a medir.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparativas con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Runtime en estado draft: los programas provienen de `loom-port` `40c6eb6cf9` y requieren una compilacion especifica de `loom-serve`; las versiones publicadas de `hrx-loom 0.3.0` y Lemonade no los sirven.
- Sin evidencia de correccion: todas las puertas de correccion aparecen como "not yet re-measured", por lo que no hay garantia publicada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput en Strix Halo.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe el uso en produccion multiusuario.
- Maximo de 4.096 tokens de salida por peticion, inferior a la ventana de contexto de 40.960 tokens.
- Entrada de imagen no soportada por Loom, aunque el modelo upstream si la tiene.
- Tool calling y modo thinking sin determinar.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue.
- La licencia MIT del paquete no necesariamente cubre los pesos del modelo base; no se detalla la licencia del checkpoint `ornith-ai/Ornith-1.5-35B-A3B-GGUF` en la informacion proporcionada.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el mismo dia (2026-12-15), lo que sugiere un artefacto recien publicado y sin validacion de la comunidad.
- Los resultados de busqueda web devueltos corresponden a productos no relacionados (Loom de grabacion de video y Loom de moda), por lo que no aportan informacion tecnica sobre este modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/ornith-ai-Ornith-1.5-35B-A3B-loom
- Modelo base (GGUF): https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-GGUF
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Repositorio `hrx-system` (ROCm): https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
