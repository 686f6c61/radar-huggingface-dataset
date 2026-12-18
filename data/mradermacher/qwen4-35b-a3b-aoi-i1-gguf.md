# mradermacher/Qwen4-35B-A3B-Aoi-i1-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Aoi-i1-GGUF` es una coleccion de cuantizaciones GGUF con calibracion imatrix (metodo i1) del modelo base `Kandandan/Qwen4-35B-A3B-Aoi`, un modelo de la familia Qwen4 con arquitectura Mixture-of-Experts (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token. El autor de las cuantizaciones es mradermacher, que publica versiones comprimidas listas para su uso en llama.cpp, Ollama y otros motores compatibles con GGUF.

El modelo base esta etiquetado como multimodal, con soporte de japones, ingles y caracteres multilingues, y ha sido entrenado con tecnicas de RLVR (Reinforcement Learning with Verifiable Rewards). La licencia Apache 2.0 permite uso comercial sin restricciones adicionales. El interes practico de esta publicacion reside en que ofrece 25 variantes de cuantizacion desde 20,8 GB (IQ1_S) hasta 52,0 GB (Q6_K), lo que permite desplegar un MoE de 35B en GPUs de consumo con 24-48 GB de VRAM manteniendo un rendimiento razonable.

El repositorio ocupa 697,8 GB en total porque agrupa todas las variantes, pero el usuario solo necesita descargar el archivo GGUF correspondiente a la cuantizacion elegida. Los metadatos del Hub indican 56.376.690.560 parametros en los pesos completos, cifra superior a los 35B nominales del nombre, probablemente por la inclusion de componentes multimodales (proyector de vision) y embeddings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), multimodal |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B nominales en el nombre |
| Parametros activos | 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_M, Q3_K_S, IQ3_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (todas con calibracion imatrix i1) |
| Idiomas soportados | japones (ja), ingles (en), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce el coste computacional de inferencia a niveles cercanos a un modelo denso de 3B. El modelo base incorpora componentes multimodales, segun los tags `multimodal` y la mencion a `mmproj` en la model card. El entrenamiento incluye RLVR, una tecnica de refuerzo con recompensas verificables que suele emplearse para mejorar razonamiento y matemáticas en modelos de la familia Qwen.

Las cuantizaciones de este repositorio emplean el metodo `i1` de mradermacher, que combina cuantizacion ponderada con un fichero imatrix (matriz de importancia) generado a partir de datos de calibracion. El fichero imatrix se incluye en el repositorio (0,5 GB) para que otros usuarios puedan generar sus propias cuantizaciones. El autor indica que las variantes IQ suelen ser preferibles a las K de tamano similar, y que Q4_K_S es el punto optimo entre tamano, velocidad y calidad, mientras que Q4_K_M es la opcion recomendada para uso general.

## Capacidades

- Generacion de texto conversacional en japones, ingles y otros idiomas multilingues.
- Capacidades multimodales (procesamiento de imagen) segun los tags del modelo base; el soporte efectivo depende de que el motor GGUF cargue el proyector correspondiente.
- Razonamiento mejorado mediante entrenamiento con RLVR, orientado a tareas verificables como matematicas y logica.
- Arquitectura MoE que permite throughput alto con coste por token bajo (3B activos).
- Compatibilidad con endpoints y librerias del ecosistema transformers y llama.cpp.
- Soporte de cuantizacion agresiva hasta IQ1_S, lo que facilita despliegue en hardware limitado.
- No se documenta explicitamente soporte de tool calling, function calling ni modo agente en la informacion disponible.

## Casos de uso

