# frankmorales2020/gpt-oss-20b-gov-mask-jepa-q8-gguf

## Resumen

`gpt-oss-20b-gov-mask-jepa-q8-gguf` es un checkpoint derivado de `openai/gpt-oss-20b` publicado por el usuario frankmorales2020. Sobre el modelo base se añaden unos adaptadores entrenados con la técnica denominada `gov_mask` (unidades específicas por tarea en las últimas cuatro capas, tres cabezas de tarea y máscaras de tarea) y una pérdida auxiliar JEPA durante el entrenamiento. El resultado se distribuye como un único archivo GGUF en cuantización Q8_0 (los expertos del modelo base permanecen en MXFP4), con los tensores de los adaptadores añadidos como tensores extra `govmask.*`.

El objetivo declarado es el aprendizaje continuo sin olvido catastrófico: entrenar secuencialmente tres tareas binarias derivadas de AG News manteniendo la precisión en las tareas anteriores. Según la model card, el checkpoint alcanza una precisión media del 94,88 % en las tres tareas con un FGT (olvido) de 0,00, prácticamente idéntico al checkpoint original en bf16 (94,82 %). El autor advierte explícitamente de que una sonda lineal por tarea sobre las características congeladas del modelo base obtiene la misma precisión (94,78 %), por lo que estos resultados demuestran ausencia de olvido, no una mejora atribuible a los adaptadores ni a JEPA.

El modelo tiene 20.917.725.638 parámetros según los metadatos del Hub y un repositorio de 12,1 GB. La licencia es Apache 2.0. Es relevante ahora como ejemplo reproducible de adaptación paramétrica eficiente sobre un modelo MoE de 20B y de su empaquetado en GGUF, aunque su uso práctico está muy restringido por la incompatibilidad con los motores de inferencia estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base `openai/gpt-oss-20b`) con adaptadores `gov_mask` añadidos tras las capas 20-23 |
| Parametros totales | 20.917.725.638 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 para los tensores base no expertos; MXFP4 para los expertos; adaptadores en el mismo archivo GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un único archivo, tokenizer incluido) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 20,9 mil millones de parámetros, cuyos expertos se mantienen en MXFP4 mientras el resto de tensores base se cuantizan a Q8_0. Sobre ese base se incorporan los tensores `govmask.*`: cuatro adaptadores con 128 unidades propias por tarea y por capa en los últimos cuatro bloques (capas 20 a 23), tres cabezas de tarea y las máscaras de tarea. La ruta de cómputo descrita en la model card es: LayerNorm sin parámetros afines, proyección descendente, GELU, máscara de tarea, proyección ascendente y suma al flujo residual; después, el estado oculto final del último token pasa por una LayerNorm sin parámetros y por la cabeza de tarea correspondiente.

El entrenamiento se realizó con semilla 125 y una pérdida auxiliar JEPA, cuyo módulo no se incluye en el archivo distribuido. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La evaluación se hizo sobre tres tareas binarias derivadas de AG News con la identidad de la tarea proporcionada en tiempo de test; las medias de cinco semillas del método son 94,78 ± 0,18 con JEPA y 94,53 ± 0,24 sin JEPA.

## Capacidades

- Generación de texto conversacional, heredada del modelo base `openai/gpt-oss-20b`.
- Clasificación de tres tareas binarias concretas derivadas de AG News mediante cabezas de tarea dedicadas.
- Aprendizaje continuo secuencial sin olvido catastrófico medible en el protocolo evaluado (FGT = 0,00).
- Enrutado por tarea: la máscara de tarea selecciona qué unidades del adaptador se activan en cada inferencia.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento adicional en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en aprendizaje continuo: el checkpoint sirve como referencia reproducible para estudiar olvido catastrófico con un modelo MoE de 20B, comparando la precisión por tarea antes y después de entrenar secuencialmente tres tareas.
- Validación de adaptadores paramétricos eficientes: permite verificar que un conjunto reducido de unidades por tarea (128 por capa en las cuatro últimas capas) basta para mantener la precisión en tareas de clasificación de texto corto.
- Reproducción de resultados de JEPA como pérdida auxiliar: el autor publica medias de cinco semillas con y sin JEPA, lo que permite replicar la comparación en un entorno controlado.
- Evaluación de cuantización Q8_0 sobre modelos MoE: la comparación entre el checkpoint bf16 (94,82 %) y el GGUF Q8 (94,88 %) sirve para medir el impacto de la cuantización en tareas de clasificación.
- Desarrollo de motores de inferencia alternativos: el archivo solo carga en `gguf-xla`, por lo que es un caso de prueba útil para implementar soporte de tensores extra y grafos de adaptadores en runtimes GGUF.
- Clasificación de titulares de noticias en un pipeline experimental: las tres tareas binarias de AG News pueden emplearse como banco de pruebas para integrar cabezas de clasificación sobre un modelo generativo.
- No se recomienda su uso en atención al cliente, generación de código en producción ni despliegues con llama.cpp u Ollama, porque estos motores rechazan los tensores `govmask.*` según la propia model card.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre AG News (tres tareas binarias, identidad de tarea conocida en test):

