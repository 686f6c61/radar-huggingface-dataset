# loom-draft/huihui-ai-Huihui-Qwen3.8-27B-abliterated-loom

## Resumen

`loom-draft/huihui-ai-Huihui-Qwen3.8-27B-abliterated-loom` es un paquete de despliegue para el runtime AMD Loom, no un modelo entrenado desde cero. Empaqueta el checkpoint GGUF `Huihui-Qwen3.8-27B-abliterated-UD-Q4_K_XL.gguf`, publicado por el usuario `huihui-ai`, que a su vez es una variante "abliterated" (orientada a eliminar mecanismos de rechazo) de una supuesta familia Qwen3.8 de 27B parámetros. El paquete lo genera la herramienta `loom-port` (commit `1e66114734`) contra ROCm/hrx-system (`4804a0259e`) y produce programas `.loom`, un `model.json` y los ficheros auxiliares necesarios para servir el modelo con `loom-serve`.

Su relevancia es de nicho: permite ejecutar el checkpoint en hardware AMD con arquitectura gfx1151 (Strix Halo, Ryzen AI Max+ 395) mediante un backend alternativo a llama.cpp, con una API compatible con OpenAI (`/v1/chat/completions`). El repositorio tiene 0 descargas, 0 likes y un tamaño de 0,0 GB, lo que indica que es un borrador de publicación (etiqueta `loom-draft`) y no un artefacto consolidado. Las mediciones de rendimiento y de corrección todavía no se han vuelto a realizar para este paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla en la informacion disponible; heredada del checkpoint base Qwen3.8-27B) |
| Parametros totales | 27B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_XL (UD-Q4_K_XL) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base); empaquetado en programas `.loom` y `weights.loom` |

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura interna ni sobre el proceso de entrenamiento en la documentacion proporcionada. El paquete declara como modelo base `huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF` (revision `c4b9022`), un checkpoint GGUF de 27B parámetros cuantizado en Q4_K_XL. El sufijo "abliterated" indica que el modelo ha sido modificado para atenuar los comportamientos de rechazo típicos de los modelos alineados, pero no se documenta la técnica concreta ni los datos empleados.

La contribución técnica de este repositorio es el port a Loom: `loom-port` genera kernels y programas `.loom` a partir del GGUF sin intervención de un LLM en el bucle. El paquete incluye `model.json` y `model.json.lock` con los hashes SHA-256 de los ficheros fuente, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`. Se trata de un runtime en estado de borrador: la versión publicada `hrx-loom 0.3.0` y Lemonade todavía no pueden servirlo, y hay que compilar `loom-serve` desde el mismo commit de `loom-port`.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 32.768 tokens por peticion y salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia: 1 peticion simultanea.
- Tool calling: no determinado.
- Razonamiento / modo thinking: no determinado (el checkpoint base Qwen3.8 emplea etiquetas think, pero el estado en Loom no se ha verificado).
- Esfuerzo de razonamiento: no determinado.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo original sí la admite.
- Entrada y salida de audio: no aplicable.
- Muestreo (`temperature`, `top_k`, `seed`, penalizaciones): no determinado.

## Casos de uso

- Servicio local de chat en un Ryzen AI Max+ 395 (Strix Halo): el paquete esta pensado para ejecutarse con `loom-serve --device=amdgpu://` sobre gfx1151, ofreciendo un endpoint compatible con OpenAI en `http://127.0.0.1:8080/v1/chat/completions` para clientes que ya hablan el protocolo OpenAI.
- Evaluacion de un backend alternativo a llama.cpp en AMD: los gates de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`) permiten comparar token a token la salida de Loom frente a llama.cpp sobre el mismo GGUF, util para ingenieros que validan runtimes de inferencia.
- Prototipado de asistentes conversacionales con contexto medio: con 32k tokens de ventana y 4k de salida cabe un historial de conversacion extenso o un documento de referencia de decenas de miles de caracteres en una sola peticion.
- Generacion de texto sin filtros de seguridad para investigacion sobre alineacion: la variante abliterated reduce los rechazos, lo que resulta util en estudios de comportamiento de modelos y en tareas de red teaming controlado.
- Integracion en pipelines locales con Lemonade: el flujo `lemonade pull loom-draft/...` esta documentado, aunque el propio autor advierte que Lemonade aun no puede servir estos programas en su version publicada.
- Analisis de documentos largos en local: la combinacion de cuantizacion Q4_K_XL (que reduce la huella de memoria de un modelo de 27B) y 32k de contexto permite procesar informes o expedientes completos en una maquina de sobremesa con GPU AMD integrada de gran memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" para este paquete, y que todos los gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". Sin evidencia registrada no hay datos de throughput ni de latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un checkpoint de 27B en Q4_K_XL ocupa del orden de 15-16 GB de pesos, a lo que hay que sumar la cache KV para 32k de contexto.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; es el unico dispositivo mencionado en la documentacion.
- GPU consumer: el paquete esta orientado a APU AMD con memoria unificada grande; no se documenta compatibilidad con NVIDIA ni con GPUs AMD discretas.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `1e66114734` de `loom-port`), `loom-fetch` para descargar el paquete, y Lemonade como cliente (con la salvedad de que la version publicada aun no sirve estos programas).
- Ajustes de ejecucion documentados: `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU y `--pool_backing=fixed` para reservar el pool de memoria por adelantado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/huihui-ai-Huihui-Qwen3.8-27B-abliterated-loom` | 27B | 32.768 | `.loom` (GGUF Q4_K_XL empaquetado) | MIT | Borrador para Loom en Strix Halo; sin mediciones |
| `huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF` | 27B | no disponible | GGUF | no disponible en la informacion | Checkpoint base del que deriva este paquete |
| llama.cpp sobre el mismo GGUF | 27B | configurable | GGUF | MIT (llama.cpp) | Referencia de correccion citada en la model card; no se aportan cifras comparativas |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Estado de borrador: el paquete se publica bajo el espacio `loom-draft` con 0 descargas y 0 likes; `hrx-loom 0.3.0` y Lemonade no pueden servirlo todavia y hay que compilar `loom-serve` desde un commit concreto.
- Sin evidencia de correccion: ninguno de los gates de la model card tiene mediciones registradas para este paquete, por lo que no hay garantia verificada de que la salida coincida con llama.cpp.
- Capacidades sin determinar: tool calling, modo de razonamiento, esfuerzo de razonamiento y parametros de muestreo figuran como "not determined".
- Sin soporte de vision en Loom: el modelo original admite entrada de imagen, pero este runtime no.
- Concurrencia limitada a una peticion simultanea, lo que descarta cargas de produccion con varios usuarios.
- La variante abliterated elimina o atenua los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido danino o inapropiado; no es adecuada para aplicaciones de cara al publico sin filtros adicionales.
- Licencia MIT declarada en el paquete, pero la licencia del checkpoint base no se detalla en la informacion disponible; conviene verificarla antes de uso comercial.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas para este checkpoint en la informacion proporcionada.
- Idiomas soportados: no disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/huihui-ai-Huihui-Qwen3.8-27B-abliterated-loom
- Checkpoint base: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/1e66114734e032661b212fdc544fbdbeecf97c79
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
