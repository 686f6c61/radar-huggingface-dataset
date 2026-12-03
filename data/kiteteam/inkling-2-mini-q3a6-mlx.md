# kiteteam/Inkling-2-Mini-q3a6-MLX

## Resumen

Inkling 2 Mini q3a6 MLX es una cuantizacion mixta de precision del modelo Inkling 2 Mini de Thinking Machines, un transformer de mezcla de expertos (MoE) con nucleo recurrente ("looped") de 26.400 millones de parametros totales y 3.400 millones activos. Lo publica el usuario kiteteam como build optimizado para Macs con Apple Silicon de 24 GB o mas, partiendo de la conversion densa en BF16 de pipenetwork. El modelo original resuelve tareas multimodales imagen-texto, conversacion y uso de herramientas, con una arquitectura poco habitual: las 12 capas centrales (6-17) se ejecutan tres veces por token mientras las 12 externas (0-5 y 18-23) se ejecutan una sola vez.

La relevancia de esta ficha concreta esta en el trabajo de cuantizacion: reduce los pesos de 19,59 GB a 13,62 GB (un 30,5% menos) manteniendo un 94,1% de acuerdo top-1 con la base BF16 y una divergencia KLD de 0,02688 sobre 511 filas de validacion. Lo consigue asignando precision de forma asimetrica: NVFP4 nativo en el nucleo recurrente, 4 bits en las capas de salida, 6 bits en atencion y proyecciones de convolucion corta, 8 bits en embeddings y torre de vision, y solo 2 bits en las ocho capas externas de un solo paso. El resultado cabe en el presupuesto de GPU de 18,08 GB de un Mac de 24 GB con contexto de hasta 96K tokens.

El modelo esta pensado para inferencia local en Apple Silicon mediante MLX, con licencia Apache 2.0 y soporte exclusivo de ingles segun la model card. No es un modelo nuevo: es un artefacto de despliegue que traslada un modelo de 26,4B a hardware de consumo, y por eso su interes esta tanto en el rendimiento medido (52,7 tok/s en decodificacion a 4K en un M4 Pro) como en las tecnicas de cuantizacion empleadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con nucleo recurrente (looped): 12 capas centrales con 3 visitas por token, 12 capas externas con 1 visita; incluye torre de vision |
| Parametros totales | 9.907.372.498 (dato de safetensors del repo cuantizado); la model card declara 26,4B en el modelo original |
| Parametros activos | 3,4B (segun la model card del modelo base) |
| Longitud de contexto | Hasta 96K tokens (16,00 GB de pico en M4 Pro con KV en 4 bits) |
| Tipos de cuantizacion | Mixta: NVFP4 (nucleo recurrente), affine 2-bit g64, affine 4-bit g64, affine 6-bit g64, affine 8-bit g64; KV cache en 4 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base es un MoE con enrutamiento por experto y una estructura de bucle: las capas 6 a 17 (el nucleo) se evaluan tres veces por token y concentran aproximadamente el 75% del computo de expertos, mientras las capas 0-5 y 18-23 se ejecutan una sola vez. Incluye proyecciones de atencion (q/k/v/r/o/gate/sink), convoluciones cortas (`_sconv.weight_proj`), puertas de mensaje de bucle y una torre de vision con 140 proyecciones lineales 2D. La model card del artefacto cuantizado no detalla el volumen de tokens de entrenamiento ni la composicion del dataset del modelo original, por lo que esos datos no estan disponibles en la informacion proporcionada.

