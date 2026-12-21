# loom-draft/soyaakinohara-Spark-X2.5-4B-Heretic-jp-loom

## Resumen

Spark-X2.5-4B-Heretic-jp es un modelo de lenguaje de 4.000 millones de parámetros afinado por el usuario soyaakinohara y distribuido en formato GGUF cuantizado Q4_K_M. Su nombre indica un ajuste orientado al japonés ("jp") con la variante "Heretic", un término habitual en la comunidad para designar ajustes que eliminan o reducen los mecanismos de rechazo aprendidos en el alineamiento. La ficha que nos ocupa no es el modelo en sí, sino un paquete de despliegue para el runtime Loom sobre GPUs AMD.

El paquete, publicado por loom-draft, contiene programas `.loom` y una tarjeta `model.json` generados automáticamente con la herramienta loom-port a partir del checkpoint GGUF original, sin modificar los pesos. Su propósito es ofrecer una alternativa de inferencia de alto rendimiento al backend llama.cpp ROCm sobre hardware Strix Halo, con mejoras medidas de entre el 4 % y el 76 % según la fase (decodificación o prefill) y la longitud de contexto.

Es relevante ahora porque el ecosistema de inferencia sobre GPUs AMD integradas está creciendo y Loom es un runtime emergente que compite con llama.cpp en ese nicho. El paquete incluye benchmarks reproducibles frente a llama.cpp ROCm y una API compatible con OpenAI, aunque el runtime está en estado de borrador y no todos los backends publicados pueden servirlo todavía.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 4.000 millones (según el nombre del modelo) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset de Loom) |
| Tipos de cuantización | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible (el sufijo "jp" sugiere enfoque en japonés) |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como `.loom` con `model.json` |
| Modelo base | soyaakinohara/Spark-X2.5-4B-Heretic-jp-gguf |
| Runtime objetivo | Loom (hrx-loom, hrx-system) sobre AMD Strix Halo |
| Concurrencia | 1 petición concurrente |
| Máximo de tokens de salida | 4.096 (preset `max_tokens`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base (tipo de transformer, número de capas, dimensiones, atención, etc.). El checkpoint original es un GGUF cuantizado Q4_K_M de 4B parámetros, y el paquete Loom no modifica los pesos: simplemente genera programas de ejecución específicos para el runtime y una tarjeta de configuración.

Tampoco hay datos sobre el entrenamiento del modelo base: número de tokens, composición del dataset, uso de RLHF, DPO u otras técnicas de alineamiento. El sufijo "Heretic" sugiere que el ajuste reduce o elimina los comportamientos de rechazo típicos del alineamiento, pero no se documenta el método empleado. El sufijo "jp" indica un ajuste orientado al japonés, sin más detalle. La innovación técnica destacable de este paquete no está en el modelo sino en el runtime: Loom genera kernels y programas optimizados para el hardware AMD Strix Halo, con opciones como espera activa de finalizaciones de GPU (`completion_spin_ns`) y pool de memoria fijo (`--pool_backing=fixed`).

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición.
- Máximo de 4.096 tokens de salida por petición según el preset.
- Concurrencia limitada a 1 petición simultánea.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado en la model card.
- Decodificación especulativa: no aplicable (sin cabecera MTP en el GGUF ni drafter publicado).
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Capacidades multilingües: no disponibles; el sufijo "jp" sugiere enfoque en japonés, pero no hay confirmación.

## Casos de uso

- Servicio de chat local en equipos con GPU AMD Strix Halo: el paquete está diseñado específicamente para servir un modelo 4B cuantizado Q4_K_M en este hardware con un runtime optimizado, lo que permite desplegar un asistente conversacional local sin depender de GPUs NVIDIA ni de servicios en la nube.
- Procesamiento de documentos largos en japonés: con 40.960 tokens de contexto, el modelo puede resumir o responder preguntas sobre documentos extensos, y el rendimiento de prefill medido (entre 2.233 y 3.071 tokens/s según la longitud) hace viable procesar documentos de decenas de miles de tokens en pocos segundos.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions`, el modelo puede integrarse en clientes y frameworks que ya hablan el protocolo OpenAI sin cambios de código, útil para pruebas de concepto locales.
- Evaluación de runtimes de inferencia: el paquete incluye benchmarks reproducibles frente a llama.cpp ROCm, por lo que sirve como caso de estudio para comparar motores de inferencia sobre GPUs AMD.
- Asistente de código o texto en entornos con restricciones de privacidad: al ejecutarse localmente con licencia MIT, puede usarse en escenarios donde los datos no deben salir de la máquina, siempre que la calidad del modelo 4B ajustado al japonés sea suficiente para la tarea.
- Investigación sobre ajustes "Heretic": el checkpoint base es un ejemplo de ajuste que reduce rechazos, útil para estudiar el comportamiento de modelos desalineados en tareas de generación libre, con las advertencias de seguridad correspondientes.
- Despliegue en entornos de desarrollo con Lemonade: el paquete se instala con `lemonade pull`, lo que facilita incorporarlo a flujos de trabajo que ya usan Lemonade como gestor de modelos locales.

## Benchmarks y rendimiento

Los benchmarks publicados comparan el runtime Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1413`) con el mismo GGUF, el mismo runner AMD DevLab Dispatch Strix Halo a 85 W y los mismos prompts. Valores medianos de 3 sesiones.

| Métrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 68,0 | +4 % |
| Decode tok/s, contexto 2k | 65,0 | +19 % |
| Decode tok/s, contexto 32k | 48,0 | +15 % |
| Prefill tok/s, documento 1k | 2.881,9 | +74 % |
| Prefill tok/s, documento 2k | 3.037,5 | +73 % |
| Prefill tok/s, documento 8k | 3.071,6 | +76 % |
| Prefill tok/s, documento 16k | 2.676,3 | +66 % |
| Prefill tok/s, documento 32k | 2.233,6 | +62 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las pruebas de correctitud del runtime (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; un modelo de 4B en Q4_K_M ocupa del orden de 2,5-3 GB de pesos, más overhead de contexto y runtime. El contexto máximo de 40.960 tokens incrementa el consumo de memoria KV.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), probada en runners AMD DevLab Dispatch a 85 W.
- Compatibilidad con GPU de consumo: el paquete está orientado a Strix Halo; no se documenta compatibilidad con GPUs NVIDIA ni con otras AMD.
- Opciones de despliegue: Lemonade (`lemonade pull`) o `loom-serve` instalado con `pipx install "hrx-loom[hf]==0.3.0"`, con la salvedad de que la versión publicada 0.3.0 no sirve estos programas y hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Latencia y throughput: decode de 48-68 tokens/s y prefill de 2.233-3.071 tokens/s según contexto, medidos en Strix Halo a 85 W.
- Concurrencia: 1 petición simultánea en el preset publicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Spark-X2.5-4B-Heretic-jp (paquete Loom) | 4B | 40.960 tokens | MIT | GGUF + paquete Loom | Runtime Loom sobre AMD Strix Halo |
| Spark-X2.5-4B-Heretic-jp-gguf (base) | 4B | no disponible | MIT | GGUF | Checkpoint original sin paquete de runtime |
| llama.cpp ROCm (motor, no modelo) | n/a | según configuración (`-c 65536` en el benchmark) | MIT | Amplia | Referencia de rendimiento en el mismo hardware |

No se dispone de datos de benchmarks de calidad que permitan comparar el modelo con alternativas de 4B como Qwen, Llama o Gemma, por lo que la comparativa se limita a aspectos de despliegue y licencia.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con loom-port `85a695125d` y requieren compilar `loom-serve` desde ese commit; la versión publicada hrx-loom 0.3.0 y Lemonade no pueden servirlos todavía.
- Sin evidencia de correctitud: las pruebas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia", por lo que no hay garantía publicada de que la salida coincida con la del modelo de referencia.
- Concurrencia de 1 petición: el preset no soporta múltiples peticiones simultáneas, lo que limita su uso en producción con varios usuarios.
- Tool calling y modo de razonamiento no determinados: no hay confirmación de que el modelo soporte function calling ni etiquetas think.
- Idiomas no documentados: aunque el sufijo "jp" sugiere enfoque en japonés, no se especifica qué idiomas domina ni su calidad en castellano.
- Riesgo de alucinación: no hay datos de evaluación; los modelos de 4B ajustados con técnicas "Heretic" pueden presentar mayor propensión a generar contenido no filtrado o inexacto.
- Sesgos conocidos: no disponibles; el ajuste "Heretic" implica reducción de rechazos, lo que puede aumentar la probabilidad de respuestas inapropiadas en producción.
- Licencia MIT: permite uso comercial sin restricciones, pero conviene verificar la licencia del modelo base original.
- Dependencia de hardware concreto: el paquete está optimizado para AMD Strix Halo; no se documenta funcionamiento en otras GPUs.
- Medidas de rendimiento con espera activa: los benchmarks usan `completion_spin_ns=4294967295`, que consume CPU mientras la GPU trabaja; sin esa opción el rendimiento puede diferir.

## Enlaces

- Paquete Loom en Hugging Face: https://huggingface.co/loom-draft/soyaakinohara-Spark-X2.5-4B-Heretic-jp-loom
- Modelo base GGUF: https://huggingface.co/soyaakinohara/Spark-X2.5-4B-Heretic-jp-gguf
- Repositorio hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmarks (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50644893856
- `info.json` con datos brutos de rendimiento: incluido en el repositorio del paquete en Hugging Face
