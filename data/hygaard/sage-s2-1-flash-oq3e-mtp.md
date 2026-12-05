# Hygaard/Sage-S2.1-Flash-oQ3e-mtp

## Resumen

Sage-S2.1-Flash-oQ3e-mtp es una conversión cuantizada del modelo multimodal y agéntico Sage S2.1 Flash, desarrollado por Shanghai Artificial Intelligence Laboratory / InternLM. Esta versión concreta la publica el usuario Hygaard y está pensada para ejecutarse en Apple Silicon mediante MLX. El modelo base se construye sobre la arquitectura GLM-5.3-Flash y combina procesamiento de texto, visión y capacidades científicas y agénticas.

La conversión aplica cuantización mixta de precisión (oQ3e) con un almacenamiento efectivo de 3,69 bits por peso, lo que reduce el checkpoint original a 148,35 GB distribuidos en 29 shards. Se conservan íntegros el conjunto completo de expertos, el codificador de visión, la cabeza de predicción multi-token (MTP) y el tokenizador, procesador y plantilla de chat originales. No se aplicó entrenamiento adicional, abliteration ni poda de expertos.

El modelo resulta relevante para quien necesite desplegar un modelo de 321.323 millones de parámetros con capacidades multimodales y agénticas en hardware Apple Silicon, donde las opciones de cuantización de alta calidad para arquitecturas MoE son escasas. La licencia MIT facilita su uso comercial, aunque el requisito de memoria y el ecosistema de ejecución (oMLX) limitan su adopción a entornos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLM-5.3-Flash (transformer MoE con atención lineal e híbrida, MTP) |
| Parametros totales | 321.323.031.390 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ3e mixta (3-bit/4-bit expertos enrutados, 8-bit atención/proyecciones/embeddings, BF16 visión y convoluciones, FP32 routers y bias) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (29 shards, 148,35 GB / 138,16 GiB) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura GLM-5.3-Flash, un transformer de mezcla de expertos (MoE) que incorpora atención lineal e híbrida, conexiones recurrentes con controles de decaimiento y una cabeza de predicción multi-token (MTP) para decodificación especulativa nativa. La model card de la conversión detalla la distribución de componentes: los expertos MoE enrutados concentran 311.653.564.416 parámetros, las proyecciones de atención 6.088.556.544, los expertos compartidos 1.082.130.432 y el codificador de visión 563.627.008, entre otros. La conversión conserva además nueve proyectores científicos en FP32 (0,168 GB) y una proyección de fusión MTP de 33.554.432 parámetros.

El proceso de cuantización lo realizó la herramienta nativa oMLX 0.8.0rc1 con calibración sobre 128 muestras de 512 tokens cada una, extraídas de un corpus de código y multilingüe incluido. No se dispone de información sobre el volumen de tokens de entrenamiento del modelo base, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el codificador de visión incluido en BF16.
- Capacidades científicas: el modelo base incorpora proyectores científicos y requiere los codificadores SciPerception correspondientes para entradas científicas.
- Soporte de tool calling y function calling, según indica la model card para el runtime oMLX.
- Razonamiento agéntico y multi-paso, con decodificación MTP nativa para acelerar la generación.
- Capacidades multilingües: la calibración usó un corpus multilingüe, aunque no se detallan los idiomas soportados.
- Modo de predicción multi-token (MTP) para decodificación especulativa.

## Casos de uso

