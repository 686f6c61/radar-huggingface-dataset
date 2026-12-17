# loom-draft/bartowski-Llama-3.2-1B-Instruct-loom

## Resumen

`loom-draft/bartowski-Llama-3.2-1B-Instruct-loom` es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `bartowski/Llama-3.2-1B-Instruct-GGUF` (`Llama-3.2-1B-Instruct-Q4_K_M.gguf`). Lo publica el usuario `loom-draft` y se orienta a la ejecucion del modelo Llama 3.2 1B Instruct de Meta sobre GPUs AMD mediante el stack ROCm/hrx-system y el runtime `loom-serve`, con integracion en Lemonade.

El modelo subyacente es un transformer decoder-only de 1.000 millones de parametros en version Instruct, cuantizado en Q4_K_M, con una ventana de contexto configurada de 40.960 tokens por peticion y un limite de salida de 4.096 tokens. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`) y esta pensado para entornos AMD, en particular el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

Su relevancia es acotada pero tecnica: no es un modelo nuevo, sino un artefacto de portabilidad que traduce un GGUF estandar a un formato ejecutable nativo en hardware AMD. La publicacion se etiqueta explicitamente como runtime en borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servirlo, y las mediciones de rendimiento y las puertas de correccion en Strix Halo no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B Instruct, checkpoint GGUF original) |
| Parametros totales | 1.000 millones (1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom distribuye `weights.loom` generado desde ese GGUF |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT (segun metadatos del paquete) |
| Formato de pesos | GGUF de origen; artefactos Loom (`program/*.loom`, `weights.loom`, `model.json`, `tokenizer.json`, `llm_config.json`, `info.json`, `REPORT.md`) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI: `/v1/chat/completions` |
| Version de esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.2 1B Instruct, un transformer decoder-only denso de 1.000 millones de parametros con atencion causal estandar y tokenizador BPE de Llama 3. La informacion proporcionada no incluye detalles del entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos deben consultarse en la documentacion de Meta y de `bartowski/Llama-3.2-1B-Instruct-GGUF`.

Lo diferencial de este paquete no es el modelo sino el pipeline de portabilidad: `loom-port` (commit `c78994a957`) genera programas `.loom` y un `model.json` a partir del GGUF sin modificar, sin intervencion de un LLM en el bucle. El paquete se construyo contra ROCm/hrx-system `4804a0259e` con backports del runtime de `loom-port`. El checkpoint de origen esta fijado al commit `067b946` de `bartowski/Llama-3.2-1B-Instruct-GGUF`. El tokenizador se distribuye como `tokenizer.json` y la configuracion de generacion como `llm_config.json`; las mediciones y evidencias de las puertas de correccion se recogen en `info.json` y `REPORT.md`.

## Capacidades

- Generacion de texto conversacional en formato chat multi-turno mediante `/v1/chat/completions`.
- Contexto de hasta 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Soporte de tool calling / function calling: estado "no determinado" en la tarjeta; la puerta de correccion `agent` (bucle multi-turno de tool calling) figura como "no vuelta a medir".
- Razonamiento / modo thinking: no aplicable.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no aplicable.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado"; la puerta `sampling` no se ha vuelto a medir.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Asistente conversacional local en equipos con APU AMD Strix Halo: el modelo se sirve via `loom-serve` con API compatible con OpenAI, lo que permite conectar clientes existentes (por ejemplo, interfaces tipo chat) sin adaptar el codigo de cliente, aprovechando la memoria unificada del APU.
- Prototipado de pipelines de agentes en hardware AMD: aunque el tool calling esta "no determinado", la API expone el formato de chat de OpenAI y el paquete incluye pruebas de bucle de tool calling (`agent`, `agent_think_off`), por lo que sirve como banco de pruebas para validar esos flujos antes de llevarlos a produccion.
- Evaluacion comparativa de runtimes de inferencia: el paquete esta disenado para medirse frente a llama.cpp con el mismo GGUF (puertas `golden`, `compare`, `kl`, `logits`), de modo que un equipo de plataforma puede usarlo para cuantificar divergencias numericas y de rendimiento entre runtimes.
- Generacion de texto offline con requisitos de privacidad: al ejecutarse localmente sobre el APU con un modelo de 1B en Q4_K_M, encaja en escenarios donde los datos no deben salir de la maquina, como resumenes internos o clasificacion de correos.
- Chat de contexto largo en documentos: con 40.960 tokens por peticion, el paquete admite consultas sobre documentos de decenas de miles de tokens (la tarjeta cita pruebas con documentos de 1k a 32k tokens), util para extraccion de informacion en contratos o informes.
- Integracion en Lemonade: el paquete se instala con `lemonade pull loom-draft/bartowski-Llama-3.2-1B-Instruct-loom`, lo que permite incluirlo en flujos de trabajo que ya gestionan modelos locales con esa herramienta.
- Validacion de portabilidad de checkpoints GGUF: como artefacto generado automaticamente por `loom-port`, sirve para verificar que un GGUF dado (Q4_K_M) se compila y ejecuta correctamente en el stack ROCm/hrx-system antes de portar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "no vueltas a medir". No hay tabla comparativa frente a llama.cpp en esta publicacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 1.000 millones de parametros en Q4_K_M, el peso del modelo ronda el orden de 0,7-0,8 GB, pero la informacion proporcionada no da cifras de memoria del paquete Loom.
- GPU recomendadas: el paquete se ha construido y orientado a AMD gfx1151 (Ryzen AI Max+ 395 "Strix Halo"); la tarjeta no documenta otras GPU.
- Compatibilidad con GPU de consumo: no disponible; no se mencionan RTX 4090 ni otras GPU NVIDIA o AMD de escritorio.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/bartowski-Llama-3.2-1B-Instruct-loom`) y `loom-fetch` para descargar el paquete. Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavia; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Parametros de ejecucion relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput estimados: no disponibles; la tarjeta no incluye mediciones en esta revision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/bartowski-Llama-3.2-1B-Instruct-loom` | 1B | 40.960 tokens | Loom (`.loom` + `model.json`) | MIT (segun metadatos) | Runtime en borrador; solo AMD gfx1151 documentado; puertas sin re-medir |
| `bartowski/Llama-3.2-1B-Instruct-GGUF` | 1B | 128k en el modelo original de Llama 3.2 (no verificado en la informacion) | GGUF | Licencia de Llama 3.2 (no MIT) | Checkpoint de origen; ejecutable con llama.cpp, Ollama y similares |
| Llama 3.2 1B Instruct (Meta) | 1B | 128k en el modelo original (no verificado en la informacion) | safetensors / GGUF | Llama 3.2 Community License | Modelo base oficial; ecosistema amplio de runtimes |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete; es necesario compilar `loom-serve` desde un commit concreto de `loom-port`.
- Sin evidencia de correccion en esta revision: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `agent`, `sampling`, `logits`, `decision`, entre otras) figuran como "no vueltas a medir", por lo que no hay garantia documentada de equivalencia frente a llama.cpp.
- Sin mediciones de rendimiento: no hay cifras de latencia, throughput ni comparativa con llama.cpp en Strix Halo para esta publicacion.
- Tool calling y muestreo con estado "no determinado": no deben asumirse en produccion sin validacion previa.
- Concurrencia limitada a 1 peticion simultanea: no apto para cargas con multiples usuarios concurrentes sin escalado horizontal.
- Licencia: los metadatos del paquete indican MIT, pero el modelo subyacente es Llama 3.2, sujeto a la Llama 3.2 Community License de Meta; conviene verificar la compatibilidad de la licencia del derivado con el uso comercial previsto.
- Hardware: solo se documenta AMD gfx1151; no hay informacion sobre compatibilidad con otras GPU.
- Sesgos y alucinacion: no hay informacion especifica en la tarjeta; un modelo de 1B en cuantizacion Q4_K_M tiene una capacidad de razonamiento limitada y mayor propension a errores factuales que modelos mayores.
- Idiomas: no disponibles en la informacion proporcionada; no debe asumirse cobertura multilingue sin verificar el modelo base.
- Cero descargas y cero likes en el momento de la consulta: artefacto muy reciente (creado el 2026-12-17), sin validacion de la comunidad.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/bartowski-Llama-3.2-1B-Instruct-loom
- Checkpoint GGUF de origen: https://huggingface.co/bartowski/Llama-3.2-1B-Instruct-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Los resultados de busqueda web devueltos corresponden a Loom (loom.com, herramienta de grabacion de video) y a Loom (loom.fr, marca de ropa), sin relacion con este paquete de inferencia; se descartan como fuentes.
