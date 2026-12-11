# Jadro-ML/Nejtron-50M-Instruct-GGUF

## Resumen

Nejtron-50M-Instruct es un modelo de lenguaje conversacional de 51,9 millones de parametros desarrollado por Jadro ML, entrenado desde cero sobre cuentos infantiles sencillos (TinyStories) y posteriormente ajustado mediante instrucciones sobre aproximadamente 20.000 conversaciones simples en ingles. Esta ficha cubre la version GGUF del modelo, publicada para su uso con llama.cpp y las aplicaciones construidas sobre el (LM Studio, Ollama y similares).

El modelo resuelve un nicho muy concreto: demostrar que un transformer de apenas 50 millones de parametros puede mantener conversaciones triviales (saludos, preguntas simples, consejos basicos y cuentos cortos) cuando se entrena sobre un corpus linguisticamente acotado. No compite con modelos generalistas; su interes es educativo, de investigacion y de experimentacion con tecnicas de cuantizacion extrema (hasta 1 bit por peso).

La relevancia actual reside en el catalogo de cuantizaciones: el repositorio ofrece practicamente todas las variantes que soporta llama.cpp, desde F16 (104,1 MB) hasta Q1_0 (10,4 MB), lo que lo convierte en un banco de pruebas util para estudiar el degradado de calidad segun la precision. La licencia es Apache-2.0 y el unico idioma soportado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalles no disponibles) |
| Parametros totales | 51.919.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, Q2_K, Q2_K_S, Q2_0, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S, Q1_0 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only entrenado desde cero, sin recurrir a destilacion ni a un modelo mayor como inicializacion. El preentrenamiento se realizo sobre TinyStories, un corpus de cuentos infantiles sinteticos introducido por Ronen Eldan y Yuanzhi Li (arXiv:2305.07759), caracterizado por un vocabulario reducido y una sintaxis muy simple. Posteriormente el modelo se ajusto por instrucciones sobre aproximadamente 20.000 conversaciones simples en ingles, generadas con Qwen3.5-9B (Apache-2.0). No se documentan detalles sobre el numero de tokens de preentrenamiento, la composicion exacta del dataset de instrucciones ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable no esta en la arquitectura sino en el proceso de cuantizacion: los ficheros GGUF (excepto F16 y Q8_0) se generaron con una importance matrix calculada sobre 1.500 de las conversaciones de entrenamiento. Ademas, la tabla de embeddings de tokens se mantiene a mayor precision en todas las variantes, lo que explica que los bits por peso efectivos sean superiores a los que sugiere el nombre de cada tipo. El modelo se convirtio con `convert_hf_to_gguf.py` y `llama-quantize` de llama.cpp.

## Capacidades

- Generacion de texto conversacional en ingles: saludos, respuestas a preguntas simples y consejos basicos.
- Narracion de cuentos cortos, heredada del corpus TinyStories.
- Formato de chat nativo con etiquetas `user` y `assistant` y token de fin de turno `end`.
- No dispone de system prompt.
- No documenta soporte de tool calling ni function calling.
- No documenta capacidades de agente ni razonamiento multi-paso.
- No documenta capacidades de codigo, matematicas, vision ni audio.
- Multilingue: no, solo ingles.

## Casos de uso

