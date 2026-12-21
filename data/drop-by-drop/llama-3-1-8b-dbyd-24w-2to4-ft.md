# Drop-by-Drop/Llama-3.1-8B-DbyD-24W-2to4-FT

## Resumen

Llama-3.1-8B-DbyD-24W-2to4-FT es una versión cuantizada del modelo Llama-3.1-8B de Meta, desarrollada por el grupo Drop-by-Drop (autores: Liza Babaoglu, Shuangyi Chen y Ashish Khisti). Su particularidad es que implementa una cuantización de precisión variable ("any-precision") mediante libros de códigos aditivos: un único checkpoint puede ejecutarse a 2, 3 o 4 bits por peso, y las precisiones menores son prefijos de las mayores, lo que permite cambiar de precisión en tiempo de ejecución sin recuantizar ni recargar el modelo.

El checkpoint ocupa 5,6 GB en el Hub y contiene 4.545.056.768 parámetros en los metadatos. La relevancia de esta técnica radica en que desacopla la precisión efectiva de los pesos del almacenamiento: se puede mantener cargado el modelo a 4 bits y bajar a 2 o 3 bits dinámicamente según la presión de memoria o el requisito de latencia, algo útil en despliegues con restricciones de VRAM variables.

El trabajo acompaña al artículo "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks", aceptado en ICLR 2027 (arXiv:2606.12876). La licencia es la Llama 3.1 Community License, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B, cuantizado con libros de códigos aditivos) |
| Parámetros totales | 4.545.056.768 (metadatos del Hub; modelo base de 8B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en la evaluación reportada; el modelo base Llama 3.1 soporta hasta 128K |
| Tipos de cuantización | 2, 3 y 4 bits por peso (conmutables en runtime); 4 libros de códigos aditivos, códigos de 8 bits, grupos de 8 pesos |
| Idiomas soportados | No disponible en la model card (heredados del modelo base Llama 3.1) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (librería transformers; requiere código de carga específico `hf.dbyd_hf`) |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.1-8B, un transformer decoder-only con RoPE y GQA. Sobre ese modelo base se aplica la cuantización Drop-by-Drop (DbyD): 4 libros de códigos aditivos con códigos de 8 bits y agrupación de 8 pesos, combinados con una rotación Block-Hadamard (bloque de 256, signos aleatorios) que reduce valores atípicos antes de cuantizar. La calibración se realiza sobre el conjunto de entrenamiento de WikiText-2 (1024 secuencias de 4096 tokens).

Tras la calibración capa por capa, se aplica un ajuste fino con Matryoshka KL en 2 y 4 bits. Esta etapa de fine-tuning es la que da nombre al sufijo "-FT" del checkpoint y busca que el modelo mantenga calidad razonable en las precisiones bajas sin degradar las altas. La propiedad clave del método es la estructura de prefijos: los bits de menor precisión son un subconjunto de los de mayor precisión, de modo que `set_bits(2)` o `set_bits(3)` cambia la precisión efectiva sin recargar pesos.

## Capacidades

- Generación de texto autoregresiva en inglés y otros idiomas del modelo base Llama 3.1.
- Razonamiento, código y matemáticas heredados de Llama-3.1-8B (la cuantización degrada estas capacidades de forma dependiente de la precisión elegida).
- Conmutación dinámica de precisión entre 2, 3 y 4 bits por peso en tiempo de ejecución mediante `model.set_bits()`.
- Compatible con el ecosistema transformers y con text-generation-inference (tag `text-generation-inference`).
- No se documentan capacidades de tool calling, agentes, visión ni audio específicas en la model card; las heredadas del base no están verificadas en esta versión cuantizada.

## Casos de uso

- Despliegue con VRAM limitada y calidad ajustable: cargar el checkpoint a 4 bits y bajar a 2 o 3 bits cuando la memoria disponible disminuya o cuando se priorice latencia sobre calidad, sin recargar el modelo.
- Servicio multi-tenant con SLA diferenciados: atender peticiones de baja latencia a 2 bits y peticiones de mayor calidad a 4 bits desde el mismo proceso y los mismos pesos en memoria.
- Investigación en cuantización: reproducir los resultados del artículo (perplejidad en WikiText-2 y C4 a 2, 3 y 4 bits) y comparar con métodos de referencia.
- Evaluación de técnicas de rotación y libros de códigos aditivos: usar el checkpoint como punto de partida para experimentos con Block-Hadamard y Matryoshka KL.
- Prototipado en GPUs de consumo: con 2 bits por peso el modelo cabe en GPUs de gama media, permitiendo pruebas locales antes de escalar a producción.
- Fine-tuning o adaptación posterior sobre la versión cuantizada: el checkpoint se distribuye en safetensors y es cargable con transformers, lo que facilita experimentos de adaptación (aunque la model card no documenta soporte de PEFT/LoRA sobre esta versión).

## Benchmarks y rendimiento

Perplejidad reportada por el autor (contexto 4096; menor es mejor):

| Bits | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 5.84 | 8.43 |
| 4 | 4.01 | 6.17 | 9.08 |
| 3 | 3.01 | 7.29 | 10.78 |
| 2 | 2.01 | 10.51 | 16.44 |

Los datos provienen de una única ejecución según el autor. No se han publicado en la información disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3 GB a 2 bits, 3,4 GB a 3 bits y 4,5 GB a 4 bits solo para pesos (4.545.056.768 parámetros × bits/8), más overhead de activaciones y KV cache para contexto de 4096 tokens.
- GPU recomendadas: A100, H100 o L40S para producción; el modelo cabe en GPUs de consumo como RTX 4090 (24 GB) con holgura en cualquier precisión, y en GPUs de 8-12 GB a 2-3 bits.
- Cabe en consumer GPU: sí, en RTX 4090, RTX 3090 y, a 2 bits, en GPUs de 8 GB.
- Opciones de despliegue: transformers con el código de carga `hf.dbyd_hf` del repositorio GitHub del proyecto; tag `text-generation-inference` y `endpoints_compatible` en el Hub. No se documenta soporte de llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-DbyD-24W-2to4-FT | 4,55B (metadatos) | 4096 evaluado (base 128K) | 2/3/4 bits conmutables | Llama 3.1 Community | Hugging Face (98 descargas) |
| Llama-3.1-8B (base) | 8B | 128K | FP16/BF16 | Llama 3.1 Community | Hugging Face |
| Cuantizaciones estándar de Llama-3.1-8B (p. ej. GPTQ/AWQ 4 bits) | 8B | 128K | 4 bits fija | Llama 3.1 Community | Hugging Face |

La ventaja diferencial del checkpoint DbyD frente a cuantizaciones de precisión fija es la conmutación de precisión sin recargar; no se dispone de comparativas de rendimiento frente a GPTQ o AWQ en la información proporcionada.

## Limitaciones y advertencias

- La perplejidad a 2 bits (10,51 en WikiText-2) es notablemente peor que la base (5,84); el uso a 2 bits implica una degradación de calidad significativa.
- Los resultados de perplejidad provienen de una única ejecución según el autor; no hay validación independiente publicada en la información disponible.
- La evaluación reportada usa contexto de 4096 tokens; el comportamiento con contextos más largos (hasta 128K del base) no está documentado para esta versión cuantizada.
- Requiere código de carga específico (`hf.dbyd_hf` del repositorio GitHub); no es un checkpoint estándar de transformers cargable con `AutoModelForCausalLM`.
- Licencia Llama 3.1 Community: restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); revisar los términos antes de producción.
- No se documentan sesgos específicos ni tasas de alucinación; hereda los del modelo base Llama-3.1-8B.
- El modelo base fue modificado mediante cuantización; el autor lo indica explícitamente en la model card.
- No se documenta soporte de tool calling, agentes ni multimodalidad en esta versión.

## Enlaces

- Hugging Face: https://huggingface.co/Drop-by-Drop/Llama-3.1-8B-DbyD-24W-2to4-FT
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Repositorio GitHub del método: https://github.com/liza-babaoglu/Drop-by-Drop
- Artículo (arXiv): https://arxiv.org/abs/2606.12876
