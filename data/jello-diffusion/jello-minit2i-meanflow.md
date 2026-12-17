# jello-diffusion/jello-minit2i-meanflow

## Resumen

JELLO (Jointly Evolving Loops via Lamarckian Optimization) es un checkpoint de ajuste fino publicado por jello-diffusion sobre el modelo base MiniT2I-B-16-MF-jax, un Diffusion Transformer (DiT) destilado con MeanFlow que genera imagenes en espacio de pixeles a 512x512. El modelo resuelve el problema de alinear un DiT preentrenado con recompensas de preferencia humana sin necesidad de un modelo de recompensa, busqueda o reranking en inferencia: solo requiere una pasada directa con el plan de bucles aprendido y los pesos adaptados.

La relevancia practica del checkpoint es doble. Por un lado, mejora todas las metricas evaluadas (DPG-Bench, ImageReward, HPSv3, PickScore, GenEval y GenEval 2) respecto al modelo base de 4 pasos, y lo hace reduciendo el coste computacional de 4 pasos (68 llamadas a bloque, 0.82 TMACs) a 3 pasos (57 llamadas, 0.69 TMACs). Por otro, demuestra que es posible inyectar adaptadores NoRA (outer rank 192, inner rank 4 / 48 inner dim) y puertas residuales por bucle sobre un backbone congelado de 17 bloques MMJiT conjuntos imagen/texto, condicionado por Flan-T5-Large.

El repositorio pesa 0.4 GB y contiene unicamente los estados aprendidos (adaptadores, base SVD congelada, plan de bucles y estado), no los pesos completos del backbone. La licencia es jello-cc-by-nc-4.0-upstream-bases: CC BY-NC 4.0 para las contribuciones JELLO y los terminos del modelo base para las partes congeladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) en espacio de pixeles, 17 bloques MMJiT conjuntos imagen/texto, destilado con MeanFlow |
| Parametros totales | no disponible (el repo de 0.4 GB solo contiene adaptadores NoRA, base SVD y estado; los pesos del backbone residen en MiniT2I/MiniT2I-B-16-MF-jax) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo text-to-image; la condicion textual se procesa con Flan-T5-Large) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en FP32) |
| Idiomas soportados | no disponible |
| Licencia | jello-cc-by-nc-4.0-upstream-bases (CC BY-NC 4.0 para contribuciones JELLO; terminos upstream para las bases congeladas) |
| Formato de pesos | safetensors (adaptadores NoRA en FP32 y base SVD congelada) + schedule.json + state.json |

Datos adicionales del checkpoint: resolucion 512x512, patch 16x16, 3 pasos de denoising, 57 llamadas a bloque por muestra, 0.69 TMACs con adaptadores fusionados, guidance-conditioned con omega=12 en una pasada por paso, y SHA-256 del tensor de adaptador `e74b1cc6bfac426d2c641e48aec1fc10780aa7b03c857ad4f3d96a898cc53a6e`.

## Arquitectura y entrenamiento

El backbone es MiniT2I B/16 MeanFlow en su variante destilada: un Diffusion Transformer que opera en espacio de pixeles con parches de 16x16 y 17 bloques MMJiT que procesan conjuntamente las representaciones de imagen y texto. La condicion textual proviene de Flan-T5-Large y la generacion se realiza en 3 pasos de denoising con guidance-conditioned (omega=12) en una sola pasada por paso. El checkpoint original del backbone esta en JAX (MiniT2I/MiniT2I-B-16-MF-jax, revision 922ce3b5) y se convierte a PyTorch mediante `scripts/prepare_minit2i_mf_weights.py`.

JELLO ajusta ese backbone congelado mediante tres componentes: adaptadores NoRA con parametrizacion outer rank 192 e inner rank 4 (48 dimensiones internas), puertas residuales por bucle heredadas entre generaciones, y un plan de bucles especifico por paso y por bloque (`schedule.json`). La optimizacion es Lamarckiana: los planes de bucle y los adaptadores evolucionan conjuntamente contra recompensas de preferencia humana, y las puertas aprendidas se transmiten a la siguiente generacion. En inferencia no se usa modelo de recompensa, busqueda ni reranking. Los coeficientes NoRA entrenados dependen de la base SVD congelada en `learned_states/nora_basis/`, por lo que ambos deben cargarse juntos.

## Capacidades

- Generacion de imagenes text-to-image a 512x512 en espacio de pixeles.
- Generacion en 3 pasos de denoising (57 llamadas a bloque, 0.69 TMACs), mas rapida que el base de 4 pasos (68 llamadas, 0.82 TMACs).
- Alineacion con preferencias humanas aprendida sin modelo de recompensa en inferencia.
- Condicionamiento textual mediante Flan-T5-Large.
- Control de semilla para reproducibilidad (el ejemplo de la model card usa seed 2047).
- Guidance-conditioned con omega=12 integrado en una pasada por paso.
- No dispone de tool calling, function calling, modo thinking, vision de entrada, audio ni capacidades de agente; es exclusivamente un modelo de generacion de imagen.

## Casos de uso

