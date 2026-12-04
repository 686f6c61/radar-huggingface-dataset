# JojO043456/azoo-s03-GGUF

## Resumen

azoo-s03-GGUF es una cuantización Q4_K_M del modelo Qwen2.5-Coder-7B-Instruct tras fusionarle el adaptador LoRA "azo'o s03" desarrollado por Synergieloc (autor: Assou Gbedjagni). Se publica en el repositorio de Hugging Face JojO043456 y está pensada para evaluación técnica local no comercial. El modelo base es un transformer decoder-only de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) de Alibaba Cloud, especializado en código y publicado bajo licencia Apache 2.0; el adaptador añade un ajuste fino con rango 64 y alpha 128 sobre todas las proyecciones lineales.

El interés de esta ficha es doble: por un lado, documenta una variante comunitaria de un modelo de código ampliamente utilizado; por otro, ilustra un caso de licencia híbrida poco habitual, con términos personalizados (LicenseRef-S) que restringen la redistribución y el uso comercial alojado. La model card advierte explícitamente de que no se han publicado benchmarks ni evaluaciones de seguridad reproducibles para esta cuantización fusionada, por lo que cualquier uso en producción debe ir precedido de validación propia.

El contexto, los idiomas y las capacidades heredadas corresponden al modelo base Qwen2.5-Coder-7B-Instruct, si bien la model card solo declara inglés y francés como idiomas soportados. El archivo GGUF ocupa 4.683.074.208 bytes (4,68 GB) y está pensado para inferencia local con herramientas compatibles como Ollama o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5 soporta hasta 32.768 tokens, pero la model card no lo confirma para esta variante) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | Ingles, frances |
| Licencia | synergieloc-azoo-s03-evaluation (LicenseRef-S); base Apache 2.0 |
| Formato de pesos | GGUF (azoo-s03-q4_k_m.gguf) |
| Tamano del archivo | 4.683.074.208 bytes (4,68 GB) |
| SHA-256 | af5a075d2cb8832b2e70305512dd81d35d377dfd9c4c3ce6315804f83c7ed764 |
| Modelo base | Qwen/Qwen2.5-Coder-7B-Instruct |
| Adaptador | LoRA rank 64, alpha 128, todas las proyecciones lineales |
| Pasos de entrenamiento | 678 pasos en dos epocas (segun notas del autor) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-Coder-7B-Instruct: un transformer decoder-only denso con atención por causalidad estándar, diseñado por Alibaba Cloud para tareas de generación y razonamiento sobre código. Sobre ese modelo se aplicó un adaptador LoRA de rango 64 y alpha 128 que afecta a todas las proyecciones lineales, entrenado durante 678 pasos repartidos en dos épocas. Posteriormente, los pesos fusionados se convirtieron a formato GGUF y se cuantizaron a Q4_K_M.

No se detalla en la información disponible la composición del dataset de entrenamiento del adaptador, ni si hubo fases de RLHF o DPO, ni el número de tokens utilizados. Tampoco se documentan innovaciones técnicas propias más allá de la fusión del adaptador y la cuantización. La model card indica que no existe una evaluación pública reproducible de benchmarks ni de seguridad para esta variante fusionada, lo que limita la caracterización objetiva del ajuste.

## Capacidades

- Generación de texto y código: hereda del modelo base Qwen2.5-Coder-7B-Instruct la capacidad de completar, explicar y refactorizar código en múltiples lenguajes de programación.
- Razonamiento sobre código: resolución de problemas algorítmicos y tareas de depuración.
- Conversación multi-turno: el pipeline declarado es text-generation con etiqueta conversational.
- Soporte multilingüe: la model card declara inglés y francés; no se confirman otros idiomas en esta variante.
- Tool calling / function calling: no confirmado explícitamente en la información proporcionada para esta variante (el modelo base lo soporta, pero la model card no lo detalla).
- Modo thinking: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles (el modelo base es solo texto).
- Ejecución local: compatible con herramientas de inferencia GGUF como Ollama o llama.cpp.

## Casos de uso

