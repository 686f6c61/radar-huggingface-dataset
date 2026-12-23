# loom-draft/mradermacher-DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-Abliterated-i1-loom

## Resumen

Este repositorio no contiene un modelo entrenado, sino un paquete de despliegue en formato Loom (`.loom` y `model.json`) para el checkpoint GGUF `DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-Abliterated.i1-Q4_K_M.gguf`, publicado por el usuario `loom-draft`. El paquete se genera con la herramienta `loom-port` (commit `85a695125d`) contra ROCm/hrx-system y esta pensado para ejecutarse en GPU AMD Strix Halo a traves de `loom-serve` o Lemonade. El modelo subyacente es un Qwen de 9.000 millones de parametros, destilado a partir de DeepSeek-V4.1-Flash y sometido a un proceso de "abliteration" (eliminacion de rechazos) por el autor `mradermacher`, cuantizado a Q4_K_M.

Su relevancia es de nicho y experimental: demuestra el ecosistema Loom de ROCm para servir GGUF en hardware AMD integrado, con un preset de inferencia medido frente a llama.cpp ROCm. El propio autor advierte que es un "draft runtime": las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo, y hay que compilar `loom-serve` desde un commit concreto. El repositorio ocupa 0,0 GB y no incluye pesos; solo los programas de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (derivada de Qwen, 9B); detalles de capas no disponibles |
| Parametros totales | 9.000 millones (segun el nombre del checkpoint) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (unica variante incluida en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint referenciado, no incluido en el repo) + programas `.loom` y `model.json` |
| Tamano del repositorio | 0,0 GB |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | `/v1/chat/completions` estilo OpenAI |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo subyacente mas alla de su nombre: un Qwen de 9B destilado desde DeepSeek-V4.1-Flash (fecha de instantanea 1017) y modificado mediante "abliteration", una tecnica de ajuste que elimina la direccion de rechazo en el espacio de activaciones para reducir las negativas del modelo. No se especifican numero de capas, dimensiones de atencion, tipo de atencion ni datos de entrenamiento (tokens, composicion del dataset, uso de RLHF o DPO). Tampoco hay informacion sobre si el modelo base es multimodal, aunque la tabla de caracteristicas de Loom indica que "el modelo original tiene entrada de imagen" y que Loom no la soporta.

