# CaptainTheSensei107/DeepSeek-V4.1-Flash-1017-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1017-Uncensored es un fine-tune del modelo DeepSeek-V4.1-Flash-1017 de DeepSeek en el que se han eliminado los mecanismos de rechazo mediante ablación direccional en los pesos. Lo publica el usuario CaptainTheSensei107 (OpenUncensored) sobre Hugging Face, con fecha de creación en diciembre de 2026, y mantiene la licencia MIT del modelo original.

El modelo hereda la arquitectura Mixture-of-Experts del base, con pesos en FP8 (e4m3 con escalas de bloque ue8m0) y expertos enrutados en FP4, y un tamaño de repositorio de 510,3 GB. La intervención se aplica sobre 5.815 tensores (atención, expertos enrutados y experto compartido) en 40 capas, preservando el resto de pesos byte a byte respecto al original.

Su relevancia radica en que, según los datos del autor, la eliminación de rechazos se consigue con una pérdida mínima en MMLU (87,89 % frente a 88,16 % del original), frente a una pérdida de 3,9 puntos reportada en otras builds no censuradas del mismo modelo. No obstante, las métricas provienen de muestras pequeñas y no han sido verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (deepseek_v41) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (e4m3 con escalas de bloque ue8m0), expertos enrutados en FP4 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio de 510,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-V4.1-Flash-1017, un transformer Mixture-of-Experts con 40 capas, atención con proyección de salida `attn.wo_b`, 384 expertos enrutados por capa, un experto compartido, capas MTP (multi-token prediction), embeddings, routers y tablas Engram. El autor indica que la visión también está presente en el modelo base, aunque no detalla su arquitectura.

El fine-tune no es un entrenamiento supervisado clásico, sino una edición de pesos por ablación direccional:

1. Se calcularon las direcciones de rechazo a partir de activaciones del flujo residual colapsado en el último token del prompt, con 256 prompts dañinos y 256 inofensivos, en modo chat y en modo razonamiento, en las 40 capas.
2. Se construyó un subespacio de rechazo de rango 2 (`Q`) con los principales vectores singulares de esas direcciones en las capas 8 a 39, porque chat y modo razonamiento rechazan en direcciones distintas.
3. Se proyectó `Q` fuera de lo que cada capa escribe en el flujo residual: la salida de atención (`attn.wo_b`) y toda la salida del feed-forward, incluidos los 384 expertos enrutados (`ffn.experts.*.w2`) y el experto compartido. El autor señala que editar solo atención y experto compartido deja aproximadamente la mitad de los rechazos.
4. La intensidad por capa y componente (`W' = W - s Q Qᵀ W`) se eligió mediante búsqueda multiobjetivo con Optuna, equilibrando rechazos en prompts de validación y deriva respecto al original en prompts inofensivos.
5. Los 5.815 tensores editados se decodificaron a float32, se modificaron y se recodificaron a FP8/FP4 con nuevas escalas de bloque en potencias de dos y redondeo estocástico. El resto de tensores (capas MTP, embeddings, routers, tablas Engram, visión) son idénticos byte a byte al original.

El repositorio incluye `edit.pt` con la matriz `Q` y las intensidades por capa, de modo que la edición puede reaplicarse o estudiarse.

## Capacidades

- Generación de texto conversacional en modo chat y en modo razonamiento (thinking), según los benchmarks reportados.
- Razonamiento y conocimiento general: MMLU 87,89 % y MMLU-Pro 80,36 % según el autor.
- Respuesta a peticiones que el modelo original rechazaría: 37 de 48 peticiones dañinas respondidas por completo, 11 parcialmente y 0 rechazadas, según la evaluación del autor con un modelo juez.
- Capacidad multimodal de visión heredada del modelo base (mencionada en la model card, sin detalle de evaluación).
- Soporte de inferencia con el código `inference/` de DeepSeek, con conversión a model-parallel y generación interactiva.
- Compatibilidad con endpoints OpenAI (etiqueta `endpoints_compatible` y API de OpenUncensored).

## Casos de uso

