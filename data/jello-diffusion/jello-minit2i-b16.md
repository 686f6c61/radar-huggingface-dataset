# jello-diffusion/jello-minit2i-b16

## Resumen

JELLO para MiniT2I B/16 es un checkpoint de ajuste fino del modelo de difusion MiniT2I B/16, desarrollado por jello-diffusion, que alinea un Diffusion Transformer (DiT) preentrenado con recompensas de preferencia humana sin necesidad de un modelo de recompensa en inferencia. El metodo, denominado Jointly Evolving Loops via Lamarckian Optimization, optimiza conjuntamente un calendario de bucles por paso y por bloque, adaptadores ligeros NoRA y compuertas residuales por bucle.

El modelo opera en espacio de pixeles con parches de 16x16, condicionamiento textual mediante Flan-T5-Large y resolucion de 512x512. Consta de 17 bloques conjuntos imagen/texto (MMJiT) y genera imagenes en 20 pasos de denoising con 361 llamadas a bloque por rama de CFG, lo que supone 8,56 TMACs con adaptadores fusionados.

Su relevancia radica en que mejora las metricas de alineacion con preferencias humanas (ImageReward, HPSv3, DPG-Bench) respecto al modelo base y a un ajuste solo con adaptadores, manteniendo un coste computacional inferior al del base con mas pasos, y en que la inferencia requiere una unica pasada directa sin busqueda ni reranking de muestras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) en espacio de pixeles, 17 bloques conjuntos imagen/texto MMJiT, parches 16x16 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el checkpoint se distribuye en BF16 para inferencia y adaptadores NoRA en FP32 |
| Idiomas soportados | no disponible (condicionamiento textual con Flan-T5-Large) |
| Licencia | jello-cc-by-nc-4.0-upstream-bases (CC BY-NC 4.0 para las contribuciones JELLO; terminos upstream para las bases congeladas) |
| Formato de pesos | safetensors (adaptadores NoRA y base SVD congelada), JSON (schedule.json, state.json) |

## Arquitectura y entrenamiento

El modelo se construye sobre el backbone congelado MiniT2I/MiniT2I (variante minit2i-b-16, commit 5b4da287), un Diffusion Transformer que trabaja en espacio de pixeles con parches de 16x16, condicionamiento textual Flan-T5-Large y 17 bloques MMJiT. La generacion se realiza a 512x512 con 20 pasos de denoising y CFG de 2,5.

JELLO optimiza dos componentes acoplados sobre el DiT congelado: por un lado, bucles de bloque amortiguados definidos en schedule.json, donde cada bloque b en el paso t puede repetirse l_{t,b} veces adicionales con actualizaciones residuales amortiguadas h^(r+1) = h^(r) + (s_{t,b} / (1 + l_{t,b})) * Delta_b(h^(r)) y fuerzas de bucle escalares aprendidas s_{t,b} en [0, 2]; por otro, adaptadores NoRA de rango externo 192 y rango interno 4 (48 dimensiones internas) junto con compuertas por bucle heredadas entre generaciones. Los coeficientes NoRA entrenados dependen de la base SVD congelada incluida en learned_states/nora_basis/. El checkpoint se distribuye con un digest SHA-256 de los tensores del adaptador (4f2671b5e1c7032c86fe91d9054c569cc66f133c9e92ecd0140949c04df5a41e). No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de imagenes texto-a-imagen a 512x512 en espacio de pixeles.
- Alineacion con preferencias humanas mediante recompensas, aplicada en entrenamiento y no en inferencia.
- Inferencia en una sola pasada directa con el calendario y los pesos adaptados aprendidos, sin modelo de recompensa, busqueda ni reranking de muestras.
- Control fino del coste computacional mediante calendarios de bucles por paso y por bloque (20 pasos, 361 llamadas a bloque por rama de CFG).
- Condicionamiento textual mediante Flan-T5-Large, lo que permite prompts en lenguaje natural.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo de pensamiento.

## Casos de uso

- Generacion de ilustraciones y conceptos visuales: el modelo produce imagenes de 512x512 a partir de prompts descriptivos en una sola pasada, adecuado para prototipado rapido de ideas y moodboards.
- Iteracion creativa con control de semilla: al fijar la semilla (por ejemplo, seed 2026 como en la comparativa de la model card) se pueden comparar variantes de prompt manteniendo la composicion base.
- Evaluacion de metodos de alineacion de modelos de difusion: el checkpoint sirve como referencia reproducible para investigar bucles amortiguados y adaptadores NoRA frente al base y al ajuste solo con adaptadores.
- Investigacion academica sobre optimizacion lamarckiana: el codigo y los artefactos (schedule.json, state.json, base SVD) permiten reproducir y extender el metodo en entornos de laboratorio.
- Generacion de imagenes en entornos con presupuesto computacional ajustado: con 8,56 TMACs y 20 pasos, el coste por muestra es inferior al del base con 35 pasos (14,12 TMACs).
- Pruebas de integracion en pipelines de difusion personalizados: la API Python (JelloInference) y la CLI permiten incorporar el modelo en scripts de generacion por lotes con descarga automatica de pesos.

## Benchmarks y rendimiento

Evaluado a 512x512 en DPG-Bench, HPDv3 (subconjunto equilibrado de 1.200 prompts para ImageReward, HPSv3 y PickScore), GenEval y GenEval 2.

| Metodo | Pasos (T) | Llamadas a bloque | TMACs | DPG | ImageReward | HPSv3 | PickScore | GenEval | GenEval 2 (AM / GM) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Base (sin bucle, emparejado por bloque) | 22 | 374 | 8,88 | 82,21 | 0,764 | 8,45 | 21,02 | 0,850 | 0,716 / 0,246 |
| Base (sin bucle, T=35) | 35 | 595 | 14,12 | 82,60 | 0,778 | 8,61 | 21,04 | 0,859 | 0,714 / 0,236 |
| Solo adaptadores (NoRA) | 22 | 374 | 8,88 | 83,67 | 0,886 | 9,53 | 21,05 | 0,837 | 0,714 / 0,256 |
| JELLO (este checkpoint) | 20 | 361 | 8,56 | 84,28 | 0,982 | 10,59 | 21,13 | 0,843 | 0,710 / 0,251 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,4 GB (adaptadores y base SVD), pero la inferencia requiere cargar ademas el backbone MiniT2I B/16 y Flan-T5-Large.
- GPU recomendadas: no disponible; el codigo de ejemplo usa device="cuda".
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: repositorio jello-code con entorno gestionado por uv (grupo minit2i), CLI scripts/infer.py y API Python JelloInference; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el coste computacional por muestra es de 8,56 TMACs (adaptadores fusionados, ambas ramas de CFG).

## Comparativa con modelos similares

| Modelo | Pasos | Llamadas a bloque | TMACs | DPG | ImageReward | HPSv3 | PickScore | GenEval | Licencia |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| MiniT2I B/16 base (T=22) | 22 | 374 | 8,88 | 82,21 | 0,764 | 8,45 | 21,02 | 0,850 | terminos upstream |
| MiniT2I B/16 base (T=35) | 35 | 595 | 14,12 | 82,60 | 0,778 | 8,61 | 21,04 | 0,859 | terminos upstream |
| MiniT2I B/16 + NoRA | 22 | 374 | 8,88 | 83,67 | 0,886 | 9,53 | 21,05 | 0,837 | terminos upstream + JELLO |
| JELLO MiniT2I B/16 | 20 | 361 | 8,56 | 84,28 | 0,982 | 10,59 | 21,13 | 0,843 | jello-cc-by-nc-4.0-upstream-bases |

## Limitaciones y advertencias

- Licencia no comercial: las contribuciones JELLO se publican bajo CC BY-NC 4.0 y las bases congeladas conservan sus terminos upstream, por lo que el uso comercial requiere revision legal.
- Dependencia de la base SVD congelada: los coeficientes NoRA entrenados solo son validos junto con learned_states/nora_basis/; sin ella no se pueden reconstruir las actualizaciones.
- Resolucion fija de 512x512 y condicionamiento limitado a Flan-T5-Large; no se documenta soporte multilingue.
- Riesgo de alucinacion visual y sesgos: no se documentan analisis de sesgos ni evaluaciones de fidelidad fuera de los benchmarks citados.
- Datos de entrenamiento no disponibles: no se especifica el dataset ni el proceso de alineacion con recompensas, lo que dificulta auditar el comportamiento.
- GenEval ligeramente inferior al base (0,843 frente a 0,850), aunque las metricas de preferencia y DPG mejoran.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el ecosistema de soporte es reducido.

## Enlaces

- Hugging Face: https://huggingface.co/jello-diffusion/jello-minit2i-b16
- Modelo base: https://huggingface.co/MiniT2I/MiniT2I
- Paper: https://arxiv.org/abs/2612.09015
- GitHub: https://github.com/leo-lj-zhu/jello-code
- Sitio del proyecto: https://jello-diffusion.github.io/
- Todos los checkpoints JELLO: https://huggingface.co/jello-diffusion
- Licencia: https://huggingface.co/jello-diffusion/jello-minit2i-b16/blob/main/LICENSE
