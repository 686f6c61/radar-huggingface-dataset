# loom-draft/Qwen-Qwen3-VL-2B-Instruct-loom

## Resumen

`loom-draft/Qwen-Qwen3-VL-2B-Instruct-loom` es un paquete de despliegue para el runtime AMD Loom (proyecto `hrx-system` de ROCm) que empaqueta el checkpoint GGUF sin modificar `Qwen3VL-2B-Instruct-Q4_K_M.gguf` del modelo Qwen3-VL-2B-Instruct de Alibaba Qwen. No es un modelo nuevo ni un fine-tuning: es una conversión del GGUF original a programas `.loom` y una tarjeta `model.json`, generada automaticamente con la herramienta `loom-port` (commit `c78994a957`), sin intervencion de un LLM en el proceso.

El interes practico esta en que permite ejecutar un modelo multimodal de 2B parametros cuantizado en Q4_K_M sobre GPUs AMD con arquitectura gfx1151 (Ryzen AI Max+ 395 "Strix Halo") mediante una API compatible con OpenAI (`/v1/chat/completions`). Es un paquete en estado de borrador: la model card advierte explicitamente de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo, y que las mediciones de rendimiento y las puertas de correccion no se han vuelto a medir.

La relevancia es acotada pero clara: cubre el nicho de inferencia local en hardware AMD integrado con memoria unificada, donde las alternativas habituales (llama.cpp con backend ROCm/HIP, vLLM) tienen soporte mas maduro pero menos integracion especifica con el stack Loom.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), segun el modelo base; detalles de capas y atencion no disponibles en la informacion proporcionada |
| Parametros totales | 2B (segun el nombre del modelo base Qwen3-VL-2B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unico incluido en el paquete) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`Qwen3VL-2B-Instruct-Q4_K_M.gguf`) convertido a programas `.loom` y `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI `/v1/chat/completions` |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre el entrenamiento del modelo subyacente: la model card solo describe el proceso de empaquetado. El checkpoint fuente es `Qwen/Qwen3-VL-2B-Instruct-GGUF` en su variante Q4_K_M, fijado al commit `52d6c8f`, y `loom-port` genera a partir de el un conjunto de programas `.loom` (`program/*.loom`) mas un fichero de pesos (`weights.loom`), junto con `tokenizer.json`, `llm_config.json`, `model.json` con bloqueo sha256 de los ficheros fuente, `info.json` con las mediciones y `REPORT.md` con la metodologia.

La innovacion tecnica del paquete no esta en el modelo sino en el runtime: Loom compila kernels especificos para la GPU destino y expone opciones de ejecucion como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). El sistema de validacion (`loom-benchmark`) define puertas de correccion como `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits` y `decision`, pero en esta tarjeta todas aparecen como "not yet re-measured" para Strix Halo.

## Capacidades

- Generacion de texto por chat con API estilo OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling: estado "not determined" en la model card; no hay evidencia registrada de que funcione ni de que falle.
- Razonamiento / thinking mode: no aplicable en este paquete.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: **no soportada por Loom**, aunque el modelo upstream Qwen3-VL si la tiene. Es la limitacion funcional mas importante del paquete.
- Entrada/salida de audio: no aplicable.
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponibles en la informacion proporcionada (dependerian del modelo base, pero no se documentan aqui).

## Casos de uso

- Inferencia local en equipos con Ryzen AI Max+ 395 (Strix Halo): el paquete esta pensado para ejecutar un modelo de 2B en Q4_K_M sobre la GPU integrada gfx1151 con memoria unificada, sin GPU dedicada. Es el escenario para el que se genero.
- Asistente de chat de proposito general en local: con 40.960 tokens de contexto y API compatible con OpenAI, se puede conectar a clientes existentes (por ejemplo, los que hablan con `/v1/chat/completions`) para resumen de documentos, redaccion y preguntas sobre textos largos.
- Procesamiento de documentos extensos en el borde: el contexto de 40k tokens permite pasar articulos, informes o contratos completos en una sola peticion, util en entornos sin conectividad donde no se quiere enviar datos a la nube.
- Evaluacion y desarrollo de kernels ROCm: el paquete sirve como caso de prueba para el stack Loom y para validar la generacion de codigo de `loom-port` frente a referencias de llama.cpp.
- Integracion en Lemonade: la model card documenta `lemonade pull loom-draft/Qwen-Qwen3-VL-2B-Instruct-loom` como via de despliegue, por lo que encaja en flujos de trabajo que ya usan Lemonade como servidor local (con la salvedad del estado de borrador).
- Pruebas de conformidad y regresion del runtime: las puertas `golden`, `compare`, `kl` y `consistency` estan disenadas para comparar la salida de Loom con llama.cpp sobre el mismo GGUF; el paquete es un candidato natural para ejecutar esas baterias cuando se publiquen mediciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para Strix Halo (gfx1151) "are not yet re-measured" y que todas las puertas de correccion aparecen sin ejecucion registrada. Tampoco hay datos de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, un modelo de 2B en Q4_K_M ocupa del orden de 1,5-2 GB de pesos, pero la model card no publica cifras de consumo del pool de memoria de Loom.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada. El paquete esta generado para `amdgpu://`.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este paquete, que apunta a gfx1151 y al runtime Loom.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`) o Lemonade (`lemonade pull`). La model card advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete todavia; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Opciones de ejecucion relevantes: `completion_spin_ns=4294967295` (espera activa, usa CPU mientras la GPU trabaja) y `--pool_backing=fixed` (reserva fija de memoria).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/Qwen-Qwen3-VL-2B-Instruct-loom` | 2B | 40.960 tokens (preset Loom) | `.loom` / Loom (`loom-serve`, Lemonade) | MIT | Paquete de borrador para gfx1151; vision no soportada por Loom; sin mediciones |
| `Qwen/Qwen3-VL-2B-Instruct-GGUF` | 2B | no disponible en la informacion proporcionada | GGUF / llama.cpp y derivados | MIT (segun el paquete) | Checkpoint fuente; soporta entrada de imagen en el modelo upstream |
| `Qwen/Qwen3-VL-2B-Instruct` | 2B | no disponible en la informacion proporcionada | safetensors / transformers, vLLM, TGI | MIT (segun el paquete) | Version original en pesos completos; no verificada en esta busqueda |

La comparativa se limita al mismo modelo base en distintos formatos, porque la informacion proporcionada no incluye datos de modelos alternativos de otros autores. No hay datos de rendimiento comparado disponibles.

## Limitaciones y advertencias

- **Estado de borrador**: la model card indica que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete; es necesario compilar `loom-serve` desde un commit concreto de `loom-port`. No es apto para produccion sin ese paso.
- **Sin vision**: aunque el modelo base Qwen3-VL es multimodal, Loom no soporta entrada de imagen en este paquete. Cualquier caso de uso que requiera imagenes queda fuera.
- **Sin mediciones de rendimiento ni de correccion**: todas las puertas (`golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured" para Strix Halo. No hay evidencia registrada de que la salida coincida con llama.cpp.
- **Tool calling sin determinar**: el estado de la funcion de tool calling es "not determined"; no se debe asumir que funcione en agentes o pipelines que dependan de ella.
- **Concurrencia limitada a 1 peticion**: no es adecuado para servir a multiples usuarios simultaneos.
- **Salida maxima de 4.096 tokens**: las respuestas largas se truncan o deben dividirse en varias peticiones.
- **Hardware muy especifico**: orientado a gfx1151 (Strix Halo); no hay soporte documentado para otras GPU.
- **Riesgo de alucinacion y sesgos**: no disponibles en la informacion proporcionada; dependen del modelo base Qwen3-VL-2B-Instruct, cuyas caracteristicas no se detallan aqui.
- **Licencia MIT**: permisiva para uso comercial segun la etiqueta del repositorio, pero conviene verificar la licencia del checkpoint fuente y de los componentes del runtime Loom por separado.
- **Idiomas**: no se documenta la cobertura linguistica; no se debe asumir soporte de castellano sin probarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-VL-2B-Instruct-loom
- Modelo base (GGUF): https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de busqueda web devueltos corresponden a Loom (la herramienta de grabacion de video) y a la marca de ropa Loom, no al runtime AMD Loom; no se han incluido por no ser relevantes.
