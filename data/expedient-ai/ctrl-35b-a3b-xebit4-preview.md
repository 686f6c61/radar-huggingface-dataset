# expedient-ai/CTRL-35B-A3B-XeBit4-Preview

## Resumen

CTRL-35B-A3B-XeBit4-Preview es una cuantización de 4 bits del modelo CTRL-35B-A3B, un mixture of experts (MoE) de la familia Qwen4 afinado para responder preguntas sobre historia documentada a partir de registros fechados. El modelo base parte de Qwen4-35B-A3B y ha sido post-entrenado por expedient-ai; esta variante concreta ha sido empaquetada por el mismo autor en el formato XeBit4 de Sergio Barrientos para ejecutarse en GPUs Intel Arc Pro (arquitectura Xe2) mediante el motor xe-serve.

Se trata de un preview de la época 1 (epoch 1) del entrenamiento, conservado como referencia; la versión final se publica por separado como expedient-ai/CTRL-35B-A3B. La relevancia de esta ficha radica en que demuestra un pipeline de cuantización específico para hardware Intel Arc, con pesos rotados con Hadamard, escalas de grupo 16 y empaquetado para las unidades matriciales Xe2, algo poco habitual en el ecosistema, dominado por CUDA.

El modelo declara 35B parámetros totales y 3B activos por token, con una ventana de contexto de 1M tokens y capacidades de visión-lenguaje según la model card. No obstante, el recuento real de parámetros en safetensors es de 6.374.827.171, lo que sugiere que el repositorio contiene únicamente un subconjunto de tensores (proyecciones densas re-cuantizadas) y no el modelo completo, o que el dato de 35B se refiere al modelo base. Esta discrepancia debe tenerse en cuenta al evaluar el artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) basada en Qwen4-35B-A3B, con atención lineal y atención completa, hyper-connections y cabeza MTP; cuantización XeBit4 (Hadamard rotado, escalas grupo 16, empaquetado para Xe2) |
| Parametros totales | 35B declarados en la model card; 6.374.827.171 en safetensors del repo (subconjunto de tensores) |
| Parametros activos | 3B por token (declarado) |
| Longitud de contexto | 1M tokens (declarado) |
| Tipos de cuantizacion | XeBit4: 4 bits en todas las proyecciones y expertos cuantizados, grupo 16, ~4,3 bits por peso; tabla n-gram PLE en INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (XeBit), más `ngram_int8_row128.bin` (tabla n-gram PLE INT8) y manifiesto SHA-256 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen4 con 35B parámetros totales y 3B activos por token. La model card menciona atención lineal y atención completa distribuidas en capas (30 capas con atención lineal y 10 con atención completa según el desglose de módulos re-cuantizados), hyper-connections, una cabeza MTP (multi-token prediction) y una cabeza draft para decodificación especulativa. Incluye además una tabla n-gram PLE (probablemente "positional language embedding" o similar) en INT8 que se mantiene idéntica a la del modelo base.

El post-entrenamiento de CTRL se centra en responder preguntas sobre historia documentada a partir de registros fechados; la model card cita datos de Arete y Propaganda_Eval de Nous Research. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset. Esta variante XeBit4 se construye a partir del checkpoint XeBit4 de Sergio Barrientos para Qwen4-35B-A3B: se re-cuantizan 250 proyecciones densas (in_proj_qkv, in_proj_z y out_proj de la atención lineal en 30 capas; q/k/v/o_proj de la atención completa en 10 capas; y gate/up/down_proj del experto compartido en 40 capas) a partir de los pesos CTRL, con el mismo ancho de bits, bloque Hadamard de 128 y semilla de signo 101. El resto de tensores (expertos enrutados, router, hyper-connections, cabeza MTP, cabeza draft y tabla n-gram) se copian byte a byte del checkpoint de Sergio. Una diferencia relevante: las 250 proyecciones re-cuantizadas usan la búsqueda de escalas propia del formato sin calibración, mientras que las originales de Sergio se resolvieron con GPTQ sobre texto de calibración; el coste de esta diferencia no está medido.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento sobre historia documentada y registros fechados (objetivo principal del post-entrenamiento CTRL).
- Capacidades de visión-lenguaje según la model card del modelo base (banner y descripción mencionan "vision-language mixture of experts").
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y cronologías.
- Decodificación especulativa nativa mediante cabeza MTP (`--mtp-k 1` en xe-serve).
- Servidor compatible con la API de OpenAI en xe-serve (`serve --port 8000`).
- Paralelismo de tensor (`--tp 2`) para repartir el modelo entre dos GPUs Arc.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Consulta histórica asistida: el modelo está post-entrenado para responder preguntas sobre historia documentada a partir de registros fechados, por lo que encaja en asistentes de archivo, hemeroteca o divulgación histórica que requieran citar cronologías concretas.
- Procesamiento de corpus documentales largos: con 1M tokens de contexto puede ingerir actas, correspondencia o expedientes completos y responder preguntas transversales sin trocear el documento.
- Despliegue en estaciones de trabajo con GPUs Intel Arc: el formato XeBit4 y xe-serve permiten ejecutar un MoE de 35B en hardware Arc Pro B50/B60/B65/B70, una alternativa a las soluciones CUDA para entornos con hardware Intel.
- Servicio de inferencia compatible con OpenAI: mediante `xe-serve serve` se puede exponer el modelo en el puerto 8000 y conectarlo a clientes existentes que hablen la API de OpenAI, facilitando la integración en aplicaciones ya desplegadas.
- Investigación en cuantización para Xe2: el repositorio documenta el proceso de re-cuantización, los hashes por tensor y las comprobaciones de reconstrucción (cosine 0.996), lo que lo convierte en material de referencia para estudiar el impacto de la cuantización sin calibración frente a GPTQ.
- Prototipado con decodificación especulativa: la cabeza MTP integrada permite medir latencia y throughput con `--mtp-k 1` en una sola GPU Arc Pro B70 (186,1 tok/s reportados para el modelo base), útil para evaluar viabilidad antes de pasar a producción.
- Evaluación de sesgos en contenido histórico: al estar orientado a registros fechados y citar Propaganda_Eval, puede emplearse en estudios sobre cómo distintos modelos tratan propaganda y narrativas históricas, siempre con supervisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son de eficiencia y reconstrucción, medidos sobre el modelo base por Sergio Barrientos:

