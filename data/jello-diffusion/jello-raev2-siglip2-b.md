# jello-diffusion/jello-raev2-siglip2-b

## Resumen

JELLO for RAEv2 SigLIP2-B es un checkpoint de ajuste fino del modelo de difusion de texto a imagen RAEv2 SigLIP2-B (615M de parametros), desarrollado por jello-diffusion. Aplica el metodo JELLO (*Jointly Evolving Loops via Lamarckian Optimization*), que alinea Diffusion Transformers (DiT) preentrenados con recompensas de preferencia humana mediante la evolucion conjunta de horarios de bucle por paso y bloque, adaptadores ligeros NoRA y compuertas residuales por bucle.

El resultado es un modelo que genera imagenes de 256x256 en 8 pasos de denoising (291 llamadas a bloque) sin necesidad de modelo de recompensa, busqueda ni reranking en inferencia: una sola pasada hacia delante con el horario aprendido y los pesos adaptados. Frente a la linea base equivalente por bloques, mejora +8,44 en DPG-Bench y +8,52 en HPSv3 usando incluso menos computo (2,82 TMACs frente a 2,91).

Es relevante porque demuestra que la alineacion con preferencias humanas en modelos de difusion puede lograrse con adaptadores pequenos y un horario de computo aprendido, reduciendo pasos y llamadas frente a tecnicas como Loop Guidance, que multiplica el coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DDT, 30 bloques: 28 encoder + 2 head) sobre espacio latente RAE (SigLIP2-B) |
| Parametros totales | 615M (modelo base); adaptadores NoRA adicionales (rank externo 192, rank interno 4 / 48 dim interna) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento de texto mediante Qwen3-0.6B) |
| Tipos de cuantizacion | no disponible (checkpoint en BF16 para inferencia; adaptadores en FP32) |
| Idiomas soportados | no disponibles (prompts de texto en ingles en los ejemplos) |
| Licencia | jello-cc-by-nc-4.0-upstream-bases (CC BY-NC 4.0 para contribuciones JELLO, terminos upstream para bases congeladas) |
| Formato de pesos | safetensors (adaptadores NoRA y base SVD congelada) + schedule.json + state.json |
| Resolucion de generacion | 256x256 |
| Pasos de denoising | 8 |
| Llamadas a bloque por muestra | 291 |
| Computo | 2,82 TMACs (adaptadores fusionados) |
| Guidance | Ninguno (CFG = 1.0), time shift 6,93 |
| Precondicionamiento de texto | Qwen3-0.6B |

## Arquitectura y entrenamiento

El modelo parte de la linea base `diffusion-bench/diffusion-bench` (commit `a4a0f5c2`), un Diffusion Transformer con 30 bloques (28 encoder y 2 head DDT) que opera en el espacio latente RAE de SigLIP2-B. El condicionamiento de texto se realiza con Qwen3-0.6B. La generacion usa un esquema de denoising de 8 pasos con time shift 6,93 y sin classifier-free guidance (CFG = 1.0).

JELLO introduce adaptadores NoRA (parametrizacion de rango externo 192 e interno 4, con dimension interna 48) combinados con compuertas residuales por bucle, heredadas entre generaciones del proceso evolutivo. El entrenamiento optimiza conjuntamente el horario de bucle por paso y bloque (guardado en `schedule.json`) y los pesos de los adaptadores (guardados en `learned_states/` como safetensors en FP32, con un digest SHA-256 `e2e085aa...`). La base SVD congelada necesaria para reconstruir las actualizaciones NoRA se incluye en `learned_states/nora_basis/`. No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se empleo RLHF o DPO; el metodo se describe como alineacion con recompensas de preferencia humana mediante optimizacion lamarckiana.

## Capacidades

