# loom-draft/bartowski-Nanbeige_Nanbeige4.3-33B-loom

## Resumen

`loom-draft/bartowski-Nanbeige_Nanbeige4.3-33B-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF `Nanbeige_Nanbeige4.3-33B-Q4_K_M.gguf` publicado por bartowski, que a su vez deriva del modelo Nanbeige4.3-33B de Nanbeige. El paquete lo produce `loom-port` (generador automatico sin LLM en el bucle) contra ROCm/hrx-system, y su proposito es ejecutar el modelo en GPUs AMD, en concreto el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151), mediante `loom-serve` o Lemonade.

El modelo subyacente es un transformer de 33.000 millones de parametros en cuantizacion Q4_K_M, con una ventana de contexto configurada de 40.960 tokens por peticion y 4.096 tokens maximos de salida. La relevancia de este repositorio no esta en el modelo en si (que es un derivado de terceros), sino en que demuestra la cadena de portabilidad GGUF a Loom para hardware AMD integrado, un nicho con soporte historicamente escaso en el ecosistema de inferencia local.

Es importante senalar que se trata de un **draft runtime**: los programas generados dependen de una revision concreta de hrx-system (`4804a0259e`) con backports de loom-port (`40c6eb6cf9`), y ni hrx-loom 0.3.0 publicado ni Lemonade pueden servirlos todavia sin compilar `loom-serve` desde ese commit. El repositorio tiene 2 descargas y 0 likes, y un tamano de 0,0 GB registrado (los pesos se referencian desde el GGUF original, no se duplican).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de capas y atencion no disponibles) |
| Parametros totales | 33B (segun nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) empaquetado como Loom (`weights.loom`, `program/*.loom`) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (gfx1151), Ryzen AI Max+ 395 |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo Nanbeige4.3-33B en la documentacion proporcionada: no se detallan numero de capas, dimension de atencion, tipo de atencion (MHA/GQA/MLA), funcion de activacion ni si emplea tecnicas como RoPE escalado para el contexto de 40.960 tokens. Tampoco hay datos sobre el corpus de entrenamiento, numero de tokens vistos, composicion del dataset ni si se aplico RLHF, DPO o alguna fase de post-entrenamiento.

Lo que si se documenta es la capa de despliegue: `loom-port` genera programas `.loom` (kernels y grafo de ejecucion) a partir del GGUF sin modificar el checkpoint, y `loom-serve` los ejecuta sobre ROCm/hrx-system. El paquete incluye `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con el detalle de mediciones y versiones. Las opciones de ejecucion destacadas son `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). No hay innovaciones tecnicas documentadas del modelo en si (decodificacion especulativa, atencion lineal, etc.); de hecho, la tabla de caracteristicas marca la decodificacion especulativa como "no aplicable" en este paquete.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, adecuada para documentos largos.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling / function calling: estado "no determinado" en la tabla de caracteristicas del paquete.
- Razonamiento / thinking mode: estado "no determinado"; el razonamiento por esfuerzo se marca como "no aplicable".
- Entrada de imagen: no aplicable (el paquete no incluye proyector de vision).
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Capacidades multilingues: no disponibles en la informacion del repositorio.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- **Inferencia local en APUs AMD Strix Halo**: ejecutar un modelo de 33B en cuantizacion Q4_K_M sobre un Ryzen AI Max+ 395 usando `loom-serve` con backend ROCm/hrx-system, aprovechando la memoria unificada del APU para cargar pesos que no cabrian en GPUs de consumo con VRAM discreta limitada.
- **Asistente conversacional de contexto largo en estacion de trabajo**: con 40.960 tokens de ventana se pueden procesar contratos, informes tecnicos o expedientes completos en una sola peticion, util para resumen y preguntas sobre documentos extensos en entornos sin conexion a la nube.
- **Prototipado de pipelines OpenAI-compatible en hardware AMD**: al exponer `/v1/chat/completions`, el paquete permite sustituir un endpoint de OpenAI por uno local sin reescribir el cliente, util para desarrollar y depurar integraciones antes de llevarlas a produccion.
- **Evaluacion de la cadena de portabilidad GGUF a Loom**: investigadores y desarrolladores de compiladores de inferencia pueden usar este paquete como caso de prueba para validar kernels generados, comparar logits y tokens codiciosos frente a llama.cpp y medir el impacto de `completion_spin_ns` y `--pool_backing=fixed`.
- **Generacion de codigo y texto tecnico en local**: un modelo de 33B en Q4_K_M ofrece calidad suficiente para autocompletado, redaccion de documentacion y explicacion de fragmentos de codigo en un equipo de sobremesa, siempre que se acepte el limite de 4.096 tokens de salida por respuesta.
- **Despliegue con Lemonade**: mediante `lemonade pull loom-draft/bartowski-Nanbeige_Nanbeige4.3-33B-loom` se integra el modelo en el gestor de modelos de Lemonade una vez que la version de hrx-loom incluya la revision necesaria, facilitando la gestion de pesos y del servidor de inferencia.
- **Analisis de documentos en una sola pasada**: con 40.960 tokens de contexto se puede cargar un documento de decenas de paginas y hacer preguntas de seguimiento sin trocear, reduciendo perdidas de informacion entre fragmentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento para Strix Halo (gfx1151) "no se han vuelto a medir todavia" (`not yet re-measured`), y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran sin evidencia registrada. No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- **Hardware objetivo declarado**: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), APU con memoria unificada; no se documentan requisitos de VRAM minimos ni maximos.
- **VRAM estimada**: no disponible en la informacion proporcionada. Para referencia general, un modelo de 33B en Q4_K_M suele ocupar del orden de 18-20 GB de pesos, pero este dato no aparece en la model card.
- **GPU recomendadas**: Strix Halo (gfx1151) es el unico dispositivo mencionado. No se indica compatibilidad con A100, H100, RTX 4090 ni otras GPU.
- **GPU de consumo**: no se confirma compatibilidad con GPU consumer; el paquete esta generado contra ROCm/hrx-system para amdgpu.
- **Opciones de despliegue**: `loom-serve` (requiere compilar desde el commit `40c6eb6cf9` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descargar el paquete, y Lemonade (aunque la version publicada de hrx-loom 0.3.0 todavia no puede servir estos programas).
- **Flags de ejecucion relevantes**: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- **Latencia y throughput**: no disponibles; las mediciones para Strix Halo no se han repetido.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo en este paquete, por lo que la comparativa se limita a caracteristicas estructurales. Las alternativas de la misma categoria (modelos densos de ~33B en GGUF cuantizado para inferencia local) incluyen:

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Nanbeige4.3-33B (este paquete, Q4_K_M) | 33B | 40.960 tokens | MIT | Loom sobre GGUF | no disponible |
| Checkpoint GGUF original de bartowski | 33B | no disponible en esta ficha | MIT | GGUF | no disponible |
| Alternativas de ~30-34B en GGUF (p. ej. familias Qwen/Llama de ese rango) | ~30-34B | no disponible | variable | GGUF | no disponible |

No se han proporcionado datos de modelos comparables concretos (parametros exactos, contexto, benchmarks ni licencias de alternativas) en la informacion disponible, por lo que no se puede establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- **Runtime en estado draft**: los programas `.loom` provienen de loom-port `40c6eb6cf9` contra ROCm/hrx-system `4804a0259e`; ni hrx-loom 0.3.0 publicado ni Lemonade pueden servirlos sin compilar `loom-serve` desde ese commit. Riesgo alto de incompatibilidad con versiones estables.
- **Sin evidencia de correccion**: todas las puertas de la tabla de correctitud figuran como "not yet re-measured"; no hay verificacion registrada de que la salida coincida con llama.cpp en tokens codiciosos, logits, muestreo, tool calling ni concurrencia.
- **Capacidades sin determinar**: tool calling, razonamiento/thinking y muestreo aparecen como "not determined"; no se debe asumir su funcionamiento en produccion.
- **Concurrencia limitada a 1**: el paquete declara 1 peticion concurrente, lo que lo descarta para cargas con varios usuarios simultaneos.
- **Limite de salida de 4.096 tokens**: insuficiente para tareas que requieran respuestas muy largas en una sola generacion.
- **Idiomas no documentados**: no hay informacion sobre cobertura multilingue ni sobre el comportamiento en castellano.
- **Sesgos y alucinacion**: no hay informacion sobre sesgos del modelo base ni evaluaciones de fidelidad; al ser un modelo de 33B cuantizado a Q4_K_M, cabe esperar degradacion respecto a la version en f16 y riesgo de alucinacion no cuantificado.
- **Licencia MIT**: permite uso comercial, pero se hereda del checkpoint de origen; conviene verificar la licencia del modelo Nanbeige4.3-33B original y del GGUF de bartowski antes de redistribuir.
- **Repositorio practicamente vacio en metricas**: 2 descargas, 0 likes y tamano de repo de 0,0 GB; no hay senales de validacion por parte de la comunidad.
- **Dependencia de hardware concreto**: el paquete esta generado para amdgpu/Strix Halo; no hay garantia de funcionamiento en otras GPU AMD o NVIDIA.
- **Los resultados de busqueda web no son relevantes**: las referencias encontradas corresponden a Loom (herramienta de grabacion de video) y Loom (marca de ropa), no al runtime Loom de ROCm/hrx-system; no deben usarse como fuente tecnica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-Nanbeige_Nanbeige4.3-33B-loom
- Checkpoint GGUF base: https://huggingface.co/bartowski/Nanbeige_Nanbeige4.3-33B-GGUF
- Repositorio loom-port (generador): https://github.com/loom-fun/loom-port
- Commit concreto de loom-port: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (gestor de modelos): https://lemonade-server.ai/docs/guide/install/
