# loom-draft/HauhauCS-Gemma4-12B-QAT-Uncensored-HauhauCS-Balanced-loom

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF `Gemma4-12B-QAT-Uncensored-HauhauCS-Balanced-Q4_K_M.gguf`, publicado por el usuario HauhauCS. El paquete lo produce `loom-port`, una herramienta que traduce checkpoints GGUF a programas ejecutables sobre el runtime Loom de ROCm/hrx-system, orientado a GPUs AMD (en concreto Strix Halo, gfx1151). El autor del repositorio es `loom-draft` y la licencia declarada es MIT.

El interés practico del paquete es que permite servir un modelo de 12B cuantizado en Q4_K_M sobre hardware AMD mediante una API compatible con OpenAI (`/v1/chat/completions`), con un contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida. No obstante, se trata de un borrador de runtime: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo y es necesario compilar `loom-serve` desde un commit concreto de `loom-port`. Ademas, el repositorio no contiene pesos en si (tamano 0,0 GB) y las mediciones de rendimiento y las puertas de correccion aparecen como no re-medidas.

Al ser un artefacto de portabilidad y no una ficha de modelo original, la informacion disponible sobre arquitectura, entrenamiento y benchmarks del modelo subyacente es muy limitada; los datos que siguen se limitan a lo declarado en la model card y a los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma4-12B; detalles de arquitectura no declarados en la informacion proporcionada) |
| Parametros totales | 12B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas Loom (`.loom`) y `weights.loom`; tokenizer en `tokenizer.json` |

Otros datos del paquete: esquema de tarjeta `loom-card/3`, generador de tarjeta `7742274`, `max_tokens` de preset 4.096, concurrencia de 1 peticion simultanea, API compatible con OpenAI.

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de transformer, atencion, capas, cabezas) ni sobre su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). El nombre del checkpoint sugiere que se trata de un ajuste fino "uncensored" con cuantizacion consciente del entrenamiento (QAT, quantization-aware training) sobre una variante Gemma4-12B, pero estos extremos no estan documentados en la informacion proporcionada.

Lo que si describe la model card es la capa de ejecucion: `loom-port` genera kernels y programas Loom a partir del GGUF sin modificar el checkpoint, y `loom-serve` los ejecuta sobre ROCm/hrx-system con opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). Se mencionan ademas puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) para comparar la salida frente a llama.cpp, aunque todas figuran como no re-medidas en Strix Halo.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion y salida maxima de 4.096 tokens.
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado"; el esfuerzo de razonamiento figura como no aplicable.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream la tiene.
- Entrada y salida de audio: no soportadas por Loom, aunque el modelo upstream las tiene.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio local de chat sobre GPU AMD: desplegar el paquete con `loom-serve` o Lemonade para exponer un endpoint compatible con OpenAI en una maquina con Strix Halo, util para prototipos y entornos de desarrollo sin GPU NVIDIA.
- Evaluacion de la cadena de herramientas Loom: usar el paquete como banco de pruebas para validar kernels generados por `loom-port` frente a las referencias de llama.cpp mediante las puertas de correccion.
- Asistentes de documento largo: el contexto de 40.960 tokens permite resumir o consultar documentos extensos en una sola peticion, siempre que se acepte la concurrencia de 1.
- Generacion de texto en entornos con requisitos de licencia permisiva: al declararse MIT, encaja en proyectos que necesitan una licencia laxa, aunque conviene verificar la licencia del checkpoint base.
- Investigacion sobre modelos "uncensored": el checkpoint base esta orientado a reducir rechazos, lo que puede interesar en estudios de seguridad y alineacion, con las cautelas oportunas.
- Integracion en pipelines de inferencia AMD: servir el modelo detras de una API HTTP para tareas de generacion por lotes de baja concurrencia, como clasificacion o redaccion asistida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento en Strix Halo (gfx1151) "not yet re-measured" y que todas las puertas de correccion carecen de ejecucion registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un checkpoint de 12B en Q4_K_M suele requerir del orden de 7-8 GB de pesos, mas overhead de contexto y runtime, pero la informacion proporcionada no lo confirma.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unica plataforma mencionada en la model card.
- Compatibilidad con GPU de consumo: no disponible; el runtime Loom esta orientado a AMD y no se menciona soporte para NVIDIA ni para GPUs AMD de escritorio.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull`), y compilacion manual de `loom-serve` con Bazel desde el commit `c78994a957` de `loom-port`.
- Latencia y throughput: no disponibles; las mediciones frente a llama.cpp no se han re-medido.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparativas con otros modelos, y el paquete depende de un runtime en borrador que no es directamente comparable con despliegues estandar de llama.cpp u otros servidores.

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete; es necesario compilar `loom-serve` desde un commit concreto de `loom-port`.
- Repositorio vacio de pesos: el tamano declarado es 0,0 GB; los pesos se obtienen al ejecutar `loom-fetch` desde el checkpoint de origen.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) figuran como no re-medidas.
- Funcionalidades sin determinar: tool calling, razonamiento y muestreo no estan confirmados.
- Modalidades recortadas: vision y audio no estan soportadas por Loom aunque el modelo upstream si las tenga.
- Concurrencia de 1 peticion: limita el uso en produccion con trafico concurrente.
- Modelo "uncensored": el ajuste fino del checkpoint base reduce los rechazos, lo que incrementa el riesgo de contenido inapropiado o danoso y exige filtros adicionales en produccion.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Licencia: el paquete declara MIT, pero la licencia y las condiciones del checkpoint base no se detallan; conviene revisarlas antes de uso comercial.
- Idiomas: no disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/HauhauCS-Gemma4-12B-QAT-Uncensored-HauhauCS-Balanced-loom
- Checkpoint base: https://huggingface.co/HauhauCS/Gemma4-12B-QAT-Uncensored-HauhauCS-Balanced
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