- Docencia y divulgacion sobre LLM: el modelo permite ejecutar un transformer completo en cualquier portatil y explicar de forma tangible el ciclo preentrenamiento, ajuste por instrucciones y cuantizacion.
- Banco de pruebas de cuantizacion: comparar la calidad de salida entre F16, Q8_0, Q4_K_M, IQ2_XXS, IQ1_M y Q1_0 sobre las mismas preguntas permite medir empiricamente el degradado por precision en un modelo pequeno.
- Prototipado de interfaces de chat con llama.cpp: sirve para validar plantillas de prompt, integracion con `llama-server` y APIs compatibles con OpenAI antes de pasar a un modelo mayor.
- Pruebas de CI/CD en pipelines de inferencia: su tamano (desde 10,4 MB en Q1_0) permite incluirlo como fixture en tests automatizados de servidores de inferencia sin coste de GPU.
- Demos embebidas y aplicaciones offline: con Q4_K_M (32,2 MB) cabe en dispositivos con recursos minimos y funciona sin conexion.
- Investigacion sobre corpus sinteticos: reproduccion y extension del experimento TinyStories para estudiar que capacidades emergen con 50 millones de parametros y datos linguisticamente simples.
- Generacion de cuentos infantiles de ejemplo: util para prototipos de aplicaciones de narracion, siempre con revision humana por la baja fiabilidad factual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente reporta observaciones cualitativas del autor sobre las cuantizaciones: todo hasta IQ2_XXS "sigue conversando correctamente"; IQ2_XXS empieza a confundir hechos menores; IQ1_M e IQ1_S escriben frases pero pierden la identidad ("I am the Mosk Cloud"); Q2_0 y Q1_0 estan rotos (Q2_0 produce "word salad" y Q1_0 repite una palabra).

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente despreciable. El fichero mas grande (F16) ocupa 104,1 MB y el recomendado Q4_K_M, 32,2 MB; el modelo completo cabe en memoria principal de cualquier sistema.
- GPU recomendadas: no requiere GPU. Funciona en CPU en cualquier hardware moderno; una GPU consumer (GTX 1050, RTX 3050 o superior) acelera la inferencia pero no es necesaria.
- Cabe en cualquier GPU consumer, incluida la iGPU de portatiles y placas como Raspberry Pi.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), LM Studio, Ollama y cualquier aplicacion basada en llama.cpp. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles de forma cuantitativa; por el tamano del modelo se espera una generacion muy rapida en CPU, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nejtron-50M-Instruct | 51,9 M | no disponible | en | Apache-2.0 | GGUF en HF |
| TinyStories-1M / 33M (Eldan y Li) | 1 M / 33 M | no disponible | en | no disponible | pesos publicados por los autores |
| SmolLM-135M-Instruct (HuggingFace) | 135 M | no disponible | en | Apache-2.0 | safetensors y GGUF |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens | multilingue | Apache-2.0 | safetensors y GGUF |

La comparativa se limita a la categoria de modelos muy pequenos. Nejtron-50M se situa entre los modelos TinyStories originales y SmolLM-135M en cuanto a tamano, pero su ambito funcional es mucho mas estrecho: conversacion trivial y cuentos, solo en ingles. Para cualquier tarea real de produccion, SmolLM-135M o Qwen2.5-0.5B ofrecen mayor capacidad, contexto documentado y soporte multilingue.

## Limitaciones y advertencias

- Ambito linguistico y cognitivo muy limitado: solo maneja conversaciones simples y cuentos; fallara en razonamiento, codigo, matematicas y conocimiento factual.
- Entrenado exclusivamente en ingles; no soporta castellano ni otros idiomas.
- Riesgo alto de alucinacion y de perdida de coherencia en turnos largos o preguntas fuera de dominio.
- No dispone de system prompt, lo que impide establecer instrucciones de sistema o roles.
- La longitud de contexto no esta documentada; se desconoce el limite practico de la ventana.
- Las cuantizaciones por debajo de IQ2_XXS degradan la calidad de forma severa; Q2_0 y Q1_0 estan rotas y no deben usarse.
- Sesgos: no documentados por el autor; al entrenarse sobre cuentos infantiles sinteticos y chats generados por Qwen3.5-9B, puede heredar sesgos del generador de instrucciones.
- Licencia Apache-2.0 permite uso comercial, pero la utilidad practica en produccion es marginal dado el rendimiento.
- Los datos de TinyStories estan bajo CDLA-Sharing-1.0; conviene revisar esa licencia si se redistribuyen derivados del corpus.
- Fecha de creacion del repositorio en Hugging Face: 2026-12-10; descargas y likes registrados: 0 en el momento de la consulta.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Jadro-ML/Nejtron-50M-Instruct-GGUF
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-50M-Instruct
- Paper de TinyStories: https://arxiv.org/abs/2305.07759
- llama.cpp: https://github.com/ggml-org/llama.cpp
