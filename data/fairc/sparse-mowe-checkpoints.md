# FAIRC/sparse-mowe-checkpoints

## Resumen

FAIRC/sparse-mowe-checkpoints es un repositorio de checkpoints intermedios de entrenamiento de un modelo de lenguaje autorregresivo disperso (sparse) de aproximadamente 786 millones de parámetros almacenados, publicado por la organización FAIRC con fines de investigación. No se trata de un modelo final listo para uso, sino de instantáneas de pesos tomadas a lo largo del entrenamiento para estudiar la dinámica de aprendizaje de una arquitectura denominada "Sparse MoWE" (mixture of experts ponderada y dispersa).

El modelo emplea un decoder de 15 capas con 128 características residuales activas, una capa feed-forward activa de 256 unidades, cuatro cabezas de atención y ocho grupos de enrutamiento. Cada proyección enrutada utiliza únicamente el 5 % de las coordenadas por eje, lo que da lugar a una estructura altamente dispersa. La longitud de contexto es muy reducida (256 tokens) y la cabeza de salida es jerárquica, prediciendo 50.277 clases de token organizadas en 225 grupos de hasta 224 entradas cada uno.

Los checkpoints se publican como instantáneas por paso de optimizador (por ejemplo, `step-0007500/model.safetensors`), cubriendo 196.608 tokens de entrenamiento por paso. Se planificaron seis instantáneas: cuatro de la programación inicial y dos adicionales procedentes de una continuación tras el update 60.001. El repositorio solo contiene pesos en formato safetensors; no incluye implementación de Transformers, tokenizador, mapeo de tokens ni estado completo del optimizador, por lo que no es directamente desplegable sin el código del decoder Sparse MoWE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder autorregresivo híbrido/disperso "Sparse MoWE" (feed-forward enrutado con dispersión por coordenadas) |
| Parametros totales | 786.449.408 almacenados (parámetros activos no disponibles explícitamente) |
| Parametros activos | no disponible (cada proyección enrutada activa el 5 % de coordenadas por eje) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (solo pesos en safetensors sin cuantizar documentados) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (un archivo `model.safetensors` por paso) |

## Arquitectura y entrenamiento

El backbone es un decoder autorregresivo de 15 capas con 128 características residuales activas y cuatro cabezas de atención. Las proyecciones enrutadas del bloque feed-forward operan en modo disperso: cada una utiliza el 5 % de las coordenadas por eje, seleccionadas mediante mecanismos de enrutamiento agrupados en ocho grupos. La cabeza de salida es jerárquica y predice un espacio de 50.277 clases de token distribuidas en 225 grupos de hasta 224 entradas, lo que reduce el coste computacional de la softmax final. Este diseño combina la idea de mixture of experts con sparsity estructurada por coordenadas, buscando reducir FLOPs por token manteniendo capacidad parámetrica alta.

El entrenamiento se documenta por pasos de optimizador; cada paso cubre 196.608 tokens. Las instantáneas iniciales provienen de una programación de entrenamiento base (cuatro checkpoints planificados) y las dos últimas de una continuación tras el update 60.001, lo que sugiere una reanudación o extensión del entrenamiento. El repositorio no describe la composición del dataset, el número total de tokens de entrenamiento, ni si hubo fases de RLHF, DPO o instruction tuning. Tampoco se documenta la función de pérdida del enrutamiento ni mecanismos de balanceo de carga, datos que serían necesarios para reproducir el entrenamiento.

## Capacidades

- Generación de texto autorregresiva en el espacio de vocabulario jerárquico definido por el modelo (50.277 clases en 225 grupos).
- Modelado de lenguaje a nivel de investigación, orientado a estudiar la dinámica de aprendizaje de arquitecturas dispersas.
- Razonamiento, código, matemáticas o capacidades multilingües: no documentadas ni evaluadas en la información disponible.
- Tool calling / function calling: no documentado.
- Soporte de agentes o razonamiento multi-paso: no documentado.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- El contexto máximo de 256 tokens limita severamente cualquier tarea conversacional o de documentos largos.

## Casos de uso