| Metrica | Valor | Contexto |
|---|---|---|
| Divergencia KL WikiText-2 vs BF16 | 0,0708 | Modelo base Qwen4-35B-A3B XeBit4, xe-serve v0.3.1 |
| Throughput | 186,1 tok/s | Una Arc Pro B70, MTP-1, xe-serve v0.3.1 |
| Reconstruccion de pesos empaquetados | cosine 0,996 | Verificación de los tensores de Sergio frente a Qwen4 base |
| Coste de re-cuantizacion sin calibracion | no medido | Las 250 proyecciones densas re-cuantizadas |

## Requisitos de hardware

- VRAM estimada: el repo ocupa 42,4 GB en total, de los cuales 21,6 GB son el decodificador XeBit (safetensors) y 20,8 GB la tabla n-gram INT8. La tabla puede sustituirse por la versión de 9,5 GB de Sergio (`--ngram-path`), reduciendo el total a unos 31 GB.
- GPU recomendadas: Intel Arc Pro B50, B60, B65 y B70 (arquitectura Xe2). El motor xe-serve está diseñado específicamente para estas GPUs.
- Configuración multi-GPU: `--tp 2` permite repartir el modelo entre dos GPUs Arc.
- RAM del host: 8-16 GB suficientes si se usa streaming de la tabla n-gram desde NVMe (`--ngram-residency auto`, opción por defecto).
- Cabe en GPU de consumo: no disponible para GPUs de consumo convencionales (NVIDIA/AMD); el formato XeBit4 es específico de las unidades matriciales Xe2.
- Opciones de despliegue: xe-serve v0.3.1 o superior (build propio con `install.sh`), servidor OpenAI-compatible incluido. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 186,1 tok/s en una Arc Pro B70 con MTP-1 (dato del modelo base, mismas opciones de motor). No se ha medido aún en hardware Intel por parte de Expedient para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| CTRL-35B-A3B-XeBit4-Preview | 35B totales / 3B activos (6,37B en safetensors del repo) | 1M | XeBit4 (safetensors) | Apache-2.0 | Intel Arc Xe2 |
| Qwen4-35B-A3B-XeBit4 (SergiioB) | 35B / 3B | 1M | XeBit4 | Apache-2.0 | Intel Arc Xe2 |
| CTRL-35B-A3B-Preview (BF16) | 35B / 3B | 1M | safetensors BF16 | Apache-2.0 | GPU genéricas |
| CTRL-35B-A3B-GGUF-Preview | 35B / 3B | 1M | GGUF | Apache-2.0 | CPU/GPU genéricas |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento de estos modelos entre sí. La comparativa se limita a parámetros, contexto, formato, licencia y hardware objetivo.

## Limitaciones y advertencias

- Es un preview de la época 1 (epoch 1); el checkpoint final lo reemplazará y este quedará como revisión etiquetada.
- No ha sido ejecutado en hardware Intel por Expedient: la velocidad y la calidad en Arc están pendientes de verificación.
- Las 250 proyecciones densas re-cuantizadas usan búsqueda de escalas sin calibración, a diferencia de las de Sergio resueltas con GPTQ; el impacto en calidad no está medido.
- El recuento real de parámetros en safetensors (6,37B) no coincide con los 35B declarados, lo que indica que el repositorio contiene un subconjunto de tensores; conviene verificar la integridad antes de desplegar.
- Riesgo de alucinación en contenido histórico: el modelo responde sobre registros fechados, pero no se documenta ningún mecanismo de citación o verificación de fuentes.
- Sesgos conocidos: no disponible en la información proporcionada; la model card cita Propaganda_Eval, lo que sugiere conciencia del problema, pero sin resultados publicados.
- Idiomas soportados: no disponible; no se garantiza un comportamiento correcto fuera del inglés o de los idiomas vistos en el post-entrenamiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen4-35B-A3B y de los checkpoints XeBit de Sergio Barrientos; conviene revisar ambas licencias.
- Dependencia de hardware y software muy específicos: requiere GPUs Intel Arc Xe2 y xe-serve v0.3.1+, lo que limita la portabilidad frente a formatos GGUF o safetensors estándar.
- El servidor admite `--max-concurrent 8`; no se documentan límites de concurrencia superiores ni comportamiento bajo carga sostenida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit4-Preview
- Modelo base (BF16): https://huggingface.co/expedient-ai/CTRL-35B-A3B-Preview
- Versión final: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- Colección CTRL: https://huggingface.co/expedient-ai
- GGUF: https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF-Preview
- MLX 4-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-Preview
- MLX 8-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-8bit-Preview
- NPU Q4_0: https://huggingface.co/expedient-ai/CTRL-35B-A3B-NPU-Preview
- XeBit3.6m: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit3.6m-Preview
- XeBit3: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit3-Preview
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint XeBit4 de Sergio Barrientos: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit4
- Tabla n-gram reducida: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE-Table
- Motor xe-serve: https://github.com/SergiioB/xe-serve
- Código de empaquetado: https://github.com/SergiioB/vllm-hf-int4-g16-xpu
