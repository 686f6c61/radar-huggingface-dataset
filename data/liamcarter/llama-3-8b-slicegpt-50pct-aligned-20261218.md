# LiamCarter/Llama-3-8B-SliceGPT-50pct-aligned-20261218

## Resumen

Llama-3-8B-SliceGPT-50pct-aligned-20261218 es un checkpoint derivado de meta-llama/Meta-Llama-3-8B al que se ha aplicado poda estructurada mediante el metodo SliceGPT, con un objetivo de reducir el 50 % de los parametros del modelo original. El autor del repositorio es LiamCarter y el modelo se publica bajo la licencia llama3, heredada del modelo base.

El resultado es un modelo de aproximadamente 4.002 millones de parametros (una reduccion efectiva del 50,16 % respecto al Llama 3 8B original), lo que lo situa en la categoria de modelos de ~4B pensados para inferencia con menos memoria y computo. El checkpoint no se distribuye en formato estandar de pesos (safetensors o GGUF), sino como un state dictionary de SliceGPT junto con un fichero JSON de configuracion de recorte, lo que condiciona su proceso de carga.

Su relevancia radica en que permite evaluar el impacto de la poda estructurada de SliceGPT sobre Llama 3 8B en un punto de compresion agresivo (50 %), util para investigacion sobre eficiencia de inferencia y para comparar la degradacion de calidad frente al modelo denso original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), con poda estructurada SliceGPT |
| Parametros totales | 4.002.194.880 (reduccion del 50,1611 % respecto al base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3 8B soporta 8.192 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | llama3 |
| Formato de pesos | State dictionary de SliceGPT (.pt) + configuracion JSON de recorte (`Meta-Llama-3-8B_0.5674.json`) |

## Arquitectura y entrenamiento

El modelo parte de Meta-Llama-3-8B, un transformer decoder-only con atencion por grupos (GQA) y embeddings rotatorios (RoPE). Sobre esa arquitectura se aplica SliceGPT, un metodo de poda estructurada que elimina filas y columnas de las matrices de pesos (y ajusta los atajos residuales mediante transformaciones ortogonales) en lugar de podar pesos individuales, de modo que la reduccion se traduce en matrices mas pequenas y en un ahorro real de FLOPs y memoria.

Los datos concretos del proceso de poda son: objetivo del 50 %, reduccion efectiva del 50,1611 %, `native_ratio=0.5674` y round interval de 8. La carga requiere usar SliceGPT con sparsity 0,5674 y restaurar las dimensiones recortadas y los atajos residuales desde el JSON de configuracion antes de cargar el `.pt`. No se proporciona informacion sobre datos de entrenamiento, fine-tuning posterior, RLHF/DPO ni sobre el conjunto de calibracion empleado para la poda.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base Llama 3 8B.
- Razonamiento y respuesta a instrucciones en la medida en que lo permita el modelo base (el checkpoint es un derivado podado del modelo base, no un modelo instruct).
- Generacion de codigo y matematicas: capacidad esperable del modelo base, aunque degradada por la poda; no hay evaluacion publicada en la informacion disponible.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible; el modelo base Llama 3 8B no esta orientado a chat ni a uso de herramientas.
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma nativa.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Investigacion sobre poda estructurada: el checkpoint sirve como referencia reproducible para medir la degradacion de calidad de SliceGPT al 50 % sobre Llama 3 8B, comparando perplejidad y tareas downstream frente al modelo denso.
- Inferencia en entornos con VRAM limitada: al reducir los parametros a ~4B, cabe en GPUs consumer de gama alta (por ejemplo, RTX 4090) con cuantizacion, algo inviable para el 8B en configuraciones ajustadas de memoria.
- Despliegue en servidores de bajo coste: permite servir un modelo de la familia Llama 3 en GPUs de 16-24 GB con mayor margen de memoria para el contexto y el batch.
- Evaluacion de tecnicas de compresion: util como linea base en estudios comparativos entre SliceGPT, cuantizacion y destilacion para modelos de ~4B.
- Prototipado de pipelines de generacion de texto en research: para experimentos donde el coste por token importa mas que la calidad maxima del modelo.
- Benchmarking de latencia y throughput: permite medir la ganancia real de velocidad de SliceGPT frente al Llama 3 8B original en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (fp16/bf16) unos 8-9 GB solo de pesos para ~4.002M parametros; con cuantizacion a 8 bits ~4-5 GB y a 4 bits ~2,5-3 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) como opciones consumer viables.
- Cabe en GPU consumer: si, previsiblemente en RTX 4090, RTX 3090 y GPUs de 16 GB con cuantizacion; el proceso de carga depende de SliceGPT y no de un runtime estandar.
- Opciones de despliegue: la carga requiere el flujo de SliceGPT (state dictionary + JSON de configuracion); no se documenta compatibilidad directa con vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3-8B-SliceGPT-50pct-aligned-20261218 | 4.002M | No disponible (base: 8.192) | llama3 | HF (state dict SliceGPT) |
| meta-llama/Meta-Llama-3-8B | 8.000M | 8.192 | llama3 | HF (safetensors) |
| Llama 3.2 3B (referencia de tamano similar) | ~3.200M | 128K | llama3.2 | HF (safetensors) |
| Mistral 7B | ~7.200M | 32K | Apache 2.0 | HF (safetensors) |

La comparativa con modelos de ~4B no es directa porque este checkpoint es un derivado podado sin evaluacion publicada; la comparacion con Llama 3.2 3B y Mistral 7B es solo orientativa en cuanto a tamano y licencia.

## Limitaciones y advertencias

- La poda del 50 % implica una degradacion esperable de la calidad respecto al Llama 3 8B original; no hay evaluacion publicada que cuantifique esa perdida.
- El formato de pesos no es estandar (.pt + JSON de configuracion de SliceGPT), lo que dificulta su uso con herramientas habituales (llama.cpp, Ollama, vLLM) sin conversion previa.
- Es un derivado del modelo base, no un modelo instruct; no esta ajustado para seguir instrucciones ni para chat.
- Licencia llama3: el uso comercial esta sujeto a la Llama 3 Community License y a la politica de uso aceptable de Meta; conviene revisar los ficheros LICENSE, Notice y USE_POLICY.md del repositorio.
- Riesgo de alucinacion y sesgos: heredados del modelo base, sin mitigaciones documentadas.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.
- No se documenta el conjunto de calibracion usado en la poda, lo que limita la reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LiamCarter/Llama-3-8B-SliceGPT-50pct-aligned-20261218
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Ficheros de referencia en el repo: `provenance.json`, `SHA256SUMS`, `LICENSE`, `Notice`, `USE_POLICY.md`, `Meta-Llama-3-8B_0.5674.json`, `Meta-Llama-3-8B_0.5674.pt`
