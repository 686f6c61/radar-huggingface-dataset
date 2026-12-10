# mradermacher/Kvark-Sparkle-2.1-35B-A3B-i1-GGUF

## Resumen

Kvark-Sparkle-2.1-35B-A3B-i1-GGUF es una recopilación de cuantizaciones GGUF generadas por mradermacher a partir del modelo base Egzakta/Kvark-Sparkle-2.1-35B-A3B. El nombre indica una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, aunque el recuento real de parámetros en los pesos safetensors asciende a 56.376.690.560, lo que sugiere que la etiqueta del nombre no coincide con el tamaño efectivo del checkpoint. El repositorio contiene únicamente ficheros GGUF cuantizados, no los pesos originales.

El modelo está orientado a uso conversacional, según las etiquetas del repositorio, y las cuantizaciones se han generado con método imatrix (importance matrix), lo que suele mejorar la fidelidad de las cuantizaciones agresivas respecto a las cuantizaciones estándar. El paquete incluye un abanico amplio de niveles de cuantización, desde IQ1_S e IQ1_M hasta Q6_K, lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta estaciones de trabajo con aceleradores profesionales.

La relevancia de esta ficha radica en que el repositorio es una distribución de cuantizaciones, no un modelo original: no aporta información sobre el entrenamiento, los datos, la licencia ni los idiomas del modelo subyacente. Cualquier evaluación rigurosa debe remitirse al modelo base Egzakta/Kvark-Sparkle-2.1-35B-A3B, del que aquí no se dispone de model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun nomenclatura del nombre; detalles no disponibles |
| Parametros totales | 56.376.690.560 (pesos safetensors); el nombre indica 35B |
| Parametros activos | Aproximadamente 3B segun el nombre (A3B); no confirmado en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones imatrix) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base más allá de la indicación de mezcla de expertos implícita en el sufijo A3B del nombre. El repositorio es una conversión a GGUF del checkpoint original en formato Hugging Face (la model card indica `convert_type: hf`), realizada con cuantización ponderada mediante imatrix. No hay datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal.

La única información técnica fiable del proceso de conversión es que se ha aplicado una importance matrix (imatrix) para guiar la cuantización, y que se han generado 24 variantes de cuantización distintas, incluyendo niveles de 1 bit (IQ1_S, IQ1_M) hasta 6 bits (Q6_K). El tamaño del repositorio es de 54,1 GB, coherente con un modelo de decenas de miles de millones de parámetros distribuido en múltiples ficheros GGUF.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` del repositorio indica que el modelo está ajustado para diálogo multi-turno, aunque no se detalla el formato de prompt ni las plantillas de chat.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que puede servirse mediante infraestructura de inferencia compatible con la API de Hugging Face.
- Razonamiento y código: no confirmado en la información disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Despliegue en hardware de consumo: las cuantizaciones IQ1_S, IQ1_M e IQ2_XXS permiten ejecutar el modelo en GPUs con 8-12 GB de VRAM, aunque con pérdida de calidad significativa; útil para pruebas locales y prototipado rápido.
- Servicio conversacional de bajo coste: las variantes Q4_K_M y Q5_K_M ofrecen un equilibrio razonable entre calidad y tamaño para chatbots de atención al cliente en entornos con GPUs de gama media.
- Evaluación comparativa de cuantizaciones: al incluir 24 niveles distintos, el repositorio sirve para medir el impacto de la cuantización imatrix en la calidad de las respuestas sobre un mismo modelo base.
- Inferencia en CPU con llama.cpp: los ficheros GGUF son directamente compatibles con llama.cpp y Ollama, lo que permite ejecutar el modelo en servidores sin GPU para tareas de baja concurrencia.
- Experimentación académica con MoE: investigadores que quieran estudiar el comportamiento de un MoE de ~56B parámetros con ~3B activos pueden usar estas cuantizaciones para reducir los requisitos de memoria en sus experimentos.
- Integración en pipelines de generación de texto: mediante vLLM o TGI con soporte GGUF, se puede servir el modelo para tareas de resumen, redacción o clasificación, siempre que se valide la calidad de la cuantización elegida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según el tamaño del repo de 54,1 GB distribuido en cuantizaciones):
  - IQ1_S / IQ1_M: en torno a 12-16 GB, apto para RTX 4080/4090 y GPUs de 16 GB.
  - IQ2_XXS / IQ2_XS / IQ2_S / IQ2_M: en torno a 16-20 GB, apto para RTX 4090 (24 GB) y A5000.
  - Q3_K_S / Q3_K_M / Q3_K_L / IQ3_*: en torno a 22-28 GB, requiere RTX 4090 al límite o A6000.
  - Q4_K_S / Q4_K_M / IQ4_XS / IQ4_NL: en torno a 30-36 GB, requiere A100 40 GB o dos GPUs de 24 GB.
  - Q5_K_S / Q5_K_M: en torno a 38-44 GB, requiere A100 40 GB o A100 80 GB.
  - Q6_K: en torno a 46-50 GB, requiere A100 80 GB o H100.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones de 1-3 bits; A100 40/80 GB y H100 para 4-6 bits; A6000 y L40S como alternativas de 48 GB.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 4080 con cuantizaciones de 1-2 bits; en RTX 3090 (24 GB) con IQ2 y Q3 ajustadas.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (soporte GGUF), TGI con backend GGUF, y servidores compatibles con la API de Hugging Face (etiqueta `endpoints_compatible`).
- Latencia y throughput: no disponibles; dependerán de la cuantización, del hardware y del número de tokens activos (~3B), que en teoría favorece un throughput alto frente a modelos densos del mismo tamaño total.

## Comparativa con modelos similares

No se dispone de información suficiente sobre el modelo base (licencia, contexto, benchmarks) para establecer una comparativa rigurosa con alternativas. Se indica a continuación una comparación estructural mínima basada solo en datos verificables del repositorio:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Kvark-Sparkle-2.1-35B-A3B (este repo) | 56,4B (safetensors) | ~3B (segun nombre) | no disponible | no disponible | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio es una distribución de cuantizaciones, no un modelo original: la licencia, los idiomas y las condiciones de uso comercial deben consultarse en el modelo base Egzakta/Kvark-Sparkle-2.1-35B-A3B, que no está disponible en la información proporcionada.
- Existe una discrepancia entre el nombre del modelo (35B) y el recuento real de parámetros en safetensors (56,4B), lo que puede inducir a error al planificar requisitos de memoria.
- Las cuantizaciones de 1 y 2 bits (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad y no se recomiendan para producción.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se especifica la plantilla de chat ni el formato de prompt, por lo que la integración conversacional requiere inspeccionar el modelo base.
- La fecha de creación (2026-12-10) es futura respecto a la mayoría de referencias conocidas; conviene verificar la integridad y procedencia de los ficheros antes de usarlos en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Kvark-Sparkle-2.1-35B-A3B-i1-GGUF
- Modelo base: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B
- Herramienta de cuantización de mradermacher: no disponible en la información proporcionada
- Paper o blog del modelo base: no disponible
- Demo: no disponible
