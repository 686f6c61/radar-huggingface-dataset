# mradermacher/gemma-4-31B-it-faithful-guard-i1-GGUF

## Resumen

`mradermacher/gemma-4-31B-it-faithful-guard-i1-GGUF` es una colección de cuantizaciones GGUF generadas por mradermacher a partir del modelo `abacusai/gemma-4-31B-it-faithful-guard`, un checkpoint de 30.697.345.596 parámetros (aproximadamente 31B) derivado de la familia Gemma 4 en su variante instruct (`-it`) y ajustado específicamente con un mecanismo de "faithful guard". El resultado es una familia de ficheros listos para ejecutarse con motores de inferencia basados en GGUF, incluyendo llama.cpp, Ollama y servidores compatibles con la API de endpoints.

La relevancia de este repositorio radica en que pone a disposición del ecosistema open source un modelo de ~31B parámetros con una batería amplia de niveles de cuantización (desde 1 bit hasta 6 bits, más cuantizaciones de 4 bits heredadas), lo que permite desplegar el modelo en hardware muy distinto: desde GPUs de consumo con cuantizaciones agresivas hasta servidores con capacidad para cuantizaciones Q5/Q6. El proceso de cuantización se ha realizado con imatrix (importance matrix), lo que suele preservar mejor las capacidades del modelo que las cuantizaciones sin ponderar, especialmente en niveles bajos.

Es importante señalar que la model card de este repositorio es mínima: no se documenta la arquitectura interna del modelo base, la composición del dataset de entrenamiento, los idiomas soportados ni la licencia aplicable. Toda la información disponible se limita a los metadatos del Hub, al tamaño de pesos y a la lista de cuantizaciones generadas, por lo que los campos no documentados se marcan como "no disponible".

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Gemma 4; arquitectura interna no documentada en la model card) |
| Parametros totales | 30.697.345.596 (~31B) |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_XXS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_NL (small-IQ4_NL), IQ4_XS, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF (generado a partir del checkpoint HF original, `convert_type: hf`, con imatrix) |

Otros metadatos del repositorio: tamaño total 44,1 GB, tags `gguf`, `endpoints_compatible`, `region:us`, `imatrix`, `conversational`, `nicoboss`; creado el 2026-12-29, con 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

No se dispone de información técnica sobre la arquitectura del modelo base en la model card proporcionada. Por el nombre y el linaje (`abacusai/gemma-4-31B-it-faithful-guard`), se trata de un checkpoint de la familia Gemma 4 en su variante instruct, con un ajuste adicional orientado a "faithful guard" (alerta frente a desviaciones de instrucciones o comportamiento), pero no se documenta en el repositorio ni el número de tokens de entrenamiento, ni la mezcla del dataset, ni si se emplearon métodos de RLHF/DPO.

En cuanto al proceso de cuantización, los comentarios de la model card indican que las cuantizaciones se han generado con imatrix (importance-weighted), con `quantize_version: 2`, `output_tensor_quantised: 1` y conversión desde un checkpoint en formato HF. La lista de variantes cubre desde 1 bit (IQ1_S, IQ1_M) hasta 6 bits (Q6_K), incluyendo las cuantizaciones "legacy" Q4_0 y Q4_1. El autor aplica el sufijo `i1` para identificar esta generación concreta de cuantizaciones ponderadas.

## Capacidades

- Generación de texto conversacional en modo instruct, según el tag `conversational` del Hub.
- Razonamiento y respuesta a instrucciones complejas, heredado del checkpoint instruct de Gemma 4 (no documentado en detalle en la model card).
- Generación de código y matemáticas: presumiblemente, por la familia Gemma, pero no verificado en la información disponible.
- Tool calling / function calling: no documentado.
- Soporte para agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas (idiomas no disponibles).
- Capacidades de visión, audio o modo "thinking": no documentadas.
- Compatibilidad con endpoints compatibles con OpenAI, según el tag `endpoints_compatible`.

## Casos de uso