El paquete en si es un artefacto de compilacion: `loom-port` genera kernels y un preset de ejecucion a partir del GGUF sin intervencion de un LLM en el bucle. El preset fija contexto de 40.960 tokens, un maximo de 4.096 tokens de salida, un pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`). No se documenta decodificacion especulativa: no hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y codigo: no determinados en la model card ("not determined").
- Tool calling / function calling: no determinado.
- Modo de razonamiento o thinking: no determinado.
- Entrada de imagen: el modelo original la soporta, pero Loom no (marcado como no soportado).
- Audio: no aplicable.
- Multilingue: no disponible; no se declaran idiomas.
- Concurrencia: 1 peticion simultanea.
- Muestreo: no determinado.

## Casos de uso

- Inferencia local en AMD Strix Halo: el paquete esta disenado para servir el GGUF Q4_K_M en GPU integrada AMD con `loom-serve` o Lemonade, aprovechando el preset de 40.960 tokens de contexto para cargas de un solo usuario.
- Evaluacion del runtime Loom frente a llama.cpp ROCm: el autor publica una comparativa reproducible (mismo GGUF, mismo runner, mismos prompts) util para decidir entre motores en hardware AMD.
- Prototipado de asistentes conversacionales sin censura: el checkpoint "Abliterated" reduce los rechazos, lo que puede interesar en entornos de investigacion sobre seguridad y alineamiento, siempre con revision humana.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion, admite resumenes o preguntas sobre documentos de decenas de miles de tokens en una sola pasada.
- Pruebas de integracion de API OpenAI-compatible: el endpoint `/v1/chat/completions` permite sustituir un cliente existente por `loom-serve` con cambios minimos en el codigo.
- Banco de pruebas para desarrollo de kernels: el repo incluye puertas de correccion (`kernel_tests`, `golden`) que sirven para validar la generacion de kernels de Loom, aunque en la informacion disponible no hay evidencia de que se hayan superado.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S03-D03), limite de potencia de 85 W, Loom frente a llama.cpp ROCm `b1412` con el mismo GGUF y los mismos prompts. Medianas de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 38,6 | -3 % |
| Decode tok/s, contexto 2k | 37,7 | -4 % |
| Decode tok/s, contexto 32k | 31,7 | -4 % |
| Prefill tok/s, documento 1k | 1526,7 | +44 % |
| Prefill tok/s, documento 2k | 1572,9 | +44 % |
| Prefill tok/s, documento 8k | 1472,1 | +33 % |
| Prefill tok/s, documento 16k | 1297,3 | +22 % |
| Prefill tok/s, documento 32k | 1010,3 | +4 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un Q4_K_M de 9B suele rondar los 5-6 GB de pesos, pero el paquete no publica cifra de memoria.
- GPU objetivo: AMD Strix Halo (GPU integrada de la familia Ryzen AI Max), medido en runners DevLab Dispatch a 85 W.
- GPU consumer NVIDIA: no hay datos; el paquete es especifico de Loom sobre ROCm/AMD.
- Despliegue: `loom-serve` (compilado desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) o Lemonade con `lemonade pull`.
- Latencia y throughput: decode de 31,7 a 38,6 tok/s segun contexto; prefill de 1010,3 a 1572,9 tok/s segun tamano de documento.
- Concurrencia: 1 peticion concurrente; el preset no esta pensado para servir multiples usuarios.

## Comparativa con modelos similares

| Aspecto | Este paquete (Loom, Qwen-9B destilado) | llama.cpp ROCm (mismo GGUF) | Modelo base sin cuantizar (referencia) |
|---|---|---|---|
| Parametros | 9B | 9B | 9B |
| Contexto | 40.960 tokens (preset) | 65.536 configurado (`-c 65536`) | no disponible |
| Decode (prompt corto) | 38,6 tok/s | ~39,8 tok/s (3 % superior) | no aplica |
| Prefill (documento 1k) | 1526,7 tok/s | ~1060 tok/s (44 % inferior) | no aplica |
| Licencia | MIT | MIT (mismo checkpoint) | MIT |
| Disponibilidad | Paquete Loom para AMD | Motor generico, multiplataforma | Pesos completos no incluidos aqui |

No hay comparativa con otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde un commit concreto y usar `--pool_backing=fixed` y la espera activa de GPU.
- El repositorio no contiene los pesos: solo programas `.loom` y un `model.json`; el GGUF se descarga aparte desde el repo de `mradermacher`.
- Correccion sin evidencia: la puerta `kernel_tests` figura como "no evidence" y la puerta `golden` aparece truncada en la informacion disponible; no consta que los kernels generados hayan pasado validacion frente a referencia.
- Abliteration: el checkpoint ha sido modificado para reducir rechazos, lo que puede aumentar la generacion de contenido sensible o inapropiado; requiere filtros y revision humana en produccion.
- Concurrencia limitada a 1 peticion y maximo de 4.096 tokens de salida por peticion.
- Sin soporte de imagen en Loom, aunque el modelo original la tenga.
- Tool calling, razonamiento y muestreo no determinados en la model card.
- Sin datos de sesgos, idiomas ni alucinacion; el modelo base es una destilacion de un modelo mayor, con riesgo de degradacion en tareas fuera de dominio.
- Licencia MIT del paquete, pero conviene verificar la licencia del checkpoint subyacente antes de uso comercial.
- Rendimiento medido en un unico tipo de hardware (Strix Halo a 85 W); no extrapolable a otras GPU.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-Abliterated-i1-loom
- Checkpoint GGUF base: https://huggingface.co/mradermacher/DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-Abliterated-i1-GGUF
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50595181056
- Resultados de busqueda web: los enlaces devueltos corresponden a Loom (loom.com, loom.fr, Atlassian), que es una empresa de grabacion de video sin relacion con el runtime Loom de este repositorio, y no se han incluido como fuentes.