- Investigación de dinámica de aprendizaje: cargar pares de checkpoints consecutivos (por ejemplo, `step-0007500` frente a pasos posteriores) para medir cambios en normas de pesos, activaciones dispersas y pérdida a lo largo del entrenamiento en una arquitectura Sparse MoWE.
- Estudio de enrutamiento disperso: inspeccionar qué coordenadas se activan en cada proyección enrutada y cómo evoluciona la distribución de grupos de enrutamiento (ocho grupos) durante el entrenamiento, útil para evaluar técnicas de sparsity estructurada.
- Validación de implementaciones propias: servir como referencia cuantitativa para desarrolladores que implementen el decoder Sparse MoWE y la cabeza jerárquica, comparando salidas de modelos de 786M parámetros con contexto de 256 tokens.
- Investigación sobre vocabularios jerárquicos: analizar el comportamiento de la cabeza jerárquica de 225 grupos × 224 entradas y estudiar su coste computacional frente a softmax planas en modelos pequeños.
- Reproducibilidad de experimentos: utilizar los pasos exactos de optimizador como puntos de control documentados (196.608 tokens por paso) para reproducir curvas de entrenamiento en un hardware de investigación modesto, al tratarse de un modelo sub-1B con contexto corto.
- Análisis de sparse training a pequeña escala: comparar el efecto de la dispersión del 5 % por eje frente a arquitecturas densas equivalentes en tareas de modelado de lenguaje con ventanas de 256 tokens.
- Enseñanza universitaria: usar los checkpoints y su código de carga vía `huggingface_hub` + `safetensors` como material didáctico sobre pesos en safetensors y arquitecturas de transformer disperso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos suman 786.449.408 parámetros. En fp32 suponen ~3,1 GB; en bf16/fp16 ~1,57 GB; en int8 ~0,79 GB. No obstante, la memoria activa para ejecutar el decoder Sparse MoWE no está documentada.
- GPU recomendadas: al tratarse de un modelo sub-1B, cabe en GPU consumer (RTX 3090, RTX 4090, series 20xx con ≥8 GB) y también en GPU de datacenter (A100, H100) si se requiere procesar lotes grandes.
- Cabe en GPU consumer: sí, incluso en tarjetas de 4–8 GB con pesos en bf16/int8.
- Opciones de despliegue: no hay integración con vLLM, llama.cpp, Ollama ni TGI, porque el repositorio no aporta implementación de Transformers ni tokenizador. El uso previsto es cargar los tensores con `safetensors` y ejecutar el decoder Sparse MoWE propio.
- Latencia y throughput: no disponibles; dependen de la implementación del enrutamiento disperso y de la cabeza jerárquica.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| FAIRC/sparse-mowe-checkpoints | 786M almacenados | 256 | no disponible | safetensors, solo pesos | Checkpoints de investigación, sin tokenizador ni código del decoder |
| GPT-2 small (referencia) | 124M | 1.024 | MIT | Transformers, GGUF, ONNX, etc. | Denso, ecosistema amplio, no sparse |
| OLMo 1B (referencia) | ~1B | 2.048 | Apache 2.0 | Transformers, vLLM, llama.cpp | Denso, totalmente abierto con datos de entrenamiento |
| Pythia 1B (referencia) | ~1B | 2.048 | Apache 2.0 | Transformers | Suite de checkpoints de investigación, denso |

La comparativa directa con MoE dispersos no es posible con la información disponible; el principal diferencial del modelo es su diseño de dispersión estructurada por coordenadas (5 % por eje) y su cabeza jerárquica.

## Limitaciones y advertencias

- No es un modelo listo para producción: el repositorio solo contiene pesos; se requiere el decoder Sparse MoWE y el mapeo de tokens originales para ejecutarlo.
- Contexto máximo de 256 tokens: insuficiente para la mayoría de tareas reales de atención al cliente, RAG o generación de código extensa.
- Ausencia total de licencia documentada: no se puede asumir permiso para uso comercial ni redistribución; contactar con el autor antes de cualquier uso más allá de la investigación.
- No hay datos sobre composición del dataset, sesgos, seguridad o alineación; no se ha realizado instruction tuning ni evaluación de seguridad desplegable.
- Riesgo de alucinación no evaluado y alta probabilidad de salidas incoherentes si el modelo se usa fuera de su régimen de entrenamiento (contexto >256, prompts fuera de distribución).
- Los checkpoints son instantáneos intermedios: la calidad de generación puede ser notablemente inferior a la de un modelo convergido.
- Idiomas soportados desconocidos; no hay evidencia de cobertura multilingüe.
- Los archivos se añaden "a medida que se verifican", por lo que el repositorio puede estar incompleto en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/FAIRC/sparse-mowe-checkpoints
- Ejemplo de carga en la model card:
  - `hf_hub_download("FAIRC/sparse-mowe-checkpoints", "step-0007500/model.safetensors")`
  - carga con `safetensors.torch.load_file`
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
