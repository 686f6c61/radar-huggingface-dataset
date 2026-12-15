# loom-draft/unsloth-Qwen3-Coder-30B-A3B-Instruct-loom

## Resumen

`loom-draft/unsloth-Qwen3-Coder-30B-A3B-Instruct-loom` es un paquete de ejecucion para la plataforma AMD Loom (runtime `hrx-loom`, orientado a GPUs ROCm como la Ryzen AI Max+ 395 "Strix Halo", gfx1151) que empaqueta el checkpoint GGUF sin modificar `unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF` en la variante `UD-Q4_K_XL`. No es un modelo nuevo: es una distribucion de inferencia generada automaticamente con la herramienta `loom-port` (sin LLM en el bucle) que traduce los pesos y la configuracion del GGUF a programas `.loom` y un `model.json` con metadatos.

El modelo subyacente es Qwen3-Coder-30B-A3B-Instruct, un transformer de tipo Mixture-of-Experts con 30.000 millones de parametros totales y aproximadamente 3.300 millones activos por token, especializado en generacion de codigo y tareas agenticas. La relevancia de este paquete concreto es de infraestructura: permite servir el modelo con una API compatible con OpenAI (`/v1/chat/completions`) sobre hardware AMD integrado mediante `loom-serve` y Lemonade, en lugar de depender de llama.cpp.

