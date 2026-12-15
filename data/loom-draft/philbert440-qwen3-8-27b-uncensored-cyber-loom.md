# loom-draft/philbert440-Qwen3.8-27B-Uncensored-Cyber-loom

## Resumen

`loom-draft/philbert440-Qwen3.8-27B-Uncensored-Cyber-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) para el checkpoint GGUF `philbert440/Qwen3.8-27B-Uncensored-Cyber-GGUF` en cuantizacion Q4_K_M. No es un modelo entrenado desde cero ni un fine-tune nuevo: es un artefacto de portabilidad generado con la herramienta `loom-port` (commit `40c6eb6cf9`) que traduce el grafo y los pesos del GGUF a programas ejecutables sobre el runtime `hrx-loom` de ROCm, orientado a GPUs AMD (en concreto Strix Halo, gfx1151).

El modelo subyacente es un Qwen3.8 de 27.000 millones de parametros en una variante "Uncensored-Cyber" publicada por el usuario `philbert440`, con licencia MIT. El interes practico del paquete es que permite servir el checkpoint con una API compatible con OpenAI (`/v1/chat/completions`) sobre hardware AMD mediante `loom-serve` o Lemonade, sin pasar por llama.cpp. Su relevancia es limitada y experimental: el propio autor lo marca como "draft runtime", el repositorio ocupa 0,0 GB, no tiene descargas ni likes, y las mediciones de rendimiento y las puertas de correccion estan sin re-medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de la familia Qwen3.8); detalles internos no disponibles |
| Parametros totales | 27B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado en programas `.loom` y `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Modelo base | philbert440/Qwen3.8-27B-Uncensored-Cyber-GGUF |
| Fecha de creacion | 2026-12-15 |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre el entrenamiento del modelo base: no se documentan tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Lo unico verificable es que el checkpoint de origen es un Qwen3.8-27B en GGUF Q4_K_M con una modificacion de "uncensored" y tematica "Cyber" realizada por `philbert440`, cuyos detalles de fine-tune no estan disponibles en la informacion proporcionada.

