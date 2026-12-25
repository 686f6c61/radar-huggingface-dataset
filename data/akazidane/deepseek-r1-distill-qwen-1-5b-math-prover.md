# akazidane/DeepSeek-R1-Distill-Qwen-1.5B-Math-Prover

## Resumen
DeepSeek-R1-Distill-Qwen-1.5B-Math-Prover es una distribucion en formato GGUF del modelo destilado DeepSeek-R1 sobre la base Qwen2 de 1.500 millones de parametros, publicada por el usuario akazidane en Hugging Face. La model card del repositorio no describe el proceso de destilacion ni el ajuste especifico de "Math-Prover": se limita a indicar que la conversion a GGUF se realizo con la herramienta de Unsloth y a listar los ficheros de pesos disponibles.

El repositorio agrupa catorce variantes de cuantizacion, desde BF16 y F16 hasta IQ2_XXS, lo que permite ejecutar el modelo en hardware muy modesto, incluido CPU, mediante llama.cpp. Los metadatos del Hub registran 1.777.088.000 parametros de pesos completos y un tamano de repositorio de 20,1 GB.

Su relevancia practica reside en que empaqueta un modelo de razonamiento destilado de 1,5B en un unico repositorio listo para `llama-cli` y `llama.cpp` con soporte de plantilla Jinja, sin necesidad de descargar los pesos originales en safetensors ni de convertir el modelo manualmente. No obstante, el repositorio no aporta informacion verificada sobre licencia, idiomas, contexto, datos de entrenamiento ni evaluaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only); datos tecnicos de la variante destilada no disponibles |
| Parametros totales | 1.777.088.000 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_1, Q4_0, Q3_K_M, Q2_K_L, IQ4_XS, IQ3_XXS, IQ2_M, IQ2_XXS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo es una distribucion GGUF del destilado DeepSeek-R1 sobre la base Qwen2 de 1,5B, segun indica la clave `qwen2` en los tags del repositorio. La model card no detalla la variante exacta de Qwen2, el numero de capas, las dimensiones de atencion ni si se empleo atencion de ventana deslizante o GQA.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del corpus, el procedimiento de destilacion, posibles fases de RLHF o DPO, ni sobre las particularidades del ajuste que justifica el sufijo "Math-Prover". La unica etapa tecnica documentada es la conversion a GGUF de los ficheros de pesos originales mediante Unsloth.

## Capacidades
- Generacion de texto conversacional en formato chat (`conversational` en los tags del Hub).
- Capacidad de razonamiento y resolucion de problemas matematicos, heredada del linaje DeepSeek-R1, con etiquetas think en la salida del modelo original; el repositorio usa plantilla Jinja (`--jinja`).
- Ejecucion en llama.cpp y llama-cli, tanto por identificador de Hugging Face como desde fichero GGUF local.
- Compatibilidad con endpoints mediante el tag `endpoints_compatible` del Hub.
- Capacidades multilingues, soporte de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso
- Resolucion de problemas matematicos en local: ejecutar las variantes Q4_K_M o Q5_K_M con `llama-cli` y `--jinja` para obtener cadenas de razonamiento paso a paso en equipos sin GPU dedicada.
- Asistente de escritorio sin conexion: desplegar el GGUF Q4_0 o Q4_K_M en una aplicacion basada en llama.cpp para consultas conversacionales y de calculo sin enviar datos a la nube.
- Prototipado rapido de aplicaciones con plantilla Jinja: usar el formato chat integrado para validar prompts y flujos conversacionales antes de migrar a un modelo mayor.
- Evaluacion de cuantizaciones: comparar IQ2_XXS, Q4_K_M y Q8_0 sobre el mismo modelo para medir la perdida de calidad en problemas matematicos segun el nivel de compresion.
- Integracion en endpoints compatibles: servir el modelo GGUF a traves de un endpoint con la interfaz de chat gracias al tag `endpoints_compatible`.
- Educacion y autoaprendizaje: disponer de un modelo de 1,5B de razonamiento para explicar pasos intermedios en ejercicios de matematica en entornos restringidos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (calculada a partir del numero de parametros y del tamano de fichero implicito en el repositorio): aproximadamente 3,5 GB en BF16 y F16, 1,7 GB en Q8_0, 1,1 GB en Q4_K_M y en torno a 0,6-0,8 GB en IQ2_XXS e IQ2_M.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (RTX 3050 8 GB, RTX 4060, RTX 4090, A100, H100) ejecuta holgadamente las variantes Q4 y Q5; las variantes BF16 y F16 son viables en GPUs de 8 GB o superiores.
- Cabe en GPU de consumo: si, en tarjetas con 4-8 GB de VRAM para cuantizaciones Q4/IQ4, y en CPU via llama.cpp para las variantes Q2 a Q5, segun el tamano de contexto elegido.
- Opciones de despliegue: llama.cpp, llama-cli y llama-mtmd-cli (este ultimo citado en la model card), Ollama y servidores compatibles con GGUF; vLLM y TGI no estan documentados para este repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| akazidane/DeepSeek-R1-Distill-Qwen-1.5B-Math-Prover | 1,78B | no disponible | no disponible | GGUF (14 cuantizaciones) | Hugging Face, 0 descargas, 0 likes |
| DeepSeek-R1-Distill-Qwen-1.5B (modelo base) | 1,5B | no disponible en esta ficha | no disponible en esta ficha | safetensors y variantes comunitarias | Publicado por DeepSeek; popular y ampliamente descargado |
| Qwen2-1.5B | 1,5B | no disponible en esta ficha | no disponible en esta ficha | safetensors, GGUF | Modelo base preentrenado de Alibaba |
| Llama-3.2-1B | 1,2B | no disponible en esta ficha | no disponible en esta ficha | safetensors, GGUF | Publicado por Meta |

La comparativa se limita a la identidad de los modelos; el repositorio no aporta datos propios de rendimiento que permitan contrastar calidad o latencia frente a estas alternativas.

## Limitaciones y advertencias
- El repositorio no declara licencia: no puede asumirse permiso de uso comercial sin verificar la licencia del modelo base (DeepSeek-R1-Distill-Qwen-1.5B) y de Qwen2.
- No se detalla el proceso de destilacion ni el ajuste "Math-Prover", por lo que no hay garantia documentada de mejoras en demostracion matematica frente al destilado original.
- Riesgo de alucinacion en cadenas de razonamiento largas, especialmente en variantes muy comprimidas como IQ2_XXS o IQ2_M.
- La model card menciona `llama-mtmd-cli` "for multimodal models", pero el repositorio contiene un modelo de texto Qwen2; no debe asumirse soporte multimodal.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto; el modelo hereda las limitaciones del base Qwen2 de 1,5B.
- El repositorio registra 0 descargas y 0 likes en el Hub: no hay evidencia comunitaria de calidad ni de funcionamiento en produccion.
- El tamano del repositorio (20,1 GB) se debe a la suma de catorce cuantizaciones; descargar el repositorio completo no es necesario, conviene seleccionar un unico fichero GGUF.

## Enlaces
- Hugging Face: https://huggingface.co/akazidane/DeepSeek-R1-Distill-Qwen-1.5B-Math-Prover
- Unsloth (herramienta de conversion citada): https://github.com/unslothai/unsloth
