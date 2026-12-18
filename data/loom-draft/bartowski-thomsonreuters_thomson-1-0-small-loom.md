# loom-draft/bartowski-thomsonreuters_Thomson-1.0-Small-loom

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF cuantizado Q4_K_M de `thomsonreuters/Thomson-1.0-Small`, publicado originalmente por bartowski. El paquete lo firma el usuario `loom-draft` y su proposito es ejecutar ese GGUF sin modificar sobre el runtime AMD Loom, orientado a aceleradores Radeon (en concreto, el SoC Strix Halo, gfx1151).

La relevancia es de infraestructura mas que de modelado: demuestra la generacion automatica de programas Loom a partir de un GGUF existente mediante la herramienta `loom-port`, sin intervencion de un LLM en el bucle. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), con un limite de 40.960 tokens de contexto por peticion y 4.096 tokens maximos de salida.

Se trata de un borrador (draft runtime): requiere una build concreta de `hrx-loom` y no funciona con la version publicada 0.3.0 ni con Lemonade sin recompilar. El pipeline declarado en Hugging Face es `image-text-to-text`, aunque el propio paquete indica que la entrada de imagen no esta soportada por Loom.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Thomson-1.0-Small; el paquete no documenta la arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` y `weights.loom` |
| Tamano del repositorio | 0,1 GB |
| Concurrencia | 1 peticion simultanea |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Backend | AMD Loom / hrx-loom (ROCm), dispositivo `amdgpu://` |
| Version de esquema de tarjeta | `loom-card/3` |
| Generador | loom-port `c78994a957`, contra ROCm/hrx-system `4804a0259e` |

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura del modelo subyacente ni sobre su entrenamiento en la documentacion disponible. El paquete Loom no reentrena ni modifica el checkpoint: toma el GGUF Q4_K_M de `bartowski/thomsonreuters_Thomson-1.0-Small-GGUF` (revision `8c78087`) y genera, mediante `loom-port`, un conjunto de programas `.loom` que implementan la inferencia sobre el runtime hrx-loom.

El elemento tecnico destacable es el propio flujo de portado: generacion de kernels y programas especificos para el dispositivo a partir del grafo del GGUF, con verificacion de integridad por sha256 en `loom-fetch` (`model.json.lock`). El paquete incluye `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con la metodologia de medida. No se documenta decodificacion especulativa (marcada como no aplicable), ni modo de razonamiento, ni esfuerzo de razonamiento.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos largos en una sola pasada.
- Salida limitada a 4.096 tokens por respuesta.
- Tool calling: estado no determinado en la documentacion del paquete.
- Razonamiento o modo thinking: estado no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene (el pipeline declarado es `image-text-to-text`).
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado no determinado.
- Multilingue: no disponible.

## Casos de uso

- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion, el modelo puede resumir o extraer informacion de contratos, informes o articulos completos sin troceado agresivo, ejecutandose sobre una GPU Radeon integrada.
- Asistente conversacional de un solo usuario en estacion de trabajo: la concurrencia de 1 peticion y el limite de 4.096 tokens de salida encajan con un uso interactivo personal sobre un equipo Strix Halo, sin depender de la nube.
- Evaluacion de runtime y portabilidad: el paquete sirve para comparar el comportamiento de Loom frente a llama.cpp sobre el mismo GGUF, con puertas de correctitud definidas (tokens greedy, log-probs top-5, KL frente a una ejecucion f32, consistencia en concurrencia).
- Integracion en pipelines con interfaz OpenAI: al exponer `/v1/chat/completions`, puede conectarse a clientes y orquestadores que ya hablan ese protocolo, sustituyendo el endpoint por `http://127.0.0.1:8080`.
- Clasificacion y extraccion por lotes en local: para tareas de etiquetado o extraccion estructurada sobre volumenes moderados de texto, con coste marginal nulo una vez desplegado.
- Desarrollo de kernels y validacion de portes: util para ingenieros que trabajen en el ecosistema Loom y necesiten un caso de prueba real con un GGUF de terceros y sus pruebas de correctitud asociadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La seccion de rendimiento frente a llama.cpp en Strix Halo (gfx1151) figura explicitamente como "not yet re-measured", y todas las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen sin medicion registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 0,1 GB, lo que corresponde a un GGUF Q4_K_M de muy baja huella, pero no se indica el peso exacto del checkpoint.
- GPU objetivo: AMD Radeon con soporte ROCm; el paquete se describe para Strix Halo (gfx1151), es decir, AMD Ryzen AI Max+ 395.
- Compatibilidad con GPU consumer: si, en el sentido de que el objetivo declarado es un SoC con GPU integrada Radeon; no hay datos para RTX 4090, A100 ni H100, ya que el runtime es especifico de AMD.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque se requiere compilar desde el commit `c78994a957` de loom-port) o Lemonade (`lemonade pull loom-draft/bartowski-thomsonreuters_Thomson-1.0-Small-loom`, con la salvedad de que la version publicada 0.3.0 no puede servir estos programas).
- Opciones de descarga: `loom-fetch huggingface:loom-draft/bartowski-thomsonreuters_Thomson-1.0-Small-loom:chat --output=Thomson-1.0-Small`.
- Ajustes de ejecucion recomendados por el autor: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; no se han remedido en Strix Halo.

