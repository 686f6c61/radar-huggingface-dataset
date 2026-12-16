# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive es un archivo publico de cuantizaciones GGUF del modelo Qwen4-35B-A3B-Uncensored, publicado por GCSA-AiLab. El modelo base es una variante sin censura (uncensored) del Qwen4-35B-A3B oficial de Qwen, un modelo vision-lenguaje de tipo mixture-of-experts (MoE) orientado a documentos largos, programacion y tareas de varios pasos. El repositorio actua como archivo original con tres variantes de cuantizacion (Q4_K_M, Q6_K y Q8_0) y un proyector multimodal `mmproj` opcional para entrada de imagen.

El modelo destaca por su ventana de contexto nativa de 1.048.576 tokens y por una arquitectura que alterna atencion lineal y atencion dispersa (sparse attention) para reducir la cache necesaria en secuencias largas. El backbone de lenguaje tiene 35.000 millones de parametros con unos 3.000 millones activos por token (de ahi el sufijo A3B), a los que se suman componentes separados: 20.000 millones para embeddings de n-gramas y 2.000 millones para prediccion multi-token (MTP). Los metadatos del Hub reportan 55.518.065.792 parametros totales de pesos.

Es relevante ahora porque combina contexto de un millon de tokens, capacidades multimodales (texto, imagen y video) y un formato GGUF listo para ejecutarse en runtimes locales como llama.cpp u Ollama, lo que permite desplegar un modelo MoE de gran tamano en hardware de consumo con cuantizacion agresiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) de 40 capas con atencion lineal y dispersa alternada; backbone de lenguaje de 35B con 3B activos por token, mas 20B en embeddings de n-gramas y 2B en MTP |
| Parametros totales | 55.518.065.792 (metadatos del Hub) |
| Parametros activos | ~3.000 millones por token en el backbone de lenguaje |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q6_K, Q8_0; proyector multimodal mmproj en Q8_0; MTP opcional en Q8_0 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (21 shards por variante; 22 ficheros contando el mmproj) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos de 40 capas. El backbone de lenguaje contiene 35.000 millones de parametros pero solo activa aproximadamente 3.000 millones por token, lo que reduce el coste computacional por paso de inferencia frente a un modelo denso de tamano equivalente. La innovacion tecnica principal es la alternancia de mecanismos de atencion lineal y atencion dispersa, disenada para disminuir el consumo de memoria de la cache KV en secuencias muy largas, lo que hace viable el contexto de 1.048.576 tokens.

A la arquitectura principal se anaden dos componentes separados: 20.000 millones de parametros dedicados a embeddings de n-gramas y 2.000 millones para prediccion multi-token (MTP, multi-token prediction), que puede usarse de forma opcional en runtimes que lo soporten. El modelo es multimodal: acepta texto, imagenes y video como entrada, y produce texto o codigo como salida, mediante un proyector de vision (`mmproj`) que debe cargarse junto al modelo. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El origen declarado es la version FP8 oficial (`Qwen/Qwen4-35B-A3B-FP8`), sobre la que GCSA-AiLab ha producido la variante sin censura y su cuantizacion a GGUF.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Razonamiento de varios pasos y trabajo sobre documentos largos gracias a la ventana de 1.048.576 tokens.
- Generacion y analisis de codigo; el modelo puede comparar capturas de interfaz con el codigo CSS correspondiente.
- Capacidades multimodales: entrada de imagen (requiere el proyector `mmproj`) y de video, con salida en texto o codigo.
- Ajuste del esfuerzo de razonamiento: el usuario puede solicitar un razonamiento mas profundo o una respuesta directa.
- Prediccion multi-token (MTP) opcional para acelerar la decodificacion en runtimes compatibles.
- Variante sin censura (uncensored), que elimina parte de las restricciones de rechazo del modelo original.
- No se menciona soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso

- Revision de interfaz contra codigo: el modelo compara una captura de pantalla con el CSS o el codigo fuente, identifica problemas de maquetacion (por ejemplo, un boton de pago oculto) y propone la correccion minima junto con una prueba para pantallas estrechas. Es adecuado por su entrada de imagen y su capacidad de razonamiento sobre codigo.
- Analisis de documentos extensos: con 1.048.576 tokens de contexto, puede procesar libros tecnicos, expedientes o repositorios completos en una sola pasada, sin necesidad de trocear el contenido, gracias a la atencion lineal y dispersa que reduce la cache.
- Asistente de programacion en local: las cuantizaciones Q4_K_M (32,6 GiB) y Q6_K (39,1 GiB) permiten ejecutar el modelo con llama.cpp u Ollama en una estacion de trabajo con GPU de 48 GB o en configuraciones multi-GPU, sirviendo como asistente de codigo sin enviar datos a la nube.
- Analisis de video y capturas: al aceptar video e imagen como entrada, sirve para resumir grabaciones de pantalla, extraer pasos de un tutorial o describir el contenido de fotogramas clave.
- Generacion de contenido sin filtros: la variante uncensored es util en investigacion sobre seguridad, red teaming o generacion creativa donde las restricciones del modelo original resultan limitantes.
- Procesamiento de documentos en chino e ingles: el soporte bilingue permite tareas de traduccion, resumen y extraccion de informacion en ambos idiomas.
- Despliegue experimental de MoE en hardware de consumo: la activacion de solo 3B parametros por token hace que la inferencia sea mas rapida que la de un modelo denso de 35B, lo que facilita pruebas locales con la variante Q4_K_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a una evaluacion FP8 del modelo base (`README_EN.md`), pero no se incluyen cifras concretas en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso de los ficheros GGUF es de 32,644 GiB (Q4_K_M), 39,089 GiB (Q6_K) y 46,355 GiB (Q8_0). A esto hay que sumar la memoria de la cache de contexto, el proyector `mmproj` y el overhead del runtime; el propio autor advierte de que hay que presupuestar memoria para los pesos de los expertos no activos, los embeddings de n-gramas y la cache de contexto.
- GPU recomendadas: para Q8_0 (46,4 GiB) se necesita al menos una GPU de 48 GB (A6000, L40S) o varias GPUs; para Q6_K (39,1 GiB) y Q4_K_M (32,6 GiB), GPUs de 40-48 GB o configuraciones multi-GPU.
- Cabe en GPU de consumo: la variante Q4_K_M (32,6 GiB) es la unica que se acerca al limite de una RTX 5090 (32 GB), aunque con el contexto y el overhead probablemente requiera descarga parcial a RAM o cuantizaciones mas agresivas no listadas. En una RTX 4090 (24 GB) no cabe completa y exigiria offloading a memoria del sistema.
- Opciones de despliegue: llama.cpp y Ollama (formato GGUF), y runtimes compatibles con el proyector `mmproj` para entrada de imagen; el MTP opcional requiere un runtime con soporte de prediccion multi-token. El archivo tambien enlaza una version MLX para Apple Silicon.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La activacion de ~3B parametros por token y el MTP opcional deberian mejorar el throughput frente a un modelo denso de 35B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (GGUF) | 55,5B totales, ~3B activos | 1.048.576 tokens | Apache 2.0 | GGUF en Hugging Face (Q4_K_M, Q6_K, Q8_0) |
| Qwen/Qwen4-35B-A3B-FP8 (original) | 55,5B totales, ~3B activos | 1.048.576 tokens | No disponible en la informacion | FP8 en Hugging Face |
| Modelos MoE densos de ~35B activos | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo original del que deriva esta variante; no se dispone de datos de rendimiento ni de especificaciones de alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- La variante "uncensored" elimina parte de las restricciones de rechazo del modelo original, lo que aumenta el riesgo de generar contenido inapropiado o danino; debe evaluarse antes de cualquier uso en produccion.
- Riesgo de alucinacion: no se han publicado benchmarks que permitan cuantificarlo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta documentado.
- Contexto: aunque la ventana nativa es de 1.048.576 tokens, la memoria necesaria para la cache crece con la longitud, por lo que en hardware limitado habra que reducir el contexto efectivo.
- Licencia Apache 2.0: permite uso comercial, pero la variante uncensored puede incumplir politicas de uso aceptable de plataformas o clientes.
- El repositorio es un archivo de 101,9 GB con 21 shards por variante; es imprescindible descargar una sola variante completa y cargar el primer shard. La entrada de imagen requiere el `mmproj` correspondiente de la misma revision.
- La fecha de creacion del repositorio (2026-12-11) y el nombre "Qwen4" no se corresponden con modelos publicados conocidos; conviene verificar la procedencia y autenticidad antes de confiar en el modelo.

## Enlaces

- Repositorio GGUF (archivo original): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive
- Modelo base sin cuantizar: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored
- Variante Q4_K_M: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q4_K_M
- Variante Q6_K: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q6_K
- Variante Q8_0: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q8_0
- MTP opcional Q8_0: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-MTP-Q8_0
- Version MLX: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive
- Evaluacion FP8 del modelo base: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored/blob/main/README_EN.md
- Modelo oficial de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuracion oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