- Generacion rapida de imagenes en produccion: con 3 pasos y 0.69 TMACs por muestra, el modelo es adecuado para pipelines que necesitan throughput alto a 512x512, por ejemplo miniaturas o ilustraciones de articulos generadas en lote.
- Prototipado de interfaces creativas: al requerir solo una pasada por paso y no usar modelo de recompensa ni reranking, se puede integrar en herramientas de diseno que generan variantes a partir de un prompt y una semilla fija.
- Investigacion en alineacion de modelos de difusion: el checkpoint sirve como referencia reproducible para estudiar adaptadores NoRA, planes de bucle por paso y bloque, y puertas residuales heredadas entre generaciones.
- Evaluacion comparativa de metodos de destilacion: al publicar resultados en DPG-Bench, ImageReward, HPSv3, PickScore, GenEval y GenEval 2 frente al base de 4 pasos, permite reproducir la comparativa en un entorno PyTorch.
- Generacion condicionada por semilla en entornos de test: la combinacion prompt + seed fija (como el ejemplo con seed 2047) facilita pruebas de regresion visual en CI.
- Experimentos academicos de bajo presupuesto: el repo de 0.4 GB solo contiene adaptadores y estado, de modo que un grupo con el backbone MiniT2I ya convertido puede aplicar JELLO sin entrenar desde cero.
- Demostraciones de inferencia local: el CLI `scripts/infer.py` con `--download` descarga `learned_states/` y genera una imagen a partir de un prompt, lo que simplifica montar demos reproducibles.

## Benchmarks y rendimiento

Evaluado a 512x512 en DPG-Bench, HPDv3 (subconjunto equilibrado de 1.200 prompts para ImageReward, HPSv3 y PickScore), GenEval y GenEval 2.

| Metodo | Pasos (T) | Llamadas a bloque | TMACs | DPG ↑ | ImageReward ↑ | HPSv3 ↑ | PickScore ↑ | GenEval ↑ | GenEval 2 (AM / GM) ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 4-Step MeanFlow (Base) | 4 | 68 | 0.82 | 83.24 | 0.787 | 9.15 | 21.05 | 0.829 | 0.701 / 0.226 |
| MeanFlow + JELLO (este checkpoint) | 3 | 57 | 0.69 | 84.60 | 1.030 | 11.17 | 21.25 | 0.848 | 0.709 / 0.246 |

JELLO mejora todas las metricas mientras reduce el coste de 4 pasos (68 llamadas) a 3 pasos (57 llamadas, 0.69 TMACs). Las mejoras mas pronunciadas son ImageReward (+0.243) y HPSv3 (+2.02).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repo de 0.4 GB solo contiene adaptadores y estado; la VRAM real depende del backbone MiniT2I B/16 MeanFlow, cuyos pesos no se distribuyen en este repositorio.
- GPU recomendadas: no disponible. La model card no especifica GPU objetivo; el ejemplo de API usa `device="cuda"`.
- Cabe en GPU de consumo: no disponible (depende del backbone, no documentado aqui).
- Opciones de despliegue: el repositorio oficial proporciona `scripts/infer.py` (CLI) y la API Python `jello.JelloInference.from_checkpoint("minit2i_mf", device="cuda")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de este tipo.
- Latencia y throughput estimados: no disponibles como tiempos absolutos. El coste computacional documentado es de 0.69 TMACs por muestra con adaptadores fusionados, frente a 0.82 TMACs del base.

## Comparativa con modelos similares

| Modelo | Pasos | Llamadas a bloque | TMACs | DPG ↑ | ImageReward ↑ | HPSv3 ↑ | PickScore ↑ | GenEval ↑ | Licencia |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| MeanFlow + JELLO (este checkpoint) | 3 | 57 | 0.69 | 84.60 | 1.030 | 11.17 | 21.25 | 0.848 | jello-cc-by-nc-4.0-upstream-bases |
| 4-Step MeanFlow (Base, MiniT2I-B-16-MF) | 4 | 68 | 0.82 | 83.24 | 0.787 | 9.15 | 21.05 | 0.829 | terminos upstream del backbone |

No se han proporcionado datos de otros modelos comparables (mismo tamano o misma tarea) en la informacion disponible.

## Limitaciones y advertencias

- Licencia no comercial: las contribuciones JELLO se publican bajo CC BY-NC 4.0, por lo que el uso comercial del checkpoint requiere revisar los terminos y obtener permiso; las partes congeladas del backbone se rigen por los terminos upstream de MiniT2I.
- El repositorio no contiene los pesos completos del backbone: es obligatorio descargar MiniT2I/MiniT2I-B-16-MF-jax (rev 922ce3b5) y convertirlo a PyTorch antes de usar el checkpoint.
- Dependencia de la base SVD: los coeficientes NoRA entrenados solo son validos junto con `learned_states/nora_basis/`; cargar los adaptadores sin la base produce reconstrucciones incorrectas.
- Resolucion fija de 512x512 y patch 16x16: no se documenta soporte para otras resoluciones.
- Modelo exclusivamente text-to-image: no hay soporte de tool calling, agentes, vision de entrada, audio ni razonamiento multi-paso.
- Idiomas soportados no disponibles: la condicion textual usa Flan-T5-Large, pero la model card no documenta cobertura linguistica ni calidad por idioma.
- Riesgo de alucinacion visual y sesgos: no se documentan analisis de sesgos ni tasas de fallo; como todo modelo de difusion, puede generar contenido incorrecto o estereotipado segun el prompt.
- Precisión FP32 en los adaptadores: no se documentan variantes cuantizadas ni en FP16/BF16, lo que puede afectar al consumo de memoria y a la latencia.
- El checkpoint se publica con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de robustez en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/jello-diffusion/jello-minit2i-meanflow
- Modelo base: https://huggingface.co/MiniT2I/MiniT2I-B-16-MF-jax
- Organizacion jello-diffusion: https://huggingface.co/jello-diffusion
- Paper (arXiv): https://arxiv.org/abs/2612.09015
- GitHub: https://github.com/leo-lj-zhu/jello-code
- Web del proyecto: https://jello-diffusion.github.io/
- Licencia: https://huggingface.co/jello-diffusion/jello-minit2i-meanflow/blob/main/LICENSE
