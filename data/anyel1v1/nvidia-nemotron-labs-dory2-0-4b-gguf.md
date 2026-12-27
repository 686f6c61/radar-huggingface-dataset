# ANYEL1V1/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF es la version cuantizada en GGUF (formato BF16) del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, un modelo de lenguaje de 4.116.202.816 parametros (~4B) desarrollado por NVIDIA y subido a Hugging Face por el usuario ANYEL1V1. Se trata de un modelo hibrido de arquitectura gated delta product (GDP) con atencion, disenado para usar recurrencia latente elastica: un bloque compartido de 24 capas se ejecuta entre 1 y 4 veces (bucle k), de modo que el coste computacional por token puede ajustarse en tiempo de inferencia sin cambiar de checkpoint.

Su relevancia radica en que combina un tamano de 4B con ventana de contexto de hasta 256K tokens y la posibilidad de escalar la precision del razonamiento mediante bucles adicionales, compitiendo con modelos bastante mas grandes en tareas de razonamiento matematico y agentes. Incluye innovaciones como el cacheo KV solo en la ultima iteracion, decodificacion auto-especulativa (el propio checkpoint genera borradores con un bucle y los verifica con mas bucles) y un modo de razonamiento en espacio latente que reduce el numero de tokens generados. Licencia OpenMDW 1.1, apto para uso comercial y no comercial segun la model card. El repo ocupa 8,2 GB y tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped hybrid gated delta product (GDP) + attention: bloque de entrada de 14 capas, bloque recurrente compartido de 24 capas ejecutado k veces (k=1..4) y bloque de salida de 14 capas |
| Parametros totales | 4.116.202.816 (~4B) |
| Parametros activos | No aplica (no es MoE; el bloque compartido se reutiliza, no se selecciona por experto) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | Este repo contiene GGUF en BF16; la model card indica disponibilidad del modelo tambien en NVFP4 y BF16 (no GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW-1.1 (licencia "other" con nombre openmdw-1.1) |
| Formato de pesos | GGUF (BF16); el formato original del modelo base es BF16 y existe variante NVFP4 |

## Arquitectura y entrenamiento

Dory2.0-4B emplea una arquitectura hibrida que combina capas de gated delta product (una forma de recurrencia lineal con estado) con atencion estandar. La red se organiza en tres bloques: 14 capas de entrada, 24 capas compartidas que se ejecutan k veces (de 1 a 4) y 14 capas de salida, seguidas de la cabeza LM. En cada bucle, la salida del bloque de entrada se suma de nuevo a la representacion (conexion residual h^in) y se inyecta una condicion de bucle c_i que codifica la posicion de la iteracion y el presupuesto total de bucles. Este diseno, denominado Elastic Latent Recurrence, permite aumentar el computo por token aplicando el bloque compartido mas veces sin incrementar el numero de parametros.

Segun los metadatos y la model card, el entrenamiento se apoya en datasets de NVIDIA: nvidia/nemotron-pre-training-datasets y nvidia/nemotron-post-training-v3. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas concretas de RLHF o DPO. Se desconoce la fecha de corte de los datos (aparece como TODO en la model card). Las innovaciones destacadas son la recurrencia elastica, la decodificacion auto-especulativa, el cacheo KV de solo ultima iteracion y el razonamiento en espacio latente que reduce los tokens generados. La fecha de release indicada en la model card es el 22 de diciembre de 2026 y el paper asociado es arXiv:2610.12582.

## Capacidades

- Generacion de texto en ingles con razonamiento general-purpose en un tamano de 4B.
- Razonamiento matematico y de competicion (AIME25, AIME26, IMO-AnswerBench) que mejora sustancialmente al aumentar el numero de bucles.
- Resolucion de tareas de ingenieria de software (SWE-bench Verified), con incremento de precision al escalar k de 1 a 4.
- Tareas de agentes y banking (evaluado en tau^3-Banking), adecuado para flujos multi-paso.
- Razonamiento de contexto largo (hasta 256K tokens, evaluado en AA-LCR).
- Modo de razonamiento en espacio latente: el bucle adicional consume computo interno en lugar de generar mas tokens de salida.
- Decodificacion auto-especulativa con el propio checkpoint (borrador a 1 bucle, verificacion a k mayor).
- Cacheo KV de ultima iteracion para mantener el consumo de memoria de atencion equivalente a un solo bucle.
- No se documentan capacidades de vision, audio ni tool calling/function calling en la informacion disponible.

## Casos de uso

- Razonamiento matematico intensivo con presupuesto variable: para problemas de dificultad alta se usan 4 bucles (AIME25 pasa de 74,8 a 94,6), mientras que consultas simples se sirven con 1 bucle para ahorrar computo, todo con un mismo checkpoint.
- Agentes de tareas de banca y finanzas: la evaluacion en tau^3-Banking y su capacidad de razonamiento multi-paso permiten integrarlo en flujos de atencion o gestion de transacciones simuladas o reales con moderacion.
- Asistente de revision de codigo y resolucion de incidentes: SWE-bench Verified sube de 47,1 (1 bucle) a 65,5 (4 bucles), util en pipelines de CI/CD donde se puede decidir el numero de bucles segun la complejidad del PR.
- Analisis de documentos extensos: con contexto de hasta 256K tokens y buen rendimiento en AA-LCR, es apto para resumen y preguntas sobre contratos, informes o bases de codigo largas.
- Servicio de chat multi-turno a bajo coste: al mantener el cache KV en la huella de un solo bucle con last-loop KV caching y reducir tokens de salida, reduce el coste por tarea resuelta en despliegues con trafico alto.
- Despliegue en entorno edge/consumer con llama.cpp: al distribuirse en GGUF, puede ejecutarse en portatiles o estaciones con GPUs consumer para prototipado y pruebas locales sin infraestructura de servidor.
- Uso como generador de borradores en inferencia especulativa: su capacidad de auto-especulacion (1 bucle borrador, k bucles verificador) puede aprovecharse para acelerar la decodificacion en entornos con latencia crítica.

## Benchmarks y rendimiento

Los unicos datos numericos explicitos en la informacion disponible son los siguientes (Dory2.0-4B):

| Benchmark | K=1 bucle | K=4 bucles | Nota |
|---|---|---|---|
| AIME25 | 74,8 | 94,6 | la model card indica que a 4 bucles obtiene la mejor puntuacion entre los modelos comparados |
| SWE-bench Verified | 47,1 | 65,5 | mejora con el numero de bucles |
| tau^3-Banking | no disponible | no disponible | la model card afirma mejor puntuacion entre los comparados a 4 bucles |
| AIME26 | no disponible | no disponible | mejor puntuacion entre los comparados a 4 bucles |
| IMO-AnswerBench | no disponible | no disponible | mejor puntuacion entre los comparados a 4 bucles |
| AA-LCR | no disponible | no disponible | mejor puntuacion entre los comparados a 4 bucles |

La tabla completa de benchmarks del modelo card (comparando Dory2.0-4B en K=1..4 con Qwen3.5 4B, Qwen3.5 9B, Gemma4 12B, Gemma4 26B-A4B y Qwen3.6 35B-A3B) aparece en la fuente como imagen y tabla HTML truncada, por lo que los valores completos no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos BF16 de ~4,12B parametros, los pesos ocupan aproximadamente 8,2 GB (coincide con el tamano del repo), a los que hay que sumar el cache KV y overhead; el cacheo KV de ultima iteracion mantiene el consumo de atencion en la huella de un solo bucle independientemente del numero de bucles.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, GPUs con >=12-16 GB como RTX 4090, A100, H100 o L40S permiten ejecutar la version BF16 con holgura para contexto moderado.
- Cabe en GPU consumer: si, en tarjetas con al menos ~10-12 GB de VRAM para BF16; en tarjetas mas pequenas habria que recurrir a cuantizaciones adicionales no incluidas en este repo.
- Opciones de despliegue: llama.cpp (libreria declarada en el repo), compatible con endpoints; el modelo base dispone de variantes NVFP4 y BF16 para otras rutas de despliegue (no se detalla llamativo vLLM/TGI/Ollama).
- Latencia y throughput estimados: no disponibles. La model card menciona que mas bucles reducen el numero de tokens generados y que con 2 bucles se reduce el coste por tarea resuelta en la mayoria de benchmarks, pero no da cifras de latencia o tokens/s.

## Comparativa con modelos similares

Segun la model card, los modelos de referencia comparados son Qwen3.5 4B, Qwen3.5 9B, Gemma4 12B, Gemma4 26B-A4B y Qwen3.6 35B-A3B. La informacion disponible no incluye la tabla completa de resultados ni los detalles de contexto, licencia o parametros de cada comparado, por lo que la comparativa cuantitativa no esta disponible.

| Aspecto | Dory2.0-4B | Qwen3.5 4B | Gemma4 12B | Qwen3.6 35B-A3B |
|---|---|---|---|---|
| Parametros | 4,12B | no disponible | no disponible | no disponible (A3B segun nombre) |
| Contexto | 256K | no disponible | no disponible | no disponible |
| Benchmarks | AIME25 94,6; SWE-bench Verified 65,5 (K=4) | no disponible | no disponible | no disponible |
| Licencia | OpenMDW-1.1 | no disponible | no disponible | no disponible |
| Disponibilidad | GGUF/BF16/NVFP4 | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles (en); no se documenta soporte multilingue.
- La model card contiene campos sin completar (fecha de corte de datos "TODO"), lo que impide conocer la frescura del entrenamiento.
- Riesgo de alucinacion inherente a modelos de lenguaje; no hay datos especificos de mitigaciones en la informacion disponible.
- El repo tiene 0 descargas y 0 likes y fue publicado el 27 de diciembre de 2026 por un usuario externo (ANYEL1V1); conviene verificar que los pesos coinciden con el modelo oficial NVIDIA antes de usarlo en produccion.
- La arquitectura de bucles implica que el coste por token crece con k; aunque hay ahorro por menos tokens generados, el throughput puede degradarse a k=4.
- Licencia OpenMDW-1.1: revisar los terminos completos antes de uso comercial; la model card afirma que es apto para uso comercial y no comercial.
- Idiomas adicionales, capacidades de vision, tool calling y agentes no estan documentadas, por lo que no deben asumirse en produccion.
- El resultado de busqueda web proporcionado (Uniswap/Unichain) no guarda relacion con el modelo y no aporta informacion tecnica relevante.

## Enlaces

- Hugging Face (repo GGUF): https://huggingface.co/ANYEL1V1/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Blog de NVIDIA: https://research.nvidia.com/labs/nemotron/dory2.0/
- Paper: https://arxiv.org/abs/2610.12582
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Pagina de desarrollador Nemotron: https://developer.nvidia.com/nemotron
- Discord NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Dataset post-entrenamiento: https://huggingface.co/datasets/nvidia/nemotron-post-training-v3
- Dataset pre-entrenamiento: https://huggingface.co/datasets/nvidia/nemotron-pre-training-datasets