- Evaluación técnica local de la variante: cargar el GGUF en Ollama o llama.cpp para comparar cualitativamente las respuestas del adaptador frente al modelo base en tareas de código, dado que no hay benchmarks publicados.
- Asistencia a la programación en entornos de escritorio: usar el modelo cuantizado para autocompletado y explicación de fragmentos de código en un IDE con integración local, aprovechando el tamaño de 4,68 GB.
- Generación de tests unitarios: pedir al modelo que produzca casos de prueba para funciones existentes en inglés o francés, con revisión humana posterior.
- Traducción técnica inglés-francés en contextos de desarrollo: el modelo declara ambos idiomas y puede emplearse para traducir documentación técnica o comentarios de código, siempre con verificación.
- Prototipado de pipelines de CI/CD con revisión de código: integrar el modelo en un paso de análisis estático asistido para sugerir correcciones, teniendo en cuenta que el tool calling no está confirmado.
- Docencia y formación en programación: generar explicaciones paso a paso de algoritmos en un entorno controlado y sin conexión, adecuado por su despliegue local y su licencia de evaluación no comercial.
- Experimentación con adaptadores LoRA: servir como caso de estudio de fusión de adaptadores sobre Qwen2.5-Coder y de conversión a GGUF para investigadores interesados en el flujo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no existe una evaluación pública reproducible ni de rendimiento ni de seguridad para esta cuantización fusionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 4,68 GB; con overhead de contexto y caché KV, se recomienda al menos 6-8 GB de VRAM para contextos cortos. La model card advierte que el tamaño del archivo por sí solo no garantiza que quepa en 8 GB de VRAM a cualquier longitud de contexto.
- GPU recomendadas: no hay datos específicos publicados. Por tamaño, una RTX 3060 de 12 GB, RTX 4070, RTX 4090 o GPUs de datacenter (A100, H100) pueden alojarlo con holgura; en GPUs de 8 GB puede requerir reducir el contexto o descargar capas a CPU.
- Cabe en GPU de consumo: probablemente sí en modelos con 8 GB o más, con limitaciones de contexto; no confirmado oficialmente.
- Opciones de despliegue: Ollama (la model card incluye un ejemplo de Modelfile), llama.cpp y cualquier runtime compatible con GGUF. vLLM y TGI no se mencionan para esta variante.
- Latencia y throughput: no disponibles; dependen de la máquina y de la longitud de contexto, según la propia model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| azoo-s03-GGUF (esta ficha) | 7,6 B | No disponible | synergieloc-azoo-s03-evaluation (no comercial para evaluación local) | GGUF Q4_K_M | Fusion de LoRA sobre Qwen2.5-Coder-7B-Instruct; sin benchmarks publicados |
| Qwen2.5-Coder-7B-Instruct | 7,6 B | Hasta 32.768 tokens (modelo base) | Apache 2.0 | Safetensors, GGUF, AWQ, GPTQ | Modelo base oficial, con benchmarks publicados por Alibaba |
| DeepSeek-Coder-6.7B-Instruct | 6,7 B | 16.384 tokens (modelo base) | Licencia propia de DeepSeek (uso comercial permitido con condiciones) | Safetensors, GGUF | Alternativa comunitaria popular para código |
| CodeLlama-7B-Instruct | 6,7 B | 16.384 tokens | Llama 2 Community License | Safetensors, GGUF | Modelo de Meta para código, con restricciones de uso |

La comparación directa de rendimiento no es posible porque esta variante no publica benchmarks; las cifras del modelo base Qwen2.5-Coder-7B-Instruct sí están disponibles en su repositorio oficial, pero no se reproducen aquí al no formar parte de la información proporcionada.

## Limitaciones y advertencias

- Ausencia de benchmarks: no hay evaluación pública reproducible de rendimiento ni de seguridad para la cuantización fusionada; el comportamiento puede diferir del modelo base.
- Licencia restrictiva: los términos synergieloc-azoo-s03-evaluation permiten evaluación técnica local no comercial; el uso comercial alojado se ofrece por separado por Synergieloc, y la redistribución de los pesos fusionados o servicios alojados competidores requiere licencia adicional.
- Atribución obligatoria: la model card remite a LICENSE-Qwen y NOTICE para la atribución del modelo base (Apache 2.0) y los cambios realizados.
- Riesgo de alucinación: inherente a los modelos de lenguaje; la model card recomienda revisar el código y las salidas consecuentes antes de usarlas.
- Idiomas limitados: solo se declaran inglés y francés; el rendimiento en castellano no está garantizado.
- Contexto no confirmado: la longitud de contexto efectiva de esta variante no se documenta; a mayor contexto, mayores requisitos de memoria.
- Sesgos: no se documentan evaluaciones de sesgo; se heredan los del modelo base y los del dataset del adaptador, no descrito.
- Producción: la combinación de licencia restrictiva y falta de validación desaconseja su uso directo en producción sin revisión legal y técnica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JojO043456/azoo-s03-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Licencia del adaptador: LICENSE (referenciada en el repositorio, LicenseRef-S)
- Atribución del modelo base: LICENSE-Qwen y NOTICE (incluidos en el repositorio)
- No se han encontrado en la búsqueda web papers, blogs, repositorios de código ni demos adicionales asociados a esta variante.
