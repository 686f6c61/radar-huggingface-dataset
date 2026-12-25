# frank8465/Agent-Venus-35BA3B-radiance2-bf16

## Resumen
Agent-Venus-35BA3B-radiance2-bf16 es una conversión en formato radiance (fichero `.rad`) del modelo de tipo mezcla de expertos (MoE) inclusionAI/Agent-Venus-35BA3B. Publicado por el usuario frank8465 en Hugging Face, empaqueta el checkpoint original a la revisión `f24ab44072b4ab86b52c4c4ea2d2571aaf64b403` sin recetas ni cuantización adicional, conservando todos los tensores en BF16.

El artefacto está orientado a inferencia en inventario AMD mediante ROCm, con soporte explícito para el objetivo `gfx1151`, y la librería radiance 2.12.0 como único motor compatible: no se puede cargar ni en llama.cpp/GGUF ni en safetensors. El contenedor incorpora el tokenizador y la plantilla de chat del checkpoint original, y ocupa 105,85 GiB (113.660.071.936 bytes), un tamaño coherente con un modelo MoE de 35B parámetros en precisión BF16.

Por su licencia Apache 2.0, el peso y el tamaño del repo (113,7 GB), el modelo es relevante para investigadores que necesitan reproducir el checkpoint de agentes visuales de inclusiónAI en infraestructura AMD con exactitud numérica (sin pérdida de cuantización) y para quienes quieran evaluar el impacto del formato radiance en el despliegue de modelos multimodales grandes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos); el checkpoint base no detalla capas o diseño interno en la información disponible |
| Parámetros totales | 35B aproximados (según el ID `35BA3B` del checkpoint base); no disponible cifra exacta desglosada |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | ninguno en el contenedor: todos los pesos en BF16; no se admite GGUF ni safetensors |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | radiance `.rad` (fichero único `agent-venus-35ba3b-bf16.rad`, 113.660.071.936 bytes, SHA256 `b0799ce9595070fbf3e159782e4a85f6ef2797d3a986c0b61fe2d012162f7701`) |

## Arquitectura y entrenamiento
El modelo base es inclusionAI/Agent-Venus-35BA3B, un MoE multimodal (pipeline `image-text-to-text`) orientado a tareas de agente. Este contenedor no modifica la arquitectura ni reentrena: empaqueta el checkpoint a la revisión fijada `f24ab44072b4ab86b52c4c4ea2d2571aaf64b403` en el formato radiance 2.x, conservando todos los tensores en BF16. El contenedor incluye 22.148 tensores en BF16, sin expertos protegidos (todos los expertos enrutados permanecen en BF16) y con la tabla de n-gramas PLE del checkpoint intacta en BF16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, fases de RLHF/DPO ni innovaciones técnicas internas del checkpoint base (atención lineal, decodificación especulativa, etc.). El motor necesario es radiance 2.12.0 (hash de imagen `sha256:492916619739d14bfa5fb972c5e6a87f0d8e0637e65044f7b3daf2873d4460e8`).

## Capacidades
- Generación de texto multimodal: la pipeline es `image-text-to-text`, por lo que el modelo recibe imagen y texto y produce texto.
- Razonamiento de agente: el checkpoint se denomina "Agent-Venus", lo que indica un uso previsto en flujos de agente, aunque la información disponible no detalla tool calling ni function calling.
- Modo razonamiento (thinking): no se menciona en la información disponible; no hay etiquetas think referenciadas.
- Idiomas: inglés únicamente según el campo `language` de la model card.
- Visión: soporte de entrada de imagen declarado por la pipeline `image-text-to-text`.
- No se documentan capacidades de audio, vídeo, código o matemáticas específicas en la información disponible.

