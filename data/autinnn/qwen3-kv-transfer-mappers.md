# autinnn/qwen3-kv-transfer-mappers

## Resumen

`autinnn/qwen3-kv-transfer-mappers` no es un modelo de lenguaje al uso, sino una colección de mapeadores lineales entrenados para transferir la caché KV entre modelos de la familia Qwen3 de distinto tamaño. La idea, tomada del trabajo de Heo et al. sobre transferencia de caché KV entre modelos de una misma familia, consiste en traducir la caché KV generada por un modelo pequeño (por ejemplo Qwen3-0.6B) al formato que espera un modelo mayor (Qwen3-1.7B, 4B u 8B), de modo que el modelo grande pueda responder sin ejecutar su propia fase de prefill.

El repositorio lo publica el usuario autinnn como artefacto complementario de la implementación `github.com/autinn/kv-transfer`, y contiene cuatro ficheros `torch.save` con los `state_dict` de las clases `KVMapper`: tres mapeadores con top-k = 8 (0.6B→1.7B, 1.7B→4B, 4B→8B) y uno con k = 1 (0.6B→1.7B). Cada mapeador es una regresión ridge ajustada en forma cerrada por cada capa destino y cabeza KV.

Su relevancia es práctica: si la transferencia funciona con una retención razonable de calidad, se puede reutilizar el prefill de un modelo barato para alimentar a uno caro, reduciendo el coste computacional de la fase de prefill en despliegues con prompts largos. Los números publicados muestran una retención del 89-95 % en HellaSwag, lo que indica que la aproximación es útil pero no gratuita en calidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mapeadores lineales (regresión ridge) sobre caché KV de transformers Qwen3 |
| Parámetros totales | No aplica (no es un modelo de lenguaje); tamaño de fichero 0.24-2.4 GB en fp32 |
| Parámetros activos | No aplica |
| Longitud de contexto | No disponible (la calibración usa secuencias de 1.024 tokens) |
| Tipos de cuantización | No disponible (ficheros en fp32) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | `torch.save` de `state_dict` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

Cada mapeador transforma la caché KV de un modelo Qwen3 origen al espacio del modelo destino mediante una regresión ridge ajustada en forma cerrada. Para cada capa y cabeza KV del modelo destino se seleccionan las k capas origen más predictivas mediante una sonda de una sola capa, y se usan las 8 cabezas KV de cada capa origen como features. Las claves se mapean con RoPE eliminado y se vuelven a aplicar para el modelo destino; las claves y los valores eligen sus capas origen de forma independiente.

Los datos de calibración son 500 secuencias de 1.024 tokens de FineWeb-Edu (`sample-10BT`, semilla 0), conservando uno de cada cuatro tokens, lo que da 128.000 observaciones por cabeza. El ajuste usa λ = 0.01 escalado por la varianza media de las features, con intercepto no penalizado, y se resuelve a partir de `XᵀX` / `XᵀY` calculados en streaming. Los ficheros incluidos cubren los pares 0.6B→1.7B (k = 1 y k = 8), 1.7B→4B (k = 8) y 4B→8B (k = 8); el mapeador 14B→32B mencionado en el repositorio no está incluido.

## Capacidades

- Traducción de caché KV de Qwen3-0.6B a Qwen3-1.7B (versiones k = 1 y k = 8).
- Traducción de caché KV de Qwen3-1.7B a Qwen3-4B (k = 8).
- Traducción de caché KV de Qwen3-4B a Qwen3-8B (k = 8).
- Reutilización de prefill: el modelo destino puede responder sin ejecutar su propia fase de prefill.
- Mapeo de claves con eliminación y reaplicación de RoPE específica del modelo destino.
- Selección independiente de capas origen para claves y para valores.
- No soporta tool calling, agentes, visión ni audio: no es un modelo generativo, sino un artefacto de infraestructura.

## Casos de uso

- Reducción del coste de prefill en producción: con prompts largos, ejecutar el prefill en Qwen3-0.6B y transferir la caché a Qwen3-8B evita el prefill del modelo grande, que es la fase más costosa en cómputo para contextos extensos.
- Enrutado en cascada con presupuesto variable: un sistema puede empezar con el modelo pequeño y, si la consulta requiere más calidad, transferir la caché al modelo grande sin repetir el procesamiento del prompt.
- Evaluación de la técnica de transferencia KV: los ficheros permiten reproducir los experimentos del repositorio `kv-transfer` con el script `scripts/07_eval_tasks.py` y las configuraciones `configs/qwen3_*.yaml`.
- Investigación sobre representaciones internas de Qwen3: los mapeadores permiten estudiar qué capas y cabezas KV de un modelo pequeño son más predictivas para un modelo mayor de la misma familia.
- Prototipado de servidores de inferencia con caché compartida: útil para experimentar con arquitecturas de serving que separan prefill y decode entre modelos de distinto tamaño.
- Docencia y experimentación con RoPE: el pipeline de eliminar y reaplicar RoPE en las claves sirve como ejemplo práctico de cómo se manipula la caché KV en transformers con atención rotatoria.
- No es adecuado para generación de texto directa, clasificación, extracción de información ni ninguna tarea de NLP estándar: requiere el código de `kv-transfer` y un modelo Qwen3 base para funcionar.

