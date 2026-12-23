# loom-draft/mradermacher-DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-Abliterated-loom

## Resumen

`loom-draft/mradermacher-DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-Abliterated-loom` es un paquete de inferencia en formato Loom (`.loom` y un `model.json`) publicado por el usuario `loom-draft` el 19 de diciembre de 2026. No es un modelo entrenado desde cero: empaqueta el checkpoint GGUF Q4_K_M de `mradermacher/DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-Abliterated-GGUF`, que a su vez es una destilación de DeepSeek-V4.1-Flash sobre la base Qwen 9B, con una variante "abliterated" (eliminación de rechazos por fine-tuning). El paquete se ha generado con la herramienta `loom-port` (commit `85a695125d`) sin intervención de un LLM en el proceso.

El interés de esta ficha está en el runtime, no en el modelo: Loom es un stack de ejecución para GPUs AMD (en concreto Strix Halo, APU con memoria unificada) que compila los grafos del GGUF a programas nativos y los sirve mediante una API compatible con OpenAI (`/v1/chat/completions`). El paquete está marcado explícitamente como *draft runtime*: las versiones publicadas de `hrx-loom 0.3.0` y Lemonade todavía no pueden servirlo, y hay que compilar `loom-serve` desde el mismo commit de `loom-port`.

La relevancia es acotada pero concreta: demuestra que un modelo de ~9B en Q4_K_M puede servirse en una APU Strix Halo con 40.960 tokens de contexto por petición y un prefill entre un 23 % y un 45 % más rápido que llama.cpp ROCm, a costa de un decode marginalmente inferior (entre un 3 % y un 4 % por debajo). El repositorio tiene 138 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de Qwen 9B; detalles de capas y atención no publicados en la información disponible) |
| Parametros totales | ~9B (según el nombre del checkpoint; cifra exacta no disponible) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset de Loom); contexto máximo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (único GGUF empaquetado en este repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programa Loom (`.loom` + `model.json`) |
| Concurrencia | 1 petición simultánea |
| Máximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Tool calling | no determinado |
| Modo razonamiento | no determinado |
| Entrada de imagen | no soportada en Loom (el modelo upstream sí la tiene) |
| Decodificación especulativa | no aplica (sin cabeza MTP en el GGUF ni drafter publicado) |
| Tamaño del repo | 0.0 GB reportado por Hugging Face |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo. Lo que sí se puede afirmar por trazabilidad de nombres y metadatos: el checkpoint es una destilación de DeepSeek-V4.1-Flash (etiqueta `1017`) sobre una base Qwen de 9B, con una variante "abliterated", es decir, un fine-tuning orientado a suprimir la capa de rechazo del modelo alineado. El autor del GGUF es `mradermacher`, conocido por publicar cuantizaciones GGUF de terceros; el paquete Loom lo genera `loom-port` de forma puramente mecánica, sin LLM en el bucle, a partir del `Q4_K_M.gguf` sin modificar.

No hay datos públicos en esta información sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni sobre innovaciones de arquitectura (atención lineal, decodificación especulativa, etc.). El GGUF no incluye cabeza MTP, lo que descarta drafting especulativo en este paquete. La innovación técnica relevante es del runtime: Loom compila los kernels del modelo para AMD y los sirve con espera activa de completions GPU (`completion_spin_ns=4294967295`) y pool de memoria de reserva fija (`--pool_backing=fixed`), lo que explica las ganancias en prefill.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, con hasta 4.096 tokens de salida.
- Razonamiento y modo "thinking": no determinado en la información disponible.
- Tool calling / function calling: no determinado.
- Capacidades de agente y razonamiento multi-paso: no determinadas.
- Capacidades multilingües: no disponibles (el campo de idiomas del repo está vacío).
- Visión: el modelo upstream tiene entrada de imagen, pero Loom no la soporta; en este paquete no hay visión.
- Audio: no aplica.
- Concurrencia: 1 petición simultánea (sin batching de múltiples streams en el preset publicado).

## Casos de uso

- Asistente local en un equipo con APU AMD Strix Halo: el paquete está pensado para ejecutarse en memoria unificada de este tipo de APU con `loom-serve` y `--device=amdgpu://`, sin GPU discreta. Es el escenario para el que se publicó.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill de 982 a 1.506 tok/s según longitud del documento, es adecuado para resumir o extraer información de contratos, informes o expedientes que no deben salir del equipo.
- Evaluación de runtimes de inferencia en AMD: el paquete incluye mediciones frente a llama.cpp ROCm en el mismo runner, por lo que sirve como banco de pruebas reproducible para comparar motores de ejecución sobre el mismo GGUF.
- Prototipado de asistentes conversacionales sin dependencia de la nube: el endpoint es compatible con OpenAI, así que se puede apuntar un cliente existente a `http://127.0.0.1:8080/v1` sin reescribir la integración.
- Investigación sobre modelos "abliterated": permite probar en local el comportamiento de una variante sin rechazos de un modelo destilado, útil para estudiar sesgos, seguridad y tasas de respuesta ante peticiones sensibles.
- Generación de texto y código de uso general en un único equipo: un modelo de ~9B en Q4_K_M con 37 tok/s de decode es suficiente para autocompletado, redacción técnica y tareas de código de baja latencia en escritorio.
- Integración en pipelines de CI/CD con Lemonade: una vez disponible un `hrx-loom` que incluya el commit `85a695125d`, se puede desplegar con `lemonade pull` y consumir como servicio local en runners con hardware AMD.

## Benchmarks y rendimiento

Mediciones publicadas por el autor del paquete, en AMD DevLab Dispatch Strix Halo con límite de potencia de 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, mismo runner y mismos prompts. Mediana de 3 sesiones; sin decodificación especulativa en ninguno de los dos motores.

| Métrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 37,9 | -4 % | no calculado |
| Decode tok/s, contexto 2k | 37,0 | -4 % | no calculado |
| Decode tok/s, contexto 32k | 31,5 | -3 % | no calculado |
| Prefill tok/s, documento 1k | 1.469,8 | +45 % | no calculado |
| Prefill tok/s, documento 2k | 1.505,8 | +43 % | no calculado |
| Prefill tok/s, documento 8k | 1.408,0 | +32 % | no calculado |
| Prefill tok/s, documento 16k | 1.258,9 | +23 % | no calculado |
| Prefill tok/s, documento 32k | 982,4 | +5 % | no calculado |
| 4 streams, decode agregado | no medido | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplica | no aplica | no aplica |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las puertas de corrección del paquete (`kernel_tests`, `golden`) figuran como "sin evidencia" o incompletas en la model card.

## Requisitos de hardware

- VRAM/memoria: no se publica una cifra explícita. Por el tamaño del checkpoint (~9B en Q4_K_M) se estima en torno a 5-6 GB de pesos, más overhead de contexto para 40.960 tokens; la cifra exacta no está disponible en la información proporcionada.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), medido en runners DevLab Dispatch (`X2-LA03-S04-D05`) con límite de 85 W. No hay mediciones publicadas en GPU discretas AMD ni NVIDIA.
- GPU de consumo: no hay datos sobre RTX 4090, 3090 ni similares; el paquete está orientado a AMD y su runtime (`hrx-loom`) no documenta soporte NVIDIA en esta información.
- Despliegue: `loom-serve` (compilado desde `loom-port` commit `85a695125d` mientras no exista release que lo incluya) o Lemonade (`lemonade pull`), con `--pool_backing=fixed` y `completion_spin_ns=4294967295` para las cifras de rendimiento publicadas.
- Latencia y throughput: decode de 37,9 tok/s en prompt corto y 31,5 tok/s a 32k de contexto; prefill de 982-1.506 tok/s según longitud. Concurrencia de 1 petición.
- Limitación operativa: las versiones publicadas de `hrx-loom 0.3.0` y Lemonade no pueden servir este paquete; hace falta compilar `loom-serve` con Bazel (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-Abliterated, Q4_K_M en Loom) | ~9B | 40.960 tokens por petición | 37,9 tok/s decode, 1.469,8 tok/s prefill (Strix Halo, 85 W) | MIT | 138 descargas; runtime en estado draft |
| Mismo GGUF en llama.cpp ROCm `b1412` | ~9B | 65.536 configurado (`-c 65536`) | Decode ~4 % superior, prefill entre 5 % y 45 % inferior | MIT (hereda) | Disponible |
| Qwen 9B base (familia de la que deriva) | ~9B | no disponible | no disponible | no disponible | no disponible |
| DeepSeek-V4.1-Flash (modelo original del que se destila) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es contra el mismo checkpoint servido por llama.cpp: Loom gana en prefill (hasta +45 % en documentos de 1k) y pierde marginalmente en decode (-3 % a -4 %). No hay datos para comparar calidad con otros modelos de ~9B.

