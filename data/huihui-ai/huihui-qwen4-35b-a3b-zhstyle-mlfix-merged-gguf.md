# huihui-ai/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged-GGUF

## Resumen

Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged-GGUF es una distribucion cuantizada en formato GGUF de un modelo multimodal de tipo image-text-to-text derivado de la familia Qwen4-35B-A3B. Lo publica el colectivo huihui-ai, conocido por redistribuir y modificar modelos abiertos con fines experimentales. El modelo base es huihui-ai/Qwen4-35B-A3B-ZhStyle-MLFix-Merged, que a su vez se obtuvo fusionando dos LoRA sobre el modelo original Qwen/Qwen4-35B-A3B: una LoRA de correccion multilingue (LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA) y otra de estilo en chino (komeijishiki/Qwen4-35B-A3B-ZhStyle-LoRA).

El objetivo declarado de la fusion es corregir el problema de intrusiones aleatorias de ingles en las respuestas, un defecto observado en el modelo base, y reforzar el estilo de redaccion en chino. El autor indica explicitamente que no se trata de un modelo ablacionado, sino de una regeneracion mediante merge de LoRA. La nomenclatura "35B-A3B" sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, aunque el recuento de parametros del repositorio no esta verificado.

La relevancia actual de esta ficha es doble: por un lado, documenta una practica habitual en el ecosistema open source (fusion de LoRA para corregir sesgos de idioma y estilo); por otro, advierte de que el modelo se distribuye con las salvaguardas de seguridad reducidas y sin garantias para uso en produccion. El repositorio ocupa 211,8 GB y acumula 922 descargas y 2 likes en el momento de la consulta, lo que lo situa como un artefacto de nicho orientado a investigacion y pruebas controladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con mezcla de expertos, segun la nomenclatura A3B; detalles no disponibles |
| Parametros totales | 35B segun nomenclatura (recuento sin verificar) |
| Parametros activos | 3B segun nomenclatura (recuento sin verificar) |
| Longitud de contexto | 262.144 tokens (deducido del ejemplo de llama-cli con -c 262144) |
| Tipos de cuantizacion | GGUF, con al menos Q4_K_M (fichero dividido en 2 partes); otras variantes no disponibles |
| Idiomas soportados | No disponibles; el modelo base esta orientado a chino con correccion multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio tambien con pesos transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer multimodal con mezcla de expertos segun la convencion de nombres de la familia (35B totales, 3B activos). Sobre esa base se aplicaron dos LoRA: una de correccion multilingue para evitar la intrusion del ingles y otra de estilo en chino. El autor indica que la fusion modifica unicamente el lm_head y las capas inferiores, en concreto linear_attn.out_proj, self_attn.k_proj, self_attn.o_proj, self_attn.q_proj, self_attn.v_proj, mlp.gate y las proyecciones del experto compartido (down_proj, gate_proj, up_proj). La parte de expertos enrutados no se modifico.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo original. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia fusion de LoRA. La presencia de capas de atencion lineal (linear_attn) y de un experto compartido (shared_expert) sugiere un diseno hibrido dentro de la familia Qwen, pero no hay detalles publicados en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno, con pipeline declarado image-text-to-text.
- Procesamiento de imagenes y texto combinados (entrada multimodal), segun el pipeline_tag del repositorio.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4-35B-A3B, aunque no se documentan resultados especificos.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: el merge incorpora una LoRA de correccion multilingue, pero no se detallan los idiomas cubiertos.
- Estilo de redaccion en chino reforzado mediante la LoRA ZhStyle.
- Contexto largo de hasta 262.144 tokens segun el ejemplo de uso con llama.cpp.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre fusion de LoRA: el modelo sirve como caso de estudio reproducible para analizar como un merge de dos adaptadores corrige la intrusion de ingles y refuerza el estilo en chino, comparando salidas antes y despues de la fusion.
- Evaluacion de modelos multimodales en contexto largo: con 262.144 tokens de ventana, se puede usar para probar tareas de image-text-to-text que requieran documentos extensos o conversaciones prolongadas con imagenes intercaladas.
- Generacion de contenido en chino con estilo controlado: util en entornos de prueba para redactar textos con un registro estilistico concreto, aprovechando la LoRA ZhStyle.
- Pruebas de robustez y red-teaming: al tener las salvaguardas reducidas, es adecuado para estudiar comportamientos del modelo ante prompts adversarios en un entorno aislado.
- Despliegue local con llama.cpp: el formato GGUF y el ejemplo de llama-cli permiten ejecutar el modelo en estaciones de trabajo sin infraestructura de servidor, util para prototipado offline.
- Analisis de sesgos linguisticos: la correccion multilingue permite investigar como se comporta el modelo ante mezclas de idiomas y medir la tasa de intrusion de ingles.
- Benchmarking de cuantizacion: comparar la variante Q4_K_M frente a los pesos originales en tareas de generacion y vision para medir la perdida de calidad por cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. El repositorio ocupa 211,8 GB, pero el recuento de parametros no esta verificado y no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- La variante Q4_K_M se distribuye en dos ficheros GGUF; el tamano exacto de cada fichero no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponibles. Para un modelo de esta familia se requeriria normalmente hardware de centro de datos (A100, H100) o varias GPU consumer, pero no hay datos confirmados.
- Compatibilidad con GPU consumer: no confirmada.
- Opciones de despliegue: llama.cpp (documentado por el autor con llama-cli), y por extension otros runners compatibles con GGUF como Ollama o llama-cpp-python. vLLM y TGI no estan confirmados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged-GGUF | 35B (3B activos, sin verificar) | 262.144 tokens | Apache 2.0 | GGUF | Fusion de LoRA con salvaguardas reducidas |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B (3B activos, sin verificar) | No disponible en esta ficha | No disponible en esta ficha | No disponible | Modelo original sin las LoRA de estilo y correccion |
| huihui-ai/Qwen4-35B-A3B-ZhStyle-MLFix-Merged | 35B (3B activos, sin verificar) | No disponible en esta ficha | Apache 2.0 | Pesos transformers | Version sin cuantizar del mismo merge |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El filtrado de seguridad esta significativamente reducido, segun advierte el propio autor; puede generar contenido sensible, controvertido o inapropiado.
- No es adecuado para audiencias generales, menores ni aplicaciones que requieran alta seguridad.
- El autor recomienda uso exclusivo en investigacion, pruebas o entornos controlados, evitando produccion o aplicaciones comerciales de cara al publico.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan evaluaciones especificas de fidelidad.
- La correccion multilingue es una LoRA aplicada sobre el modelo base; no hay garantia de que elimine por completo la intrusion de ingles en todos los contextos.
- Solo se modificaron lm_head y determinadas capas; los expertos enrutados conservan el comportamiento del modelo original.
- Licencia Apache 2.0 permite uso comercial, pero las advertencias del autor sobre seguridad y responsabilidad legal deben tenerse en cuenta.
- No se dispone de informacion sobre sesgos conocidos, limitaciones de idioma concretas ni evaluaciones de robustez.
- El recuento de parametros no esta verificado; no se debe inferir el tamano de pesos ni la VRAM a partir de la nomenclatura.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged-GGUF
- Modelo base del merge: https://huggingface.co/huihui-ai/Qwen4-35B-A3B-ZhStyle-MLFix-Merged
- LoRA de correccion multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- LoRA de estilo en chino: https://huggingface.co/komeijishiki/Qwen4-35B-A3B-ZhStyle-LoRA
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ko-fi del autor: https://ko-fi.com/huihuiai
