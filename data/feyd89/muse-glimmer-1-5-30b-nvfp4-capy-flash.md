# Feyd89/Muse-Glimmer-1.5-30B-NVFP4-capy-flash

## Resumen
Muse-Glimmer-1.5-30B-NVFP4-capy-flash es un artefacto listo para servir del modelo Muse Glimmer 1.5 30B de Meta Superintelligence Labs, cuantizado en NVFP4 y empaquetado por el usuario Feyd89 para el motor de inferencia capy-flash v0.19.0 o superior. El paquete permite ejecutar generacion de texto completamente en GPU sobre dos tarjetas NVIDIA sm_120 de 16 GB en paralelo de tensores, sin requerir transferencia entre GPUs ni offload a CPU, e incluye el drafter DFlash2 de Meta para decodificacion especulativa.

La arquitectura subyacente consta de 52 capas transformer, de las cuales 39 atienden sobre una ventana local fija de 2.048 tokens y 13 capas son globales cuyo cache crece linealmente con el contexto (6.656 bytes por token por tarjeta). El modelo soporta hasta 1.048.576 tokens de contexto (practico de 786.432 con KV en BF16 en la configuracion por defecto), con modo de razonamiento activado y niveles `low`, `medium`, `high` y `xhigh`. Licencia Apache 2.0.

