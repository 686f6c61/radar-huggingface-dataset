# MCG-NJU/TimeLens2-8B-SFT

## Resumen

TimeLens2-8B-SFT es un modelo multimodal de lenguaje para video orientado a *temporal grounding*: dado un video y una consulta en texto, devuelve todos los intervalos temporales que contienen la evidencia visual solicitada. Lo desarrolla el grupo MCG-NJU y se inicializa desde Qwen3-VL-8B-Instruct, sobre el que se aplica un ajuste supervisado (SFT) con supervisión de grounding temporal de contexto largo.

El modelo forma parte del proyecto TimeLens2, cuyo articulo ha sido aceptado en ICLR 2027. Este checkpoint concreto es la base para la fase de generacion de rollouts y entrenamiento GRPO del pipeline TimeLens2; no es la version final optimizada con refuerzo. Su relevancia radica en que trabaja con contexto de video completo (secuencias empaquetadas de hasta 100K tokens) y supervisa conjuntos de intervalos temporales de cardinalidad variable, un escenario poco cubierto por los modelos multimodales generalistas.

La arquitectura subyacente es la de Qwen3-VL (transformer multimodal con codificador visual congelado durante el SFT), con aproximadamente 8B parametros segun el identificador del modelo y pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL) con codificador visual congelado en SFT |
| Parametros totales | ~8B (segun identificador del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 100K tokens en entrenamiento (secuencias empaquetadas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Instruct, un transformer multimodal de ~8B parametros, y se ajusta con supervisión para la tarea de temporal grounding sobre video. Durante el SFT el codificador visual permanece congelado, de modo que el entrenamiento se concentra en el componente de lenguaje y en la alineacion temporal de las representaciones visuales con los intervalos de salida.

El entrenamiento usa ejemplos de TimeLens2-93K, TimeLens-100K y el split oficial de entrenamiento de Ego4D-NLQ-v2. La receta del checkpoint 8B SFT es de una epoca, con secuencias empaquetadas de hasta 100K tokens, batch global de 256 y learning rate de 5e-6. Se supervisan conjuntos de intervalos temporales de cardinalidad variable y se exponen instrucciones de grounding diversas y distintos formatos de respuesta con marcas de tiempo. El checkpoint sirve como punto de partida para la generacion de rollouts off-policy y el entrenamiento GRPO posterior.

## Capacidades

- Temporal grounding en video: devuelve todos los intervalos temporales que contienen la evidencia visual solicitada por una consulta en texto.
- Manejo de contexto de video largo (hasta 100K tokens en entrenamiento).
- Salida de conjuntos de intervalos de cardinalidad variable, no solo un unico intervalo.
- Comprension imagen-texto y video-texto (pipeline `video-text-to-text`).
- Generacion de rollouts off-policy para entrenamiento con refuerzo (GRPO).
- Soporte de distintos formatos de respuesta con marcas de tiempo e instrucciones de grounding diversas.
- Capacidades heredadas de Qwen3-VL-8B-Instruct (razonamiento multimodal general, generacion de texto), aunque el ajuste se centra en grounding temporal.
- Tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Recuperacion de evidencia en video para busqueda: dado un video largo y una consulta como "cuando aparece el perro saltando al agua", el modelo devuelve los intervalos exactos que contienen la evidencia, aprovechando su contexto de hasta 100K tokens.
- Anotacion automatizada de datasets de grounding temporal: generar intervalos candidatos sobre videos no etiquetados para pre-anotar y acelerar la construccion de datasets tipo Ego4D-NLQ.
- Investigacion en entrenamiento con refuerzo para video: usar el checkpoint como generador de rollouts off-policy en la fase GRPO del pipeline TimeLens2, reproduciendo o extendiendo la receta SFT-to-GRPO.
- Indexado de archivos de video para produccion audiovisual: localizar planos o eventos concretos en material de archivo mediante consultas en lenguaje natural y devolver marcas de tiempo para corte o montaje.
- Analisis de video egocentrico (Ego4D): localizar acciones o momentos especificos en grabaciones de camara en primera persona, tarea para la que el modelo se entrena con el split oficial de Ego4D-NLQ-v2.
- Estudio de grounding temporal de contexto largo: analizar el comportamiento del modelo antes del ajuste con refuerzo para comparar con la version final TimeLens2-8B.
- Moderacion o auditoria de contenido en video: localizar intervalos que contienen eventos definidos por una consulta textual para revision humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el tamano del repositorio es de 17.5 GB en safetensors, lo que orienta el orden de magnitud de los pesos en precision de entrenamiento.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; el contexto de video de hasta 100K tokens y el tamano del repositorio sugieren requisitos elevados, pero no hay datos confirmados.
- Opciones de despliegue: carga con Transformers mediante `AutoModelForImageTextToText` y `AutoProcessor`; el checkpoint se aloja en un repositorio de tipo dataset y se descarga con `snapshot_download` (`repo_type="dataset"`). Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TimeLens2-8B-SFT | ~8B | Hasta 100K tokens en entrenamiento | Temporal grounding en video (SFT) | Apache-2.0 | Hugging Face (MCG-NJU) |
| TimeLens2-8B | no disponible | no disponible | Temporal grounding en video (GRPO) | no disponible | Hugging Face (MCG-NJU) |
| Qwen3-VL-8B-Instruct | ~8B | no disponible | Multimodal general imagen/video-texto | no disponible | Hugging Face (Qwen) |

TimeLens2-8B-SFT se diferencia de Qwen3-VL-8B-Instruct, su modelo base, por el ajuste especifico en grounding temporal con salida de intervalos multiples; frente a TimeLens2-8B, es el checkpoint previo al entrenamiento con GRPO.

## Limitaciones y advertencias

- Es un checkpoint SFT, no la version final optimizada con GRPO del articulo TimeLens2; su rendimiento puede ser inferior al de la release final.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo generativo puede producir intervalos temporales inexistentes o imprecisos.
- Limitaciones de contexto o idioma: los idiomas soportados no estan disponibles; el entrenamiento se apoya en datasets en ingles (Ego4D-NLQ-v2, TimeLens) y el comportamiento en otros idiomas no esta documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento (Ego4D y otros) para usos derivados.
- El checkpoint se aloja como repositorio de tipo dataset, no como repositorio de modelo estandar; la carga requiere `repo_type="dataset"` en `snapshot_download`.
- El recuento de parametros (~8B) procede del identificador y no esta verificado; no debe inferirse VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MCG-NJU/TimeLens2-8B-SFT
- Modelo final TimeLens2-8B: https://huggingface.co/MCG-NJU/TimeLens2-8B
- Modelo base Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Dataset TimeLens2-93K: https://huggingface.co/datasets/MCG-NJU/TimeLens2-93K
- Repositorio oficial (recetas SFT/GRPO, anotaciones y evaluacion): https://github.com/MCG-NJU/TimeLens2
- Articulo TimeLens2 (arXiv:2607.17423): https://arxiv.org/abs/2607.17423