## Limitaciones y advertencias

- Runtime en estado draft: `hrx-loom 0.3.0` y Lemonade publicados no sirven este paquete; es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port`. No es apto para producción sin ese paso.
- Variante "abliterated": el fine-tuning elimina los mecanismos de rechazo del modelo alineado, lo que aumenta el riesgo de generar contenido dañino o inapropiado sin filtros. Requiere moderación adicional si se expone a usuarios.
- Riesgo de alucinación: no hay evaluación de calidad publicada (ni MMLU, ni HumanEval, ni GSM8K) que permita acotar la tasa de error; el modelo es una destilación de un modelo mayor a 9B y puede degradar en tareas de razonamiento complejo.
- Sin tool calling ni modo de razonamiento confirmados: ambos figuran como "no determinado", por lo que no se deben asumir en integraciones de agentes.
- Sin visión en Loom: aunque el modelo upstream soporta imagen, este paquete no la ofrece.
- Concurrencia de 1 petición: no apto para servir a múltiples usuarios simultáneos sin escalado horizontal.
- Límite de salida de 4.096 tokens por petición (preset `max_tokens`), insuficiente para generaciones largas.
- Idiomas no declarados: no hay garantía de calidad multilingüe más allá de lo que herede el modelo base.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar la licencia del checkpoint original de DeepSeek y de la base Qwen, ya que el paquete solo declara MIT sobre su propio empaquetado.
- Corrección no verificada: las puertas `kernel_tests` y `golden` no tienen evidencia completa en la model card, lo que deja sin validar la fidelidad numérica de los kernels generados frente a la referencia.
- Hardware restringido: solo hay mediciones en AMD Strix Halo; el comportamiento en otras GPU AMD o NVIDIA no está documentado.

## Enlaces

- Repositorio Hugging Face del paquete: https://huggingface.co/loom-draft/mradermacher-DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-Abliterated-loom
- Checkpoint GGUF base: https://huggingface.co/mradermacher/DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-Abliterated-GGUF
- Herramienta de generación `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime ROCm `hrx-system`: https://github.com/ROCm/hrx-system
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (cliente de despliegue): https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50595967106
- Fichero de métricas crudas `info.json`: incluido en el repositorio del paquete (ruta relativa `info.json`)
