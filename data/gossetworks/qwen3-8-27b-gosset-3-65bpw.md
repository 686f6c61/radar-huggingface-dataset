# GossetWorks/Qwen3.8-27B-Gosset-3.65BPW

## Resumen

Gosset-3.65BPW es una cuantización del modelo Qwen3.8-27B publicada por GossetWorks, un perfil independiente que aplica una técnica propia de compresión basada en retículos E8 (empaquetado "gosset-packed") en lugar de los esquemas habituales de cuantización por bloques. El resultado ocupa 13,8 GB en disco y está pensado para ejecutarse en GPUs de 16 GB de VRAM, un objetivo agresivo para un modelo cuyo nombre sugiere 27.000 millones de parámetros. La ficha técnica del repositorio declara 5.235.410.416 parámetros reales en los tensores safetensors, cifra que no coincide con el "27B" del nombre y que conviene tratar con cautela.

El modelo base es Qwen/Qwen3.8-27B, una variante de la familia Qwen3 con capacidades vision-language según los tags del repositorio. Al tratarse de una cuantización y no de un modelo entrenado desde cero, sus capacidades heredan las del original, mientras que su calidad final depende de la fidelidad de la compresión. El acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.

Su relevancia actual es doble. Por un lado, explora una vía alternativa de cuantización (retículos E8) frente a GGUF/AWQ/GPTQ. Por otro, promete llevar un modelo multimodal de gran tamaño a hardware de consumo, algo que interesa a desarrolladores que quieren probar modelos Qwen3 sin infraestructura de datacenter. La ausencia de benchmarks publicados en la información disponible obliga a validar empíricamente cualquier uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, tag `qwen3_5`); multimodal visión-lenguaje según tags |
| Parámetros totales | 5.235.410.416 (según safetensors); el nombre del repo indica 27B |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 3,65 bits por peso, esquema propietario "gosset-packed" con retículos E8 |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base Qwen; requiere revisión) |
| Formato de pesos | safetensors (empaquetado gosset-packed) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer de la familia Qwen3. La cuantización de GossetWorks no modifica la topología de la red: reempaqueta los pesos en una representación de 3,65 bits por peso usando retículos E8, una estructura de empaquetado denso de esferas que en teoría reduce el error de reconstrucción frente a cuantizaciones escalares por bloque al mismo número de bits. El repositorio incluye los tags `quantization`, `e8-lattice` y `gosset-packed`, que confirman este enfoque.

No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, ni sobre si se aplicaron fases de RLHF o DPO. Tampoco hay detalles publicados sobre el procedimiento exacto de cuantización (calibración, granularidad de grupo, tratamiento de capas sensibles como las de atención o las de proyección visual). Dado que el número de parámetros declarado en safetensors (5.230 millones) difiere notablemente del "27B" del nombre, existe una discrepancia no resuelta que el autor no documenta en la información disponible.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen3.8-27B.
- Procesamiento de imágenes y texto (visión-lenguaje) según los tags del repositorio; no confirmado con documentación adicional.
- Generación de código y matemáticas, asumiendo las capacidades típicas de la familia Qwen3.
- Soporte de tool calling y function calling: no confirmado en la información disponible, aunque es habitual en Qwen3.
- Razonamiento multi-paso y uso como agente: no confirmado explícitamente.
- Capacidades multilingües: no disponibles; los idiomas no están declarados.
- Modo "thinking" (etiquetas think): no confirmado para esta variante.

## Casos de uso

- Pruebas de modelos Qwen3 en estaciones de trabajo con GPU de 16 GB: la cuantización permite cargar un modelo de la familia Qwen3 en una RTX 4080 o 4090 sin recurrir a offloading agresivo, ideal para prototipado rápido.
- Evaluación comparativa de esquemas de cuantización: investigadores que quieran medir la degradación de un modelo Qwen3 cuantizado a 3,65 bits con retículos E8 frente a GGUF Q4_K_M o AWQ de 4 bits en tareas de razonamiento.
- Desarrollo de asistentes multimodales locales: si se confirma la capacidad visión-lenguaje, puede usarse para describir imágenes, extraer texto de capturas o responder preguntas sobre documentos escaneados en entornos sin conexión.
- Generación de código en local para equipos pequeños: un modelo Qwen3 en 13,8 GB permite autocompletado y revisión de código en máquinas de desarrollo sin depender de APIs externas.
- Investigación sobre compresión de modelos: el empaquetado E8 es un caso de estudio útil para papers sobre cuantización de bajo bit-width y su impacto en la perplejidad.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en hardware propio, encaja en flujos donde los datos no pueden salir de la organización, siempre que se valide la calidad tras la cuantización.
- Fine-tuning ligero o adaptadores: no recomendado directamente sobre los pesos empaquetados; requeriría de-cuantizar primero, lo que anula la ventaja de tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 14-16 GB con la cuantización de 3,65 BPW incluida en el repo (13,8 GB de pesos más overhead de activaciones y KV cache).
- GPU recomendadas: RTX 4080 (16 GB), RTX 4090 (24 GB), RTX 5090, A100 40 GB, H100; en GPUs de 16 GB el margen es ajustado y depende de la longitud de contexto.
- Cabe en GPU de consumo: sí, en modelos con 16 GB o más, según el objetivo declarado del autor (`16gb-gpu`).
- Opciones de despliegue: el formato `gosset-packed` no es estándar; no se garantiza compatibilidad con vLLM, llama.cpp, Ollama o TGI sin un convertidor específico. Verificar si el autor publica scripts de carga o conversión a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GossetWorks/Qwen3.8-27B-Gosset-3.65BPW | 5.235 M declarados (nombre: 27B) | no disponible | safetensors gosset-packed | other (gated) | Hugging Face, acceso restringido |
| Qwen/Qwen3.8-27B (base) | 27B (según nombre) | no disponible | safetensors | Qwen (revisar) | Hugging Face |
| Cuantizaciones GGUF Q4_K_M de Qwen3 | ~27B | según base | GGUF | según base | Hugging Face, amplia comunidad |
| Cuantizaciones AWQ/GPTQ 4-bit de Qwen3 | ~27B | según base | safetensors | según base | Hugging Face |

La comparativa directa con benchmarks no es posible por falta de datos publicados. La ventaja del modelo de GossetWorks es el tamaño reducido (13,8 GB) y su orientación a 16 GB de VRAM; la desventaja es el formato no estándar y la ausencia de validación pública.

## Limitaciones y advertencias

- Discrepancia entre el nombre (27B) y los parámetros reales en safetensors (5.235 M): verificar antes de asumir capacidades del modelo base.
- Cuantización a 3,65 bits: degradación esperable en tareas sensibles a precisión (matemáticas, código, razonamiento largo) frente al modelo original en BF16.
- Formato `gosset-packed` no estándar: puede requerir código propio del autor para cargar los pesos; riesgo de incompatibilidad con tooling habitual.
- Acceso restringido (gated): hay que aceptar condiciones en Hugging Face y la licencia "other" puede imponer restricciones comerciales heredadas del modelo base Qwen.
- Idiomas y contexto no declarados: no se puede garantizar soporte multilingüe ni ventanas largas sin pruebas.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la compresión de pesos.
- Sin benchmarks publicados: no hay evidencia objetiva de calidad; se recomienda evaluar en el dominio de uso antes de producción.
- Autor independiente con pocas descargas (265) y likes (2): menor soporte comunitario y menor probabilidad de correcciones rápidas.
- Posibles sesgos heredados del modelo base Qwen3, no documentados en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/GossetWorks/Qwen3.8-27B-Gosset-3.65BPW
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
