# dendriteholdings/Ingot-VIII-27B-MLX-2bit

## Resumen

Ingot-VIII-27B-MLX-2bit es una cuantizacion ternaria de 2 bits del modelo Prism ML Ternary Bonsai 2 27B, empaquetada en formato MLX para Apple Silicon. Lo publica el usuario dendriteholdings como espejo de una submission ganadora en Ingot, un subnet de Bittensor en el que los mineros compiten por producir la cuantizacion que mas se aproxima al modelo profesor original, y el validador corona la copia con menor divergencia respecto a dicho profesor. El modelo mantiene los codigos ternarios del Bonsai 2 original y reajusta las escalas por bloque y los pesos de normalizacion para acercarse a Qwen3.8-27B.

El modelo cuenta con 27.359.638.768 parametros almacenados en un unico `model.safetensors` de 8,60 GB, lo que equivale a 2,25 bits por peso: codigos de 2 bits mas una escala fp16 y un sesgo por cada bloque de 128 pesos. La torre de vision, la configuracion, el tokenizer y los vectores de signo de Hadamard provienen del modelo base de Prism ML y no se modifican en la competicion. El resultado es un artefacto orientado a inferencia local en Mac con GPU Apple Silicon, con velocidades de decodificacion en torno a 55-60 tokens por segundo en un Mac Studio M3 Ultra.

La relevancia de esta ficha es doble: por un lado documenta un caso real de cuantizacion competitiva verificable mediante metricas de divergencia (KL y distancia de estados ocultos); por otro, ilustra el ecosistema emergente de formatos ternarios de 2 bits para modelos de 27B que caben en memoria unificada de equipos de consumo. La licencia no esta declarada en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B via Ternary Bonsai 2; incluye torre de vision) |
| Parametros totales | 27.359.638.768 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria 2-bit con escala fp16 y sesgo por bloque de 128 pesos (2,25 bits/peso efectivos) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX affine 2-bit, layout `prism_hadamard_qwen35`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento, no un entrenamiento desde cero. Parte de Prism ML Ternary Bonsai 2 27B, que a su vez deriva de Qwen3.8-27B, y aplica codigos ternarios por bloque de 128 pesos con escala fp16 y sesgo negativo de la escala (bias = -d). El minero reajusto las escalas por bloque y los pesos de normalizacion para reducir la divergencia respecto al profesor BF16, manteniendo intactos los codigos ternarios y todos los componentes estructurales (torre de vision, configuracion, tokenizer, vectores de signo de Hadamard).

La innovacion tecnica central es el layout `prism_hadamard_qwen35`, que aplica una transformacion de Hadamard a los pesos antes de la cuantizacion ternaria para reducir el error de redondeo. Este layout no lo carga mlx-lm de serie; requiere MTPLX, que incluye kernels ternarios propios. La model card no documenta el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion corresponde al modelo original de Prism ML y no se reproduce aqui. El proceso de la competicion Ingot se limita a la cuantizacion y el reajuste de escalas, sin modificar los codigos ternarios.

## Capacidades

- Generacion de texto conversacional en modo autoregresivo (pipeline `text-generation`).
- Razonamiento y codigo: la model card menciona evaluaciones sobre prompts de codigo y un drafter especulativo DFlash 2 orientado a respuestas de codigo.
- Vision: la torre de vision se hereda del modelo base de Prism ML y se conserva intacta.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Modo thinking: no disponible en la informacion.
- Decodificacion especulativa opcional mediante el drafter `dendriteholdings/Ingot-27B-DFlash2-MLX`.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el modelo ocupa 8,60 GB, por lo que cabe en equipos Apple Silicon de gama alta y permite servir un modelo de 27B en local sin GPU dedicada, usando MTPLX como servidor compatible con la API de OpenAI.
- Prototipado de asistentes conversacionales en estacion de trabajo: gracias a los 55-60 tok/s de decodificacion en un M3 Ultra, es viable iterar sobre prompts y respuestas en tiempo real sin depender de la nube.
- Evaluacion de tecnicas de cuantizacion: las metricas KL y distancia de estados ocultos publicadas (0,10415 y 0,3269 respectivamente) permiten usar este modelo como referencia para comparar otras cuantizaciones ternarias sobre el mismo profesor.
- Generacion de codigo asistida con decodificacion especulativa: combinado con el drafter DFlash 2, alcanza unos 90 tok/s en respuestas de codigo, adecuado para autocompletado en editores o generacion de parches en local.
- Investigacion sobre subnets de Bittensor: sirve como artefacto reproducible para estudiar como se evalua y corona una submission en Ingot, incluyendo el hotkey del minero y el identificador de submission.
- Despliegue de bajo consumo en entornos con restricciones de memoria: los 2,25 bits por peso reducen drasticamente la huella frente a un BF16 equivalente, lo que facilita ejecutar un 27B en portatiles Apple Silicon con 32-64 GB de memoria unificada.
- Base para fine-tuning ligero o experimentos de destilacion: al estar en safetensors y mantener la estructura del modelo original, se puede cargar con herramientas MLX para experimentos que no requieran precisión completa.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K). En su lugar reporta metricas de fidelidad respecto al profesor BF16 y velocidades de decodificacion.

