# Andy5k/Qwen4-35B-A3B-Mix-GGUF

## Resumen
Qwen4-35B-A3B-Mix (IQ1_S) es una cuantizacion GGUF experimental del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario Andy5k. Se trata de una mezcla a nivel de tensor construida automaticamente por un agente de IA: para cada uno de los 911 tensores del modelo se ha copiado byte a byte la version mas pequena encontrada en tres cuantizaciones GGUF existentes (Unsloth UD-IQ1_S, QUASAR-QAT IQ1_S e ISTA-DASLab GSQ-RCO IQ2_S), sin recuantizar ni reentrenar nada. El resultado es un archivo de 9,28 GB con 1,97 bits por peso de media, aproximadamente un 5% mas pequeno que las dos alternativas IQ1_S de referencia.

El modelo base Qwen4-35B-A3B tiene 35.896.231.808 parametros totales y arquitectura MoE (Mixture of Experts) con atencion lineal y atencion dispersa, ademas de una capa MTP (multi-token prediction). El repositorio proporciona tambien un proyector de vision (`mmproj-F16.gguf`) copiado sin cambios de Unsloth y una tabla de n-gramas en formato IQ4_NL en un segundo shard obligatorio.

Su relevancia es limitada: el propio autor advierte que es un experimento no evaluado con benchmarks, que solo se ha verificado con una prueba basica en CPU y seis prompts cortos, y que mezclar tensores de tres fuentes distintas puede degradar la calidad. No es una cuantizacion recomendada para produccion; las cuantizaciones originales de Unsloth, QUASAR-QAT o ISTA-DASLab son las opciones fiables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con atencion lineal y atencion dispersa, mas capa MTP (multi-token prediction) |
| Parametros totales | 35.896.231.808 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (prueba realizada con 4096 tokens) |
| Tipos de cuantizacion | Mezcla de IQ1_S, IQ2_XXS, IQ1_M, IQ4_XS, Q4_K, Q5_K, Q8_0, IQ4_NL, BF16 y F32 segun tensor; media de 1,97 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (split en 2 shards) + `mmproj-F16.gguf` |
| Tamano del repo | 21,7 GB (9,28 GB shard 1 + 11,52 GB shard 2 + 0,90 GB proyector) |
| Peso en GPU (excluyendo embedding y capa MTP) | 8,49 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Pipeline | text-generation |
| Libreria | gguf |

## Arquitectura y entrenamiento
El modelo no ha sido entrenado ni recuantizado por el autor de esta mezcla. La arquitectura subyacente es la del base Qwen4-35B-A3B: un transformer MoE con 40 capas principales, atencion lineal (tensores de proyeccion input/output cuantizados en IQ4_XS, Q4_K y Q5_K) combinada con atencion dispersa (tensores key/value en Q5_K, query/output en IQ4_XS, Q4_K y Q5_K), un indexer de atencion en BF16, expertos compartidos en Q5_K/F32, router en F32, hyper-connections (down en Q8_0, up en Q4_K) y una capa MTP de 30 tensores. Los datos de entrenamiento del modelo base no estan disponibles en la informacion proporcionada.

La innovacion de esta publicacion es exclusivamente metodologica: `build_mix.py` (solo libreria estandar de Python) recorrio los 911 tensores de las tres cuantizaciones de origen, eligio la version de menor tamano para cada tensor (con preferencia por Unsloth en caso de empate de tamano, seguida de QUASAR) y los ensamblo en un archivo GGUF nuevo reutilizando metadatos y tokenizer de Unsloth. De Unsloth se tomaron 822 tensores, de QUASAR 79 y de ISTA 10. No hubo etapa de calibracion, imatrix ni ajuste de calidad; el autor elimino las etiquetas de imatrix y quantizer por no describir ya el archivo resultante. El repositorio incluye `manifest.json` con fuente y SHA-256 de cada tensor para trazabilidad.

## Capacidades
- Generacion de texto conversacional en formato chat (la plantilla de chat proviene de Unsloth).
- Uso probable de tool calling y agentes heredado del base Qwen4-35B-A3B, aunque no ha sido verificado en esta mezcla (el autor lo lista explicitamente como "not checked").
- Capacidades multimodales (vision) solo si se carga el `mmproj-F16.gguf` adicional copiado de Unsloth; no verificadas en esta mezcla.
- Razonamiento y matematicas basicas verificados en seis prompts cortos en CPU (un calculo, un porcentaje, una funcion Python, un acertijo, una traduccion EN-DE y un hecho), con temperature 0.
- Soporte de decodificacion especulativa con la capa MTP incluida en el archivo, aunque no ha sido probada.
- Contexto largo: capacidad real desconocida; solo se probo con 4096 tokens.
- Capacidades multilingues: no disponibles en los metadatos del repositorio.