La innovacion de esta build es la receta de cuantizacion. El nucleo recurrente se mantiene en NVFP4 nativo para conservar los kernels de decodificacion fusionados y evitar la penalizacion de ~40% que supone el desempaquetado de 3 bits no alineado en MLX. Las ocho capas externas de un solo paso (0-5, 18-19) se comprimen a 2 bits con grupo 64 mediante Hessian-GPTQ multidominio de 48 visitas (`damp=0.025`, `als_iters=8`), calibrado sobre secuencias de chat, codigo, tool calling y prosa. Las capas de salida 20-23 usan 4 bits con el mismo GPTQ, la atencion y las convoluciones cortas quedan en 6 bits, y embeddings y torre de vision en 8 bits. El router y las puertas de mensaje de bucle permanecen en float32 sin cuantizar. La decodificacion especulativa con DFlash 2 en 4 bits permite alcanzar 111,1 tok/s a 4K.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Procesamiento de imagen y texto de entrada (pipeline image-text-to-text) mediante torre de vision cuantizada a 8 bits, con 100/100 en la comprobacion de entrada de imagen de Kite.
- Razonamiento multi-paso y uso de herramientas: la evaluacion `tool-heavy` de Kite alcanza 87,9% de aprobados.
- Ejecucion de agentes con cadenas de herramientas (ficheros, calendario, mensajes, historial, persistencia, correo, seguridad).
- Generacion de codigo y escritura, con resultados medidos en el slice `writing` de Kite (60,0% pass).
- Capacidades multimodales de documento y captura de pantalla, segun el conjunto de evaluacion de agentes.
- Presupuestos de razonamiento configurables (`low: 1024`, `minimal: 512` tokens) en el arnes de evaluacion.
- No se documentan capacidades de audio ni modo thinking explicito mas alla de los presupuestos de razonamiento.

## Casos de uso

- Asistente local en Mac de 24 GB: el modelo cabe en el presupuesto de GPU de 18,08 GB con contexto de 96K, lo que permite mantener conversaciones largas con historial completo sin salir del equipo.
- Agente de automatizacion de escritorio: con soporte de tool calling y un 87,9% de aprobados en el slice `tool-heavy`, puede encadenar acciones sobre ficheros, calendario y mensajes en flujos multi-paso.
- Automatizacion de navegador: la puerta `browser-steps` de Kite mide 75,2% de aciertos con solo 3 elecciones irreversibles sobre 407 pasos, adecuado para tareas de navegacion guiada con supervision.
- Procesamiento de documentos con imagen: la torre de vision a 8 bits permite extraer y razonar sobre capturas y documentos escaneados en local, sin enviar datos a la nube.
- Generacion de codigo en pipelines locales: integrable via mlx-lm en scripts de CI o herramientas de desarrollo, con 52,7 tok/s de decodificacion a 4K en un M4 Pro.
- Prototipado de agentes con contexto largo: 96K tokens con recall 6/6 en la prueba de contexto largo permiten resumir repositorios o expedientes completos en una sola pasada.
- Despliegue en flotas de Macs de 32 GB y 48 GB: la model card indica que es la build que Kite ejecuta en esos equipos, con margen adicional para KV cache y decodificacion especulativa.

## Benchmarks y rendimiento

| Metrica | Base MLX (BF16 denso) | q3a6 |
|---|---:|---:|
| Pesos en disco | 19,59 GB | 13,62 GB (−5,97 GB) |
| KLD sobre 511 filas retenidas | 0 | 0,02688 (mediana 0,01334) |
| Acuerdo top-1 con la base | 100% | 94,1% |
| Decodificacion 4K (M4 Pro 20 nucleos) | 36,9 tok/s (548 tok/s prefill) | 52,7 tok/s sin especulacion (1,43x) / 111,1 tok/s con DFlash 2 4-bit (3,01x) |
| Memoria y recall en contexto largo (KV 4-bit) | 24,05 GB pico / 22,44 GB estable a 96K (6/6, 28,9 tok/s) | 15,57 GB a 64K / 16,00 GB a 96K (16,86 GB pico a 95K con DFlash 2; 6/6, 42,1 tok/s a 64K) |
| Kite agente amplio (181 casos, 295 ejecuciones) | 69,0% pass / 83,2 score | 75,1% pass / 85,9 score (0 errores, 0 dano) |
| Kite `tool-heavy` (90 casos, 132 ejecuciones) | 77,2% pass / 89,1 score | 87,9% pass / 90,9 score |
| Kite `writing` (8 casos, 32 ejecuciones) | 55,0% pass / 76,4 score | 60,0% pass / 83,1 score |
| Puerta `browser-steps` (407 pasos) | 75,7% aciertos (5 irreversibles) | 75,2% aciertos (3 irreversibles) |

