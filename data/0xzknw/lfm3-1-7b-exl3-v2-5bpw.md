# 0xzknw/LFM3-1.7B-EXL3-v2-5bpw

## Resumen

LFM3-1.7B-EXL3-v2-5bpw es una cuantizacion mixta de precision del modelo LiquidAI/LFM3-1.7B, publicada por el usuario 0xzknw. El modelo base, desarrollado por Liquid AI, es un modelo de generacion de texto y conversacion de aproximadamente 1.700 millones de parametros nominales (984.139.520 parametros de pesos completos segun los metadatos del Hub). Esta version aplica una receta de cuantizacion EXL3 (ExLlamaV3) con una media exacta de 5 bits por peso sobre 142 proyecciones cuantizadas.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino una cuantizacion optimizada del LFM3-1.7B orientada a reducir el espacio en disco y la memoria de inferencia manteniendo una fidelidad alta respecto al modelo original en FP32. El archivo completo ocupa 1.968.355.144 bytes (unos 2,0 GB) y representa 9,11 bits por parametro unico del modelo fuente con pesos atados. Es una opcion practica para desplegar LFM3 en GPUs de consumo con runtimes compatibles con EXL3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-1.7B; cuantizacion EXL3 de 142 proyecciones) |
| Parametros totales | 984.139.520 (parametros de pesos completos en metadatos del Hub); 1.465.909.248 pesos cuantizados en 142 proyecciones |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (ExLlamaV3), precision mixta 4/5/6/7 bits por matriz; media de 5,00 bits por peso; embedding en BF16 y head en FP16 |
| Idiomas soportados | no disponible (la evaluacion de fidelidad cubre prosa en frances e ingles, Python, matematicas y dialogos cortos) |
| Licencia | lfm-open-license-v1.0 (LFM Open License v1.0 de Liquid AI, con condiciones de uso comercial) |
| Formato de pesos | safetensors (empaquetado EXL3, requiere cargador compatible) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base LiquidAI/LFM3-1.7B (tipo de transformer, SSM o hibrido), ni los datos de entrenamiento originales. Lo que si se documenta es el proceso de cuantizacion: se cuantizaron 142 proyecciones con una asignacion de bits por matriz de 4/5/6/7 bits para 29/73/34/6 matrices respectivamente, lo que da una media exacta de 5 bits por peso sobre 1.465.909.248 pesos. El archivo incluye embedding en BF16, head separado en FP16, escalas y otros pesos.

La conversion se realizo con ExLlamaV3 1.6.9 sobre una GPU H100, aplicando sensibilidad por proyeccion, LDLQ bilateral con factores de salida de Fisher estimados y un ajuste final de escalas de entrada/salida mediante KL (128 pasos de AdamW, 4 x 1024 tokens por paso). Se conservan el tokenizador original y la plantilla de chat. La calibracion utilizo el corpus de calibracion de bartowski para LFM3, la obra Dumas de Project Gutenberg y el modulo pathlib de CPython v3.12.8.

## Capacidades

- Generacion de texto y conversacion (pipeline text-generation, etiqueta conversational).
- Razonamiento y codigo: la evaluacion de fidelidad cubre Python, matematicas y dialogos cortos, lo que indica soporte para estas tareas en el modelo base.
- Capacidades multilingues: la evaluacion incluye prosa en frances e ingles; no se detalla la lista completa de idiomas soportados.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Conserva el tokenizador original y la plantilla de chat del modelo base.

## Casos de uso

- Despliegue local en GPU de consumo: al ocupar unos 2,0 GB en disco y requerir un cargador EXL3, el modelo cabe en GPUs consumer con 6-8 GB de VRAM, lo que permite ejecutar LFM3-1.7B en equipos de escritorio con ExLlamaV3 o Trellis.
- Prototipado rapido de chatbots conversacionales: la plantilla de chat original se conserva, por lo que se puede integrar directamente en aplicaciones de conversacion multi-turno sin reentrenamiento.
- Generacion de codigo en entornos con recursos limitados: la evaluacion de fidelidad incluye Python, y el modelo puede usarse para autocompletado o generacion de fragmentos en pipelines ligeros donde no cabe un modelo mayor.
- Asistencia en matematicas y dialogos cortos: adecuado para tareas de razonamiento acotado en aplicaciones educativas o de soporte, segun los dominios evaluados.
- Evaluacion de tecnicas de cuantizacion: este checkpoint sirve como referencia practica para comparar recetas EXL3 (4 bpw, 4,49 bpw y 5 bpw) en terminos de KL y acuerdo top-1 frente al modelo en FP32.
- Investigacion sobre fidelidad de cuantizacion: los datos de validacion publicados (KL medio, acuerdo top-1 por dominio) permiten reproducir y auditar el impacto de la cuantizacion en un modelo de ~1,7B.
- Inferencia en servidores con GPU profesional: en H100 o A100 el modelo ocupa una fraccion minima de memoria, lo que permite alta concurrencia o batching para tareas de generacion de texto a escala.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (no benchmarks de tareas como MMLU o HumanEval) frente al modelo original en FP32, evaluadas con ExLlamaV3 1.6.9 sobre 18 extractos retenidos (12.656 posiciones):