| Metrica | Este modelo | El "king" al que supero |
|---|---|---|
| KL(profesor ‖ modelo) por token de respuesta | 0,10415 | 0,10593 |
| Distancia de estados ocultos (media cada 8 capas) | 0,3269 | 0,3305 |

| Motor | Modo | Decodificacion (tok/s) |
|---|---|---|
| MTPLX 2.12 (mlx 0.32), servidor | plain | 55,3 |
| mlx-lm 0.31 con kernels ternarios de MTPLX, in-process | plain | 59,9 |
| Drafter DFlash 2 (greedy, single-stream) | especulativo | ~73 (hasta ~90 en codigo) |
| Gemelo GGUF en fork de llama.cpp (Mac Studio M3 Ultra) | plain | 56,4 |
| Gemelo GGUF en RTX PRO 6000 | plain | 137 |

Mediciones sobre Mac Studio M3 Ultra (GPU de 80 nucleos, 512 GB). Los numeros de servidor corresponden a 256 tokens generados sobre un prompt de codigo via HTTP; los in-process, a 128 tokens sin servidor.

## Requisitos de hardware

- VRAM / memoria: 8,60 GB de pesos en safetensors; se recomienda al menos 16 GB de memoria unificada para margen de activaciones y contexto.
- GPU recomendadas: Apple Silicon de gama alta (M3 Ultra, M2 Ultra, M4 Max) para el formato MLX; el gemelo GGUF se ha medido en RTX PRO 6000 a 137 tok/s.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no se ha validado en GPUs NVIDIA de consumo con este formato MLX.
- Opciones de despliegue: MTPLX (servidor compatible con API OpenAI), mlx-lm 0.31 con kernels ternarios de MTPLX en proceso, y el fork de llama.cpp de Dendrite para el gemelo GGUF.
- Latencia y throughput: 55,3 tok/s en servidor MTPLX y 59,9 tok/s in-process en M3 Ultra; con drafter especulativo, ~73 tok/s en greedy y ~90 tok/s en codigo.
- No incluye cabeza MTP draft, por lo que la decodificacion es de un token por paso salvo que se use el drafter externo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-VIII-27B-MLX-2bit | 27,36B | no disponible | Ternaria 2-bit (2,25 bpw) | no disponible | Hugging Face, formato MLX |
| dendriteholdings/Ingot-VIII-27B-Q2 | 27B (mismo origen) | no disponible | Ternaria 2-bit (GGUF) | no disponible | Hugging Face, GGUF |
| prism-ml/Ternary-Bonsai-2-27B-mlx-2bit | 27B | no disponible | Ternaria 2-bit | no disponible | Hugging Face, MLX |
| prism-ml/Ternary-Bonsai-2-27B-gguf | 27B | no disponible | Ternaria 2-bit | no disponible | Hugging Face, GGUF |

Las diferencias entre estas variantes son de formato y de reajuste de escalas, no de arquitectura ni de tamano. El gemelo GGUF alcanza 137 tok/s en RTX PRO 6000, mientras que la variante MLX esta optimizada para Apple Silicon.

## Limitaciones y advertencias

- La licencia no esta declarada en el repositorio; no se puede asumir uso comercial sin consultar al autor y al modelo base.
- No se documentan los idiomas soportados; el comportamiento multilingue es incierto.
- La longitud de contexto no se especifica en la informacion disponible.
- La cuantizacion ternaria de 2 bits introduce perdida de fidelidad respecto al profesor BF16 (KL de 0,10415 por token), lo que puede degradar tareas sensibles a precision como matematicas complejas o generacion de codigo largo.
- El layout `prism_hadamard_qwen35` no lo carga mlx-lm de serie; requiere MTPLX o los kernels ternarios especificos, lo que limita la portabilidad.
- El repositorio no incluye cabeza MTP draft; la decodificacion especulativa exige descargar un drafter separado.
- No se han publicado evaluaciones estandar (MMLU, HumanEval, GSM8K) que permitan comparar capacidades directamente con otros modelos.
- El modelo esta vinculado a una submission concreta de un subnet de Bittensor; su procedencia y el proceso de seleccion deben tenerse en cuenta en contextos de auditoria.
- Riesgo de alucinacion no cuantificado en la informacion disponible; se recomienda validacion en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-VIII-27B-MLX-2bit
- Modelo base (MLX): https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-mlx-2bit
- Modelo base (GGUF): https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Gemelo GGUF del mismo autor: https://huggingface.co/dendriteholdings/Ingot-VIII-27B-Q2
- Drafter especulativo DFlash 2: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2-MLX
- MTPLX (servidor y kernels ternarios): https://github.com/youssofal/mtplx
- Fork de llama.cpp de Dendrite: https://github.com/DendriteLabs/llama.cpp
