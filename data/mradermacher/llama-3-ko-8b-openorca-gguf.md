# mradermacher/Llama-3-Ko-8B-OpenOrca-GGUF

## Resumen

Llama-3-Ko-8B-OpenOrca-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo werty1248/Llama-3-Ko-8B-OpenOrca, un ajuste fino de Llama 3 de 8B parametros entrenado sobre el dataset kyujinpy/OpenOrca-KO. El trabajo de cuantizacion lo firma mradermacher, un autor habitual en el ecosistema GGUF que publica versiones estaticas e imatrix de modelos populares para facilitar su ejecucion en hardware de consumo.

El modelo base parte de la arquitectura Llama 3 (transformer decoder-only denso) con 8.030.261.248 parametros, lo que lo situa en la gama de 8B. El ajuste fino sobre OpenOrca-KO busca mejorar las capacidades de instruccion y razonamiento siguiendo el formato de datos OpenOrca, aunque la model card no detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset mas alla de la referencia a kyujinpy/OpenOrca-KO.

La relevancia de esta publicacion es practica: ofrece el modelo en un rango de cuantizaciones que va desde Q2_K (3,3 GB) hasta f16 (16,2 GB), lo que permite desplegarlo desde portatiles con GPU modesta hasta estaciones de trabajo. La licencia llama3 impone restricciones de uso comercial que conviene revisar antes de integrarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Llama 3, sin confirmar en la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (segun la model card; el ajuste se hizo sobre OpenOrca-KO, de tematica coreana, pero el campo language declara solo en) |
| Licencia | llama3 |
| Formato de pesos | GGUF (tambien disponible el modelo base en safetensors via werty1248) |

## Arquitectura y entrenamiento

El modelo base werty1248/Llama-3-Ko-8B-OpenOrca es un ajuste fino de Llama 3 8B sobre el dataset kyujinpy/OpenOrca-KO. Se trata de un transformer decoder-only denso con 8.030.261.248 parametros, la arquitectura estandar de la familia Llama 3. La model card del repositorio GGUF no aporta detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT adicionales mas alla del ajuste sobre OpenOrca-KO.

El trabajo de mradermacher consiste en la conversion y cuantizacion estatica del modelo original a formato GGUF, con versiones que van desde 2 a 16 bits por peso. La model card indica que las cuantizaciones ponderadas/imatrix estan disponibles en un repositorio separado (Llama-3-Ko-8B-OpenOrca-i1-GGUF), lo que sugiere que esta publicacion contiene solo las cuantizaciones estaticas. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y ajuste a instrucciones, heredadas del ajuste sobre OpenOrca-KO.
- Razonamiento y respuesta a preguntas en formato conversacional, segun el formato de datos OpenOrca.
- Capacidades multilingues limitadas: la model card declara solo ingles, aunque el dataset de ajuste tiene tematica coreana (OpenOrca-KO); el comportamiento real en coreano no esta documentado.
- No se documenta soporte de tool calling ni function calling en la model card.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documentan capacidades de vision, audio ni modo thinking.
- Compatible con endpoints (tag endpoints_compatible).

## Casos de uso

