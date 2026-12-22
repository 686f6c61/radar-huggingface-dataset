# mradermacher/ScarletKc-3.0-Flash-ST-v4.0-i1-GGUF

## Resumen

ScarletKc-3.0-Flash-ST-v4.0-i1-GGUF es una cuantizacion en formato GGUF, generada por mradermacher, del modelo RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0. El modelo base es una variante afinada para roleplay y escritura creativa sobre una arquitectura Qwen4 MoE multimodal, con especial orientacion a conversacion estilo SillyTavern y contenido para adultos. La cuantizacion emplea ficheros imatrix (i1) para mejorar la calidad en rangos bajos de bits.

El modelo esta pensado para ejecucion local en entornos de escritorio y servidores modestos, ofreciendo un abanico amplio de niveles de cuantizacion (desde IQ1_S hasta Q6_K) que permiten ajustar el equilibrio entre calidad y requisitos de memoria. Su relevancia actual radica en la popularizacion de los modelos MoE con pocos parametros activos, que ofrecen throughput alto en hardware de consumo manteniendo una calidad conversacional notable.

Los metadatos del Hub indican 56.376.690.560 parametros totales (56,4 mil millones), lo que resulta llamativo frente al nombre del modelo base (35B-A3B), por lo que conviene verificar el dato antes de planificar despliegues. El repositorio ocupa 687,6 GB en total, incluyendo todas las variantes cuantizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (familia Qwen4, segun tags) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre del modelo base sugiere 35B |
| Parametros activos | No disponible con precision; el nombre del modelo base indica A3B (3B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | Chino (zh), ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix) |

## Arquitectura y entrenamiento

La model card indica que el modelo base pertenece a la familia Qwen4 con arquitectura MoE (Mixture of Experts) y capacidad multimodal, segun los tags `qwen4_moe`, `moe` y `multimodal`. El modelo base ha sido afinado (fine-tuning) sobre RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0, con especializacion en roleplay, escritura creativa y conversacion, y con una etapa de DPO segun los tags. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni detalles tecnicos del proceso de alineacion.

La cuantizacion realizada por mradermacher utiliza ficheros imatrix (importance matrix) generados con el metodo i1, que permiten obtener cuantizaciones de baja precision con perdida de calidad reducida. Los ficheros GGUF estan disenados para su uso con llama.cpp y derivados (Ollama, LM Studio, KoboldCpp, etc.). Al tratarse de un modelo multimodal, los ficheros mmproj correspondientes se encuentran en el repositorio estatico enlazado desde la model card.

## Capacidades

- Generacion de texto conversacional y escritura creativa, con enfasis declarado en roleplay y estilo SillyTavern.
- Capacidad multimodal (vision), segun los tags del modelo; los ficheros mmproj estan en el repositorio estatico.
- Soporte multilingue limitado a chino, ingles y japones segun los metadatos.
- Afinado con DPO, orientado a preferencias conversacionales.
- Contenido para adultos (tag `not-for-all-audiences` y `nsfw`).
- No se documenta explicitamente soporte de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Personajes conversacionales y roleplay local: el modelo esta afinado especificamente para este escenario (tags `roleplay`, `sillytavern`), y las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutarlo en GPUs de consumo con 24 GB o menos.
- Escritura creativa asistida en ingles, chino o japones: la especializacion en creative-writing y el afinado DPO lo hacen adecuado para generar narrativa y dialogos con estilo consistente.
- Front-ends de chat local (SillyTavern, KoboldCpp, LM Studio): el formato GGUF con decenas de variantes de cuantizacion facilita integrarlo en estas herramientas sin necesidad de infraestructura adicional.
- Prototipado de asistentes conversacionales multilingues en entornos con pocos recursos: el bajo numero de parametros activos (si se confirma A3B) permite throughput alto en GPUs consumer.
- Generacion multimodal en local: si se descarga el fichero mmproj del repositorio estatico, puede procesar imagenes junto con texto para descripcion o narracion visual.
- Evaluacion de cuantizaciones: el repositorio incluye el fichero imatrix y 23 variantes, lo que permite comparar calidad frente a tamano en un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (solo pesos, sin overhead de contexto):
  - i1-IQ1_S (20,1 GB) a i1-IQ2_M (24,4 GB): aproximadamente 20-25 GB de VRAM, apto para RTX 3090/4090 (24 GB) con cuantizaciones IQ1/IQ2 ajustadas.
  - i1-Q3_K_M (29,6 GB) a i1-IQ4_XS (31,6 GB): requiere 32 GB o mas, por ejemplo A6000, RTX A6000 o dos GPUs consumer.
  - i1-Q4_K_M (36,7 GB): recomendado como equilibrio calidad/tamano; requiere 40-48 GB de VRAM (A100 40GB, L40S, o configuraciones multi-GPU).
  - i1-Q6_K (51,8 GB): requiere 64 GB o mas (A100 80GB, H100).
- Cabe en GPU consumer (24 GB) solo en cuantizaciones IQ1/IQ2, con calidad reducida; para Q4_K_M se necesita hardware profesional o multi-GPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp y cualquier runtime compatible con GGUF. No se menciona soporte de vLLM ni TGI para esta cuantizacion concreta.
- Latencia y throughput: no disponibles. Al ser MoE con pocos parametros activos (segun el nombre del modelo base), se espera throughput alto en relacion al tamano total, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ScarletKc-3.0-Flash-ST-v4.0-i1-GGUF | 56,4B totales (metadatos), ~3B activos segun nombre base | No disponible | Apache 2.0 | GGUF (i1) | Fine-tune de roleplay sobre Qwen4 MoE multimodal |
| RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0 | 35B-A3B (segun nombre) | No disponible | No disponible | Safetensors (base) | Modelo base del que deriva esta cuantizacion |
| Cuantizaciones estaticas ScarletKc-3.0-Flash-ST-v4.0-GGUF | Mismo modelo base | No disponible | Apache 2.0 | GGUF (estaticas) | Misma familia, sin imatrix; incluye mmproj |

No se dispone de datos suficientes para comparar con modelos de otras familias (por ejemplo, Qwen2.5, Llama 3.1 o Mistral) en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Contenido NSFW: el modelo esta afinado para contenido para adultos; no es adecuado para despliegues en entornos sensibles sin filtros adicionales.
- Idiomas: solo se declaran chino, ingles y japones; el rendimiento en castellano no esta garantizado.
- Discrepancia en parametros: los metadatos del Hub indican 56,4B totales, mientras que el nombre del modelo base sugiere 35B-A3B; conviene verificar antes de dimensionar hardware.
- Riesgo de alucinacion: no hay benchmarks publicados que permitan estimar la fiabilidad factual del modelo.
- Cuantizaciones muy bajas (IQ1, IQ2, Q2_K): la propia model card advierte de calidad muy baja ("for the desperate", "very low quality"); no se recomiendan para produccion.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y sus datos de entrenamiento pueden tener restricciones adicionales no documentadas en esta ficha.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados.
- El repositorio ocupa 687,6 GB en total; descargar todas las variantes es inviable en la mayoria de entornos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/ScarletKc-3.0-Flash-ST-v4.0-i1-GGUF
- Modelo base: https://huggingface.co/RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/ScarletKc-3.0-Flash-ST-v4.0-GGUF
- Pagina de descargas: https://hf.tst.eu/model#ScarletKc-3.0-Flash-ST-v4.0-i1-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgra
