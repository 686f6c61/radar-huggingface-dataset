# loom-draft/therickcain-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom

## Resumen

`loom-draft/therickcain-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado automáticamente por `loom-port` a partir del checkpoint GGUF `therickcain/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF`, en su variante `RVN-Q4_K_M.gguf`. No es un modelo entrenado desde cero ni un fine-tune nuevo: es una reempaquetado del GGUF original para el runtime Loom de AMD, orientado a GPUs integradas Strix Halo (gfx1151) mediante ROCm/hrx-system.

El interés es infraestructural más que algorítmico. El paquete expone el modelo a través de una API compatible con OpenAI (`/v1/chat/completions`) y está pensado para ejecutarse en AMD Ryzen AI Max+ 395 "Strix Halo", una plataforma con memoria unificada que permite cargar modelos de ~27B en cuantización Q4_K_M sin GPU discreta. El repositorio no contiene pesos: solo programas generados, tokenizador, configuración y metadatos.

Se trata de un borrador de runtime: según la propia model card, las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servir estos programas, y hay que compilar `loom-serve` desde un commit concreto de `loom-port`. Además, todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `agent`, `sampling`, etc.) figuran como "not yet re-measured" en Strix Halo, es decir, sin evidencia registrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (heredada del GGUF base, presuntamente transformer tipo Qwen; no confirmado) |
| Parametros totales | 27B (segun el nombre del checkpoint base; no verificado en la ficha) |
| Parametros activos | No disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (`RVN-Q4_K_M.gguf`) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF en el checkpoint base; el paquete Loom distribuye programas `.loom` y `weights.loom` (no pesos en safetensors) |

Otros parametros operativos declarados en la model card:

| Parametro | Valor |
|---|---|
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Decodificacion especulativa | No aplicable |
| Entrada de imagen | No soportada por Loom (el modelo upstream si la tiene) |
| Entrada/salida de audio | No aplicable |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Esquema de tarjeta | `loom-card/3` |
| Generador | `loom-port` commit `40c6eb6cf9`, contra ROCm/hrx-system `4804a0259e` |

## Arquitectura y entrenamiento

No hay informacion en la documentacion proporcionada sobre la arquitectura interna del modelo base, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El nombre del checkpoint sugiere una variante "abliterated" y "uncensored" de un Qwen3.8-27B, practica habitual en la comunidad que consiste en eliminar o reducir mecanismos de rechazo mediante edicion de pesos, pero no se documenta el metodo exacto ni el impacto sobre capacidades.

Lo que si esta documentado es la capa de despliegue. `loom-port` genera, sin intervencion de un LLM en el bucle, un conjunto de programas `.loom` y un archivo `weights.loom` a partir del GGUF y de un `llm_config.json`. Esos programas implementan los kernels de inferencia para el backend ROCm/hrx-system y se sirven mediante `loom-serve`. El paquete incluye `tokenizer.json`, `model.json` con hashes sha256 de los ficheros fuente, `info.json` con mediciones y versiones, y `REPORT.md` con el detalle de como se midio cada valor. La decodificacion especulativa no aplica en este paquete.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI.
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta segun el preset.
- Tool calling: estado "not determined" en la model card (no verificado).
- Razonamiento / modo thinking: estado "not determined" (no verificado).
- Esfuerzo de razonamiento configurable: estado "not determined".
- Muestreo (`temperature`, `top_k`, semilla): estado "not determined".
- Multilingue: no disponible.
- Vision: el modelo upstream la soporta, pero Loom no la expone en este paquete.
- Audio: no aplicable.
- Concurrencia: una sola peticion simultanea.

## Casos de uso

- Asistente local en escritorio o estacion de trabajo con Strix Halo: el paquete permite servir un modelo de 27B en Q4_K_M sobre memoria unificada de una APU AMD, sin GPU discreta, usando `loom-serve` y la API OpenAI. Es el escenario principal para el que se genero.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion se pueden resumir, extraer datos o responder preguntas sobre contratos, informes o articulos extensos en una sola pasada, siempre que la salida quepa en 4.096 tokens.
- Integracion en aplicaciones existentes compatibles con OpenAI: al exponer `/v1/chat/completions`, cualquier cliente que apunte a la API de OpenAI puede redirigirse a `http://127.0.0.1:8080` cambiando la URL base, lo que facilita prototipado rapido.
- Experimentacion con modelos "uncensored": para equipos que evaluan el comportamiento de variantes abliterated en tareas de generacion creativa o analisis de contenido sensible, este paquete ofrece un punto de despliegue reproducible con hashes verificados.
- Pruebas comparativas frente a llama.cpp: la model card define puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`) comparadas contra llama.cpp sobre el mismo GGUF, utiles para validar la fidelidad numerica del backend Loom antes de adoptarlo.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su redistribucion en productos internos o comerciales, sujeto a las condiciones del checkpoint base.
- Investigacion sobre runtimes alternativos para AMD: como borrador de runtime, sirve para que desarrolladores de ROCm/hrx-system validen kernels y rendimiento en gfx1151.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y que todas las puertas de correccion figuran sin ejecucion registrada:

| Puerta | Descripcion | Strix Halo |
|---|---|---|
| `kernel_tests` | Tests unitarios de kernels generados frente a referencias | No re-medido |
| `golden` | Tokens greedy y top-5 log-probs frente a llama.cpp | No re-medido |
| `compare` | Salida greedy token a token frente a llama.cpp | No re-medido |
| `kl` | Divergencia KL frente a la matematica exacta del modelo (f32) | No re-medido |
| `vision` | Entrada de imagen frente a llama.cpp | No re-medido |
| `consistency` | Consistencia bajo peticiones concurrentes | No re-medido |
| `spec` | Equivalencia con decodificacion especulativa on/off | No re-medido |
| `agent` | Bucle multi-turno de tool calling | No re-medido |
| `agent_think_off` | Bucle de tool calling con thinking desactivado | No re-medido |
| `sampling` | Comportamiento de temperatura, top_k, seed y penalizaciones | No re-medido |
| `logits` | Lectura de logits en host frente a llama.cpp | No re-medido |
| `decision` | Respuestas de decision (choice, score) frente a llama.cpp | No re-medido |

## Requisitos de hardware

- Plataforma objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; el paquete esta generado especificamente para `amdgpu://` en ROCm/hrx-system.
- VRAM estimada: no disponible como cifra explicita. Un modelo de 27B en Q4_K_M ocupa del orden de 15-17 GB de pesos, mas overhead de contexto y runtime; no se ha publicado la medicion real en este paquete.
- GPU recomendadas: Strix Halo (gfx1151) es la unica plataforma referenciada en la documentacion. No se mencionan A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada; el paquete esta orientado a APU AMD con memoria unificada, no a GPU discreta NVIDIA.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) o Lemonade (`lemonade pull loom-draft/therickcain-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom`), aunque la propia tarjeta advierte que Lemonade y hrx-loom 0.3.0 todavia no pueden servir estos programas.
- Ajustes de ejecucion documentados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a realizar.