El paquete se publica como borrador ("draft runtime"): los programas se generaron con el commit `40c6eb6cf9` de `loom-port` contra `ROCm/hrx-system` `4804a0259e`, y ni la version publicada de `hrx-loom` 0.3.0 ni Lemonade pueden servirlos todavia sin compilar `loom-serve` desde ese mismo commit. Ademas, las mediciones de rendimiento y las puertas de correccion para Strix Halo figuran como "not yet re-measured".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (modelo base Qwen3-Coder-30B-A3B-Instruct); paquete de inferencia Loom generado con loom-port |
| Parametros totales | 30B (30.000 millones) |
| Parametros activos | ~3B (3.300 millones, segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el modelo base soporta ventanas mayores, no confirmadas en esta ficha |
| Tipos de cuantizacion | UD-Q4_K_XL (unsloth Dynamic 4-bit, GGUF); otras cuantizaciones disponibles en el repositorio base de unsloth, no en este paquete |
| Idiomas soportados | no disponible (la model card del paquete no los declara) |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen3-Coder-30B-A3B-Instruct-UD-Q4_K_XL.gguf`) convertido a programas `.loom` y `weights.loom`; incluye `tokenizer.json`, `llm_config.json`, `model.json`, `model.json.lock`, `info.json` y `REPORT.md` |

## Arquitectura y entrenamiento

El modelo base Qwen3-Coder-30B-A3B-Instruct emplea una arquitectura de transformer con capas Mixture-of-Experts dispersas: 30.000 millones de parametros totales con unos 3.300 millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. Esta orientado a generacion de codigo, razonamiento tecnico y flujos agenticos con llamadas a herramientas. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del corpus, uso de RLHF o DPO) no se documentan en la informacion proporcionada para este paquete.

La innovacion de este repositorio no esta en el modelo sino en el runtime: `loom-port` analiza el GGUF y la configuracion del checkpoint y genera kernels y programas `.loom` especificos para el backend ROCm/hrx-system. El paquete fija la fuente exacta mediante `model.json.lock` con verificacion sha256 en `loom-fetch`, y la model card indica que el checkpoint se tomo de `unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF` en el commit `b17cb02`. No se ha modificado el checkpoint ("unmodified GGUF checkpoint").

## Capacidades

- Generacion de texto y codigo en el modelo base Qwen3-Coder-30B-A3B-Instruct, con orientacion a tareas de programacion y razonamiento tecnico.
- Servidor con API compatible con OpenAI: endpoint `/v1/chat/completions`.
- Contexto de 40.960 tokens por peticion en el preset Loom.
- Salida maxima de 4.096 tokens (valor del preset `max_tokens`).
- Concurrencia: 1 peticion simultanea.
- Tool calling: estado "not determined" en la model card del paquete; no hay evidencia registrada.
- Modo de razonamiento / thinking: no aplicable en este paquete (el modelo base es la variante Instruct, sin modo thinking).
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Sampling (temperature, top_k, seed): estado "not determined"; no hay evidencia registrada.

## Casos de uso

- Servicio local de generacion de codigo en estaciones de trabajo AMD Strix Halo: el paquete expone un endpoint compatible con OpenAI que permite conectar asistentes de codigo o plugins de IDE contra la GPU integrada sin GPU dedicada, con 40.960 tokens de contexto por peticion.
- Asistencia de programacion en un solo usuario: la concurrency de 1 peticion y la ventana de 40k tokens encajan con un flujo interactivo de edicion donde se pega un archivo o un conjunto de archivos y se pide una modificacion.
- Evaluacion de la pila Loom frente a llama.cpp: el paquete incluye `REPORT.md` y un esquema de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`, `decision`) pensado para comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF.
- Pruebas de integracion con Lemonade: permite validar el flujo `lemonade pull` y el arranque con `loom-serve` sobre hardware gfx1151 antes de adoptar el runtime en produccion.
- Prototipado de agentes de codigo en local: aunque el tool calling figura como "not determined", el modelo base Qwen3-Coder esta disenado para bucles de llamadas a herramientas; el paquete sirve para medir si el runtime reproduce correctamente el renderizado de prompts y el historial en esos bucles (puertas `agent` y `agent_think_off`).
- Analisis de documentos largos de codigo: con 40.960 tokens de contexto se pueden cargar varios modulos o un repositorio pequeno para tareas de resumen, revision o busqueda semantica asistida.
- Banco de pruebas de cuantizacion UD-Q4_K_XL: permite comparar la calidad de la cuantizacion dinamica de 4 bits de unsloth frente a otras variantes del mismo modelo base en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de rendimiento para Strix Halo (gfx1151) "are not yet re-measured", y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia para este paquete.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint es UD-Q4_K_XL de un modelo de 30B, lo que situa el peso de los pesos en torno a los 16-18 GB, aunque la model card no lo confirma.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; es el unico dispositivo mencionado en la model card.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta generado contra ROCm/hrx-system.
- Opciones de despliegue: `loom-serve` (requiere compilar desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade (`lemonade pull loom-draft/unsloth-Qwen3-Coder-30B-A3B-Instruct-loom`), con la advertencia de que la version publicada de Lemonade todavia no puede servir estos programas.
- Parametros de arranque recomendados en la model card: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria al inicio en lugar de crecimiento elastico).
- Latencia y throughput estimados: no disponibles; las mediciones para Strix Halo no se han vuelto a realizar.
- Concurrencia maxima: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen3-Coder-30B-A3B-Instruct-loom` (este paquete) | 30B totales, ~3B activos | 40.960 tokens por peticion (preset Loom) | MIT | `.loom` + `weights.loom`, runtime `loom-serve` sobre ROCm | Borrador; puertas de correccion y rendimiento sin medir |
| `unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF` (modelo base del paquete) | 30B totales, ~3B activos | no disponible en esta ficha | MIT | GGUF (incluye UD-Q4_K_XL) | Checkpoint de referencia; se sirve con llama.cpp u otros runtimes GGUF |
| Qwen3-Coder-30B-A3B-Instruct (original de Qwen) | 30B totales, ~3B activos | no disponible en esta ficha | MIT (segun el paquete derivado) | safetensors / GGUF | Fuente original del modelo; no se han consultado sus datos en esta busqueda |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port` `40c6eb6cf9` contra `ROCm/hrx-system` `4804a0259e`; ni `hrx-loom` 0.3.0 ni Lemonade pueden servirlos sin compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: todas las puertas de correccion figuran como "not yet re-measured"; no hay comparacion registrada frente a llama.cpp en este hardware.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput para Strix Halo.
- Tool calling no determinado: la model card marca el soporte de llamadas a herramientas como "not determined", lo que impide asumir que los bucles agenticos funcionen correctamente en este runtime.
- Sampling no determinado: temperature, top_k y seed no tienen comportamiento verificado.
- Contexto limitado por el preset a 40.960 tokens por peticion, por debajo de la ventana nominal del modelo base.
- Concurrencia de 1 peticion: no es adecuado para servir a varios usuarios simultaneamente.
- Idiomas no declarados en la model card del paquete; el comportamiento multilingue depende del modelo base y no esta verificado aqui.
- Sesgos y riesgo de alucinacion: no hay informacion especifica en la documentacion proporcionada; son riesgos inherentes al modelo base Qwen3-Coder y deben evaluarse antes de uso en produccion.
- Licencia MIT declarada en el paquete; conviene verificar que los terminos del checkpoint de origen y de las dependencias del runtime (ROCm/hrx-system, loom-port) sean compatibles con el uso previsto.
- Dependencia de hardware: el paquete esta generado para `amdgpu` (gfx1151); no hay indicios de portabilidad a otras GPU.
- Los resultados de busqueda web devueltos corresponden a productos no relacionados (Loom de grabacion de video y la marca de ropa Loom); no aportan informacion tecnica sobre este modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-Coder-30B-A3B-Instruct-loom
- Checkpoint GGUF base: https://huggingface.co/unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
