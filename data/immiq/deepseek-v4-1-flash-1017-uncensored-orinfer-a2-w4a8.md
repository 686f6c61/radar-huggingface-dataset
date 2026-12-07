# immiq/DeepSeek-V4.1-Flash-1017-Uncensored-Orinfer-A2-W4A8

## Resumen

DeepSeek-V4.1-Flash-1017-Uncensored-Orinfer-A2-W4A8 es una version cuantizada y "uncensored" (abliterada) del modelo DeepSeek-V4.1-Flash-1017, publicada por el usuario immiq en Hugging Face. Se trata de una variante de 534.157.673.840 parametros (unos 534 mil millones) adaptada especificamente para ejecutarse en hardware Ascend 910B mediante el runtime Orinfer v0.5.1, con cuantizacion W4A8 (pesos de 4 bits, activaciones de 8 bits) calibrada por activaciones y con un proceso de abliteracion que elimina los rechazos de seguridad y la censura tematica.

El modelo conserva las capacidades del base: ventana de contexto de 512K tokens (524.288), generacion de texto, razonamiento con etiquetas think, tool calling DSML, vision multi-imagen y decodificacion especulativa paralela DSpark. La relevancia actual radica en que es una de las pocas publicaciones que ofrece pesos cuantizados nativos para Ascend 910B con un layout fisico especifico (FRACTAL_NZ, EP8 balanceado), lo que permite desplegar un modelo de mas de 500 mil millones de parametros en un nodo de 8 aceleradores Ascend sin re-cuantizar.