Las evaluaciones se ejecutaron con el arnes de Kite (`script: true`, presupuestos de razonamiento low 1024 / minimal 512, KV en 4 bits) sobre Apple M4 Pro de 20 nucleos GPU, con jueces modelo a temperatura 1. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/GPU unificada: 13,62 GB de pesos; pico de 15,57 GB a 64K y 16,00 GB a 96K con KV en 4 bits, dentro del presupuesto de 18,08 GB de un Mac de 24 GB.
- Con decodificacion especulativa DFlash 2 en 4 bits, el pico sube a 16,86 GB a 95K, aun dentro de 24 GB.
- GPU recomendadas: Apple Silicon M-series con 24 GB o mas (M4 Pro 20 nucleos validado); la model card menciona despliegues en Macs de 24, 32 y 48 GB o mas.
- Para Macs de 16 GB existe la variante q2a6 del mismo autor.
- No esta pensado para GPU NVIDIA ni CUDA: el formato es MLX y requiere mlx-lm con el PR ml-explore/mlx-lm#2086.
- Opciones de despliegue: mlx-lm; no se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Rendimiento medido: 52,7 tok/s de decodificacion a 4K y 548 tok/s de prefill en la base; 42,1 tok/s a 64K en la variante cuantizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling 2 Mini q3a6 MLX (este) | 26,4B totales / 3,4B activos (9,9B en safetensors cuantizados) | 96K | Apache 2.0 | Hugging Face, MLX | 13,62 GB, 94,1% acuerdo top-1 con BF16 |
| Inkling 2 Mini q2a6 MLX (kiteteam) | Mismo modelo base | No disponible | Apache 2.0 | Hugging Face, MLX | Variante para Macs de 16 GB |
| Inkling 2 Mini MLX BF16 (pipenetwork) | 26,4B totales / 3,4B activos | 96K | Apache 2.0 | Hugging Face, MLX | 19,59 GB, referencia de calidad |
| Inkling 2 Mini original (Thinking Machines) | 26,4B totales / 3,4B activos | No disponible | Apache 2.0 | Hugging Face | Modelo base sin cuantizar |

No se dispone de datos de benchmarks de modelos de otros fabricantes en la informacion proporcionada para una comparacion cruzada fiable.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano no esta evaluado.
- La cuantizacion introduce perdida: 94,1% de acuerdo top-1 con la base BF16 y KLD de 0,02688, con mediana de 0,01334; no es equivalente al modelo original.
- El slice `writing` de Kite solo alcanza 60,0% de aprobados, el punto mas debil de la evaluacion.
- La puerta `browser-steps` registra 3 elecciones irreversibles, lo que exige supervision en automatizacion de navegador.
- Riesgo de alucinacion inherente a modelos generativos; no se documentan mitigaciones especificas en la model card.
- Dependencia de una version concreta de mlx-lm (PR #2086); sin ella el modelo no carga.
- Exclusivo de Apple Silicon: no hay soporte CUDA ni de otras plataformas en este artefacto.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion.
- El dato de parametros totales de safetensors (9,9B) difiere del declarado en la model card (26,4B); conviene verificar el conteo real antes de dimensionar infraestructura.

## Enlaces

- Hugging Face: https://huggingface.co/kiteteam/Inkling-2-Mini-q3a6-MLX
- Modelo base MLX BF16: https://huggingface.co/pipenetwork/Inkling-2-Mini-MLX-bf16
- Variante para 16 GB: https://huggingface.co/kiteteam/Inkling-2-Mini-q2a6-MLX
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- PR de mlx-lm requerido: https://github.com/ml-explore/mlx-lm/pull/2086
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
