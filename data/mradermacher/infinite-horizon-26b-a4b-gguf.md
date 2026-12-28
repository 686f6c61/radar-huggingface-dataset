# mradermacher/Infinite-Horizon-26B-A4B-GGUF

## Resumen

Infinite-Horizon-26B-A4B-GGUF es la distribucion en formato GGUF del modelo Sorihon/Infinite-Horizon-26B-A4B, publicada por el usuario mradermacher el 25 de diciembre de 2026. Se trata de un modelo resultante de un proceso de fusion (merge) realizado con mergekit, orientado a inferencia local y a despliegue en herramientas compatibles con GGUF como llama.cpp, Ollama o servidores con endpoints compatibles.

El modelo cuenta con 25.971.339.550 parametros totales en los metadatos del Hub, lo que justifica la denominacion "26B". La nomenclatura "A4B" sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 4.000 millones de parametros activos por token, aunque la model card no detalla la arquitectura ni confirma esta interpretacion. El repositorio ofrece once cuantizaciones estaticas que van desde Q2_K (10,9 GB) hasta Q8_0 (27,7 GB), lo que permite ajustar el modelo a distintos presupuestos de VRAM.

Su relevancia actual radica en que facilita el uso de un modelo de ~26B de parametros en hardware de consumo mediante cuantizacion agresiva, y en que existe una variante complementaria con cuantizaciones ponderadas/imatrix (i1-GGUF) para quienes priorizan la calidad frente al tamano. Todo el contenido esta en ingles y la licencia no esta especificada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de fusion generado con mergekit; la nomenclatura A4B sugiere MoE, sin confirmar) |
| Parametros totales | 25.971.339.550 |
| Parametros activos | No disponible (posible ~4B segun la nomenclatura A4B, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes ponderadas/imatrix en el repositorio i1-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base Sorihon/Infinite-Horizon-26B-A4B es el resultado de una fusion de modelos realizada con mergekit, segun las etiquetas del repositorio (`mergekit`, `merge`). Esto implica que no se ha entrenado desde cero, sino que se han combinado los pesos de modelos preexistentes, aunque la informacion disponible no especifica cuales son los modelos originarios ni la metodologia exacta de fusion.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o mecanismos de atencion lineal. La unica informacion tecnica adicional procede de los comentarios internos de la model card del cuantizador, que indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que confirma que las cuantizaciones se generaron a partir de los pesos en formato Hugging Face Transformers.

## Capacidades

- Generacion de texto en ingles, derivada de su condicion de modelo de lenguaje base fusionado.
- Razonamiento y conocimiento general: capacidades presumibles por su tamano, aunque no documentadas con benchmarks.
- Generacion de codigo y matematicas: no confirmado en la informacion disponible.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: solo ingles declarado; no se especifican otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no documentadas.

## Casos de uso

- Inferencia local en estaciones de trabajo: con la cuantizacion Q4_K_M (17,3 GB) el modelo puede ejecutarse en una GPU de consumo de 24 GB (RTX 4090) o en configuraciones con descarga parcial a CPU mediante llama.cpp, lo que permite experimentar con un modelo de ~26B sin infraestructura de datacenter.
- Prototipado rapido de aplicaciones de texto en ingles: la variedad de cuantizaciones permite iterar con Q2_K (10,9 GB) para pruebas de concepto y escalar a Q8_0 (27,7 GB) cuando se necesita maxima fidelidad respecto al modelo original.
- Despliegue en servidores con endpoints compatibles: el tag `endpoints_compatible` indica que puede servirse a traves de APIs compatibles con el formato Hugging Face/OpenAI, adecuado para integrarlo en backends existentes.
- Evaluacion comparativa de tecnicas de fusion: al ser un modelo generado con mergekit, resulta util como caso de estudio para investigar el impacto de la fusion de pesos en la calidad percibida frente a los modelos originales.
- Generacion de contenido en ingles para aplicaciones internas: adecuado para tareas de redaccion, resumen o extraccion en dominios donde el ingles es el idioma principal y no se requiere certificacion de licencia comercial.
- Experimentacion academica con cuantizacion: el repositorio ofrece tanto cuantizaciones estaticas como ponderadas/imatrix (i1-GGUF), lo que permite estudiar la degradacion de calidad entre esquemas de cuantizacion en un modelo de ~26B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11 GB para Q2_K, 16-17 GB para Q4_K_S/Q4_K_M, y 23-28 GB para Q6_K/Q8_0, segun los tamanos de fichero publicados.
- GPU recomendadas: RTX 3090/4090 (24 GB) para cuantizaciones Q4 en adelante; A100 40/80 GB o H100 para Q8_0 con contexto largo; GPUs de 12-16 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB) solo viables con Q2_K/Q3_K y posible descarga parcial a RAM.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizaciones Q4_K_S, Q4_K_M o Q5 (16-20 GB); en GPUs de 12-16 GB con Q2_K o Q3_K_S.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el modelo base en transformadores puede servirse con vLLM o TGI si se dispone de VRAM suficiente para pesos sin cuantizar (~52 GB en fp16, estimacion a partir de 26B parametros).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| Infinite-Horizon-26B-A4B-GGUF | ~26B (25.971.339.550) | No disponible | No disponible | GGUF (11 cuantizaciones) | Fusion mergekit, solo ingles |
| Sorihon/Infinite-Horizon-26B-A4B (base) | ~26B | No disponible | No disponible | Transformers/safetensors | Modelo original sin cuantizar |
| mradermacher/Infinite-Horizon-26B-A4B-i1-GGUF | ~26B | No disponible | No disponible | GGUF ponderado/imatrix | Variante de mayor calidad de cuantizacion |
| Alternativas de ~27B en GGUF | No disponible | No disponible | No disponible | No disponible | No se dispone de datos concreto para comparar |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no es posible confirmar si se permite uso comercial; debe consultarse el repositorio base antes de cualquier despliegue en produccion.
- Solo soporta ingles declarado; el rendimiento en castellano u otros idiomas no esta documentado y es probablemente deficiente.
- Es un modelo de fusion (merge), no entrenado especificamente; puede heredar sesgos y artefactos de los modelos origen, que no se detallan.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay benchmarks que cuantifiquen su fiabilidad.
- La cuantizacion Q2_K y Q3_K_M presentan degradacion notable de calidad (la propia model card marca Q3_K_M como "lower quality"); para uso serio se recomienda Q4_K_M o superior.
- La nomenclatura A4B sugiere parametros activos reducidos, pero no se confirma; el rendimiento real por token puede variar respecto a un transformer denso equivalente.
- El repositorio ocupa 187,7 GB por incluir todas las cuantizaciones; conviene descargar solo el fichero necesario.
- No hay informacion sobre longitud de contexto, lo que impide planificar casos de uso con ventanas largas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Infinite-Horizon-26B-A4B-GGUF
- Modelo base: https://huggingface.co/Sorihon/Infinite-Horizon-26B-A4B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Infinite-Horizon-26B-A4B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Infinite-Horizon-26B-A4B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Web del cuantizador: https://www.nethype.de/
