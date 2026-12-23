# AtiRage128/gpt2-124m-radiance

## Resumen

GPT-2 124M — radiance container es una conversion a formato `.rad` en bf16 del modelo GPT-2 124M original de OpenAI, publicada por el usuario AtiRage128. No se trata de un modelo nuevo ni de un fine-tuning: es un reempaquetado del checkpoint `openai-community/gpt2` (fp32 safetensors) mediante la herramienta `rad-convert`, pensado para el motor de inferencia radiance.

El contenedor incluye 149 pesos en bf16 (aproximadamente 313 MiB), la receta de conversion `gpt2-bf16.recipe` y el `config.json` y `tokenizer.json` originales. La geometria es la de GPT-2 small: 12 capas, 768 dimensiones ocultas, 12 cabezas de atencion (head_dim 64), FFN de 3072, vocabulario de 50257 tokens y contexto de 1024 tokens con embeddings posicionales aprendidos (sin RoPE).

Su relevancia es acotada: sirve como banco de pruebas para el motor radiance y su plugin `gpt2_bf16`, no como alternativa competitiva a modelos generativos actuales. El modelo base es de 2019, con 124M de parametros y una ventana de contexto muy limitada, por lo que su uso en produccion es practicamente nulo fuera de experimentacion con el propio motor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2), 12 capas, 768 hidden, 12 heads (head_dim 64), FFN 3072, activacion `gelu_new`, embeddings posicionales aprendidos (sin RoPE) |
| Parametros totales | 124M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | bf16 (contenedor `.rad`); el checkpoint original esta en fp32 safetensors |
| Idiomas soportados | No disponible (el modelo base es principalmente ingles) |
| Licencia | MIT |
| Formato de pesos | `.rad` (contenedor radiance, 149 pesos, ~313 MiB) y safetensors fp32 en el modelo base |

## Arquitectura y entrenamiento

La arquitectura es la del GPT-2 original: transformer decoder-only con atencion causal, normalizacion pre-LayerNorm, embeddings posicionales aprendidos de 1024 filas y activacion `gelu_new`. No incorpora innovaciones posteriores como RoPE, SwiGLU, GQA o atencion lineal. El tokenizador es byte-level BPE con vocabulario de 50257 tokens.

No se ha realizado ningun entrenamiento adicional: el proceso es exclusivamente una conversion de formato. Segun la model card, `rad-convert` castea 51 de los pesos a bf16 para generar el contenedor `.rad`. No hay informacion sobre datos de entrenamiento, RLHF, DPO ni procesos de alineacion en la informacion proporcionada; se heredan las caracteristicas del GPT-2 124M original de OpenAI.

La unica innovacion tecnica destacable es de infraestructura, no de modelo: el fork `AtiRage128/radiance` (rama `gpt2`) anade el plugin de arquitectura `gpt2_bf16` y una fila de dispositivo `attn_paged` h64/gqa1 en `libr4d`, lo que permite ejecutar GPT-2 en GPU. El modelo no funciona en el radiance estandar.

## Capacidades

- Generacion de texto autoregresiva en ingles, con calidad propia de un modelo de 124M parametros de 2019.
- Razonamiento basico y continuacion de texto; sin modo de pensamiento ni capacidades de razonamiento extendido.
- Generacion de codigo muy limitada y poco fiable.
- Matematicas basicas, con alta tasa de error en operaciones multi-paso.
- Sin soporte de vision, audio ni multimodalidad.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles de forma fiable; el modelo base esta entrenado principalmente en ingles.
- Sin etiquetas think ni modos de razonamiento explicito.

## Casos de uso

