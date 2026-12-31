# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX

## Resumen

Qwen4-35B-A3B-Uncensored-MLX es una coleccion de pesos cuantizados en formato MLX del modelo Qwen4-35B-A3B, un modelo de lenguaje y vision de tipo mezcla de expertos (MoE) desarrollado originalmente por Qwen, adaptado y redistribuido por GCSA-AiLab con el filtrado de seguridad reducido. El modelo base combina una columna vertebral de 40 capas con 35.000 millones de parametros totales de los que se activan aproximadamente 3.000 millones por token, a lo que se suman 20.000 millones de parametros adicionales en embeddings de n-gramas. La ventana de contexto nativa alcanza 1.048.576 tokens.

El modelo esta disenado para tareas de documentos largos, generacion de codigo y trabajo en varios pasos, e incorpora alternancia de atencion lineal y dispersa para reducir la cache necesaria en secuencias largas. Admite entradas de texto, imagen y video con salida de texto o codigo, lo que permite, por ejemplo, comparar capturas de pantalla de una interfaz con el CSS correspondiente. El repositorio publica tres niveles de cuantizacion en MLX (4, 6 y 8 bits) pensados para equipos Apple Silicon, con tamanos que van de 30,41 GiB a 56,09 GiB.

La relevancia actual del repositorio es doble: por un lado, ofrece una ruta de despliegue local en macOS para un modelo MoE de gran contexto; por otro, la variante "uncensored" plantea consideraciones de seguridad importantes que limitan su uso en entornos publicos o con usuarios vulnerables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de 40 capas con atencion lineal y dispersa alternada; vision-lenguaje; embeddings de n-gramas |
| Parametros totales | 35.000 millones en la columna vertebral de lenguaje + 20.000 millones en embeddings de n-gramas |
| Parametros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | 1.048.576 tokens nativos (segun especificaciones del modelo original) |
| Tipos de cuantizacion | MLX 4 bits (30,41 GiB), 6 bits (43,25 GiB), 8 bits (56,09 GiB); tambien existe una version GGUF del archivo base |
| Idiomas soportados | Ingles y chino (etiquetas de idioma: en, zh); la model card del repositorio incluye documentacion en varios idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), 69, 96 y 166 shards segun el nivel de cuantizacion |

## Arquitectura y entrenamiento

El modelo original es un transformer de mezcla de expertos de 40 capas: el backbone de lenguaje contiene 35.000 millones de parametros y activa aproximadamente 3.000 millones por token, a los que se anaden 20.000 millones de parametros en embeddings de n-gramas. Para gestionar la ventana de 1.048.576 tokens nativa, alterna capas de atencion lineal y atencion dispersa, lo que reduce la cache de atencion necesaria para secuencias largas. El modelo es multimodal, acepta texto, imagenes y video y produce texto o codigo; segun la model card soporta comparacion de capturas de interfaz con codigo. El prompt incluido como ejemplo pide comparar una captura movil con el CSS para diagnosticar un boton oculto.

Sobre el entrenamiento no se aportan en la informacion disponible datos de tokens, composicion del dataset ni tecnicas de alineacion (RLHF, DPO) del modelo base. El repositorio se describe como una version cuantizada en MLX del archivo "uncensored" del modelo original, con el filtrado de seguridad reducido respecto al modelo Qwen original. El repositorio no incluye la cabeza MTP; la model card indica como extraerla desde repositorios de `mlx-community` con cuantizaciones coincidentes para aceleracion opcional por decodificacion especulativa, y menciona niveles de esfuerzo de razonamiento configurables (`--thinking` con valores off, low, high y xhigh).

## Capacidades

- Generacion de texto y codigo con control ajustable del esfuerzo de razonamiento.
- Razonamiento en varios pasos y resolucion de tareas complejas en documentos largos.
- Comprension de imagenes y video: entrada multimodal (texto, imagen, video) con salida de texto o codigo.
- Comparacion de capturas de interfaz con codigo fuente (por ejemplo, captura movil frente a CSS).
- Ventana de contexto muy amplia (1.048.576 tokens nativos) para documentos extensos.
- Multilingue en ingles y chino.
- Modo "uncensored": el filtrado de seguridad se ha reducido, lo que permite respuestas que el modelo original rechazaria.

## Casos de uso

- Revision de documentacion tecnica extensa: el modelo puede procesar manuales o contratos de cientos de miles de tokens en una sola consulta gracias a su contexto nativo de 1.048.576 tokens, resumiendo y localizando clausulas sin fragmentar la entrada.
- Depuracion frontend con capturas de pantalla: dada una captura de una interfaz movil y el CSS del proyecto, el modelo compara ambos y sugiere la correccion minima; el ejemplo de la model card ilustra exactamente este flujo.
- Asistente de codigo en entornos macOS: la cuantizacion MLX permite ejecutar un MoE de 35B en un Mac con Apple Silicon mediante `chat_mlx.py`, con niveles `--thinking` para ajustar latencia frente a profundidad de razonamiento.
- Analisis de video e imagenes en documentacion: al aceptar video e imagen como entrada, se puede usar para extraer descripciones, pasos de interfaces o diagramas traduciendolos a texto o codigo.
- Prototipado de agentes de varios pasos: el modelo base esta orientado a "multi-step work"; en un script MLX se puede encadenar planificacion y ejecucion con el nivel de razonamiento `xhigh` para tareas mas duras y `off` para respuestas directas.
- Investigacion de seguridad y red teaming: la version con filtrado reducido sirve para estudiar respuestas no filtradas, siempre en entornos aislados y con revision humana exhaustiva antes de cualquier publicacion.
- Generacion de codigo multilingue (registro ingles/chino): util en equipos que mantienen repositorios con documentacion y comentarios en ambos idiomas, tipos de contexto que el modelo declara soportar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento y memoria segun la cuantizacion: 4 bits 30,41 GiB (69 shards), 6 bits 43,25 GiB (96 shards), 8 bits 56,09 GiB (166 shards). Al ser MoE, conviene presupuestar memoria para todos los pesos de expertos, los embeddings de n-gramas y la cache de contexto, no solo los 3B activos por token.
- Plataforma objetivo: Apple Silicon con MLX; no se proporcionan requisitos de VRAM para CUDA en la informacion disponible.
- El repositorio completo ocupa 141,4 GB; la model card recomienda descargar un unico directorio (`4bit/`, `6bit/` o `8bit/`) y los archivos auxiliares del raiz (`chat_mlx.py`, `hf_inputs.py`, `requirements-mlx.txt`, `SHA256SUMS.json`).
- Opciones de despliegue: script propio `chat_mlx.py` con MLX sobre Python; existe version GGUF del archivo base para otros runtimes. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Aceleracion opcional: cabeza MTP (`mtp.*`) extraida de los repositorios `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` (o variantes 6/8 bits) para decodificacion especulativa; el repositorio no la incluye.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros (total / activos) | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX | 35B + 20B n-gram / ~3B activos | 1.048.576 | Apache-2.0 | MLX (safetensors) | Filtrado reducido; 4/6/8 bits; requiere Apple Silicon |
| Qwen/Qwen4-35B-A3B-FP8 | 35B + 20B n-gram / ~3B activos | 1.048.576 | No especificada en la informacion | FP8 | Modelo original citado como fuente |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive | 35B + 20B n-gram / ~3B activos | 1.048.576 | Apache-2.0 | No disponible | Repositorio base del finetune; evaluacion FP8 enlazada |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive | 35B + 20B n-gram / ~3B activos | 1.048.576 | Apache-2.0 | GGUF | Variante GGUF del archivo |

No se dispone en la informacion proporcionada de datos de rendimiento que permitan una comparacion cuantitativa, ni de modelos alternativos de terceros con los que comparar de forma directa.

## Limitaciones y advertencias

- Filtrado de seguridad reducido: la model card advierte de un riesgo alto de salidas sensibles, controvertidas o inapropiadas; se recomienda revision rigurosa de cada salida.
- No apto para todos los publicos: puede producir contenido inadecuado para espacios publicos o usuarios menores de edad.
- Riesgo de alucinacion: no se han publicado datos de benchmarks ni evaluaciones de fidelidad en la informacion disponible; el modelo no incluye mecanismos de verificacion por si mismo.
- Contexto frente a memoria: el contexto nativo es de 1.048.576 tokens, pero la model card aclara que la ventana utilizable depende de los archivos, el runtime y la memoria disponible.
- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta documentado.
- Compatibilidad: los pesos son MLX, pensados para Apple Silicon; su uso fuera de macOS requiere convertirlos o usar la variante GGUF.
- La cabeza MTP no viene incluida: para usar decodificacion especulativa hay que extraerla manualmente de repositorios externos y seguir las instrucciones del runtime.
- Licencia Apache-2.0: permite uso comercial con atribuciones habituales, pero el comportamiento "uncensored" traslada la responsabilidad del contenido a quien despliega el modelo.

## Enlaces

- Repositorio principal (MLX): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX
- Variante MLX 4 bits: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Variante MLX 6 bits: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Variante MLX 8 bits: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Repositorio de archivo (evaluacion FP8): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive
- Variante GGUF: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuracion del modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Fuente MTP 4 bits: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Fuente MTP 6 bits: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Fuente MTP 8 bits: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8e-mtp
- Documentacion de uso: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive/blob/main/USAGE.md
- Checksums: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive/blob/main/SHA256SUMS.json
- Licencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive/blob/main/LICENSE
