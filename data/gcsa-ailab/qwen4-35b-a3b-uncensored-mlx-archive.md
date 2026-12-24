# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-Archive es un archivo publico de cuantizaciones en formato MLX del modelo Qwen4-35B-A3B, una variante "uncensored" (sin ajuste de rechazo) derivada del modelo oficial Qwen/Qwen4-35B-A3B-FP8 y mantenida por GCSA-AiLab. Se trata de un modelo de lenguaje y vision (vision-language) orientado a documentos largos, programacion y tareas de multiples pasos, con una ventana de contexto nativa de 1.048.576 tokens.

La arquitectura es un mezclador de expertos (MoE) de 40 capas cuyo backbone de lenguaje tiene 35.000 millones de parametros y activa aproximadamente 3.000 millones por token (de ahi el sufijo A3B). A esto se suman componentes separados: 20.000 millones de parametros adicionales en embeddings de n-gramas y 2.000 millones para prediccion multi-token (MTP). Alterna atencion lineal y atencion dispersa para reducir la cache necesaria en secuencias largas.

El repositorio es un archivo de coleccion que agrupa tres precisiones (4, 6 y 8 bits) en subdirectorios, cada una con sus propios pesos MTP. Su relevancia practica radica en que ofrece ejecucion en Macs con Apple Silicon mediante MLX y en que elimina las restricciones de rechazo del modelo base, algo util para investigacion sobre seguridad, red teaming y generacion sin filtros, siempre dentro de los limites de la licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezclador de expertos (MoE) de 40 capas, atencion alterna lineal y dispersa, con prediccion multi-token (MTP) y embeddings de n-gramas |
| Parametros totales | 35B en el backbone de lenguaje + 20B en embeddings de n-gramas + 2B en MTP (aprox. 57B en total) |
| Parametros activos | Aprox. 3B por token en el backbone de lenguaje (A3B) |
| Longitud de contexto | 1.048.576 tokens nativos (segun especificacion upstream) |
| Tipos de cuantizacion | MLX 4bit (30,88 GiB), MLX 6bit (43,91 GiB) y MLX 8bit (56,94 GiB) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con ficheros `model-mtp.safetensors` para MTP |
| Entrada / salida | Texto, imagenes y video como entrada; texto o codigo como salida |
| Modelo base | Qwen/Qwen4-35B-A3B-FP8 |
| Modelo del que deriva el fine-tune | GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B-FP8, un mezclador de expertos de 40 capas con atencion alterna lineal y dispersa diseñada para reducir el coste de cache en contextos de hasta 1.048.576 tokens. El backbone de lenguaje tiene 35.000 millones de parametros y activa unos 3.000 millones por token. A esa base se añaden dos componentes: 20.000 millones de parametros en embeddings de n-gramas y 2.000 millones en una cabeza de prediccion multi-token (MTP), que aceleran la decodificacion mediante prediccion especulativa.

El modelo original es multimodal: acepta texto, imagenes y video y produce texto o codigo, con capacidad declarada de comparar capturas de interfaz con codigo. Cuenta con un modo de razonamiento ajustable (parametro `--thinking` con niveles `off`, `low`, `high` y `xhigh`) que permite solicitar respuesta directa o esfuerzo de razonamiento variable.

Sobre el proceso de entrenamiento de esta variante no se dispone de informacion en la model card del archivo: no se detallan numero de tokens de entrenamiento, composicion del dataset, ni si se emplearon RLHF o DPO. La model card indica unicamente que es una version "uncensored" derivada de GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive y que las cuantizaciones en MLX conservan los pesos MTP. El archivo no aporta informacion sobre el procedimiento de eliminacion de rechazos.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento en multiples pasos con esfuerzo configurable (thinking off/low/high/xhigh).
- Generacion y analisis de codigo, con capacidad declarada de comparar interfaces (capturas de pantalla) con codigo fuente.
- Capacidades de vision: interpreta imagenes y video como entrada.
- Procesamiento de documentos largos gracias a su ventana nativa de practicamente 1 millon de tokens.
- Prediccion multi-token (MTP) para acelerar la generacion cuando el runtime la soporta.
- Variante sin ajuste de rechazo (uncensored), lo que reduce las negativas del modelo base.
- No se documenta en la informacion disponible el soporte de tool calling ni de agentes.

## Casos de uso

