# loom-draft/noctrex-Huihui-Qwen3-VL-4B-Instruct-abliterated-loom

## Resumen

`loom-draft/noctrex-Huihui-Qwen3-VL-4B-Instruct-abliterated-loom` es un paquete de despliegue para el runtime AMD Loom (hrx-system / hrx-loom), no un modelo entrenado desde cero. Empaqueta el checkpoint GGUF cuantizado Q4_K_M de `noctrex/Huihui-Qwen3-VL-4B-Instruct-abliterated-GGUF`, que a su vez deriva de Qwen3-VL-4B-Instruct de Alibaba con un ajuste "abliterated" (eliminacion de direcciones de rechazo) distribuido por huihui-ai. El modelo subyacente tiene 4.000 millones de parametros y capacidad multimodal de entrada de imagen en su version original.

El paquete ha sido generado automaticamente con la herramienta loom-port (commit `85a695125d`), sin bucle de LLM, y contiene programas `.loom` y una tarjeta `model.json` para servir el modelo sobre GPU AMD Strix Halo. Su relevancia es de nicho: permite ejecutar el checkpoint sin modificar en un stack alternativo a llama.cpp sobre ROCm, con API compatible con OpenAI. El autor lo marca explicitamente como draft runtime: ni hrx-loom 0.3.0 publicado ni Lemonade pueden servirlo todavia, y los tests de correccion (kernel_tests, golden, compare) no tienen evidencia registrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-VL-4B-Instruct; empaquetado para runtime Loom) |
| Parametros totales | 4B (heredados del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion en el preset Loom |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (embebido en programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-4B-Instruct, un transformer multimodal de 4.000 millones de parametros desarrollado por Alibaba Qwen. Sobre el se aplico una tecnica de "abliteration" (modificacion de pesos para suprimir direcciones de activacion asociadas a rechazos) que dio lugar a la variante publicada por huihui-ai y redistribuida por `noctrex` en formato GGUF Q4_K_M. No hay informacion disponible en el paquete sobre el dataset de entrenamiento, numero de tokens, composicion ni uso de RLHF/DPO.

Lo que anade este repositorio no es entrenamiento sino compilacion: loom-port genera kernels y programas `.loom` especificos para Strix Halo a partir del GGUF sin modificar. Segun la model card, el preset usa `completion_spin_ns=4294967295` (espera activa de completions en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). No se aplica decodificacion especulativa: el GGUF no tiene cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto en chat multi-turno mediante API minimal `POST /v1/chat/completions` compatible con OpenAI.
- Contexto de hasta 40.960 tokens por peticion, suficiente para documentos largos.
- Concurrencia limitada a 1 peticion simultanea en el preset.
- Limite de salida de 4.096 tokens (`max_tokens` del preset).
- Tool calling: no determinado en la model card.
- Razonamiento / thinking: no aplicable en este empaquetado.
- Entrada de imagen: no soportada por Loom, aunque el modelo base Qwen3-VL la tiene.
- Audio: no aplicable.
- Capacidad multilingue: no disponible (no se declara lista de idiomas).
- Sampling: no determinado.

## Casos de uso

- Procesado de documentos tecnicos de hasta 32k tokens en local: el preset admite 40.960 tokens de contexto y, segun las mediciones del autor, procesa prefills de 32k a 113 tok/s en Strix Halo a 85 W, adecuado para resumen o extraccion en equipos sin GPU NVIDIA.
- Sustitucion de llama.cpp en stacks ROCm: si un proyecto ya sirve GGUF en AMD via ROCm y quiere comparar motores, este paquete emite la misma API y facilita benchmarks comparables (decode 77,1 tok/s en prompt corto, +4 % frente al mejor llama.cpp).
- Prototipado de agentes locales en un solo request: al limitar a 1 peticion concurrente, encaja en flujos secuenciales de un unico usuario, como asistentes de escritorio o scripts de analisis batch con prompts largos.
- Evaluacion de modelos abliterated en castellano o ingles: permite ejecutar el checkpoint sin censura de rechazo para estudiar sesgos, incluso sin herramientas MLOps adicionales.
- Integracion via Lemonade: `lemonade pull` descarga el paquete, ideal para demos reproducibles en equipos Strix Halo dentro de un entorno de desarrollo.
- Formacion interna sobre runtimes alternativos: el repositorio incluye pasos exactos (`loom-fetch`, `loom-serve`, curl) utiles como tutorial de compilacion de kernels GGUF.
- Generacion de codigo en tareas de un solo hilo: el modelo base Qwen3-VL-4B-Instruct es competente en codigo, aunque el empaquetado no valida tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta rendimiento del runtime frente a llama.cpp ROCm en AMD Strix Halo a 85 W:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 77,1 | +4 % |
| Decode tok/s, contexto 2k | 68,4 | +4 % |
| Decode tok/s, contexto 32k | 27,1 | -6 % |
| Prefill tok/s, documento 1k | 1656,0 | -24 % |
| Prefill tok/s, documento 2k | 1225,5 | -43 % |
| Prefill tok/s, documento 8k | 452,3 | -75 % |
| Prefill tok/s, documento 16k | 234,2 | -84 % |
| Prefill tok/s, documento 32k | 113,0 | -89 % |
| 4 streams, decode agregado | no medido | no disponible |
| Decodificacion especulativa | no aplicable | no aplicable |

Metodologia declarada: mediana de 6 sesiones por fila (3 muestras para decode_32k y prefill_8k; 4 para decode_2k; 1 para el resto), comparado con llama.cpp `llamacpp-rocm/b1416` con `-ngl 99 -cram 0 -c 65536 -np 1`, sin ajuste fino en ninguno de los dos motores. La medicion se realizo el 2026-12-24 en un runner AMD DevLab Dispatch X2-LA03-S01-D08 (Linux). Las roofline no se calcularon.

## Requisitos de hardware

- VRAM estimada: no se indica cifra en la model card; para un modelo de 4B en Q4_K_M se estima un orden de 2,5 a 3,5 GB de peso mas cache KV, aunque no hay confirmacion oficial.
- GPU objetivo declarada: AMD Strix Halo a 85 W (DevLab Dispatch, Linux).
- Compatibilidad con consumer GPU NVIDIA/AMD discretas: no disponible en la informacion proporcionada; el paquete `.loom` esta compilado contra harness amdgpu.
- Opciones de despliegue: Lemonade (`lemonade pull`) o `hrx-loom` 0.3.0 con `loom-fetch` y `loom-serve`, pero la propia tarjeta advierte que ninguna version publicada sirve estos programas: hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port con Bazel (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`).
- Servidor API en `http://127.0.0.1:8080/v1/chat/completions`.
- Throughput medido en Strix Halo: 77,1 tok/s decode (prompt corto), 27,1 tok/s a 32k, prefill entre 1656 y 113 tok/s de 1k a 32k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| loom-draft/noctrex-Huihui-Qwen3-VL-4B-Instruct-abliterated-loom | 4B | 40.960 | MIT | GGUF en `.loom` | Runtime Loom, solo AMD Strix Halo, draft |
| noctrex/Huihui-Qwen3-VL-4B-Instruct-abliterated-GGUF | 4B | no disponible | MIT (heredada) | GGUF | Checkpoint fuente, compatible con llama.cpp |
| Qwen3-VL-4B-Instruct (Alibaba) | 4B | no disponible | no disponible en esta busqueda | safetensors | Base multimodal original |

No hay modelos estrictamente equivalentes en despliegue: los comparables son el propio GGUF fuente y el Qwen3-VL-4B-Instruct original. Cualquier otra comparativa carece de datos en la informacion disponible.

## Limitaciones y advertencias

- Estado draft del runtime: ni hrx-loom 0.3.0 publicado ni Lemonade pueden servir este paquete sin recompilar `loom-serve`; no apto para produccion sin ese paso.
- Sin evidencia de correccion: los gates `kernel_tests`, `golden` y `compare` estan en estado "no evidence", por lo que no hay garantia de que las salidas coincidan con llama.cpp de referencia.
- Concurrencia limitada a 1 peticion y `max_tokens` a 4.096; no soporta entrada de imagen (multimodality bloqueada en Loom).
- El ajuste abliterated persigue suprimir rechazos: aumenta el riesgo de generar contenido sensible, sesgado o potencialmente danino. No apto para uso de cara al publico sin filtros adicionales.
- Alucinacion: no hay evaluaciones publicadas de fidelidad; el riesgo es el habitual de un fine-tune de 4B sin validacion.
- Licencia MIT aparentemente permisiva; sin embargo, el linaje (Qwen3-VL de Alibaba, ajustes de huihui-ai, redistribucion por noctrex y empaquetado loom-draft) puede acumular condiciones adicionales no reflejadas en el README. Verificar terminos originales antes de uso comercial.
- Idiomas no declarados: no se garantiza cobertura en castellano.
- Rendimiento dependiente de configuracion no estandar (`completion_spin_ns` con 100 % de CPU en espera y `--pool_backing=fixed`), lo que eleva consumo de CPU y memoria reservada.
- La busqueda web solo devolvio resultados no relacionados (Loom video, Loom tienda de ropa, LOOM Architecture); no hay informacion independiente que valide el paquete.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/noctrex-Huihui-Qwen3-VL-4B-Instruct-abliterated-loom
- Modelo base GGUF: https://huggingface.co/noctrex/Huihui-Qwen3-VL-4B-Instruct-abliterated-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port 85a695125d: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Run de benchmark (GitHub Actions): https://github.com/loom-fun/loom-port/actions/runs/51525054097
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade server: https://lemonade-server.ai/docs/guide/install/
- Modelo original de huihui-ai: no disponible en la informacion proporcionada
