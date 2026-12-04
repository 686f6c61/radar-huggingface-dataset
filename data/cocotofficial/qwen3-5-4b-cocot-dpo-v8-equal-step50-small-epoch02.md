# cocotofficial/Qwen3.5-4B-CoCoT-DPO-v8-equal-Step50-Small-Epoch02

## Resumen

Qwen3.5-4B-CoCoT-DPO-v8-equal-Step50-Small-Epoch02 es un ajuste fino por DPO (Direct Preference Optimization) del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario cocotofficial. No se trata de un modelo de propósito general, sino de un "codificador de escenas visuales": recibe imágenes RGB de referencia y genera código de escena en Three.js que un lector separado utiliza para responder preguntas de razonamiento espacial. El checkpoint parte del modelo CoCoT v8-equal Step 50 y se ha entrenado durante dos épocas (30 actualizaciones del optimizador).

El modelo conserva la arquitectura del Qwen3.5-4B original (transformer multimodal con torre de visión y pipeline image-text-to-text), con 5.174.964.736 parámetros reales según los pesos en safetensors, lo que lo sitúa en la franja de 5B pese a la denominación comercial "4B". La licencia es Apache 2.0 y los pesos se distribuyen en un único archivo safetensors de 10,4 GB en el repositorio.

Su relevancia es acotada: se trata de un experimento de investigación con 31 descargas y 0 likes en el momento de la consulta, orientado a pipelines de razonamiento espacial que combinan generación de código Three.js con un módulo lector. No está pensado como asistente conversacional general ni como modelo de producción listo para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5-4B |
| Parametros totales | 5.174.964.736 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo único, 10,4 GB de repositorio) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-4B, un transformer multimodal con pipeline image-text-to-text: una torre de visión que codifica las imágenes RGB de referencia y un decodificador de lenguaje que genera la secuencia de código Three.js. El ajuste se realiza sobre el checkpoint CoCoT v8-equal Step 50 mediante DPO (Direct Preference Optimization) con parámetros completos ("full-parameter DPO"), no con adaptadores LoRA. El entrenamiento comprende dos épocas, equivalentes a 30 actualizaciones del optimizador, lo que indica un ajuste corto y de baja intensidad sobre el modelo de partida.

La innovación técnica no está en la arquitectura, sino en el uso: el modelo actúa como generador de representaciones de escena en código (Three.js) que después consume un lector separado para responder preguntas espaciales. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset de preferencias ni si hubo etapas adicionales de RLHF más allá del DPO. El autor publica el SHA-256 del archivo de pesos (`7a2bb7993c4b5d400b46851300b2fa1b814cce2706973905ae05bff5a20f0821`) para verificación de integridad.

## Capacidades

- Generación de código Three.js a partir de imágenes RGB de referencia, orientada a construir escenas 3D que representen la información espacial de la imagen.
- Razonamiento espacial indirecto: el modelo no responde preguntas espaciales directamente, sino que produce la escena que un lector posterior utiliza para responderlas.
- Procesamiento de entrada multimodal image-text-to-text, heredado del Qwen3.5-4B base.
- Ajuste por preferencias (DPO) para alinear la generación de escenas con los criterios del dataset CoCoT.
- Soporte de tool calling, function calling, agentes multi-paso, modo thinking, visión avanzada o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card está en inglés y no se documentan idiomas.

## Casos de uso

- Investigación en razonamiento espacial: el modelo genera la escena Three.js que un lector separado consulta para responder preguntas sobre relaciones espaciales en imágenes; encaja en pipelines de evaluación de benchmarks de spatial reasoning.
- Generación de escenas 3D a partir de fotografías: dado un conjunto de imágenes RGB de referencia, produce código de escena reutilizable en visores web basados en Three.js.
- Prototipado de sistemas de pregunta-respuesta visual con representación intermedia: sustituye la respuesta directa por una escena estructurada, lo que facilita la inspección y depuración del razonamiento.
- Reproducción de experimentos CoCoT: sirve como checkpoint intermedio (epoch 2) para comparar el efecto del DPO en la calidad de las escenas generadas frente al modelo Step 50 de partida.
- Docencia y experimentación con DPO multimodal: al ser un ajuste corto (30 pasos) con pesos completos y licencia Apache 2.0, es útil para estudiar el impacto del DPO en modelos de ~5B con torre de visión.
- Base para nuevos ajustes: al conservar la arquitectura Qwen3.5-4B y publicarse en safetensors, puede servir de punto de partida para fine-tunings posteriores orientados a código 3D o razonamiento espacial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (bf16/fp16): aproximadamente 10-11 GB solo para los pesos de 5.174.964.736 parámetros, más el overhead de la torre de visión, el KV cache y activaciones; en la práctica se recomienda al menos 16 GB.
- Cuantización a 8 bits: alrededor de 5-6 GB de pesos, viable en GPUs consumer de 8-12 GB.
- Cuantización a 4 bits: alrededor de 3 GB de pesos, viable en GPUs de 6-8 GB, aunque no se documentan GGUF ni otros formatos cuantizados en el repositorio.
- GPUs recomendadas: A100 40 GB u H100 para inferencia en precisión completa con lotes grandes; RTX 4090 (24 GB) o RTX 3090 (24 GB) para precisión completa con lote pequeño; RTX 4080/4070 Ti (16 GB) para 8 bits.
- Despliegue: no se documentan opciones específicas; al ser un modelo con pipeline image-text-to-text basado en Qwen3.5, cabría esperar compatibilidad con transformers y, potencialmente, vLLM o TGI si soportan la arquitectura qwen3_5; llama.cpp/Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen3.5-4B-CoCoT-DPO-v8-equal-Step50-Small-Epoch02 | 5.174.964.736 | no disponible | Apache 2.0 | Generación de escenas Three.js para razonamiento espacial |
| Qwen/Qwen3.5-4B (base) | no disponible en la información | no disponible | no disponible en la información | Modelo multimodal general image-text-to-text |
| CoCoT v8-equal Step 50 | no disponible | no disponible | no disponible | Checkpoint previo al DPO de este mismo pipeline |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación se limita al enfoque y la licencia.

## Limitaciones y advertencias

- Modelo de nicho: no es un asistente general; su función está restringida a generar código Three.js a partir de imágenes para un lector separado, y su uso fuera de ese pipeline probablemente dé resultados pobres.
- Entrenamiento muy corto: solo 30 actualizaciones del optimizador en dos épocas, lo que limita la magnitud del ajuste por preferencias y aumenta el riesgo de que el DPO tenga un efecto marginal o inestable.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al checkpoint Step 50 ni frente al Qwen3.5-4B base.
- Idiomas no documentados: se desconoce el soporte multilingüe real; la model card está únicamente en inglés.
- Longitud de contexto no documentada: no se puede garantizar el manejo de imágenes o prompts largos.
- Riesgo de alucinación: como todo modelo generativo de código, puede producir escenas Three.js sintácticamente válidas pero espacialmente incorrectas, lo que propagaría errores al lector posterior.
- Sesgos: no documentados por el autor; al derivar de Qwen3.5-4B, hereda los sesgos del modelo base y del dataset de preferencias CoCoT, no descrito.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad de validar el modelo en producción recae en el integrador.
- Madurez: 31 descargas y 0 likes indican un artefacto de investigación sin validación comunitaria; conviene verificar el SHA-256 antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/cocotofficial/Qwen3.5-4B-CoCoT-DPO-v8-equal-Step50-Small-Epoch02
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
