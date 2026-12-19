# liuyh0308/DecompJSCC

## Resumen

DecompJSCC es un conjunto de pesos de investigación (checkpoints) para codificación conjunta de fuente y canal (JSCC, Joint Source-Channel Coding) aplicada a transmisión de imágenes. Lo desarrolla el autor liuyh0308 y acompaña al artículo «DecompJSCC: Joint Source-Channel Coding With Decoupled SNR and Rate Adaptation» (arXiv:2611.18379). No es un modelo de lenguaje: es un modelo neuronal de compresión y transmisión de imagen sobre canales con ruido, y su interés radica en desacoplar la adaptación a la relación señal-ruido (SNR) de la adaptación a la tasa de bits (rate), algo que los esquemas JSCC clásicos como ADJSCC o SwinJSCC abordan de forma acoplada.

El repositorio no contiene un único modelo, sino 20 pesos de resultados en `weights/` y 6 pesos de inicialización en `pretraining/`, que cubren tres modelos conjuntos, métodos de tasa fija (CBR) en tres niveles, un modelo de ablación y cuatro modelos adicionales de la biblioteca ADJSCC/SNR-EQ de cinco niveles. La cadena de entrenamiento documentada es fixed → rate_warmup → rate_joint → snr_warmup → joint → refine → final, con el modelo conjunto final en `weights/decompjscc_awgn.pth`.