- Atencion al cliente en japones e ingles: el modelo maneja conversaciones multi-turno en ambos idiomas y, al ser MoE con 3B activos, permite servir muchas peticiones concurrentes en una sola GPU.
- Despliegue en estaciones de trabajo con GPU de consumo: la variante Q4_K_M (37,0 GB) cabe en una RTX 4090 de 24 GB solo con offload parcial a CPU, pero Q3_K_M (30,1 GB) o IQ3_M (28,2 GB) permiten un equilibrio razonable con 24 GB de VRAM y RAM del sistema.
- Procesamiento de documentos con imagenes: el componente multimodal permite extraer informacion de capturas, formularios o diagramas en flujos de digitalizacion, siempre que el motor cargue el proyector mmproj.
- Generacion de codigo y asistencia tecnica en entornos con recursos limitados: la cuantizacion Q4_K_S (35,3 GB) ofrece un compromiso de calidad aceptable para autocompletado y explicacion de codigo en ingles.
- Investigacion sobre cuantizacion y evaluacion de calidad: el repositorio incluye 25 variantes y el fichero imatrix, lo que permite comparar perplejidad y calidad entre esquemas IQ y K sobre el mismo modelo base.
- Razonamiento matematico y logico en entornos educativos: el entrenamiento RLVR del modelo base lo hace adecuado para tutoria automatica de problemas verificables, con la ventaja de un coste de inferencia bajo.
- Prototipado rapido con Ollama o llama.cpp: la disponibilidad de GGUF listo para usar permite probar el modelo en minutos sin necesidad de infraestructura de servidores dedicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (tamano del fichero GGUF mas overhead de contexto y KV cache):
  - IQ1_S (20,8 GB): ~22-24 GB de VRAM.
  - IQ2_M (25,0 GB): ~26-28 GB.
  - IQ3_M (28,2 GB): ~30-32 GB.
  - Q4_K_S (35,3 GB): ~37-39 GB.
  - Q4_K_M (37,0 GB, recomendada): ~39-41 GB.
  - Q6_K (52,0 GB): ~54-56 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, RTX A6000 48 GB para cuantizaciones medias y altas; RTX 4090 24 GB solo con cuantizaciones IQ2/IQ3 y offload parcial a CPU.
- Cabe en GPU de consumo: si, en RTX 4090 24 GB con IQ2_XXS (22,8 GB) o IQ2_XS (23,8 GB) y contexto corto; en RTX 3090 24 GB en condiciones similares. Para Q4_K_M se requiere una GPU de 48 GB o configuracion multi-GPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF como llama-cpp-python. No se documenta soporte de vLLM ni TGI para GGUF en la informacion disponible.
- Latencia y throughput: no disponibles. Al ser MoE con 3B activos, se espera throughput alto por token generado en comparacion con un denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Aoi (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF y safetensors |
| Qwen3-30B-A3B | 30B totales / 3B activos | 32K-128K (segun variante) | Apache 2.0 | GGUF y safetensors |
| Mixtral 8x7B | 46,7B totales / 12,9B activos | 32K | Apache 2.0 | GGUF y safetensors |
| DeepSeek-V2-Lite | 15,7B totales / 2,4B activos | 32K | MIT | GGUF y safetensors |

La comparativa se basa en caracteristicas publicas de modelos MoE de tamano similar; no hay datos de rendimiento comparado para este modelo concreto en la informacion disponible.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que la calidad real del modelo base es desconocida y debe evaluarse antes de usarlo en produccion.
- Las cuantizaciones por debajo de Q3 (IQ1, IQ2, Q2_K) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- El modelo esta orientado a japones e ingles; el rendimiento en castellano no esta documentado y podria ser inferior.
- El soporte multimodal en GGUF depende del proyector mmproj, que no aparece listado en los ficheros del repositorio; puede requerir descarga adicional del modelo base.
- La longitud de contexto no esta indicada, lo que impide planificar tareas de contexto largo sin consultar el modelo base.
- Riesgo de alucinacion no cuantificado; al ser un modelo conversacional sin benchmarks publicados, conviene validar salidas en dominios sensibles.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de terceros (`Kandandan/Qwen4-35B-A3B-Aoi`) y conviene verificar su procedencia y terminos antes de redistribuir.
- El repositorio ocupa 697,8 GB; descargar el repo completo es innecesario y conviene seleccionar solo el fichero GGUF deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Aoi-i1-GGUF
- Modelo base: https://huggingface.co/Kandandan/Qwen4-35B-A3B-Aoi
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Aoi-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Qwen4-35B-A3B-Aoi-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