## Comparativa con modelos similares

| Aspecto | Este paquete (Loom, Q4_K_M) | GGUF original de bartowski | Ejecucion via llama.cpp |
|---|---|---|---|
| Formato | Programas `.loom` + `weights.loom` | GGUF Q4_K_M | GGUF Q4_K_M |
| Runtime | hrx-loom (build concreta) | Cualquiera compatible con GGUF | llama.cpp |
| Contexto | 40.960 tokens por peticion | no disponible | no disponible |
| Concurrencia | 1 peticion | no disponible | configurable |
| Entrada de imagen | No soportada | Si (modelo upstream) | Si (con proyector) |
| Tool calling | No determinado | no disponible | no disponible |
| Licencia | MIT | MIT (heredada) | MIT |
| Madurez | Borrador, gates sin medir | Publicado | Estable |

No se dispone de datos para comparar con modelos de la misma categoria por parametros o tarea, ya que no se documentan el tamano ni la arquitectura del modelo base.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra una revision concreta de hrx-system y no los sirve la version publicada de hrx-loom 0.3.0 ni Lemonade; es necesario compilar `loom-serve` desde el commit indicado.
- Ausencia total de evidencia de correctitud: ninguna puerta de la bateria de pruebas tiene medicion registrada en Strix Halo, por lo que no hay garantia publicada de que la salida coincida con la referencia de llama.cpp.
- Capacidades sin determinar: tool calling, modo de razonamiento y comportamiento de muestreo figuran como "not determined".
- Sin soporte de imagen pese a que el modelo upstream la tiene y el pipeline declarado es `image-text-to-text`; un consumidor que espere entrada multimodal fallara.
- Concurrencia limitada a una peticion simultanea, lo que descarta escenarios de servidor con carga paralela.
- Salida acotada a 4.096 tokens, insuficiente para generaciones muy largas.
- No hay informacion sobre sesgos, riesgo de alucinacion, cobertura idiomatica ni calidad del modelo subyacente en la documentacion disponible.
- La licencia MIT del paquete no exime de revisar los terminos del modelo base Thomson-1.0-Small de Thomson Reuters antes de un uso comercial.
- El repositorio tiene 58 descargas y 0 likes, sin evidencia de uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-thomsonreuters_Thomson-1.0-Small-loom
- Checkpoint GGUF de origen: https://huggingface.co/bartowski/thomsonreuters_Thomson-1.0-Small-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Nota: las busquedas web devolvieron resultados sobre productos no relacionados (Loom de grabacion de pantalla, Loom de moda, la herramienta textil), sin relacion con este paquete.