El repositorio ocupa 28,4 GB y no registra descargas ni «likes» en el momento de la consulta. Su uso está pensado exclusivamente para reproducir los experimentos del artículo junto al repositorio de código del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo neuronal de codificacion conjunta de fuente y canal (JSCC) para imagenes; backbone SwinJSCC segun los checkpoints de preentrenamiento; arquitectura exacta no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en PyTorch (`.pth`) |
| Idiomas soportados | No aplica / no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pth`), con validacion SHA-256 mediante `analyze.py resources validate` |

## Arquitectura y entrenamiento

La model card indica que el modelo debe usarse junto al repositorio de código `Liuyh0308/DecompJSCC`, lo que implica que la arquitectura y el pipeline de inferencia no son autocontenidos en Hugging Face. Los checkpoints de `pretraining/` incluyen un `SwinJSCC fixed` y cinco etapas de DecompJSCC: `rate_warmup`, `rate_joint`, `snr_warmup`, `joint` y `refine`. Esta secuencia sugiere un entrenamiento por fases en el que primero se adapta la tasa y después el SNR, con un refinamiento final, coherente con el título del artículo sobre adaptación desacoplada de SNR y tasa.

Los pesos de `weights/` corresponden a 20 resultados: tres modelos conjuntos, cuatro métodos de tasa constante (CBR) en tres niveles de tasa entrenados de forma independiente, un modelo de ablación y cuatro modelos adicionales de la biblioteca ADJSCC/SNR-EQ de cinco niveles. El modelo conjunto final se ubica en `weights/decompjscc_awgn.pth`, lo que indica evaluación sobre canal AWGN. No se dispone de datos sobre número de tokens, composición del dataset de entrenamiento ni uso de técnicas de alineación, ya que no son aplicables a este tipo de modelo. El dataset asociado se aloja en `liuyh0308/DecompJSCC-datasets`.

## Capacidades

- Codificación y transmisión de imágenes sobre canales con ruido (AWGN) mediante JSCC.
- Adaptación desacoplada a la relación señal-ruido (SNR) y a la tasa de bits, según el planteamiento del artículo.
- Biblioteca de modelos conmutables por nivel de SNR/calidad: ADJSCC y SNR-EQ en cinco niveles.
- Métodos de tasa constante (CBR) en tres niveles, cada uno entrenado de forma independiente.
- Modelos de ablación para aislar el efecto de componentes del método.
- Carga y validación reproducible de pesos mediante el script `analyze.py` del repositorio de código (descarga selectiva de `weights/` o `pretraining/` y verificación SHA-256).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Reproducción de resultados de investigación: cargar `weights/decompjscc_awgn.pth` y los checkpoints de `pretraining/` con el repositorio de código para replicar las curvas del artículo arXiv:2611.18379 y validar los pesos con SHA-256.
- Investigación en codificación conjunta fuente-canal: usar los modelos CBR de tres niveles como línea base frente a los modelos conjuntos y medir la ganancia de adaptar tasa y SNR por separado.
- Transmisión de imagen en enlaces con SNR variable: emplear la biblioteca ADJSCC/SNR-EQ de cinco niveles para seleccionar el modelo adecuado según la calidad estimada del canal.
- Estudio de ablación: utilizar el checkpoint de ablación incluido en `weights/` para cuantificar la contribución de cada módulo del método DecompJSCC.
- Desarrollo de esquemas JSCC sobre canal AWGN: partir de `decompjscc_awgn.pth` y del pipeline de entrenamiento por fases (warmup de tasa, warmup de SNR, joint, refine) para adaptar el método a otros canales o dominios de imagen.
- Docencia y formación: servir de ejemplo reproducible de un pipeline JSCC completo con pesos versionados, dataset separado y script de validación de integridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de métricas (PSNR, MS-SSIM, tasa-distorsión) ni comparativas numéricas; dichos resultados deben consultarse en el artículo arXiv:2611.18379.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 28,4 GB, pero ese tamaño incluye 26 checkpoints; el peso de un checkpoint individual no se indica.
- GPU recomendadas: no disponible. Al tratarse de un modelo de visión basado en SwinJSCC, es esperable que funcione en GPU de consumo, pero no hay datos confirmados en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende del tamaño de cada checkpoint y de la resolución de imagen de entrada.
- Opciones de despliegue: el único flujo documentado es el repositorio de código `Liuyh0308/DecompJSCC` con PyTorch y `huggingface_hub` para la descarga (`python analyze.py resources download`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DecompJSCC | JSCC para imagen (SwinJSCC) | No disponible | No aplica | No publicado en la ficha | MIT | Pesos en HF + código en GitHub |
| SwinJSCC | JSCC para imagen (backbone) | No disponible | No aplica | No disponible | No disponible | Usado como inicialización en `pretraining/` |
| ADJSCC | JSCC con adaptación a SNR | No disponible | No aplica | No disponible | No disponible | Biblioteca de cinco niveles incluida en `weights/` |
| SNR-EQ | JSCC con ecualización de SNR | No disponible | No aplica | No disponible | No disponible | Biblioteca de cinco niveles incluida en `weights/` |

Los tres comparables son los propios métodos de referencia que el repositorio incluye como checkpoints (SwinJSCC, ADJSCC y SNR-EQ); no se dispone de datos de parámetros, contexto ni rendimiento para ninguno de ellos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo multimodal: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- Los pesos están pensados para investigación y reproducción de experimentos («research-checkpoints»); no hay evidencia de validación para producción.
- Requieren el repositorio de código externo `Liuyh0308/DecompJSCC`; sin él, los checkpoints no son utilizables de forma directa.
- La evaluación documentada es sobre canal AWGN (`decompjscc_awgn.pth`); el comportamiento en otros canales no está confirmado en la ficha.
- El repositorio completo pesa 28,4 GB, lo que exige espacio en disco considerable y descargas selectivas mediante el script del autor.
- No se han publicado métricas de rendimiento en la model card, por lo que no es posible comparar objetivamente con alternativas sin consultar el artículo.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- Sesgos y riesgo de alucinación: no aplican en el sentido habitual de modelos generativos de texto; el riesgo se limita a la calidad de reconstrucción de imagen bajo condiciones de canal no vistas durante el entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/liuyh0308/DecompJSCC
- Dataset: https://huggingface.co/datasets/liuyh0308/DecompJSCC-datasets
- Código: https://github.com/Liuyh0308/DecompJSCC
- Artículo: arXiv:2611.18379, «DecompJSCC: Joint Source-Channel Coding With Decoupled SNR and Rate Adaptation» (el enlace directo a arXiv no figura en la información proporcionada)