- Generacion de imagenes de texto a imagen a 256x256 en 8 pasos de denoising.
- Condicionamiento de texto mediante Qwen3-0.6B, con prompts descriptivos en ingles.
- Inferencia en una sola pasada hacia delante: no requiere modelo de recompensa, busqueda ni reranking de muestras.
- Horario de bucle aprendido por paso y bloque, con adaptadores NoRA fusionables para reducir computo (2,82 TMACs).
- Generacion reproducible mediante semilla (los ejemplos usan `seed 0` y `seed 2034`).
- Soporte de CLI (`scripts/infer.py`) y API de Python (`JelloInference.from_checkpoint`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo thinking.

## Casos de uso

- Generacion rapida de imagenes en prototipado: con 8 pasos y 291 llamadas a bloque, el modelo permite iterar sobre prompts y semillas en segundos en una GPU consumer, adecuado para exploracion creativa y diseno de conceptos.
- Evaluacion de metodos de alineacion en investigacion: el checkpoint sirve como referencia reproducible (horario y adaptadores versionados con SHA-256) para comparar tecnicas de alineacion de DiT frente a Loop Guidance o adaptadores NoRA aislados.
- Generacion de ilustraciones para articulos y documentacion tecnica: a 256x256 y sin CFG, el coste por imagen es bajo y la salida es determinista con semilla fija, lo que facilita la regeneracion de assets.
- Pruebas de integracion en pipelines de difusion: la API de Python y el CLI permiten incorporar el modelo en scripts de generacion por lotes o en tests de regresion de calidad de imagen.
- Investigacion sobre horarios de computo adaptativos: el `schedule.json` aprendido por paso y bloque puede analizarse o transferirse como punto de partida en experimentos de asignacion dinamica de computo.
- Demostraciones academicas de alineacion con preferencias humanas: el modelo ilustra como adaptadores ligeros y compuertas por bucle mejoran DPG-Bench y HPSv3 sin aumentar el coste de inferencia.

## Benchmarks y rendimiento

Evaluado en DPG-Bench, HPDv3 (subconjunto equilibrado de 1.200 prompts para ImageReward / HPSv3 / PickScore), GenEval y GenEval 2 (con upsampling a 512 px).

| Metodo | Pasos (T) | Llamadas a bloque | TMACs | DPG ↑ | ImageReward ↑ | HPSv3 ↑ | PickScore ↑ | GenEval ↑ | GenEval 2 (AM / GM) ↑ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Base (sin bucle, equiparado por bloques) | 10 | 300 | 2,91 | 72,25 | -0,267 | 2,45 | 19,62 | 0,339 | 0,386 / 0,078 |
| Base (sin bucle, T=50) | 50 | 1500 | 14,5 | 72,91 | -0,237 | 2,80 | 19,52 | 0,351 | 0,398 / 0,079 |
| Dense Token Loop | 50 | 2100 | 19,8 | 73,57 | -0,173 | 3,28 | 19,60 | 0,376 | 0,412 / 0,087 |
| Loop Guidance (g=9) | 50 | 2850 | 27,1 | 74,84 | 0,085 | 5,16 | 19,85 | 0,449 | 0,464 / 0,102 |
| Solo adaptadores (NoRA) | 10 | 300 | 2,91 | 79,70 | 0,961 | 10,07 | 20,75 | 0,508 | 0,542 / 0,122 |
| JELLO (este checkpoint) | 8 | 291 | 2,82 | 80,69 | 0,984 | 10,97 | 20,91 | 0,515 | 0,521 / 0,104 |

JELLO logra +8,44 en DPG y +8,52 en HPSv3 sobre la linea base equiparada por bloques, con 291 llamadas a bloque frente a 300 y 2,82 TMACs frente a 2,91. En GenEval 2, el metodo "Solo adaptadores (NoRA)" obtiene un valor ligeramente superior en AM/GM (0,542 / 0,122 frente a 0,521 / 0,104).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 0,5 GB y el checkpoint se ejecuta en BF16, por lo que el peso del modelo base (615M) mas adaptadores y activaciones cabe en GPUs consumer de gama media-alta.
- GPUs recomendadas: no especificadas; el codigo de ejemplo usa `device="cuda"`. Por tamano, es compatible con RTX 3090, RTX 4090, A100 y H100.
- GPU consumer: si, previsiblemente en GPUs con 8-16 GB de VRAM o mas, dado el tamano del modelo y la resolucion de 256x256.
- Opciones de despliegue: entorno Python con `uv` (grupo `raev2`), repositorio `jello-code`, dependencia de DiffusionBench (commit `4848f0c9`), CLI `scripts/infer.py` y API `JelloInference`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el coste computacional documentado es de 2,82 TMACs por muestra en 8 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Pasos | Llamadas a bloque | TMACs | DPG ↑ | HPSv3 ↑ | Licencia |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| JELLO RAEv2 SigLIP2-B | 615M | 8 | 291 | 2,82 | 80,69 | 10,97 | CC BY-NC 4.0 (contribuciones) |
| Base RAEv2 SigLIP2-B (sin bucle) | 615M | 10 | 300 | 2,91 | 72,25 | 2,45 | Terminos upstream |
| RAEv2 SigLIP2-B + NoRA | 615M | 10 | 300 | 2,91 | 79,70 | 10,07 | Terminos upstream + NoRA |
| RAEv2 SigLIP2-B + Loop Guidance | 615M | 50 | 2850 | 27,1 | 74,84 | 5,16 | Terminos upstream |

No se dispone de datos comparativos frente a otros modelos de difusion de texto a imagen de la misma categoria (por ejemplo, modelos de 500M-1B) en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no comercial: las contribuciones JELLO se publican bajo CC BY-NC 4.0, lo que restringe el uso comercial; ademas, las bases congeladas se rigen por sus terminos upstream, que deben verificarse antes de cualquier despliegue.
- Resolucion fija de 256x256: no se documenta soporte para resoluciones mayores sin upsampling externo.
- Sin classifier-free guidance (CFG = 1.0): la fidelidad al prompt depende del horario y adaptadores aprendidos; no se documenta comportamiento con otros valores de CFG.
- Idioma: no se especifican idiomas soportados; los ejemplos y evaluaciones usan prompts en ingles, por lo que el rendimiento en castellano no esta verificado.
- Dependencias de entorno: requiere el repositorio `jello-code`, el grupo `raev2` de dependencias y DiffusionBench en un commit concreto (`4848f0c9`), lo que anade complejidad de reproduccion.
- Riesgo de alucinacion visual y sesgos: no se documentan analisis de sesgos ni tasas de fallo; como todo modelo de difusion, puede generar contenido inexacto o estereotipado.
- Advertencia de integridad: los adaptadores se validan con un SHA-256 concreto (`e2e085aa...`); usar pesos distintos invalida la reproducibilidad de los resultados.
- El checkpoint es un ajuste sobre una linea base de investigacion (`diffusion-bench`), no un modelo de produccion con garantias de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/jello-diffusion/jello-raev2-siglip2-b
- Repositorio de checkpoints JELLO: https://huggingface.co/jello-diffusion
- Paper (arXiv): https://arxiv.org/abs/2612.09015
- GitHub: https://github.com/leo-lj-zhu/jello-code
- Web del proyecto: https://jello-diffusion.github.io/
- Modelo base: https://huggingface.co/diffusion-bench/diffusion-bench
- Repositorio DiffusionBench: https://github.com/End2End-Diffusion/diffusion-bench
- Licencia: https://huggingface.co/jello-diffusion/jello-raev2-siglip2-b/blob/main/LICENSE
