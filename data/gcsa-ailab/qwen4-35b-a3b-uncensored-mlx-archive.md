# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-Archive es un repositorio archivistico publicado por GCSA-AiLab que reúne tres cuantizaciones en formato MLX (4, 6 y 8 bits) de un modelo derivado de la familia Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) multimodal con 35B de parametros en el tronco de lenguaje y aproximadamente 3B activos por token. El modelo base es un fine-tune sin censura ("uncensored") del Qwen4-35B-A3B-FP8 oficial, orientado a generacion de texto, vision-lenguaje y tareas de codigo de varios pasos.

El interés practico del repositorio radica en que empaqueta las tres variantes MLX en un unico archivo de 141,4 GB con scripts de descarga selectiva (`hf download --include "4bit/*"`), checksums SHA256 y utilidades de inferencia (`chat_mlx.py`) pensadas para Apple Silicon. El modelo hereda una ventana de contexto nativa de 1.048.576 tokens, atencion hibrida lineal/mas dispersa y capacidad de alternar entre respuesta directa y razonamiento extendido mediante un parametro `--thinking` con cuatro niveles (off, low, high, xhigh).

El modelo no tiene descargas ni likes registrados en el momento de la consulta y es una publicacion de archivo, no un lanzamiento oficial de Qwen. Su relevancia es nicho: usuarios de Mac que necesitan una variante cuantizada y sin filtrado de seguridad del Qwen4-35B-A3B, con las advertencias evidentes que implica una reduccion significativa de los mecanismos de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de 40 capas con atencion lineal/dispersa alternada; multimodal texto-imagen-video |
| Parametros totales | 35B en el tronco de lenguaje mas 20B en embeddings n-gram; aproximadamente 55B efectivos |
| Parametros activos | Aproximadamente 3B por token (A3B) |
| Longitud de contexto | 1.048.576 tokens nativos (segun especificacion upstream; el contexto usable depende del runtime y la memoria) |
| Tipos de cuantizacion | MLX 4-bit, 6-bit y 8-bit |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repositorio MLX), con lineas paralelas GGUF publicadas por el mismo autor |

Datos adicionales del repositorio: 69 shards en 4-bit (30,41 GiB), 96 shards en 6-bit (43,25 GiB) y 166 shards en 8-bit (56,09 GiB). Repositorio total: 141,4 GB. Modelo base: `GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive`, a su vez derivado de `Qwen/Qwen4-35B-A3B-FP8`.

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos de 40 capas con un tronco de 35B de parametros en el que se activan aproximadamente 3B por token. Segun la model card, alterna atencion lineal y atencion dispersa para reducir la memoria de la cache KV en secuencias muy largas, lo que permite sostener una ventana declarada de 1.048.576 tokens. A esto se suman 20B de parametros en embeddings n-gram, una tecnica que enriquece la prediccion con patrones de n-gramas mas alla del contexto local de la atencion. El modelo es multimodal: acepta texto, imagenes y video y produce texto o codigo.

Una innovacion destacada es el control del esfuerzo de razonamiento: la interfaz `--thinking` admite cuatro niveles (`off`, `low`, `high`, `xhigh`), de modo que el usuario puede pedir una respuesta directa o una cadena de razonamiento mas larga segun el coste de latencia. El repositorio no incluye cabezal MTP (multi-token prediction) para decodificacion especulativa; la model card remite a repositorios `mlx-community` de cuantizacion oQ4e, oQ6e y oQ8e para extraer los tensores `mtp.*` si se desea activar esa aceleracion.

Los detalles de entrenamiento (numero de tokens, composicion del corpus, si hubo RLHF, DPO u otras etapas de alineamiento) no estan disponibles en la informacion proporcionada. Tampoco se especifica el procedimiento exacto de "uncensoring" aplicado sobre el modelo Qwen original, mas alla de la advertencia de que el filtrado de seguridad ha sido reducido significativamente.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento de varios pasos con esfuerzo configurable mediante los niveles de `--thinking`.
- Generacion y analisis de codigo, incluida la comparacion entre capturas de interfaz y codigo CSS o HTML.
- Capacidades vision-lenguaje: entrada de imagenes y video, salida de texto o codigo.
- Comprension de documentos largos gracias a la ventana nativa de 1.048.576 tokens.
- Soporte de tool calling y function calling: no disponible como capacidad confirmada en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: la model card menciona "multi-step work" como caso de uso general, sin detalles operativos.
- Capacidad especial: modo de razonamiento ajustable (etiquetas think gestionadas por el runtime `chat_mlx.py`).
- Plantilla de chat propia (`chat_template.jinja`) y tokenizador rapido (`tokenizer.json`) con `trust_remote_code=False` recomendado.

## Casos de uso

