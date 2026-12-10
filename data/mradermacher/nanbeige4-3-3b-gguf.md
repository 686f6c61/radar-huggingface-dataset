# mradermacher/Nanbeige4.3-3B-GGUF

## Resumen

Nanbeige4.3-3B-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo Nanbeige4.3-3B, publicada por el usuario mradermacher. El repositorio no contiene pesos originales ni informacion sobre el entrenamiento, sino conversiones del checkpoint base (Nanbeige/Nanbeige4.3-3B) a distintos niveles de cuantizacion para su uso con motores de inferencia compatibles con GGUF, como llama.cpp u Ollama. El modelo base pertenece a la familia Nanbeige, desarrollada por Nanbeige, y por el nombre se infiere un tamano de aproximadamente 3.000 millones de parametros, aunque este dato no se confirma en la informacion disponible.

La relevancia de este repositorio es practica: permite ejecutar un modelo de la familia Nanbeige 4.3 en hardware de consumo mediante cuantizaciones de 2 a 8 bits, sin necesidad de GPU de datacenter. Al tratarse de una conversion de terceros, la ficha tecnica del modelo original (arquitectura, datos de entrenamiento, licencia, idiomas) no esta documentada en este repositorio y se marca como no disponible cuando corresponde.

La model card es minima: solo lista los tipos de cuantizacion generados y enlaza al modelo base. No incluye benchmarks, especificaciones de contexto ni condiciones de licencia. Cualquier evaluacion rigurosa del comportamiento del modelo debe hacerse contra el repositorio original Nanbeige/Nanbeige4.3-3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Nanbeige4.3-3B; arquitectura no documentada en este repositorio) |
| Parametros totales | aproximadamente 3B (inferido del nombre; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas; convert_type: hf) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en este repositorio. El nombre Nanbeige4.3-3B sugiere un transformer decoder-only de aproximadamente 3.000 millones de parametros, pero la model card no confirma tipo de atencion, uso de MoE, atencion lineal ni ninguna innovacion arquitectonica. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF, DPO o ajuste por preferencias.

Lo unico verificable es el proceso de conversion: la model card indica `convert_type: hf` y `quantize_version: 2`, lo que corresponde al pipeline de cuantizacion de llama.cpp aplicado sobre pesos en formato Hugging Face. Se han generado cuantizaciones estaticas desde f16 hasta Q2_K, incluyendo variantes K-quants e IQ4_XS. No se ha incluido el fichero mmproj, lo que sugiere que el modelo base no es multimodal o que la conversion no contempla proyeccion visual.

## Capacidades

- Generacion de texto autoregresiva en el formato estandar de modelos causales; el repositorio no documenta capacidades especificas adicionales.
- Razonamiento, codigo y matematicas: no confirmado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion en CPU y GPU mediante llama.cpp y derivados, gracias al formato GGUF.

## Casos de uso

- Prototipado local en estaciones de trabajo sin GPU dedicada: las cuantizaciones Q4_K_M y Q4_K_S permiten cargar el modelo en RAM de un portatil moderno y probar generacion de texto sin infraestructura cloud.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes (de Q2_K a f16) para medir la degradacion de calidad frente al coste de memoria en un mismo modelo.
- Integracion en aplicaciones de escritorio con llama.cpp: el binario y la libreria permiten incrustar el modelo en herramientas ofimaticas o asistentes locales sin dependencia de API externa.
- Despliegue en dispositivos con VRAM limitada: Q3_K_M o IQ4_XS caben en GPUs de 6-8 GB, lo que facilita demos en portatiles con RTX 3060 o similares.
- Filtrado y clasificacion de texto a pequena escala: con un modelo de ~3B cuantizado a Q5_K_M se pueden ejecutar tareas de etiquetado por lotes en CPU con latencia aceptable.
- Fine-tuning ligero sobre la base original: aunque este repositorio solo contiene GGUF, sirve para validar el comportamiento antes de invertir en el entrenamiento sobre el checkpoint Hugging Face original.
- Pruebas de regresion en pipelines de CI: un GGUF pequeno permite ejecutar tests de humo de inferencia en runners sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (aproximada, asumiendo ~3B parametros): Q2_K ~1,5-2 GB; Q4_K_M ~2,5-3 GB; Q8_0 ~4 GB; f16 ~6 GB. Estas cifras son estimaciones por tamano de pesos y no estan confirmadas en la model card.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para las variantes mayores; el modelo es lo bastante pequeno para no requerir datacenter.
- Cabe en GPU de consumo: si, previsiblemente en GTX 1660 (6 GB), RTX 3060 (12 GB), RTX 4060 Ti (16 GB) y superiores, con las cuantizaciones adecuadas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no consumen GGUF de forma nativa, por lo que requeririan el checkpoint original.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-GGUF (este) | ~3B (inferido) | no disponible | no disponible | GGUF | Hugging Face |
| Llama 3.2 3B Instruct | 3,2B | 128k | Llama 3.2 Community | safetensors, GGUF | Hugging Face, Ollama |
| Qwen2.5 3B Instruct | 3,1B | 32k | Apache 2.0 | safetensors, GGUF | Hugging Face, Ollama |
| Gemma 2 2B | 2,6B | 8k | Gemma Terms | safetensors, GGUF | Hugging Face, Ollama |

La comparativa es orientativa: los datos de Nanbeige4.3-3B no estan confirmados y los modelos alternativos se incluyen por categoria de tamano, no por equivalencia funcional verificada.

## Limitaciones y advertencias

- La model card no declara licencia; no se puede asumir uso comercial permitido sin consultar el repositorio original Nanbeige/Nanbeige4.3-3B.
- No hay informacion sobre sesgos, datos de entrenamiento ni filtros de seguridad aplicados al modelo base.
- Riesgo de alucinacion no evaluado; al no haber benchmarks ni evaluaciones publicadas en este repositorio, no se puede estimar su fiabilidad.
- Idiomas soportados no declarados; el rendimiento en castellano es desconocido.
- Longitud de contexto no documentada; no se debe asumir una ventana concreta en produccion sin verificarla contra el modelo base.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad de forma notable; para uso real se recomienda Q4_K_M o superior.
- Al ser una conversion de terceros, no hay garantia de que los pesos GGUF reproduzcan fielmente el comportamiento del checkpoint original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nanbeige4.3-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