Es relevante porque demuestra que un modelo de 30B en cuantizacion NVFP4 de 4 bits puede servirse en menos de 18 GB de VRAM total en dos GPUs consumer, con decodificacion especulativa integrada y ventanas de contexto muy largas, manteniendo los pesos originales de Meta sin recuantizacion adicional (solo cambio de empaquetado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 52 capas con atencion hibrida (39 capas locales de ventana 2.048 tokens + 13 capas globales) y drafter especulativo DFlash2 (5 capas) con selector de candidatos |
| Parametros totales | 30B (modelo base Muse-Glimmer-1.5-30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens (786.432 en configuracion por defecto con KV BF16) |
| Tipos de cuantizacion | NVFP4 (E2M1, escala E4M3 cada 16 elementos, divisor por tensor, escala de activacion estatica); W4A4 en chunks de prompt >16 tokens, W4A16/BF16 en decodificacion; drafter en NVFP4 W4A16 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (copias de la licencia y USAGE_POLICY.md de Meta incluidas) |
| Formato de pesos | `.ninfer` propietario de capy-flash (17.569.780.740 bytes), con `conversion.json`, `SHA256SUMS`, tokenizer y `chat_template.jinja` embebidos |

Otras especificaciones: runtime requerido capy-flash v0.19.0+, Linux x86_64, driver NVIDIA con soporte CUDA 13.1 (R580+), dos GPUs `sm_120` con 16 GB cada una (probado en dos RTX 5070 Ti), 21 GB de disco.

## Arquitectura y entrenamiento
Muse Glimmer 1.5 es un transformer de 30B de parametros con un patron de atencion hibrido: 39 de las 52 capas usan ventana de atencion local de 2.048 tokens con cache de tamano fijo, mientras que solo 13 capas atienden de forma global, reduciendo el coste de memoria KV a 6.656 bytes por token por GPU. Esta diseno permite escalar el contexto hasta 1.048.576 tokens sin un crecimiento cuadratico del coste de memoria.

El modelo se distribuye ya cuantizado por Meta con cuantizacion en el bucle de entrenamiento (NVFP4), es decir, los pesos originales ya son de 4 bits con ajuste y calibracion de escalas. El artefacto capy-flash incluye ademas el drafter DFlash2 de Meta (5 capas, comparte embedding y cabeza de salida con el modelo objetivo) que actua como modelo asistente para decodificacion especulativa: se proponen 7 candidatos por paso (7 o 15 desde capy-flash v0.20.0) y se verifican los que probablemente compensen, con coste de ronda de 1,5 a 1,6 pasos ordinarios lo que hace rentable la especulacion incluso a 786.000 tokens de contexto. El modelo tiene modo de razonamiento activo con `reasoning_effort` configurable. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO.

## Capacidades
- Generacion de texto de alta calidad con 30B de parametros en cuantizacion NVFP4.
- Modo de razonamiento (thinking) con niveles `low`, `medium`, `high` y `xhigh`; el servidor mapea `none` al desactivarlo y `xhigh` es el valor por defecto en la plantilla.
- Contexto muy largo: hasta 1.048.576 tokens teoricos, 786.432 practicos en configuracion por defecto, con atencion local en la mayoria de capas.
- Decodificacion especulativa integrada con DFlash2 para reducir latencia en generacion autoregresiva.
- Servicio compatible con APIs OpenAI y Anthropic (`/v1/chat/completions`, cabeceras y roles correspondientes).
- Concurrencia: hasta 16 peticiones simultaneas (v0.19.1+) compartiendo cache de contexto, con hasta 4 borradores en paralelo.
- Comparticion de cache de conversaciones con el mismo system message y conjunto de herramientas (tools).
- Soporte de tool calling y function calling mediante la plantilla de chat embebida (`chat_template.jinja`).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision: no incluida en este artefacto (existe variante separada `Feyd89/Muse-Glimmer-1.5-30B-NVFP4-Vision-capy-flash` o se anade con `add_vision.py`).

## Casos de uso
- Atencion al cliente automatizada: el modelo puede sostener conversaciones multi-turno con contexto de hasta 786.000 tokens en la configuracion por defecto, suficiente para arrastrar historial, documentacion y herramientas dentro de una misma ventana sin truncado agresivo, y con concurrencia compartida para multiples sesiones.
- Asistentes de codigo en entornos de dos GPUs consumer: un equipo pequeno puede desplegar un modelo de 30B con tool calling en dos RTX 5070 Ti de 16 GB, usando los endpoints OpenAI- o Anthropic-compatibles para integrarse con IDEs y agentes existentes.
- Analisis de documentos extensos: sumarios de contratos, expedientes o bases de codigo usando la ventana efectiva de 786k tokens y la atencion hibrida local/global que mantiene el coste KV lineal en solo 13 capas.
- Agentes multi-paso con razonamiento: `reasoning_effort` en `xhigh` permite trazar razonamiento profundo antes de responder, util para planificacion de tareas y uso encadenado de herramientas.
- Evaluacion comparativa de cuantizacion NVFP4: este artefacto permite reproducir inferencias sobre los pesos oficiales NVFP4 de Meta con verificacion bit-exacta (`check_conversion.py` reporto 0 diferencias en los 709 parametros), util como banco de pruebas para tecnicas de cuantizacion.
- Inferencia de baja latencia en un solo nodo: la decodificacion especulativa DFlash2 con coste de ronda 1,5-1,6× y 7-15 candidatos reduce el coste por token en entornos interactivos sin sacrificar la salida greedy (identica con y sin drafter).
- Procesamiento batch de conversaciones con system prompt y herramientas compartidos: multiples conversaciones que comparten prefijo aprovechan la cache de contexto y permiten hasta 16 peticiones simultaneas con 4 borradores concurrentes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

Datos de rendimiento disponibles del artefacto: verificacion bit-exacta de los 709 parametros frente a los checkpoints oficiales (0 diferencias), tiempo de conversion de 33 segundos en Ryzen 9 9900X, coste de ronda especulativa de 1,5 a 1,6 pasos ordinarios hasta 786k tokens, y ~0,25 GiB libres por tarjeta en configuracion de contexto completo.

## Requisitos de hardware
- VRAM: dos GPUs NVIDIA `sm_120` de 16 GB cada una (32 GB totales), probadas en dos RTX 5070 Ti. En contexto maximo (1.048.576 tokens) quedan ~0,25 GiB libres por tarjeta.
- GPUs recomendadas: RTX 5070 Ti (referencia probada). Otras `sm_120` con 16 GB de VRAM deberian ser compatibles; no se indica compatibilidad con A100, H100 ni generaciones anteriores.
- No cabe en una sola GPU de 16 GB; si cabe en dos consumer de 16 GB. No se indica soporte para GPUs profesionales/enterprise.
- Requisitos de sistema: Linux x86_64, driver NVIDIA con CUDA 13.1 (R580+), 21 GB de disco, 17,5 GB de artefacto. No se requiere RAM o CPU especial: la inferencia corre completamente en GPU (el embedding de tokens reside en RAM del host).
- Despliegue: capy-flash v0.19.0+ (instalacion via script `install.sh`), con launcher `serve-muse-glimmer.sh`; sirve APIs OpenAI y Anthropic compatibles en el puerto 8080. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Concurrencia: hasta 16 peticiones simultaneas (v0.19.1+), con hasta 4 borradores concurrentes.
- Latencia y throughput: no se proporcionan cifras absolutas (tokens/s ni ms/token). Se indica que la decodificacion especulativa reduce el coste por paso a 1,5-1,6 pasos ordinarios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Requisitos de inferencia | Estado |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4-capy-flash (este) | 30B | 1.048.576 (786.432 efectivo) | NVFP4 W4A4/W4A16 | Apache 2.0 | 2× GPU 16 GB sm_120, capy-flash | Disponible |
| meta-models/Muse-Glimmer-1.5-30B | 30B (BF16) | No disponible | BF16 | Apache 2.0 | Requiere bastante mas VRAM (no cuantizado) | Disponible |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B | No disponible | NVFP4 | Apache 2.0 | Depende del runtime; pesos originales | Disponible |
| Feyd89/Muse-Glimmer-1.5-30B-NVFP4-Vision-capy-flash | 30B | No disponible | NVFP4 | Apache 2.0 | 2× GPU 16 GB sm_120 | Disponible (con torre de vision) |

No se dispone de datos de benchmarks para comparar el rendimiento numerico con alternativas de otros autores.

## Limitaciones y advertencias
- Dependencia total del runtime capy-flash v0.19.0+ con CUDA 13.1 y GPUs `sm_120`: no sirve para GPUs anteriores (Ampere, Ada, Hopper) ni para entornos sin capy-flash. No hay ruta de despliegue estandar (vLLM/llama.cpp/Ollama no listados).
- Repo poco contrastado: 670 descargas y 1 like; el autor Feyd89 no es el desarrollador original (Meta) ni el mantenedor del runtime, aunque los pesos se verifican bit-exactos frente a los checkpoints oficiales.
- El artefacto incluye `USAGE_POLICY.md` de Meta ademas de la licencia Apache 2.0: hay que revisar la politica de uso antes de despliegues comerciales.
- Vision no incluida por defecto; si el caso de uso requiere imagenes hay que usar la variante Vision o ejecutar `add_vision.py`.
- El contexto maximo de 1.048.576 tokens deja solo ~0,25 GiB libres por tarjeta en configuracion de dos GPUs; en la practica el contexto efectivo con KV en BF16 es 786.432 tokens. Concurrencia alta (hasta 16) reduce el contexto disponible por peticion.
- No se proporcionan datos sobre sesgos, idiomas soportados, calidad multilingue ni riesgo de alucinacion; se asume comportamiento similar a modelos 30B de la misma familia.
- La salida greedy con y sin drafter es identica segun el autor, pero conviene verificar en produccion la estabilidad de la decodificacion especulativa a contexto muy largo (comportamiento dependiente de las heuristicas `--spec auto`).
- No se indican benchmarks, cifras de latencia ni throughput reales: la evaluacion de calidad debe hacerse por cuenta propia antes de produccion.

## Enlaces
- Artefacto en Hugging Face: https://huggingface.co/Feyd89/Muse-Glimmer-1.5-30B-NVFP4-capy-flash
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Release NVFP4 oficial de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Drafter NVFP4-assistant: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Variante con vision: https://huggingface.co/Feyd89/Muse-Glimmer-1.5-30B-NVFP4-Vision-capy-flash
- Runtime capy-flash: https://github.com/ValerioDolci/capy-flash