## Comparativa con modelos similares

No hay datos de rendimiento publicados para este paquete, por lo que la comparativa se limita a aspectos estructurales y de disponibilidad.

| Aspecto | Este paquete (Loom) | Checkpoint GGUF base | Ejecucion con llama.cpp sobre el mismo GGUF |
|---|---|---|---|
| Formato | Programas `.loom` + `weights.loom` | `RVN-Q4_K_M.gguf` | GGUF directo |
| Runtime | `loom-serve` (borrador) | Cualquiera compatible con GGUF | llama.cpp |
| Contexto | 40.960 tokens por peticion | No disponible | Depende de configuracion |
| Concurrencia | 1 peticion | No disponible | Configurable |
| Vision | No soportada por Loom | Soportada por el modelo upstream | Soportada con proyector |
| Tool calling / thinking | No determinado | No disponible | No disponible |
| Licencia | MIT | MIT (segun etiqueta del repo base) | MIT |
| Evidencia de correccion | Puertas sin ejecutar | No aplica | Referencia de comparacion |

No se dispone de informacion sobre modelos alternativos comparables de la misma categoria (27B en Q4_K_M para APU AMD) en el material proporcionado.

## Limitaciones y advertencias

- Borrador de runtime: la model card advierte que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde un commit concreto de `loom-port`.
- Sin evidencia de correccion: las doce puertas de la tabla de correctitud figuran como "not yet re-measured"; no hay garantia registrada de que la salida coincida con llama.cpp ni con la matematica exacta del modelo.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput en Strix Halo para este paquete.
- Concurrencia limitada a una peticion simultanea, lo que restringe su uso en servicios con multiples usuarios.
- Salida maxima de 4.096 tokens por respuesta segun el preset, insuficiente para tareas de generacion muy larga.
- Sin vision: aunque el modelo upstream soporta entrada de imagen, Loom no la expone.
- Capacidades no verificadas: tool calling, razonamiento, esfuerzo de razonamiento y muestreo figuran como "not determined".
- Modelo "uncensored"/"abliterated": no se documenta el metodo de edicion de pesos ni su efecto sobre sesgos, seguridad o calidad; en produccion conviene evaluar el riesgo de contenido inapropiado y de alucinacion.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingue.
- Licencia MIT del paquete: conviene revisar tambien las condiciones del checkpoint base y del modelo original Qwen antes de uso comercial.
- Repositorio sin descargas ni likes en el momento de la consulta y con tamano de repo de 0,0 GB, coherente con que no contiene pesos.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/therickcain-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom
- Checkpoint GGUF base: https://huggingface.co/therickcain/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit concreto de loom-port: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