- Analisis de documentos extensos para investigacion: la ventana de 1.048.576 tokens permite ingerir contratos, expedientes o bases de codigo completas en una sola pasada sin fragmentacion, algo util para resumenes y consultas sobre corpus largos.
- Revision de interfaces web a partir de capturas: el modelo acepta imagenes y puede comparar una captura con el CSS o el HTML asociado para diagnosticar problemas de maquetacion (por ejemplo, un boton de pago oculto), como propone la propia model card.
- Generacion y depuracion de codigo en local en Apple Silicon: las cuantizaciones MLX de 4, 6 y 8 bits permiten ejecutar el modelo en un Mac con memoria unificada suficiente, sin depender de GPU en la nube.
- Prototipos de asistentes de programacion con respuesta directa o razonamiento: los niveles de thinking permiten elegir entre respuestas rapidas para autocompletado y razonamiento profundo para problemas complejos.
- Investigacion sobre seguridad y red teaming: la variante uncensored es util para estudiar respuestas no restringidas del modelo, siempre que se respeten las politicas de uso interno y la licencia Apache-2.0.
- Generacion de codigo y texto en entornos bilingues ingles-chino: el soporte nativo de ambos idiomas es adecuado para bases de codigo o documentacion mixtas.
- Inferencia acelerada con decodificacion especulativa: los pesos MTP incluidos en cada version permiten desplegar prediccion multi-token en runtimes compatibles con Qwen4 MTP, reduciendo latencia en generacion autoregresiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza una evaluacion FP8 ([FP8 evaluation](https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md)), pero los valores no figuran en el contenido proporcionado.

## Requisitos de hardware

- VRAM / memoria unificada estimada por cuantizacion (tamaño de pesos): 30,88 GiB en 4bit, 43,91 GiB en 6bit y 56,94 GiB en 8bit. A esto hay que sumar la cache de contexto y los estados intermedios; con contexto muy largo el consumo adicional puede ser considerable.
- Entorno objetivo declarado: Macs con Apple Silicon mediante MLX, con memoria unificada superior al tamaño de la cuantizacion elegida (recomendable 64 GB o mas para 4bit y 8bit con margen de cache).
- GPU: la model card no especifica GPUs compatibles; el formato MLX esta orientado a Apple Silicon. Para GPUs NVIDIA u otras plataformas existe una version GGUF separada (enlazada mas abajo).
- Cabe en consumer GPU: no disponible en la informacion proporcionada (no se documenta soporte CUDA; en Apple Silicon depende de la memoria unificada del equipo).
- Opciones de despliegue:
  - MLX, mediante los scripts `chat_mlx.py`, `hf_inputs.py` y `requirements-mlx.txt` incluidos en el repositorio.
  - La decodificacion MTP requiere un runtime con soporte Qwen4 MTP.
  - Version GGUF disponible en el repositorio hermano `GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de uso: `trust_remote_code=False` y tokenizador fast por defecto (`tokenizer.json` + `chat_template.jinja`). Para el archivo de coleccion hay que cargar el subdirectorio `4bit/`, `6bit/` u `8bit/`; para los repositorios dedicados, la raiz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-Archive | 35B totales / ~3B activos (+20B n-gram, +2B MTP) | 1.048.576 tokens | Apache-2.0 | safetensors (MLX, 4/6/8bit) | Repo de archivo de coleccion |
| Qwen/Qwen4-35B-A3B-FP8 | 35B totales / ~3B activos | 1.048.576 tokens | Apache-2.0 | safetensors (FP8) | Modelo oficial base |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive | 35B totales / ~3B activos | 1.048.576 tokens | Apache-2.0 | no disponible | Repositorio de evaluacion FP8 |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive | 35B totales / ~3B activos | 1.048.576 tokens | Apache-2.0 | GGUF | Repositorio hermano para GGUF |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada. Las diferencias documentadas son de formato (MLX frente a FP8 o GGUF) y de ajuste (uncensored frente al oficial).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada. Al ser una variante "uncensored", es esperable una menor alineacion y mayor tendencia a generar contenido sensible, aunque no se documenta el alcance.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion; al ser una ventana de contexto muy grande, conviene verificar salidas en tareas factuales.
- Idiomas: el soporte declarado se limita a ingles y chino; no se garantiza calidad en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el ajuste uncensored debe evaluarse por el usuario frente a politicas internas y legislacion aplicable.
- Caveat de produccion: el contexto de 1.048.576 tokens es una especificacion upstream; el contexto usable depende de los ficheros, el runtime y la memoria disponible, y la cache puede consumir memoria sustancial.
- El repositorio es una coleccion de gran tamaño (141,4 GB); hay que descargar solo la variante deseada (`4bit/`, `6bit/` u `8bit/`) para evitar transferencias completas.
- La MTP necesita runtime con soporte Qwen4 MTP; sin el, se pierde la aceleracion por decodificacion especulativa.
- El modelo no se ha evaluado en benchmarks dentro de la informacion proporcionada; no se recomienda asumir su rendimiento sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive
- Modelo oficial base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuracion oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Variante 4bit: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Variante 6bit: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Variante 8bit: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Repositorio de evaluacion FP8: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md
- Version GGUF: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive
- Guia de uso: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive/blob/main/USAGE.md
- Checksums: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive/blob/main/SHA256SUMS.json
- Licencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive/blob/main/LICENSE
- Documentacion en japones/co/re/fr/pt y chino: enlaces a `docs/*.md` y `README_zh.md`, `README_zh_Hant.md` dentro del repositorio
- Pesos MTP de referencia: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp, https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp, https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8e-mtp