## Casos de uso
- **Investigación en infraestructura AMD**: cargar el `.rad` con radiance 2.12.0 sobre ROCm y objetivo gfx1151 para reproducir el checkpoint base sin cuantización, útil para validar el rendimiento de kernels ROCm frente al original.
- **Evaluación de agentes multimodales**: ejecutar tareas de agente con entrada de imagen y texto usando exactamente los pesos BF16 del checkpoint base, sin alteraciones por cuantización, como línea base en estudios comparativos.
- **Reproducción de resultados**: fijar la revisión del checkpoint (`f24ab44072b4ab86b52c4c4ea2d2571aaf64b403`) y el SHA256 del fichero para garantizar reproducibilidad exacta en experimentos de investigación.
- **Desarrollo sobre `gfx1151` (APU/GPUs AMD de gama específica)**: el tag `gfx1151` indica compatibilidad objetivo con esa arquitectura, permitiendo probar inferencia multimodal local en plataformas AMD que no ofrecen soporte GGUF/safetensors estándar en el pipeline del autor.
- **Pipeline de imagen-a-texto**: procesar lotes de imágenes con preguntas textuales y generar descripciones o respuestas en inglés, integrándose en radiance como servidor de inferencia.
- **Base para derivados experimentales**: al ser compatible con la librería radiance, sirve como punto de partida para quienes quieran cuantizar o adaptar posteriormente el modelo a formatos más ligeros (aunque este contenedor concreto no soporta GGUF).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- **VRAM estimada**: 105,85 GiB solo de pesos BF16; con activaciones, KV cache y buffers de imagen se requiere por encima de 110 GiB, lo que exige GPU con al menos 120-128 GiB o inferencia multi-GPU.
- **GPU recomendadas**: GPUs AMD con arquitectura ROCm y capacidad equivalente a MI250/MI300 (128-192 GiB HBM); el tag `gfx1151` restringe el uso a objetivos ROCm compatibles.
- **¿Cabe en consumer GPU?**: no en una única GPU de consumo; 105,85 GiB supera ampliamente los 24 GiB de una RTX 4090 o el rango de las APUs `gfx1151` (que requieren memoria compartida y paginación, con degradación significativa).
- **Opciones de despliegue**: solo radiance 2.12.0 (y posteriores compatibles con el formato `.rad`). No es compatible con vLLM, llama.cpp, Ollama, TGI ni safetensors en el estado actual del repositorio.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B (base) | ~35B (MoE) | no disponible | safetensors (checkpoint original) | Apache 2.0 | Hugging Face (inclusionAI) |
| Agent-Venus-35BA3B-radiance2-bf16 | ~35B (MoE) | no disponible | `.rad` (BF16) | Apache 2.0 | Hugging Face (frank8465) |
| Alternativas equivalentes | no disponible | no disponible | no disponible | no disponible | no disponible |

La única diferencia documentada entre el base y esta conversión es el formato y el motor de ejecución; no hay datos de rendimiento comparativo.

## Limitaciones y advertencias
- **Restricción de formato**: el contenedor `.rad` solo carga en radiance; no funciona con GGUF, safetensors, vLLM, llama.cpp ni Ollama, por lo que no sirve para servicios de inferencia estándar sin conversión previa (no documentada).
- **Idioma**: exclusivamente inglés; no hay soporte multilingüe ni castellano.
- **Licencia**: Apache 2.0, permite uso comercial y modificación con atribución; no se especifican restricciones adicionales en la información disponible.
- **Tamaño y hardware**: 105,85 GiB en BF16 hacen inviable el despliegue en GPUs de consumo y en la mayoría de configuraciones RTX; requiere memoria HBM de gama alta o multi-GPU.
- **Dependencia de versión**: fijado a radiance 2.12.0 con hash de contenedor concreto; versiones distintas pueden no cargar el fichero.
- **Sin cuantización**: al mantener todos los pesos en BF16, no hay opciones de reducir VRAM sin cuantizar fuera de este contenedor.
- **Riesgo de alucinación y sesgos**: no se han documentado en la model card del autor; se aplican los del checkpoint base, cuyos detalles no están en la información proporcionada.
- **Repositorio sin descargas ni likes**: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación comunitaria.

## Enlaces
- Hugging Face del contenedor: https://huggingface.co/frank8465/Agent-Venus-35BA3B-radiance2-bf16
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Licencia: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/main/LICENSE