- Revision de interfaces a partir de capturas: el modelo compara una captura de pantalla con el CSS correspondiente y senala por que un elemento queda oculto, proponiendo el cambio minimo y un test para pantallas estrechas. La combinacion de vision y codigo en un mismo contexto lo hace adecuado para este flujo.
- Analisis de documentos extensos en un unico pase: con 1.048.576 tokens de contexto nativo se pueden cargar contratos, expedientes o repositorios completos sin fragmentar, util en revision legal o auditoria tecnica.
- Generacion de codigo a partir de video o imagenes: transcribir un flujo de pantalla grabado y convertirlo en script o componente funcional, usando la entrada de video del modelo.
- Extraccion estructurada de informacion de manuales tecnicos o documentacion con graficos, aprovechando la entrada multimodal y la ventana larga.
- Asistencia de razonamiento con control de coste: tareas donde conviene desactivar el razonamiento (`--thinking off`) para respuestas rapidas y activarlo en (`high` o `xhigh`) para problemas matematicos o de diseno, sin cambiar de modelo.
- Prototipado local en Apple Silicon: despliegue en un Mac para experimentacion con un MoE multimodal sin depender de la nube, usando la variante 4-bit de 30,41 GiB como opcion de menor huella.
- Investigacion sobre modelos sin filtrado: estudios comparativos sobre comportamiento de modelos con seguridad reducida, siempre con revision humana obligatoria segun las advertencias del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a una "FP8 evaluation" en el repositorio `GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive` (`README_EN.md`), pero los valores concretos no estan incluidos en los datos proporcionados y no se reproducen aqui.

## Requisitos de hardware

- VRAM/unified memory estimada segun la variante: 4-bit unos 30,41 GiB de pesos; 6-bit unos 43,25 GiB; 8-bit unos 56,09 GiB. Hay que anadir la cache de contexto, los embeddings n-gram de 20B y el resto de pesos de expertos no activos.
- GPU recomendadas: la model card esta orientada a Apple Silicon (Mac con chip M-series); no se indican GPU NVIDIA o AMD porque el formato MLX solo se ejecuta en el stack de Apple.
- Encaje en GPU de consumo: las variantes 6-bit y 8-bit no encajan en configuraciones de memoria unificada de 32 GB; la 4-bit puede caber en Mac de 32-36 GB de memoria unificada, con margen escaso para contexto largo.
- Opciones de despliegue: `mlx` y `mlx-lm` mediante el script `chat_mlx.py` incluido; los comandos de la model card cargan con `python -B chat_mlx.py --model ./4bit`. Para GPU no Apple, el autor publica una linea GGUF separada (`GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive`). No se mencionan vLLM, TGI ni Ollama en la informacion proporcionada.
- Latencia y throughput: no disponibles. La decodificacion especulativa via MTP es opcional y requiere descargar shards externos de `mlx-community` para extraer los tensores `mtp.*`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-Archive (este) | 35B + 20B n-gram, 3B activos | 1.048.576 | Apache-2.0 | MLX safetensors (4/6/8-bit) | Fine-tune sin censura, orientado a Apple Silicon |
| Qwen/Qwen4-35B-A3B-FP8 | 35B + 20B n-gram, 3B activos | 1.048.576 | no disponible en la informacion | FP8 | Modelo upstream oficial con filtrado de seguridad |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive | 35B + 20B n-gram, 3B activos | no disponible | no disponible | no disponible | Modelo base de este repositorio en formato no MLX |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive | 35B + 20B n-gram, 3B activos | no disponible | no disponible | GGUF | Alternativa para runtimes llama.cpp/Ollama |

No se dispone de medidas de rendimiento de ninguna de las alternativas en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- Riesgo de salidas sensibles o controvertidas: el filtrado de seguridad del modelo se ha reducido significativamente, lo que puede producir contenido inapropiado. El autor recomienda revision rigurosa de las salidas.
- No apto para todas las audiencias: el propio repositorio advierte de que el contenido generado puede ser inapropiado para entornos publicos o usuarios menores de edad.
- Riesgo de alucinacion: no hay datos publicados de evaluacion que permitan cuantificarlo; como MoE multimodal de contexto muy largo, la probabilidad de mezclar informacion entre fragmentos aumenta con secuencias extensas.
- Contexto usable menor que el nominal: 1.048.576 tokens es una cifra nativa que depende del runtime y de la memoria disponible; con cuantizaciones de 4-bit en Mac de 32 GB el contexto practico sera mucho menor.
- Idiomas: solo ingles y chino declarados; el castellano no esta entre los idiomas soportados oficialmente y su calidad no esta documentada.
- Licencia Apache-2.0: permite uso comercial, pero el usuario asume la responsabilidad sobre el contenido generado por un modelo sin censura.
- Repositorio de archivo: las descargas selectivas son obligatorias; bajar el repositorio completo supone 141,4 GB y la mayoria de ficheros no son necesarios para una sola variante.
- No incluye cabezal MTP: la aceleracion por decodificacion especulativa requiere extraer tensores de repositorios `mlx-community` externos, con el coste de complejidad que implica.
- Dependencia exclusiva de Apple Silicon: el formato MLX no se ejecuta en GPU NVIDIA; para otros entornos hay que acudir a la publicacion GGUF del mismo autor.
- Modelo sin traccion publica: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de que los errores hayan sido detectados por la comunidad.

## Enlaces

- Repositorio principal: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive
- Variante MLX 4-bit: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Modelo base del fine-tune: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive
- Evaluacion FP8: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md
- Variante GGUF: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive
- Modelo upstream oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuracion upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- MTP 4-bit (externo): https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- MTP 6-bit (externo): https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- MTP 8-bit (externo): https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8e-mtp
- Guia de uso: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive/blob/main/USAGE.md
- Checksums: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive/blob/main/SHA256SUMS.json
- Licencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive/blob/main/LICENSE
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive/blob/main/README_zh.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive/blob/main/docs/pt.md