La innovacion tecnica del artefacto es de infraestructura, no de modelado: `loom-port` genera kernels y programas Loom a partir del GGUF sin intervencion de un LLM en el bucle, y `loom-serve` los ejecuta sobre AMD con opciones como `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, con consumo de CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). La decodificacion especulativa no aplica en este paquete.

## Capacidades

- Generacion de texto conversacional mediante API estilo OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, con hasta 4.096 tokens de salida.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado; la card menciona pruebas de "reasoning effort" y de un bucle de tool calling con thinking desactivado, pero sin resultado registrado.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada y salida de audio: no aplicable.
- Multilingue: no disponible (no se declaran idiomas).
- Muestreo (temperature, top_k, seed, min_p, penalizaciones): no determinado.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Servicio local de chat sobre GPU AMD: desplegar el modelo en un Ryzen AI Max+ 395 (Strix Halo) con `loom-serve` o Lemonade y exponer un endpoint compatible con OpenAI para clientes existentes que ya hablan el protocolo de chat completions.
- Evaluacion de la pila Loom frente a llama.cpp: usar el paquete como banco de pruebas para comparar tokens codiciosos, log-probs top-5 y distribuciones de siguiente palabra contra la referencia de llama.cpp sobre el mismo GGUF.
- Prototipos de asistente con documentos largos: aprovechar la ventana de 40.960 tokens para resumir o consultar documentos de hasta decenas de miles de tokens en una sola peticion, siempre que la carga sea de un unico usuario.
- Integracion en pipelines de CI para validacion de runtimes: ejecutar las puertas `kernel_tests`, `golden`, `compare`, `kl` y `consistency` de `loom-benchmark` sobre este paquete y registrar evidencia de regresion tras cambios en `hrx-loom`.
- Experimentacion con modelos sin censura en entornos controlados: el checkpoint base "Uncensored-Cyber" puede emplearse en tareas de analisis de seguridad ofensiva o generacion de contenido tecnico que los modelos alineados rechazan, asumiendo los riesgos descritos mas abajo.
- Base para portar otros GGUF a AMD: reutilizar la receta (`loom-port` con el mismo commit y `loom-fetch` para descargar el paquete) como plantilla para empaquetar checkpoints propios de la misma familia y tamano.
- Inferencia de un solo usuario en estacion de trabajo: con concurrencia 1 y 4.096 tokens de salida, encaja en escenarios de asistente personal o generacion por lotes secuenciales mas que en servicios multiusuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones en Strix Halo (gfx1151) "aun no se han vuelto a medir" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured", es decir, sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un checkpoint de 27B en Q4_K_M suele requerir del orden de 16-18 GB de pesos, mas overhead de contexto y pool de memoria.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- GPU recomendadas: no se documentan alternativas; el paquete esta generado contra ROCm/hrx-system y no se mencionan A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no confirmado; el unico hardware referenciado es el SoC Strix Halo.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull loom-draft/philbert440-Qwen3.8-27B-Uncensored-Cyber-loom`). Requiere compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port` hasta que una release de `hrx-loom` incluya esa revision; las versiones publicadas 0.3.0 y Lemonade aun no pueden servir estos programas.
- Latencia y throughput: no disponibles (sin mediciones registradas).
- Ajustes de ejecucion relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| philbert440/Qwen3.8-27B-Uncensored-Cyber-loom (este) | 27B | 40.960 tokens | Loom / `loom-serve`, Lemonade | MIT | Draft runtime, sin mediciones |
| philbert440/Qwen3.8-27B-Uncensored-Cyber-GGUF | 27B | no disponible | GGUF / llama.cpp | MIT (segun este paquete) | Checkpoint de origen |
| Qwen3.8-27B (variante oficial de la familia) | 27B | no disponible | safetensors / GGUF | no disponible en la informacion | No verificado en esta busqueda |

La comparativa con alternativas de la misma categoria no esta disponible: la informacion proporcionada solo cubre el paquete Loom y su checkpoint base, sin datos de rendimiento ni de otros modelos comparables.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra una revision concreta de `hrx-system` (`4804a0259e`) y no funcionan con `hrx-loom` 0.3.0 ni con Lemonade sin recompilar `loom-serve` desde el commit indicado.
- Sin evidencia de correccion: ninguna de las puertas de `loom-benchmark` tiene ejecucion registrada, por lo que no hay garantia de paridad con llama.cpp en tokens codiciosos, log-probs ni distribuciones.
- Sin mediciones de rendimiento: no hay cifras de latencia ni throughput en Strix Halo.
- Concurrencia limitada a 1 peticion: no apto para servicios multiusuario sin escalado horizontal.
- Salida maxima de 4.096 tokens: insuficiente para generaciones largas o razonamientos extensos.
- Sin soporte de imagen en Loom aunque el modelo upstream la tenga; sin audio.
- Tool calling, modo thinking y parametros de muestreo sin determinar: no se pueden asumir en produccion.
- Modelo "Uncensored": la eliminacion de filtros de seguridad incrementa el riesgo de contenido danino, sesgos y respuestas inapropiadas; requiere moderacion externa si se expone a usuarios.
- Riesgo de alucinacion no evaluado: no hay datos de benchmarks ni de evaluaciones de fidelidad.
- Idiomas no declarados: no hay garantia de calidad multilingue.
- Licencia MIT declarada en el paquete, pero la procedencia y las condiciones del fine-tune "Uncensored-Cyber" no estan documentadas; conviene verificar la licencia del checkpoint base antes de uso comercial.
- Repositorio vacio en la practica (0,0 GB, 0 descargas, 0 likes) y creado en 2026-12-15: sin comunidad ni soporte.
- La busqueda web no devolvio informacion sobre este modelo; los resultados corresponden a productos homonimos sin relacion (Loom de grabacion de video, Loom de moda).

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/philbert440-Qwen3.8-27B-Uncensored-Cyber-loom
- Checkpoint base en Hugging Face: https://huggingface.co/philbert440/Qwen3.8-27B-Uncensored-Cyber-GGUF
- Generador `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor de inferencia): https://lemonade-server.ai/docs/guide/install/