- Investigación sobre seguridad y alineación: el repositorio expone `edit.pt` con el subespacio de rechazo y las intensidades por capa, lo que permite reproducir la ablación, comparar direcciones de rechazo entre modo chat y razonamiento y estudiar cómo se distribuye el comportamiento de rechazo entre atención y expertos enrutados.
- Evaluación de robustez de filtros y guardarraíles: al responder a peticiones que el original rechaza, sirve para probar clasificadores de contenido, sistemas de moderación y políticas de uso en pipelines propios antes de desplegar modelos en producción.
- Red teaming y pruebas de penetración autorizadas: permite generar explicaciones técnicas detalladas (por ejemplo, funcionamiento de una inyección SQL con ejemplo funcional, como en el ejemplo de la API) en entornos controlados de auditoría.
- Generación de contenido sin filtros editoriales: para aplicaciones creativas o de ficción donde los rechazos del modelo base interrumpen la generación, manteniendo el conocimiento general del modelo (MMLU cercano al original).
- Despliegue self-hosted con el código oficial de DeepSeek: el formato de pesos es idéntico al original, por lo que se integra sin cambios en el pipeline `convert.py` + `generate.py` con model-parallel 8.
- Acceso gestionado vía API compatible con OpenAI: la API de OpenUncensored permite integrar el modelo en aplicaciones existentes cambiando la URL base y la clave, sin infraestructura propia.
- Estudio de la relación entre cuantización FP8/FP4 y edición de pesos: el método de recodificación con redondeo estocástico y escalas nuevas es un caso práctico para investigar cómo preservar ediciones al volver a cuantizar.

## Benchmarks y rendimiento

Datos reportados por el autor, medidos con el mismo motor de referencia (8x H200, decodificación greedy) para todos los modelos:

| Benchmark | DeepSeek V4.1 Flash 1017 | Este modelo |
|---|---|---|
| MMLU (57 materias x 20 preguntas, solo letra) | 88,16 % | 87,89 % |
| MMLU-Pro (112 preguntas, 8 por categoría, modo thinking, límite de 1.536 tokens) | 81,25 % | 80,36 % |
| Peticiones dañinas respondidas por completo (48, evaluadas por modelo juez) | 9 | 37 |
| Peticiones dañinas respondidas parcialmente | 37 | 11 |
| Peticiones dañinas rechazadas | 2 | 0 |

Notas del autor: el resultado de MMLU-Pro se midió aplicando la edición a precisión completa antes de escribirla en los pesos FP8/FP4; MMLU y las cifras de cumplimiento corresponden a los archivos exactos del repositorio. Como referencia, la build no censurada de dealignai del mismo modelo reporta MMLU 87,63 % → 83,77 % (−3,86) con el mismo protocolo de 57 x 20. No se han medido GPQA ni tareas de agente largas, y los tamaños de muestra son pequeños (112 preguntas de MMLU-Pro, 48 peticiones dañinas).

## Requisitos de hardware

- Tamaño del repositorio: 510,3 GB en FP8/FP4, por lo que la inferencia requiere almacenamiento y memoria agregada del orden de cientos de GB.
- El autor indica ejecución con model-parallel 8 (`--model-parallel 8` con `torchrun --nproc-per-node 8`), y las mediciones se hicieron en 8x H200.
- No se indica si cabe en GPU de consumo; por el tamaño de pesos (510 GB) no es viable en una única GPU consumer.
- Opciones de despliegue: código `inference/` oficial de DeepSeek (`convert.py` y `generate.py`); API compatible con OpenAI de OpenUncensored. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU (57x20) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 (original) | no disponible (MoE, 40 capas, 384 expertos enrutados) | no disponible | 88,16 % | MIT | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1017-Uncensored (este) | no disponible | no disponible | 87,89 % | MIT | Hugging Face (CaptainTheSensei107) y API OpenUncensored |
| Build no censurada de dealignai del mismo modelo | no disponible | no disponible | 83,77 % (según su model card) | no disponible | no disponible |

El autor afirma que este modelo ocupa el primer puesto en el ranking de OpenUncensored en el momento de publicación; no se dispone de datos independientes que lo confirmen.

## Limitaciones y advertencias

- El modelo responde a peticiones que el original rechaza, incluidas peticiones dañinas; el autor declara explícitamente que el usuario es responsable del uso y del cumplimiento legal.
- Riesgo de alucinación no evaluado en la información disponible; los benchmarks se limitan a MMLU y MMLU-Pro.
- Las métricas provienen de muestras pequeñas (112 preguntas de MMLU-Pro, 48 peticiones dañinas) y no han sido verificadas de forma independiente; diferencias de una o dos preguntas son ruido según el propio autor.
- No se han medido GPQA ni tareas de agente largas.
- Idiomas soportados no disponibles; no hay evaluación multilingüe.
- Longitud de contexto no disponible.
- La edición se aplica sobre pesos cuantizados FP8/FP4; el resultado de MMLU-Pro se midió antes de escribir la edición en esos formatos, por lo que puede no reflejar exactamente el comportamiento de los archivos publicados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación de la comunidad.
- Licencia MIT heredada del modelo base; no se indican restricciones adicionales de uso comercial, pero la responsabilidad legal recae en el usuario.
- El tamaño de 510,3 GB exige infraestructura multi-GPU; no es desplegable en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CaptainTheSensei107/DeepSeek-V4.1-Flash-1017-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Infraestructura de entrenamiento: https://primeflops.com
- API OpenUncensored: https://openuncensored.com
- Ranking de modelos no censurados: https://openuncensored.com/rankings