- Pruebas de integracion del motor radiance: el contenedor sirve para validar el plugin `gpt2_bf16` y la fila `attn_paged` h64/gqa1 en `libr4d` sobre GPU, verificando que la conversion `.rad` carga y genera correctamente.
- Benchmark de rendimiento del motor: con ~1100 tok/s en modo greedy sobre una R9700, es util como carga de trabajo ligera para medir latencia y throughput del servidor radiance con `max-num-seqs: 2` y `max-model-len: 1024`.
- Desarrollo de herramientas de conversion: sirve como caso de referencia para probar `rad-convert` y el formato de receta (`gpt2-bf16.recipe`), comparando el contenedor bf16 con el checkpoint fp32 original.
- Educacion e investigacion sobre transformers: por su tamano (124M) y su arquitectura canonica, es adecuado para estudiar el funcionamiento interno de un decoder-only clasico, inspeccionar pesos y reproducir calculos de atencion.
- Generacion de texto de relleno o prototipado: en demos internas donde no se requiere calidad alta, puede generar continuaciones cortas en ingles con baja latencia.
- Validacion de pipelines de tokenizacion: el `tokenizer.json` byte-level BPE incluido permite probar flujos de preprocesado y detokenizacion sin cargar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento proporcionado es de inferencia: aproximadamente 1100 tok/s en modo greedy sobre una GPU R9700 con el fork de radiance y el plugin `gpt2_bf16`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 313 MiB para los pesos en bf16, mas overhead de KV cache y buffers; en la practica cabe en cualquier GPU con 1-2 GB libres.
- GPU recomendadas: cualquier GPU moderna; el autor reporta ~1100 tok/s greedy en una R9700. Tambien es viable en A100, H100, RTX 4090 y GPUs consumer de gama media.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 1 GB de VRAM.
- Opciones de despliegue: exclusivamente el servidor radiance con el fork `AtiRage128/radiance` (rama `gpt2`) y el plugin `gpt2_bf16`. No funciona en radiance estandar. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este contenedor `.rad`; el modelo base `openai-community/gpt2` si es compatible con esos motores en sus formatos originales.
- Latencia y throughput estimados: ~1100 tok/s greedy en R9700 segun el autor; no hay mas datos disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| GPT-2 124M radiance container (este) | 124M | 1024 | MIT | `.rad` bf16, requiere fork de radiance |
| openai-community/gpt2 | 124M | 1024 | MIT | safetensors fp32, ampliamente soportado |
| GPT-2 Medium | 355M | 1024 | MIT | safetensors, soportado en la mayoria de motores |
| GPT-2 Large | 774M | 1024 | MIT | safetensors, soportado en la mayoria de motores |

La comparativa se limita a variantes de la misma familia porque el contenedor es una conversion del GPT-2 124M original; en parametros, contexto y licencia es identico al modelo base, y la diferencia es unicamente el formato y el motor de ejecucion. No hay datos de benchmarks para comparar rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del GPT-2 original entrenado con WebText, incluyendo sesgos de genero, raza y estereotipos en las continuaciones.
- Riesgo de alucinacion: alto; un modelo de 124M sin alineacion moderna genera texto plausible pero frecuentemente incorrecto.
- Limitaciones de contexto: ventana maxima de 1024 tokens, fijada por la tabla de posiciones aprendidas; `max-model-len` esta capado a 1024 en la configuracion de radiance.
- Limitaciones de idioma: el modelo base esta entrenado principalmente en ingles; el rendimiento en castellano es pobre.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; el contenedor hereda la licencia del modelo base.
- Caveat de produccion: no funciona en radiance estandar; requiere el fork `AtiRage128/radiance` rama `gpt2` con el plugin `gpt2_bf16`. El autor describe el modelo como "toy" y advierte que el valor por defecto de `max-num-seqs` (256) es sobredimensionado, por lo que hay que declararlo explicitamente.
- Calidad insuficiente para tareas de produccion reales: 124M parametros y arquitectura de 2019 no compiten con modelos actuales en generacion, codigo ni razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AtiRage128/gpt2-124m-radiance
- Modelo base: https://huggingface.co/openai-community/gpt2
- Repositorio radiance: https://codeberg.org/StillDeadcode/radiance
- Fork con soporte GPT-2: https://codeberg.org/AtiRage128/radiance/src/branch/gpt2