## Casos de uso
- Evaluacion experimental de mezcla de cuantizaciones: util para investigadores que quieran reproducir o auditar el metodo de "tomar el tensor mas pequeno de cada fuente" con el `manifest.json` y `build_mix.py` incluidos, comparando la perplexity resultante frente a las tres cuantizaciones originales.
- Pruebas de arranque en entornos con poca VRAM: con 8,49 GB de pesos en GPU, cabe en tarjetas consumer de 12 GB (RTX 3060 12GB, RTX 4070) ejecutando llama.cpp con `-ngl 99`, aunque con margen reducido para KV cache.
- Prototipado rapido en CPU: la prueba de humo se realizo exclusivamente en CPU con llama.cpp b13665 y contexto 4096, por lo que sirve para validar que un servidor `llama-server` arranca y responde en maquinas sin GPU.
- Integracion en lanzadores que exigen `mmproj`: el repositorio incluye `mmproj-F16.gguf` de Unsloth para que herramientas como Splash puedan instalar y servir el modelo, un caso practico de compatibilidad de infraestructura.
- Base para cuantizaciones derivadas: al estar dividido en 40 capas con tipos documentados por parte (expertos, atencion lineal, atencion dispersa, hyper-connections), sirve como punto de partida para experimentos de cuantizacion mixta por capa.
- Aprendizaje sobre formato GGUF: el archivo y los scripts asociados ejemplifican como se estructura un GGUF MoE con sharding, tabla de n-gramas y proyector de vision separado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el modelo es experimental y no ha sido evaluado con benchmarks; la unica verificacion es una prueba de humo con seis prompts cortos en CPU, llama.cpp b13665, contexto 4096, temperature 0, sin usar la capa MTP. En dicha prueba el modelo respondio correctamente a todos los prompts; en uno de ellos (un acertijo) dio primero una respuesta incorrecta y luego se autocorrigio, y la funcion Python generada solo se reviso parcialmente.

| Metrica | Valor |
|---|---|
| Benchmarks publicados | ninguno |
| Prueba de humo | 6/6 prompts cortos correctos en CPU |
| Tasa de aciertos en acertijo | 1 fallo inicial con autocorreccion posterior |
| Comparacion con cuantizaciones de origen | no realizada por el autor |

## Requisitos de hardware
- VRAM estimada para inferencia: 8,49 GB de pesos en GPU (excluyendo embedding y capa MTP) mas memoria de trabajo y KV cache. Con contexto 4096 el autor no reporta consumo total.
- GPU recomendadas para uso real del base Qwen4-35B-A3B: no disponibles en la informacion proporcionada; para esta cuantizacion de 1,97 bpw, tarjetas consumer con 10-12 GB de VRAM son el limite practico.
- Cabe en GPU consumer: si, con reservas, en RTX 3060 12GB, RTX 4070 y similares con 12 GB o mas; en GPUs de 8 GB no hay margen para el contexto completo.
- Opciones de despliegue: llama.cpp (requiere version con soporte Qwen4; probado con b13665), `llama-server` con `-ngl 99 --jinja`. No se ha probado en vLLM, TGI, Ollama ni con GPU.
- Latencia y throughput: no disponibles. La unica referencia es la prueba en CPU con 4096 tokens de contexto, sin cifras de rendimiento publicadas.
- Nota: el segundo shard (`00002-of-00002.gguf`, 11,52 GB) contiene la tabla de n-gramas IQ4_NL y debe colocarse junto al primer shard en la misma carpeta; la huella en disco es de unos 22,6 GB incluyendo el proyector.

## Comparativa con modelos similares

| Modelo | Tamano archivo | Bits por peso | Peso en GPU | Licencia | Estado |
|---|---:|---:|---:|---|---|
| Qwen4-35B-A3B-Mix (este) | 9,28 GB | 1,97 | 8,49 GB | Apache 2.0 | Experimental, sin benchmarks |
| unsloth/Qwen4-35B-A3B-GGUF (UD-IQ1_S) | 9,75 GB | 2,08 | 8,97 GB | Apache 2.0 | Cuantizacion de referencia, 822 tensores usados aqui |
| QUASAR-QAT/Qwen4-35B-A3B-GGUF (IQ1_S) | 9,74 GB | 2,07 | 8,94 GB | Apache 2.0 | Cuantizacion QAT, 79 tensores usados aqui |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (IQ2_S) | 13,39 GB | 2,75 | 11,87 GB | Apache 2.0 | Cuantizacion de 2 bits, 10 tensores usados aqui |

La ventaja de la mezcla frente a las dos IQ1_S es de aproximadamente un 5% menos de tamano; el autor recomienda usar directamente las fuentes originales si se busca una cuantizacion pequena fiable.

## Limitaciones y advertencias
- Modelo experimental sin benchmarks: solo supero seis prompts cortos; no hay evidencia de que sus respuestas sean comparables a las de las cuantizaciones de origen.
- Mezcla heterogenea de tensores: las tres fuentes prepararon sus tensores por separado, posiblemente con ajustes que asumen tensores vecinos propios; mezclarlos puede degradar la calidad.
- No verificado: contexto largo, tool calling, imagenes, razonamiento largo, inferencia en GPU y decodificacion especulativa con la capa MTP.
- Riesgo de alucinacion: alto e impredecible dado el nivel de cuantizacion (1,97 bpw) y la ausencia de evaluaciones; en el propio test se observo una respuesta incorrecta inicial en un acertijo.
- Idiomas: no disponibles en los metadatos; no hay confirmacion de soporte multilingue más alla de la traduccion EN-DE de la prueba de humo.
- Restricciones de licencia: Apache 2.0 (heredada del base y de las fuentes), sin restricciones adicionales conocidas.
- Requiere construir el modelo con llama.cpp con soporte Qwen4; el resultado depende de la version del runtime.
- Repositorio con 4 descargas y 0 likes, creado el 23 de diciembre de 2026 y actualizado al dia siguiente: no hay senal de uso comunitario ni de mantenimiento.
- Atribucion obligatoria a Unsloth, QUASAR-QAT e ISTA-DASLab: todo el trabajo de cuantizacion es suyo; esta mezcla solo selecciona tensores.
- El archivo de vision (`mmproj-F16.gguf`) es un anadido posterior del 24 de diciembre de 2026 para compatibilidad con lanzadores; no forma parte de la mezcla y no ha sido probado.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Andy5k/Qwen4-35B-A3B-Mix-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizacion QUASAR-QAT: https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-GGUF
- Cuantizacion ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