| Checkpoint | KL medio (nats/token) | Acuerdo top-1 |
|---|---:|---:|
| 4 bpw | 0,072774 | 87,02% |
| 4,49 bpw | 0,043608 | 89,93% |
| v2 · 5 bpw | 0,011121 | 94,77% |

Comprobaciones adicionales sobre un pasaje bilingue separado (499 posiciones):

| Evaluacion vs fuente FP32 | KL medio (nats/token) | Acuerdo top-1 |
|---|---:|---:|
| Pasaje bilingue historico, ExLlamaV3 | 0,007463 | 94,79% |
| Mismo pasaje, Trellis 3.0.4 compilacion local en M5 | 0,007450 | 94,59% |

El autor advierte que el acuerdo top-1 con teacher forcing mide fidelidad de prediccion, no precision en tareas ni rendimiento en contexto largo. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,0 GB para los pesos (archivo de 1.968.355.144 bytes) mas overhead de contexto y runtime; el consumo real depende de la longitud de contexto y del batching.
- GPU recomendadas: la conversion se realizo en H100; por tamano, el modelo es apto para A100, H100, RTX 4090 y GPUs consumer con 6-8 GB de VRAM o mas.
- Cabe en GPU consumer: si, en tarjetas con al menos 6-8 GB de VRAM, siempre que el runtime soporte EXL3.
- Opciones de despliegue: Trellis (runtime del autor) y ExLlamaV3 (ambos con soporte de LFM3 y EXL3 MCG). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-EXL3-v2-5bpw (este) | 984.139.520 (metadatos Hub) | no disponible | KL 0,011121; top-1 94,77% vs FP32 | lfm-open-license-v1.0 | Hugging Face (0xzknw) |
| LFM3-1.7B-EXL3-4bpw | no disponible | no disponible | KL 0,072774; top-1 87,02% | lfm-open-license-v1.0 | Hugging Face (0xzknw) |
| LFM3-1.7B-EXL3-4.49bpw | no disponible | no disponible | KL 0,043608; top-1 89,93% | lfm-open-license-v1.0 | Hugging Face (0xzknw) |
| LiquidAI/LFM3-1.7B (base) | ~1,7B nominales | no disponible | referencia FP32 | lfm-open-license-v1.0 | Hugging Face (LiquidAI) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al ser una cuantizacion del modelo base, hereda los sesgos de este.
- Riesgo de alucinacion: no evaluado en la model card; las metricas publicadas miden fidelidad de prediccion, no correccion factual.
- Limitaciones de contexto o idioma: la longitud de contexto no se documenta; la evaluacion de fidelidad solo cubre frances, ingles, Python, matematicas y dialogos cortos, por lo que el rendimiento en otros idiomas es desconocido.
- Restricciones de licencia: aplica la LFM Open License v1.0 de Liquid AI, que incluye condiciones especificas para uso comercial; es necesario revisar el archivo LICENSE y el aviso de modificacion (NOTICE).
- Caveat de produccion: los pesos estan empaquetados en EXL3 y requieren un cargador compatible (Trellis o ExLlamaV3 con soporte LFM3 y EXL3 MCG); no funcionan en runtimes estandar sin ese soporte.
- El autor advierte que el acuerdo top-1 con teacher forcing no mide precision en tareas ni rendimiento en contexto largo.
- El checkpoint v2 incluye tanto el mayor presupuesto de bits como cambios en la receta respecto a las versiones 4 bpw y 4,49 bpw, por lo que la comparativa no aisla el efecto de cada factor.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/0xzknw/LFM3-1.7B-EXL3-v2-5bpw
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/tree/0dc4268b561499c648c7ba7c9466bf3d8d01517a
- Checkpoint 4 bpw: https://huggingface.co/0xzknw/LFM3-1.7B-EXL3-4bpw
- Checkpoint 4.49 bpw: https://huggingface.co/0xzknw/LFM3-1.7B-EXL3-4.49bpw
- Repositorio Trellis: https://github.com/0xZKnw/trellis
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Corpus de calibracion de bartowski: https://huggingface.co/bartowski/LFM3-1.7B-GGUF/blob/9693095706f068e826377eaf576263ebeda926df/LFM3-1.7B-calibration-v6.txt
- Dumas (Project Gutenberg): https://www.gutenberg.org/ebooks/13951
- CPython pathlib v3.12.8: https://github.com/python/cpython/blob/v3.12.8/Lib/pathlib.py
- Validacion por dominio: validation/domains.json
- Resultados brutos: validation/audit.json
- Comprobaciones nativas: validation/native.json
