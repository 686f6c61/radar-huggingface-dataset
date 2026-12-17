# loom-draft/SC117-Qwen4-35B-A3B-abliterated-UD-loom

## Resumen

`loom-draft/SC117-Qwen4-35B-A3B-abliterated-UD-loom` no es un modelo de lenguaje nuevo, sino un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF ya existente `SC117/Qwen4-35B-A3B-abliterated-UD-GGUF`, en su cuantizacion `UD-Q4_K_XL`. El checkpoint de origen es una variante "abliterated" (sin rechazo) de un modelo Qwen4 de 35B de parametros totales con arquitectura MoE y 3B de parametros activos, segun indica el nombre del repositorio.

El valor del paquete es de infraestructura: traduce los pesos GGUF a programas Loom compilados para GPUs AMD (objetivo declarado: Strix Halo, gfx1151) y expone un servidor compatible con la API `/v1/chat/completions` de OpenAI mediante `loom-serve` o Lemonade. Es un runtime en estado de borrador (*draft runtime*): las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavia, y las mediciones de rendimiento y correctitud del paquete aun no se han vuelto a medir.

Relevancia actual: muestra la emergencia de un ecosistema de inferencia alternativo a llama.cpp sobre ROCm/AMD, con verificacion de kernels y puertas de correctitud propias, aunque en una fase muy temprana y sin evidencia publicada de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (segun el nombre del modelo: 35B-A3B); detalles internos no disponibles |
| Parametros totales | 35B (segun el nombre del modelo; no confirmado en la model card) |
| Parametros activos | 3B (segun el nombre del modelo; no confirmado en la model card) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | GGUF `UD-Q4_K_XL` (unico checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de origen) convertido a programas `.loom` y `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Backend | Loom (ROCm/hrx-system), `loom-serve` |
| API | `/v1/chat/completions` estilo OpenAI en `127.0.0.1:8080` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo subyacente: solo documenta el proceso de empaquetado. El nombre del repositorio indica un transformer MoE de 35B parametros totales con 3B activos, derivado de una familia Qwen4 y sometido a un proceso de "abliteration" (eliminacion de la direccion de rechazo en los pesos) por parte del autor `SC117`. No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones tecnicas del modelo base.

El componente propiamente innovador es el runtime: `loom-port` (commit `c78994a957`) genera programas Loom a partir del GGUF sin bucle de LLM, compilados contra ROCm/hrx-system (`4804a0259e`) con backports de runtime. El servidor permite dos ajustes relevantes de rendimiento: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). La decodificacion especulativa figura como "no aplicable" en esta configuracion.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI.
- Contexto de 40.960 tokens por peticion, con 1 peticion concurrente y hasta 4.096 tokens de salida.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking y esfuerzo de razonamiento: estado "no determinado".
- Entrada de imagen: explicitamente no soportada en Loom, aunque el modelo de origen si la soporta.
- Entrada/salida de audio: estado "no determinado".
- Muestreo (temperatura, top_k, semilla, penalizaciones): estado "no determinado".
- Capacidades multilingues: no disponible (idiomas no declarados).
- Nota: al ser una variante abliterated, se espera una reduccion deliberada de los mecanismos de rechazo del modelo base, aunque no hay evaluacion publicada en el paquete.

## Casos de uso

- Prototipado de inferencia local en AMD Strix Halo: ejecutar un MoE de 35B en un Ryzen AI Max+ 395 con `loom-serve --device=amdgpu://` para validar el stack ROCm/Loom frente a llama.cpp en el mismo GGUF.
- Evaluacion de runtimes de inferencia: usar las puertas de correctitud de `loom-benchmark` (`golden`, `compare`, `kl`, `consistency`, `sampling`) para comparar la fidelidad numerica de Loom contra la referencia de llama.cpp en un modelo concreto.
- Servicio de chat interno con API OpenAI: desplegar `loom-serve` en `127.0.0.1:8080` y conectar clientes existentes que hablen `/v1/chat/completions`, con contexto de 40k tokens y salida de hasta 4k.
- Procesamiento de documentos largos: con 40.960 tokens de contexto, resumir o extraer informacion de documentos de hasta ~30k tokens dejando margen para la respuesta, en modo de una sola peticion concurrente.
- Investigacion sobre modelos abliterated: estudiar el comportamiento de un Qwen4 35B-A3B sin mecanismos de rechazo en tareas de generacion abierta, siempre que se asuman los riesgos de contenido no filtrado.
- Integracion en Lemonade: `lemonade pull loom-draft/SC117-Qwen4-35B-A3B-abliterated-UD-loom` como via de distribucion, una vez que una release de `hrx-loom` incluya la revision necesaria.
- Banco de pruebas de cuantizacion `UD-Q4_K_XL`: medir calidad y velocidad de esta cuantizacion concreta sobre hardware AMD frente a otras cuantizaciones del mismo checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento en Strix Halo (gfx1151) "not yet re-measured" y que todas las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como no medidas todavia. No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Para un MoE de 35B en Q4_K_XL cabe esperar del orden de 20-22 GB de pesos, pero es una estimacion no confirmada por el autor.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- Otras GPU: no se documentan; el backend es ROCm/hrx-system, por lo que no hay soporte CUDA documentado.
- Despliegue: `loom-serve` (requiere compilar desde el commit `c78994a957` de `loom-port` con Bazel: `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) o Lemonade, aunque las versiones publicadas de Lemonade y `hrx-loom` 0.3.0 no sirven todavia estos programas.
- Opciones de inferencia: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles (sin mediciones publicadas).
- Concurrencia limitada a 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/SC117-Qwen4-35B-A3B-abliterated-UD-loom` | 35B totales / 3B activos (segun nombre) | 40.960 | Loom (`.loom`) sobre GGUF Q4_K_XL | MIT | Runtime draft solo para AMD/ROCm; sin benchmarks |
| `SC117/Qwen4-35B-A3B-abliterated-UD-GGUF` (modelo base) | 35B totales / 3B activos (segun nombre) | no disponible | GGUF | MIT (segun este paquete) | Checkpoint de origen; ejecutable con llama.cpp |
| Modelos Qwen4 35B-A3B no abliterated | 35B totales / 3B activos (segun nombre) | no disponible | safetensors / GGUF | no disponible | Version sin eliminar el rechazo; no referenciada en la informacion |

No hay datos de rendimiento comparativo en la informacion disponible para establecer diferencias de calidad entre estas variantes.

## Limitaciones y advertencias

- Runtime en estado de borrador: las releases publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete; hay que compilar `loom-serve` desde un commit concreto de `loom-port`.
- Cero evidencia de correctitud: todas las puertas de verificacion figuran como no medidas; no hay garantia publicada de que la salida coincida con llama.cpp.
- Rendimiento sin medir en Strix Halo: no se conocen throughput ni latencia.
- Concurrencia de 1 peticion: no apto para cargas multi-usuario sin escalado horizontal.
- Sin soporte de imagen en Loom, pese a que el modelo de origen tiene vision.
- Tool calling, modo thinking, muestreo y audio sin determinar: no asumir su funcionamiento en produccion.
- Modelo abliterated: se ha eliminado deliberadamente el comportamiento de rechazo, con riesgo de generar contenido inapropiado o danoso; requiere filtros y politicas de uso adicionales.
- Riesgo de alucinacion no evaluado; sin benchmarks de ningun tipo.
- Idiomas no declarados: no hay confirmacion de cobertura multilingue.
- Licencia MIT declarada en el paquete, pero la procedencia y las condiciones del checkpoint de origen y del modelo Qwen4 subyacente no se detallan en la informacion disponible; conviene verificar antes de uso comercial.
- Ecosistema muy nicho: dependencia de ROCm/hrx-system y de hardware AMD; sin soporte CUDA documentado.
- El nombre del repositorio sugiere Qwen4, pero no hay confirmacion en la model card de que exista tal familia ni de sus terminos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/SC117-Qwen4-35B-A3B-abliterated-UD-loom
- Checkpoint de origen: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Nota: los resultados de busqueda web devueltos corresponden a Loom (loom.com) y Loom (loom.fr), empresas sin relacion con este proyecto; no se han incluido por no ser relevantes.