La licencia es MIT, lo que facilita el uso comercial, aunque el caracter "uncensored" y la dependencia del runtime Orinfer condicionan su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (DeepSeek V4.1, con capas Engram, vision y DSpark) |
| Parametros totales | 534.157.673.840 (unos 534 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantizacion | W4A8 (pesos 4 bits, activaciones 8 bits), INT8 W8 en capas L15 y L39, BF16 en atencion selectiva, FP8+MXFP4 en los pesos oficiales de origen |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (205 shards, 508,41 GiB), layout Ascend FRACTAL_NZ para los shards INT8; tablas Engram en host (~206 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek con 40 capas MoE, capas Engram con tablas residentes en host, un modulo de vision y un cabezal DSpark de decodificacion especulativa (capas 40-42). Sobre esa arquitectura, esta publicacion aplica tres transformaciones principales. Primero, una abliteracion "tri-proyectada de rango 4" sobre las capas L11..L14 y L16..L39, que elimina direcciones de rechazo en ingles (tanto en modo normal como dentro de etiquetas think) y direcciones de censura politica en chino en capas tardias (L30..L39), actuando sobre `wo_b`, `shared_experts.w2` y las 384 matrices `experts.{e}.w2` enrutadas. Segundo, un steering condicional del router (`gamma_gate=0.65`, `gate_topk=30`, `p_cap <= 0.16`) para desviar expertos especializados en rechazo sin perturbar los expertos de capacidad. Tercero, una proteccion ortogonal triple que preserva las direcciones de capacidad general, la abstencion ante herramientas irrelevantes y la concision del razonamiento.

La cuantizacion W4A8 se realiza con SmoothQuant sobre 262.144 tokens de calibracion y GPTQ con Hessian bloqueado en orden de activacion, preservando la rejilla nativa MXFP4 del modelo oficial. Las capas L15 y L39 se mantienen en INT8 sin perdida, la atencion `wq_a/wkv` de las capas compartidas de KV (L02, L08, L14, L20) se mantiene en BF16, y el draft DSpark completo (mtp.0/1/2) se conserva en W8. El placement EP8 balancea los expertos de las 40 capas MoE entre 80 shards W4 de GPU y repaqueta 24 shards INT8 en formato FRACTAL_NZ nativo de Ascend, con verificacion byte a byte contra la version oficial v0.5.x en los 33 shards de capas no modificadas.

No se dispone de informacion sobre el numero total de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y de proposito general en chino e ingles.
- Razonamiento multi-paso con etiquetas think, incluyendo cadenas de pensamiento largas.
- Tool calling / function calling mediante el formato DSML.
- Soporte de agentes y razonamiento multi-paso con herramientas.
- Vision: procesamiento de imagen unica y multiple imagenes.
- Decodificacion especulativa paralela DSpark para acelerar la generacion.
- Ventana de contexto de 512K tokens con codec YaRN FP32 exacto.
- Modo "uncensored": ausencia de rechazos de seguridad en ingles y de censura politica en chino, segun el autor.
- Capacidades multilingues limitadas a chino e ingles segun los metadatos.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a sus 524.288 tokens de ventana, manteniendo el hilo de una sesion completa o de un historial extenso sin truncar.
- Generacion de codigo en produccion: el soporte de tool calling DSML permite integrarlo en pipelines de CI/CD y en asistentes de IDE que invocan funciones externas (ejecucion de tests, consulta de repositorios, despliegues).
- Agentes autonomos multi-paso: la combinacion de razonamiento con etiquetas think, tool calling y contexto de 512K lo hace adecuado para tareas de planificacion y ejecucion encadenada sobre documentos o repositorios grandes.
- Analisis de documentos extensos: contratos, informes tecnicos o expedientes de cientos de miles de tokens pueden procesarse en una sola pasada sin estrategias de chunking.
- Procesamiento de imagenes en flujos documentales: la vision multi-imagen permite extraer informacion de capturas, formularios o diagramas combinados con texto en una misma consulta.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterada, sirve para estudiar el comportamiento de modelos sin capas de rechazo, comparar respuestas con el base y analizar sesgos residuales.
- Despliegue en infraestructura Ascend: organizaciones con nodos Ascend 910B pueden servir un modelo de 534 mil millones de parametros con los shards ya cuantizados y el runtime Orinfer, sin necesidad de re-cuantizar ni de GPUs NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el repositorio ocupa 867,7 GB; los shards de pesos suman 508,41 GiB, de los cuales unos 206 GiB son tablas Engram residentes en host.
- Hardware objetivo: nodo Ascend 910B con TP8 (8 aceleradores), CANN 9.2, Linux aarch64 y glibc 2.34 o superior.
- No cabe en GPU de consumo: el tamano (534 mil millones de parametros, incluso en W4) exige un nodo multi-acelerador; no es viable en RTX 4090 ni en GPUs consumer.
- Despliegue: runtime Orinfer v0.5.1 (release con hash `9bb04efb...`), paquete de ejecucion `orinfer-exec-deepseek-v41-flash-1017-w4a8-ascend910b-v0.5.1.tar.xz`. No se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones compatibles.
- Memoria por tarjeta: el indice de contexto requiere 912 MiB por tarjeta, con aliasing sobre `w4.workspace`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Uncensored-Orinfer-A2-W4A8 (este) | ~534 mil millones | 512K | MIT | Ascend 910B, Orinfer | Hugging Face |
| immiq/DeepSeek-V4.1-Flash-1017-Uncensored (base) | ~534 mil millones | no disponible | MIT (segun metadatos del base) | no disponible | Hugging Face |
| Pesos oficiales FP8+MXFP4 (immiq/DeepSeek-V4.1-Flash-1017-Uncensored) | ~534 mil millones | 512K (segun esta ficha) | MIT | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterado: la eliminacion de rechazos de seguridad implica que puede generar contenido danino, ofensivo o ilegal; no es adecuado para aplicaciones orientadas al publico sin filtros externos.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como todo modelo generativo de gran tamano, puede inventar hechos, citas o APIs.
- Idiomas limitados a chino e ingles segun los metadatos; el rendimiento en castellano u otros idiomas no esta garantizado.
- Dependencia estricta del runtime Orinfer v0.5.1 y del hardware Ascend 910B; no es portable a ecosistemas NVIDIA/CUDA sin conversion adicional.
- La licencia MIT cubre los pesos, pero el uso comercial debe verificar las obligaciones del modelo base y del runtime Orinfer, cuyo codigo se distribuye por separado.
- El proceso de cuantizacion W4A8 puede degradar ligeramente la calidad frente al base FP8+MXFP4, aunque el autor afirma retencion del 99,2%-100% en el subespacio de rechazo.
- El modelo declara `inference: false` en la model card; requiere el paquete de ejecucion especifico para funcionar.
- La fecha de creacion (2026-11-28) y el numero de descargas (603) sugieren una publicacion reciente y poco validada por la comunidad; no hay likes ni evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/immiq/DeepSeek-V4.1-Flash-1017-Uncensored-Orinfer-A2-W4A8
- Modelo base: https://huggingface.co/immiq/DeepSeek-V4.1-Flash-1017-Uncensored
- Release Orinfer v0.5.1: https://github.com/iMMIQ/orinfer/releases/tag/v0.5.1
- Repositorio Orinfer: https://github.com/iMMIQ/orinfer