## Benchmarks y rendimiento

Resultados publicados en la model card (HellaSwag, 10.042 preguntas de validación, zero-shot, `acc_norm`):

| Par | k | Mapeado / standalone | Retención | R² clave / valor (held-out) |
|---|---:|---:|---:|---:|
| Qwen3-0.6B → 1.7B | 1 | 0.5384 / 0.6031 | 89.3 % | 0.643 / 0.534 |
| Qwen3-0.6B → 1.7B | 8 | 0.5563 / 0.6031 | 92.2 % | 0.710 / 0.592 |
| Qwen3-1.7B → 4B | 8 | 0.6325 / 0.6850 | 92.3 % | 0.707 / 0.574 |
| Qwen3-4B → 8B | 8 | 0.7156 / 0.7494 | 95.5 % | 0.752 / 0.642 |

La retención crece con el tamaño del par: el salto 4B→8B conserva el 95.5 % del rendimiento standalone, mientras que 0.6B→1.7B con k = 1 se queda en el 89.3 %. El mapeador 14B→32B, con un 97.8 % de retención según el repositorio, no está incluido en este repositorio de Hugging Face.

## Requisitos de hardware

- Almacenamiento: 11.8 GB en total para el repositorio; cada mapeador ocupa entre 0.24 GB (k = 1) y 2.4 GB (k = 8) en fp32.
- VRAM: depende del modelo Qwen3 base que se cargue junto al mapeador; los mapeadores en sí son pequeños en comparación con los pesos del modelo. Qwen3-0.6B cabe en cualquier GPU consumer moderna; Qwen3-8B requiere al menos 16 GB en fp16, más la caché KV y el mapeador.
- GPU recomendadas: RTX 4090 o A100/H100 para los pares que incluyen Qwen3-4B y Qwen3-8B; para el par 0.6B→1.7B basta con una GPU consumer de gama media.
- Despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma nativa; requiere el repositorio `github.com/autinn/kv-transfer` y PyTorch. La carga debe hacerse con `weights_only=False` porque los ficheros contienen diccionarios de Python.
- Latencia y throughput: no disponibles. El ahorro esperado proviene de evitar el prefill del modelo destino, pero no se publican mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

No hay modelos comparables directos en Hugging Face: se trata de un artefacto de investigación, no de un modelo de lenguaje. La comparación relevante es con la alternativa de no usar mapeadores, es decir, ejecutar el prefill en el modelo destino:

| Enfoque | Calidad (HellaSwag 4B→8B) | Coste de prefill | Dependencias |
|---|---|---|---|
| Prefill en Qwen3-8B (standalone) | 0.7494 | Prefill completo en el modelo grande | Solo transformers |
| Transferencia desde Qwen3-4B (k = 8) | 0.7156 (95.5 %) | Prefill en el modelo pequeño + mapeo lineal | `kv-transfer` + PyTorch |
| Transferencia desde Qwen3-0.6B (k = 8) | 0.5563 sobre 1.7B (92.2 %) | Prefill en el modelo pequeño + mapeo lineal | `kv-transfer` + PyTorch |

Frente a otras técnicas de reutilización de caché (prompt caching, prefix caching), la transferencia entre modelos distintos es la única que permite cambiar de tamaño de modelo sin repetir el prefill, a costa de una pérdida de calidad medible.

## Limitaciones y advertencias

- Solo cubre la familia Qwen3 y los pares concretos publicados; no es genérico a otros modelos ni a otros tamaños.
- La retención de calidad no es del 100 %: entre el 4.7 % y el 10.7 % de rendimiento se pierde según el par, lo que puede ser inaceptable en tareas sensibles.
- El mapeador 14B→32B mencionado en el repositorio no está incluido.
- Los ficheros son `torch.save` con diccionarios de Python y requieren `weights_only=False`; solo deben cargarse ficheros de confianza, ya que esto permite ejecución de código arbitrario.
- No hay información sobre licencia, idiomas ni sesgos: al no ser un modelo generativo, los sesgos proceden del modelo Qwen3 subyacente, no del mapeador.
- La calibración usa solo FineWeb-Edu en inglés con secuencias de 1.024 tokens; el comportamiento con contextos mucho más largos o con otros dominios no está validado.
- No se han publicado mediciones de latencia, throughput ni consumo de memoria en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/autinnn/qwen3-kv-transfer-mappers
- Implementación de referencia: https://github.com/autinn/kv-transfer
- Paper citado (Heo et al., *Cross-Model KV Cache Transfer in LLM Families*): https://arxiv.org/html/2608.03893v1
- Dataset de calibración FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