- Prototipado rapido en local: con la cuantizacion Q4_K_M (5,0 GB) el modelo cabe en GPUs de consumo como RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB, permitiendo iterar sobre prompts sin depender de la nube.
- Evaluacion de ajustes finos sobre OpenOrca: util para investigadores que quieran comparar el comportamiento del ajuste werty1248 frente al Llama 3 base sin descargar los pesos completos en safetensors.
- Generacion de texto asistida en ingles: el modelo puede emplearse para redaccion, resumen y reescritura en ingles, idioma declarado en la model card.
- Despliegue en entornos con VRAM limitada: la version Q2_K (3,3 GB) permite ejecucion en GPUs de 6-8 GB o incluso en CPU via llama.cpp, util para demos o pruebas de concepto.
- Fine-tuning posterior sobre GGUF: aunque el formato GGUF no es ideal para entrenamiento, sirve para evaluacion cualitativa antes de invertir en un ajuste sobre el modelo en safetensors.
- Integracion en pipelines de inferencia con llama.cpp u Ollama: el formato GGUF es directamente consumible por estas herramientas, lo que facilita su inclusion en scripts de generacion por lotes.
- Analisis de textos en coreano (con cautela): dado que el ajuste se hizo sobre OpenOrca-KO, puede probarse en tareas de comprension de coreano, aunque la model card no lo garantiza y el campo language solo declara ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion): Q2_K ~3,3 GB; Q3_K_M ~4,1 GB; Q4_K_M ~5,0 GB; Q5_K_M ~5,8 GB; Q6_K ~6,7 GB; Q8_0 ~8,6 GB; f16 ~16,2 GB. Hay que sumar el espacio para el contexto KV cache, que crece con la longitud de contexto.
- GPU recomendadas: para Q4_K_M o Q5_K_M, una RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070 12 GB son suficientes. Para Q8_0 o f16, se recomienda RTX 4090 24 GB, A100 40/80 GB o H100.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones Q2 a Q6. La f16 (16,2 GB) requiere al menos 20-24 GB de VRAM para dejar margen al contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa, por lo que requeririan el modelo en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Llama-3-Ko-8B-OpenOrca-GGUF (este) | 8,03B | no disponible | llama3 | GGUF | Ajuste sobre OpenOrca-KO, cuantizado por mradermacher |
| Llama-3-8B-Instruct (Meta) | 8,03B | 8K (oficial) | llama3 | safetensors, GGUF | Modelo base de referencia con ajuste instructivo oficial |
| Mistral-7B-Instruct-v0.3 | 7,25B | 32K | Apache 2.0 | safetensors, GGUF | Alternativa con licencia permisiva y contexto mayor |
| Qwen2.5-7B-Instruct | 7,62B | 128K | Apache 2.0 | safetensors, GGUF | Alternativa multilingue con contexto muy largo |

La comparativa es orientativa: no se dispone de benchmarks del modelo de este repositorio, por lo que no es posible afirmar superioridad o inferioridad en tareas concretas frente a las alternativas.

## Limitaciones y advertencias

- Licencia llama3: impone restricciones de uso comercial (limite de 700 millones de usuarios mensuales, obligacion de atribucion y de nombrar el modelo "Llama 3"), por lo que conviene revisar los terminos antes de integrarlo en un producto.
- La model card declara solo ingles como idioma, pese a que el ajuste se hizo sobre OpenOrca-KO (tematica coreana); el rendimiento real en coreano no esta verificado.
- Riesgo de alucinacion inherente a los modelos de 8B ajustados sobre datos sinteticos tipo OpenOrca; no se han publicado evaluaciones de fidelidad.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es recomendable asumirlas en produccion sin pruebas propias.
- La longitud de contexto no se especifica en la model card; se hereda presumiblemente de Llama 3 (8K), pero no esta confirmado.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_S) degradan notablemente la perplejidad; para uso serio se recomienda Q4_K_M o superior.
- El repositorio tiene muy pocas descargas (154) y ningun like, lo que sugiere poca validacion por parte de la comunidad.
- El tamano del repo (71,8 GB) incluye todas las cuantizaciones; descargar solo el archivo GGUF deseado, no el repositorio completo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Llama-3-Ko-8B-OpenOrca-GGUF
- Modelo base: https://huggingface.co/werty1248/Llama-3-Ko-8B-OpenOrca
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Llama-3-Ko-8B-OpenOrca-i1-GGUF
- Dataset de ajuste: https://huggingface.co/datasets/kyujinpy/OpenOrca-KO
- Pagina de descargas del autor: https://hf.tst.eu/model#Llama-3-Ko-8B-OpenOrca-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
