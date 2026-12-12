# alpha69420/halo-kernel-audit-qwen3-4b

## Resumen

halo-kernel-audit-qwen3-4b es un ajuste fino de Qwen3-4B-Instruct-2507 orientado a la generacion de kernels Triton fusionados. Lo publica el usuario alpha69420 en el contexto de la competicion White Circle Halo (pista `ft-hf`), con MagellaX como lider de equipo, y se entrena mediante la herramienta Halo. El modelo parte de la base instruct de 4.022 millones de parametros de Qwen y aplica LoRA en dos etapas supervisadas seguidas de un ciclo de GRPO de 60 actualizaciones, con fusion posterior de los adaptadores en cinco shards de safetensors en bfloat16.

El problema que aborda es concreto: escribir implementaciones Triton de operadores (SiLU, multiplicaciones y familias similares) que sean correctas y mas rapidas que la version compilada de PyTorch. En el panel de contraste de 16 formulas editadas, el modelo fusionado produce 22 de 48 kernels que pasan las tres comprobaciones de correccion y superan 1,05x la velocidad de `torch.compile` en una H200, frente a 0/48 del Qwen3-4B original y 19/48 del warm start supervisado.

Es relevante ahora porque demuestra que un modelo de 4B, con RL sobre recompensas verificadas por interprete y auditorias reales en GPU, puede adquirir una habilidad de ingenieria de kernels que el modelo base no tiene en absoluto. El coste es un deterioro medible en capacidades generales: la precision estricta en GSM8K cae de 1.071 a 952 respuestas correctas sobre 1.223 preguntas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con LoRA fusionado |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, 8.044.981.832 bytes) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura densa de Qwen3-4B-Instruct-2507 y no modifica la topologia: el entrenamiento se realiza con adaptadores LoRA que despues se fusionan en los pesos base en bfloat16. El pipeline tiene tres fases. Primero, una etapa supervisada de 558 pasos sobre 186 filas de curriculo. Segundo, una etapa sobre el checkpoint del paso 20 de un conjunto frontier de 120 filas. Tercero, 60 actualizaciones de GRPO de un solo turno con cuatro muestras por grupo, sobre 31 prompts seleccionados (30 de ellos aparecen dos veces en la traza). Las recompensas se estiman con un interprete en CPU y se validan con auditorias aleatorias de grupo completo en H200, comprobando correccion y velocidad frente a `torch.compile`.

La innovacion tecnica esta en el bucle de recompensa: el modelo no aprende de kernels escritos por humanos, sino de la verificacion automatica de que el kernel generado compila, respeta el contrato del wrapper y supera el umbral de velocidad. El dataset sintetico `alpha69420/halo-kernel-audit-data` cubre las cuatro familias de operadores presentes en entrenamiento. El protocolo de evaluacion separa formulas editadas (que cambian el orden de operaciones manteniendo entradas, formas y semillas) de controles, y exige correccion en ambos lados para la prueba primaria.

## Capacidades

- Generacion de kernels Triton fusionados para operadores de PyTorch, con contrato de wrapper correcto en la mayoria de los casos del panel evaluado.
- Razonamiento sobre orden de operaciones: distingue variantes de una misma formula (por ejemplo, SiLU antes o despues de la multiplicacion).
- Generacion de codigo Python/Triton con estructura de benchmark integrada.
- Ajuste a restricciones de velocidad: los kernels generados se comparan contra `torch.compile` con umbral de 1,05x.
- Capacidades generales heredadas de Qwen3-4B-Instruct-2507 (texto, conversacion, matematicas basicas), aunque degradadas respecto al base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de kernels Triton en produccion: el modelo escribe implementaciones de operadores fusionados que se validan automaticamente contra `torch.compile` antes de integrarse en una libreria interna, reduciendo el tiempo de iteracion de ingenieria de rendimiento.
- Autotuning asistido de operadores: dado un par de formulas con el mismo contrato de entrada, el modelo propone variantes y el pipeline de CI selecciona la mas rapida que pase las comprobaciones de correccion.
- Auditoria de kernels existentes: el modelo puede reescribir un kernel dado y comparar su salida con la referencia, util para detectar errores de orden de operaciones en codigo heredado.
- Educacion y formacion en GPU programming: sirve como generador de ejemplos de kernels Triton correctos y medibles, con la salvedad de que requiere ejecucion aislada.
- Investigacion en RL con recompensas verificadas: el checkpoint y el protocolo documentado permiten reproducir el bucle de GRPO sobre tareas de codigo con verificacion automatica.
- Prototipado rapido de fusiones de operadores: para equipos que exploran fusiones SiLU-multiplicacion u operadores similares, el modelo genera candidatos en segundos que luego se auditan en H200.