| Modelo | Task A | Task B | Task C (última) | ACC | FGT |
|---|---|---|---|---|---|
| Checkpoint original (bf16) | 98,05 | 91,05 | 95,35 | 94,82 | 0,00 |
| Este Q8 GGUF en gguf-xla | 98,10 | 91,00 | 95,55 | 94,88 | 0,00 |

Medias de cinco semillas del método: 94,78 ± 0,18 con JEPA y 94,53 ± 0,24 sin JEPA. El autor indica que una sonda lineal por tarea sobre las características congeladas del modelo base alcanza 94,78, por lo que la mejora no es atribuible a los adaptadores. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 12,1 GB, repartidos en un único archivo GGUF.
- VRAM estimada para inferencia: aproximadamente 12-14 GB para cargar el archivo completo en memoria, más el espacio de trabajo del contexto; no se dispone de mediciones publicadas.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabría en GPUs con 16 GB o más de VRAM, aunque no hay datos de rendimiento.
- Compatibilidad con GPU de consumo: no confirmada; el único runtime documentado es `gguf-xla`, orientado a aceleradores XLA (TPU), no a CUDA.
- Opciones de despliegue: únicamente `gguf-xla` según la model card. llama.cpp y Ollama no pueden cargar el archivo porque no tienen grafo para los adaptadores y rechazan los tensores extra. vLLM y TGI no están mencionados.
- Advertencia de carga: los tensores escritos por `llama-quantize` llevan dimensiones finales de tamaño 1 que deben eliminarse antes de cargar en `gguf-xla`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`gpt-oss-20b-gov-mask-jepa-q8-gguf`) | 20,9B | no disponible | 94,88 % ACC en AG News (3 tareas binarias), FGT 0,00 | Apache 2.0 | GGUF, solo gguf-xla |
| `openai/gpt-oss-20b` (base) | 20,9B | no disponible | 94,82 % ACC en el mismo protocolo (bf16) | Apache 2.0 | Pesos originales, amplio soporte de runtimes |
| Sonda lineal sobre características congeladas del base | 20,9B (congelado) | no disponible | 94,78 % ACC en el mismo protocolo | Apache 2.0 | Requiere extracción de características |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Incompatibilidad con llama.cpp y Ollama: ambos rechazan el archivo por los tensores `govmask.*`; el único runtime documentado es `gguf-xla`.
- Los tensores cuantizados por `llama-quantize` incluyen dimensiones finales de tamaño 1 que hay que eliminar manualmente antes de cargar.
- El módulo JEPA utilizado durante el entrenamiento no está incluido en el archivo distribuido.
- El autor reconoce que los adaptadores no aportan mejora medible frente a una sonda lineal sobre el modelo base en AG News; el resultado solo demuestra ausencia de olvido.
- La evaluación se limita a tres tareas binarias de AG News con la identidad de tarea dada en test; no hay evidencia de generalización a otras tareas ni de uso generativo.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe específico de este checkpoint.
- El repositorio tiene 0 descargas y 0 likes, y no consta pipeline declarado en el Hub; se trata de un artefacto experimental sin validación externa.
- Aunque la licencia es Apache 2.0, el uso comercial no está avalado por ninguna evaluación de robustez o seguridad publicada.

## Enlaces

- Hugging Face: https://huggingface.co/frankmorales2020/gpt-oss-20b-gov-mask-jepa-q8-gguf
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Runtime gguf-xla: https://github.com/frank-morales2020/gguf-xla
