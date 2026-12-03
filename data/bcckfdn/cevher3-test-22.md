# bcckfdn/cevher3-test-22

## Resumen

cevher3 es un modelo de lenguaje de 1.256 millones de parametros desarrollado por el usuario bcckfdn y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo entrenado desde cero sobre la arquitectura Gemma 3 con sliding window attention (SWA), orientado principalmente al turco y, de forma secundaria, al ingles. Con 34 capas, dimension oculta de 1792 y un vocabulario de 65.536 tokens, se posiciona en la gama de modelos pequenos, aptos para despliegue en hardware modesto.

El modelo fue entrenado con aproximadamente 491,5 millones de tokens y alcanzo una mejor perdida de validacion de 2,6430. Su ventana de contexto es de 8192 tokens. Se distribuye en formato safetensors compatible con la libreria transformers y con text-generation-inference, lo que facilita su integracion en pipelines estandar de generacion de texto.

Su relevancia actual radica en ser un ejemplo de modelo pequeno, entrenado de forma independiente y con foco en un idioma distinto del ingles, lo que resulta util para experimentacion, ajuste fino y despliegue en entornos con recursos limitados. No obstante, la informacion publicada es escasa y no incluye detalles sobre composicion del dataset, proceso de alineacion ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con sliding window attention (Gemma 3 text) |
| Parametros totales | 1.256.312.832 (aprox. 1,26 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se asume compatibilidad con cuantizacion estandar via transformers, pero no se documenta) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Otros datos tecnicos declarados: 34 capas, dimension oculta 1792, 28 cabezas de atencion para query y 4 para clave/valor, vocabulario de 65.536 tokens, 491,520 millones de tokens de entrenamiento y mejor perdida de validacion de 2,6430.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma 3 para texto (identificador `gemma3_text`), un transformer decoder-only con atencion de ventana deslizante (sliding window attention). La configuracion concreta incluye 34 capas, dimension oculta de 1792, 28 cabezas de query y 4 cabezas de clave/valor (atencion agrupada, GQA), y una ventana de contexto de 8192 tokens. El vocabulario es de 65.536 tokens.

Segun la model card, el entrenamiento utilizo aproximadamente 491,5 millones de tokens, un volumen relativamente pequeno para un modelo de este tamano. No se especifica la composicion del dataset, el numero de epocas, la tasa de aprendizaje ni si se aplicaron tecnicas de alineacion como RLHF, DPO o instruccion tuning. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal mas alla del esquema de ventana deslizante propio de la arquitectura Gemma 3.

## Capacidades

- Generacion de texto autoregresiva en turco e ingles.
- Conversacion multi-turno (etiqueta `conversational` en los metadatos).
- Razonamiento basico y generacion de texto general derivados del entrenamiento, aunque sin benchmarks publicados que lo confirmen.
- Compatibilidad con text-generation-inference y endpoints compatibles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta capacidad de vision, audio ni modo de razonamiento (thinking).
- Capacidades multilingues limitadas a turco e ingles segun los metadatos.

## Casos de uso

- Generacion de texto en turco para blogs o medios: el modelo puede redactar borradores y parrafos en turco gracias a su entrenamiento centrado en ese idioma, aunque la calidad debe validarse manualmente.
- Prototipado de asistentes conversacionales: al estar etiquetado como conversacional y soportar contextos de 8192 tokens, sirve para construir chatbots de prueba con transformers o TGI.
- Experimentacion academica: util como base para estudiar el comportamiento de arquitecturas Gemma 3 a escala pequena y para reproducir experimentos de entrenamiento.
- Ajuste fino (fine-tuning) en tareas especificas del turco: su tamano de 1,26 mil millones de parametros permite ajustarlo en una unica GPU de gama media-alta.
- Traduccion asistida turco-ingles: puede emplearse como componente en pipelines de traduccion, siempre con revision humana dada la ausencia de benchmarks.
- Despliegue en entornos con recursos limitados: su tamano reducido permite servir el modelo en hardware modesto mediante transformers o TGI.
- Educacion y demostraciones: adecuado para talleres y cursos sobre entrenamiento y despliegue de modelos de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento declarado es la mejor perdida de validacion de 2,6430 sobre el conjunto de validacion del autor, sin detalle sobre su composicion.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP32): aproximadamente 5 GB solo para pesos, mas memoria para activaciones y cache KV.
- VRAM estimada en BF16/FP16: aproximadamente 2,5 GB para pesos; en torno a 3-4 GB con overhead de inferencia.
- Cuantizacion a 8 bits: aproximadamente 1,3 GB para pesos; a 4 bits: aproximadamente 0,7 GB.
- Cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores, incluso en precision completa con margen.
- Despliegue mediante transformers (referencia en la model card) y text-generation-inference (segun metadatos). No se documenta soporte explicito de llama.cpp, Ollama o vLLM, aunque la arquitectura Gemma 3 suele estar soportada por estas herramientas; conviene verificarlo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| cevher3 (este modelo) | 1,26 B | 8192 | tr, en | Apache 2.0 | Entrenado desde cero, sin benchmarks publicados |
| Gemma 3 1B (Google) | aprox. 1 B | 32k (segun version) | multilingue | Gemma Terms | Modelo oficial de referencia de la misma familia arquitectonica; contexto mayor y benchmarks publicados |
| TinyLlama 1.1B | 1,1 B | 2048 | en (principalmente) | Apache 2.0 | Modelo pequeno de proposito general, con benchmarks publicados |
| Qwen2.5 1.5B | 1,5 B | 32k | multilingue | Apache 2.0 | Mayor contexto y soporte multilingue amplio |

La comparacion se basa en caracteristicas publicas de modelos de tamano similar; no se dispone de datos de rendimiento de cevher3 para contrastar metricas.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no es posible evaluar su calidad frente a alternativas.
- Volumen de entrenamiento reducido (491,5 millones de tokens), lo que probablemente limita su conocimiento factual y su robustez.
- Riesgo elevado de alucinacion, especialmente en dominios especializados y en ingles.
- Sesgos desconocidos: no se documenta la composicion del dataset ni procesos de filtrado o alineacion.
- Cobertura limitada a turco e ingles; no se garantiza un comportamiento correcto en otros idiomas.
- Contexto de 8192 tokens, inferior al de modelos contemporaneos de tamano similar.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento, lo que limita su uso en pipelines complejos.
- La licencia Apache 2.0 permite uso comercial, pero al no haber evaluacion de calidad ni de seguridad, se recomienda validacion exhaustiva antes de usarlo en produccion.
- La model card esta redactada en turco y contiene informacion minima; conviene contactar con el autor para obtener detalles adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bcckfdn/cevher3-test-22
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