## Benchmarks y rendimiento

| Checkpoint | Formulas editadas correctas y rapidas | Ambos lados correctos | Ambos correctos y rapidos |
|---|---:|---:|---:|
| Qwen3-4B original | 0/48 | 0/48 | 0/48 |
| Tras ambas etapas supervisadas | 19/48 | 16/48 | 16/48 |
| Modelo fusionado auditado | 22/48 | 20/48 | 20/48 |

Otros datos publicados en la model card:

| Metrica | Resultado |
|---|---|
| Panel de desplazamiento de parametros (modelo fusionado) | 37/48 |
| GSM8K estricto, base Qwen3-4B | 1.071/1.223 correctas |
| GSM8K estricto, warm SFT | 956/1.223 correctas |
| GSM8K estricto, modelo fusionado | 952/1.223 correctas |
| Respuestas originales de Qwen que fallan el contrato de wrapper | 91 de 96 |
| Adaptadores sin fusionar, proxy-only (3 semillas) | 67/144 pares |
| Adaptadores sin fusionar, verificacion completa | 61/144 pares |
| Adaptadores sin fusionar, auditorias selectivas | 58/144 pares |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 16 GB.
- GPU de referencia para evaluacion: NVIDIA H200, una sola unidad, imagen Halo 1.3.0.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (RTX 4080, RTX 4090, RTX 5090) usando cuantizacion de 8 o 4 bits, aunque la model card no publica recetas de cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp y Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles. La evaluacion usa temperatura 0,8, top-p 0,95 y tres semillas de muestreo por par.
- Nota de seguridad: los kernels generados requieren ejecucion aislada y verificacion independiente antes de su uso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea de kernels | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-kernel-audit-qwen3-4b | 4,02B | no disponible | 22/48 editadas correctas y rapidas | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible | 0/48 editadas correctas y rapidas | Apache 2.0 | Hugging Face |
| Warm SFT (etapa intermedia del mismo pipeline) | 4,02B | no disponible | 19/48 editadas correctas y rapidas | Apache 2.0 | no publicado como checkpoint independiente |

No se dispone de datos de benchmarks de otros modelos de generacion de kernels en la informacion proporcionada para una comparativa mas amplia.

## Limitaciones y advertencias

- Deterioro de capacidades generales: la precision estricta en GSM8K cae un 11,1% respecto al base (de 1.071 a 952 sobre 1.223), con 142 de las 159 respuestas perdidas recuperables permitiendo un delimitador de cierre extra.
- Cobertura limitada: el modelo solo resuelve ambos lados de un par en las tres muestras para un unico par del panel; el exito es parcial y dependiente del muestreo.
- Transferencia debil: los adaptadores sin fusionar muestran poca transferencia a ocho programas compuestos nuevos.
- Riesgo de codigo incorrecto: 91 de 96 respuestas del Qwen original fallaban el contrato de wrapper; el modelo mejora pero sigue generando kernels que no compilan o no respetan la interfaz.
- Riesgo de alucinacion en APIs de Triton y PyTorch: no hay garantia de que las funciones y firmas citadas existan en la version instalada.
- Ejecucion insegura: los kernels generados deben ejecutarse en sandbox aislado; la model card lo exige explicitamente.
- Idiomas y contexto: no disponibles, lo que impide garantizar comportamiento multilingue o ventanas largas.
- Sesgos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset sintetico deben verificarse por separado.
- Fecha de publicacion en el repositorio (2026-12-12) y ausencia de descargas y likes: modelo muy reciente y sin validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alpha69420/halo-kernel-audit-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554
- Dataset de entrenamiento: https://huggingface.co/datasets/alpha69420/halo-kernel-audit-data
- Writeup de la competicion: https://huggingface.co/spaces/alpha69420/halo-kernel-audit-writeup
- Repositorio Halo: https://github.com/whitecircle/halo
- Checkout de la competicion (pista ft-hf): https://github.com/MagellaX/halo/tree/submission/ft-hf
- Protocolo del test de contraste: https://github.com/MagellaX/halo/blob/submission/ft-hf/competition/triton_frontier/CONTRAST_TEST.md
- Informe de transferencia: https://github.com/MagellaX/halo/blob/submission/ft-hf/competition/triton_frontier/TRANSFER_RESULTS.md
- Registros del paquete: https://github.com/MagellaX/halo/tree/submission/ft-hf/competition/triton_frontier/results/frontier-rl-modal-compiled2-audit-s731-60-merged
- Entorno de kernels de Josephrp (Tonic): https://github.com/Josephrp/halo-1/blob/7284eb57692bca85f24f619e1e5c60bd7832be08/halo/environments/tasks/coding/kernels.py
- Perfil del lider de equipo: https://github.com/MagellaX