- Despliegue en GPU de consumo vía llama.cpp: usando cuantizaciones Q3_K_M o IQ3_M, el modelo puede cargarse en GPUs con 12–16 GB de VRAM y servir chat interactivo con latencias razonables para un modelo de ~31B.
- Inferencia en servidores con Ollama: cualquiera de los ficheros GGUF del repo puede importarse en Ollama para servir conversaciones multi-turno con el patrón de chat instruct de Gemma 4, aprovechando la integración con Modelfile.
- Servicio de chat con API compatible con OpenAI: el tag `endpoints_compatible` permite exponer el modelo a través de herramientas como vLLM (con backend GGUF experimental), llama.cpp server o text-generation-inference, integrándolo en aplicaciones existentes sin reescribir el cliente.
- Desarrollo local en portátiles con GPU limitada: las cuantizaciones IQ2_XXS, IQ2_XS o IQ2_M permiten ejecutar el modelo con unos 10–14 GB de VRAM, útil para prototipar agentes o pipelines de evaluación sin depender de la nube.
- Evaluación de robustez de asistentes conversacionales: al tratarse de un checkpoint con "faithful guard", puede utilizarse como referencia para estudiar comportamientos de fidelidad a instrucciones frente a otros modelos instruct de tamaño similar.
- Pipelines de generación de código asistida en entornos con restricciones de privacidad: si se confirma que el modelo mantiene las capacidades de código de Gemma 4 (no verificado en la info disponible), puede ejecutarse on-premise vía llama.cpp u Ollama para autocompletado y explicación de código sin salida a la nube.
- Investiga estudios de cuantización: el repositorio ofrece una matriz completa de cuantizaciones imatrix del mismo checkpoint, lo que permite comparar degradación de calidad entre niveles IQ1, IQ2, IQ3, Q4, Q5 y Q6 en tareas conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según tamaño de fichero de cada cuantización y overhead del runtime):
  - Q6_K: ~24–26 GB.
  - Q5_K_M: ~21–23 GB.
  - Q4_K_M: ~18–20 GB.
  - Q4_K_S / IQ4_XS: ~17–19 GB.
  - Q3_K_M: ~15–17 GB.
  - IQ2_M / Q2_K: ~11–13 GB.
  - IQ1_S / IQ1_M: ~7–9 GB (calidad muy degradada en modelos de este tamaño).
- GPU recomendadas:
  - Servidores: A100 40/80 GB, H100, H200, L40S, RTX 6000 Ada (cualquiera de estas admite Q6_K sin partición).
  - Estaciones de trabajo: RTX 4090 / 5090 (24/32 GB) admiten Q4_K_M y Q5_K_M con holgura, y Q6_K en el caso de 32 GB.
  - Consumidor: RTX 4080/5080 (16–24 GB) admiten hasta Q4_K_M; RTX 3080/4070 (10–12 GB) requieren IQ2/IQ3.
- ¿Cabe en consumer GPU? Sí, en el rango IQ2–Q4_K_M dependiendo de la VRAM; en GPUs con 24 GB (RTX 4090) es posible Q4_K_M y Q5_K_M con `offload` parcial si fuese necesario.
- Opciones de despliegue: llama.cpp (principal, es el formato nativo), Ollama (importando el GGUF con un Modelfile), llama.cpp server con API compatible con OpenAI, y vLLM con backend GGUF en modo experimental. También puede servirse con LM Studio o `llama-cpp-python`.
- Latencia y throughput: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mradermacher/gemma-4-31B-it-faithful-guard-i1-GGUF | ~31B | No disponible | No disponible | Hugging Face (este repo) |
| abacusai/gemma-4-31B-it-faithful-guard | ~31B | No disponible | No disponible | Hugging Face (checkpoint base en safetensors) |
| Cuantizaciones GGUF de la familia Gemma 4 de terceros (p. ej. bartowski, lmstudio-community) | ~31B | No disponible | No disponible | Hugging Face |

Las alternativas directas a este repositorio son las cuantizaciones GGUF del mismo checkpoint base de abacusai publicadas por otros autores, y las variantes GGUF de la familia Gemma 4 producidas por el propio mradermacher u otros cuantizadores. No se dispone de datos comparativos de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- La model card del repositorio no documenta la licencia del modelo base; es imprescindible verificar la licencia de `abacusai/gemma-4-31B-it-faithful-guard` y de la familia Gemma 4 antes de cualquier uso comercial.
- No hay información sobre idiomas soportados; si el despliegue requiere español u otros idiomas, debe validarse empíricamente.
- Las cuantizaciones IQ1_S, IQ1_M e IQ2_XXS, aunque reduzcan drásticamente los requisitos de memoria, suelen producir degradaciones notables en modelos de ~31B; no se recomiendan para tareas de razonamiento o código.
- No se han publicado benchmarks en la información disponible; no hay evidencia cuantitativa de calidad frente al checkpoint original en safetensors.
- El nombre "faithful-guard" sugiere un ajuste orientado a fidelidad a instrucciones, pero su comportamiento exacto (falsos positivos de rechazo, sobre-cautela, etc.) no está documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: es un artefacto recién publicado sin validación comunitaria.
- La conversión GGUF a partir de safetensors con imatrix es una operación técnica bien entendida, pero no hay verificación pública de que los ficheros carguen correctamente en todas las versiones de llama.cpp.
- No hay información sobre context length; si el modelo base soporta ventanas largas (p. ej. 128K), el despliegue GGUF puede requerir configuración explícita de `n_ctx` y suficiente memoria.
- Riesgo de alucinación típico de modelos ~31B cuanto más agresiva es la cuantización; las variantes Q2/IQ2 son las más expuestas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/gemma-4-31B-it-faithful-guard-i1-GGUF
- Checkpoint base: https://huggingface.co/abacusai/gemma-4-31B-it-faithful-guard
- Perfil del autor de la cuantización: https://huggingface.co/mradermacher
- Familia Gemma (Google): https://ai.google.dev/gemma