- Asistente científico multimodal: el modelo puede recibir figuras, tablas o diagramas junto a texto y razonar sobre ellos, apoyándose en los proyectores científicos y los codificadores SciPerception para tareas de interpretación de resultados experimentales.
- Automatización agéntica con tool calling: integrado en oMLX, puede orquestar llamadas a funciones externas en flujos multi-paso, útil para pipelines de investigación que consultan bases de datos o APIs.
- Análisis de documentación técnica con imágenes: al conservar el codificador de visión, permite extraer información de capturas, gráficos y esquemas en manuales o papers.
- Generación de código asistida en local: la cuantización de 3,69 BPW y el soporte de tool calling permiten desplegarlo en estaciones de trabajo Apple Silicon para autocompletado y revisión de código sin depender de la nube.
- Prototipado de agentes conversacionales: su ventana de contexto (no disponible) y su naturaleza MoE lo hacen adecuado para experimentar con agentes que mantienen estado a lo largo de interacciones.
- Investigación sobre cuantización de MoE: el repositorio incluye mapas de precisión por bloque y datos CSV/JSON de precisión por tensor, lo que lo convierte en material de referencia para estudiar el impacto de la cuantización mixta en modelos de gran tamaño.
- Despliegue de un modelo de 321B en hardware de consumo Apple: con 148,35 GB de pesos, es viable en equipos con memoria unificada suficiente (por ejemplo, Mac Studio con 192 GB o más), algo imposible con el checkpoint BF16 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 148,35 GB solo para pesos; el runtime y la caché KV requieren memoria adicional, por lo que se recomienda un mínimo de 192 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada alta (Mac Studio M2 Ultra de 192 GB, M3/M4 Max con 128-192 GB). No es compatible con GPUs NVIDIA/AMD mediante MLX.
- Cabe en GPU de consumo: solo en equipos Apple con memoria unificada suficiente; no cabe en RTX 4090 (24 GB) ni en GPUs de consumo convencionales.
- Opciones de despliegue: oMLX 0.8.0rc1 (runtime recomendado por el autor, con soporte de texto, imágenes, tool calling y MTP nativo). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Sage-S2.1-Flash-oQ3e-mtp | 321,3 B | no disponible | 3,69 BPW efectivos | MIT | Apple Silicon (MLX) |
| Sage-S2.1-Flash-oQ5e-mtp | 321,3 B | no disponible | 5,61 BPW efectivos (225,36 GB) | MIT | Apple Silicon (MLX) |
| Sage-S2.1-Flash (base) | 321,3 B | no disponible | BF16/FP32 | MIT | no disponible |

La variante oQ5e del mismo autor ofrece mayor fidelidad (5,61 BPW, 225,36 GB) a cambio de más memoria. No se dispone de datos de benchmarks que permitan comparar el rendimiento entre variantes ni con modelos de otras familias.

## Limitaciones y advertencias

- La cuantización a 3,69 BPW puede degradar la calidad respecto al checkpoint original, especialmente en los expertos enrutados a 3 bits; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- El modelo está ligado al runtime oMLX 0.8.0rc1; no se garantiza su funcionamiento en otros frameworks ni en GPUs no Apple.
- Requiere mantener juntos el tokenizador, procesador y plantilla de chat incluidos; sustituirlos puede romper el comportamiento esperado.
- Las entradas científicas requieren codificadores SciPerception adicionales que no se incluyen en el repositorio.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones de sesgo ni de robustez.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que dificulta planificar su uso en producción multilingüe o con documentos largos.
- El uso comercial está permitido por la licencia MIT, pero conviene verificar las condiciones del modelo base y de los codificadores científicos externos.
- El tamaño del repositorio (148,5 GB) y la necesidad de memoria unificada alta limitan su despliegue a infraestructura específica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hygaard/Sage-S2.1-Flash-oQ3e-mtp
- Modelo base: https://huggingface.co/internlm/Sage-S2.1-Flash
- Variante oQ5e: https://huggingface.co/Hygaard/Sage-S2.1-Flash-oQ5e-mtp
- Detalles de conversión: https://huggingface.co/Hygaard/Sage-S2.1-Flash-oQ3e-mtp/blob/main/CONVERSION.json
- Precisión por tensor (CSV): https://huggingface.co/Hygaard/Sage-S2.1-Flash-oQ3e-mtp/blob/main/WEIGHT_PRECISION.csv
- Precisión por tensor (JSON): https://huggingface.co/Hygaard/Sage-S2.1-Flash-oQ3e-mtp/blob/main/WEIGHT_PRECISION.json
