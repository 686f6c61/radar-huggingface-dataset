# Lemmy45/Qwen4-35B-A3B-langleak-mlfix-oQ8e-mtp

## Resumen

Qwen4-35B-A3B-langleak-mlfix-oQ8e-mtp es una fusión de pesos publicada por el usuario Lemmy45 sobre el modelo Qwen4-35B-A3B de Alibaba Qwen. No se trata de un entrenamiento nuevo, sino de un workaround para el problema documentado en el repositorio QwenLM/Qwen4 (issue #15): el modelo base intercala caracteres chinos y palabras en inglés en respuestas redactadas en otros idiomas, con independencia del runtime y de la cuantización empleada. La ficha del autor lo describe explícitamente como un parche de uso personal, apenas mantenido y compartido por si ahorra trabajo a terceros.

La receta consiste en tomar la versión ya cuantizada en 8 bits con decodificación especulativa MTP publicada por mlx-community (Qwen4-35B-A3B-oQ8e-mtp) e incrustar en los pesos dos adaptadores LoRA existentes que sus propios autores recomiendan cargar juntos: langleak-fix v1.0 de Baguvics, que actúa sobre las proyecciones de atención y de Gated DeltaNet, y Multilingual-Fix v3.2 de LPFchan, que solo toca la matriz de salida. El resultado es un modelo MLX de arquitectura MoE con 56.823.261.843 parámetros totales en safetensors (35B nominales, 3B activos) y un repositorio de 62,1 GB.

La relevancia es acotada pero concreta: ofrece una vía para desplegar Qwen4-35B-A3B en Apple Silicon con salida multilingüe limpia sin necesidad de gestionar LoRA en tiempo de ejecución. La evidencia aportada por el autor es un A/B ciego sobre 11 prompts en alemán con 3 respuestas cada uno, juzgado por un LLM, donde no aparecieron deslices de script foráneo en 0 de 33 respuestas, frente a 7 en el base y 6 en la fusión Ungarbled-v2 del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo qwen4_moe (tag del repo); incluye atención con Gated DeltaNet y decodificación especulativa MTP |
| Parametros totales | 56.823.261.843 (dato real de safetensors) |
| Parametros activos | 3B (denominación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (oQ8e), con decodificación especulativa MTP |
| Idiomas soportados | ru, uk, de, fr, es, hu, el, ar, he, hi, th, ko, ja, zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería mlx) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos derivada de Qwen4-35B-A3B, con 56.823 millones de parámetros totales y 3B activos por token. La arquitectura incorpora proyecciones de Gated DeltaNet, sobre las que actúa el adaptador langleak, y soporte de decodificación especulativa MTP (multi-token prediction), heredado de la versión mlx-community. El pipeline declarado es image-text-to-text, por lo que el modelo base admite entrada de imagen y texto.

No se ha entrenado nada en esta publicación. El proceso de construcción desquantizó, fusionó y recuantizó únicamente las 191 tensores que tocan los adaptadores, ubicados en los shards 5 y 6; el resto de archivos son idénticos byte a byte al modelo base. La matriz de salida (mlfix) recibió una rejilla nueva y conserva su delta casi exactamente, mientras que los 190 tensores del tronco (langleak) permanecen en la rejilla oQe del base, donde el error de redondeo de 8 bits es del orden del delta, de modo que solo parte de ese adaptador sobrevive a la fusión. Al estar los adaptadores incrustados en los pesos, el modelo se ejecuta como el base, con MTP pero sin soporte de LoRA en tiempo de ejecución.

## Capacidades

- Generación de texto y razonamiento en 15 idiomas: ruso, ucraniano, alemán, francés, español, húngaro, griego, árabe, hebreo, hindi, tailandés, coreano, japonés, chino e inglés.
- Entrada multimodal de imagen y texto, según el pipeline image-text-to-text declarado.
- Decodificación especulativa MTP integrada, que acelera la generación respecto a un decoding autoregresivo convencional.
- Salida multilingüe corregida: el objetivo declarado del merge es eliminar la intercalación de caracteres chinos y palabras inglesas en respuestas en otros idiomas.
- Capacidad de razonamiento y código heredada del modelo base Qwen4-35B-A3B (no se detalla en la información disponible).
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales en alemán, francés o español sobre Apple Silicon: la fusión elimina los deslices de script foráneo que el base introduce, lo que permite usar el modelo en atención al cliente multilingüe sin postprocesado de limpieza.
- Despliegue local en estaciones Mac con MLX: al estar los LoRA incrustados, se evita la gestión de adaptadores en runtime y se mantiene el consumo de memoria del base (~58 GB).
- Traducción y redacción multilingüe con control de idioma: útil en pipelines donde una fuga de caracteres chinos rompería el formato de salida o los validadores posteriores.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite extraer y resumir contenido de capturas o páginas escaneadas en varios idiomas.
- Generación asistida con decodificación especulativa: para aplicaciones interactivas que necesitan latencia baja, el MTP integrado reduce el coste por token frente a decodificación estándar.
- Evaluación comparativa de adaptadores: sirve como referencia reproducible para medir el efecto de langleak y mlfix sobre el base, ya que el autor documenta el método de fusión y el protocolo A/B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo aporta una evaluación cualitativa propia:

| Evaluación | Base | Ungarbled-v2 | Esta fusión |
|---|---|---|---|
| Respuestas con desliz de script foráneo (11 prompts en alemán, 3 respuestas cada uno, 33 totales) | 7 | 6 | 0 |
| Calidad global (juicio por LLM) | inferior | inferior | ligeramente superior |

El propio autor califica este resultado como una pista, no como una prueba. No hay datos de throughput ni de latencia publicados; solo se indica que el consumo de memoria y la tasa de aceptación del MTP coinciden con el base (~58 GB).

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~58 GB, según el autor, coincidiendo con el modelo base.
- Entorno probado: exclusivamente oMLX 0.8.6rc1 (motor MLX con MTP y Splash), en hardware Apple Silicon.
- Requiere Trust Remote Code, igual que el modelo base.
- No cabe en GPUs de consumo con 24 GB (RTX 4090) ni en Mac con menos de 64 GB de memoria unificada; encaja en equipos Apple con 64 GB o más.
- Opciones de despliegue: MLX a través de oMLX; otros runtimes no han sido probados por el autor.
- Latencia y throughput: no disponibles; el MTP mantiene la tasa de aceptación del base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta fusión (Lemmy45) | 56,8B totales / 3B activos | no disponible | 15 | Apache-2.0 | Hugging Face, MLX 8 bits |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales / 3B activos | no disponible | multilingüe (no detallado) | Apache-2.0 | Hugging Face |
| mlx-community/Qwen4-35B-A3B-oQ8e-mtp | 35B nominales / 3B activos | no disponible | multilingüe (no detallado) | Apache-2.0 | Hugging Face, MLX 8 bits |
| Lemmy45/Qwen4-35B-A3B-Ungarbled-v2-oQ8e-mtp | 35B nominales / 3B activos | no disponible | multilingüe (no detallado) | Apache-2.0 | Hugging Face, MLX 8 bits |

## Limitaciones y advertencias

- Proyecto de uso personal y apenas mantenido: el autor lo publica tal cual, sin garantías de soporte ni correcciones.
- Solo se ha probado con oMLX 0.8.6rc1; no hay validación en vLLM, llama.cpp, Ollama ni TGI.
- La fusión del adaptador langleak es parcial: los 190 tensores del tronco permanecen en la rejilla de 8 bits del base, donde el error de redondeo es comparable al delta, por lo que parte de la corrección se pierde.
- La evidencia de mejora proviene de un único A/B ciego con 11 prompts en alemán y juicio automático por LLM; no cubre el resto de los 14 idiomas declarados.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; se heredan los del modelo base Qwen4-35B-A3B.
- Longitud de contexto no especificada en la ficha.
- El muestreo recomendado es temperatura 1.0, top_p 0.95, top_k 20 y presence_penalty 0.0; ambos adaptadores se midieron sin penalización de presencia, y desviarse puede degradar la corrección multilingüe.
- Licencia Apache-2.0 en todos los componentes, con atribuciones recogidas en el archivo NOTICE; no se indican restricciones adicionales para uso comercial.
- El repositorio ocupa 62,1 GB, lo que exige espacio en disco y memoria unificada considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lemmy45/Qwen4-35B-A3B-langleak-mlfix-oQ8e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión MLX de referencia: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8e-mtp
- Adaptador langleak-fix LoRA v1.0 (Baguvics): https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Adaptador Multilingual-Fix LoRA v3.2 (LPFchan): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Fusión alternativa Ungarbled-v2: https://huggingface.co/Lemmy45/Qwen4-35B-A3B-Ungarbled-v2-oQ8e-mtp
- Issue de referencia QwenLM/Qwen4#15: https://github.com/QwenLM/Qwen4/issues/15
- Runtime oMLX: https://github.com/jundot/omlx
