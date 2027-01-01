# dgjy/Swift-Qwen4-35B-A3B-ZeroDRAM

## Resumen

Swift-Qwen4-35B-A3B-ZeroDRAM es un complemento (add-on) de 51 MB publicado por el usuario dgjy que aplica los ajustes finos del modelo Swift-Qwen4-35B-A3B (de UkisAI) sobre la implementación ZeroDRAM de Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parámetros totales y 3.000 millones activos. En lugar de redistribuir los pesos completos (17,8 GB), el repositorio almacena únicamente la diferencia entre el modelo afinado y el original, comprimida mediante descomposición en rangos de 32 direcciones por matriz y redondeada a 16 bits.

El objetivo del proyecto es habilitar el comportamiento de "razonamiento breve" de Swift (menos tokens dedicados a las etiquetas think) en despliegues de bajo consumo de memoria basados en ZeroDRAM con offload a SSD, sin duplicar el almacenamiento. Depende de ZeroDRAM 3.8.1 o superior y del archivo base `qwen4-35b.zdram`, por lo que no es utilizable con otros runtimes como llama.cpp, vLLM o transformers.

Es relevante ahora como ejemplo de una técnica emergente de distribución diferencial de pesos para modelos grandes: actualizaciones de bajo rango que permiten aplicar ajustes finos sobre un checkpoint cuantizado sin reempaquetar decenas de gigabytes, algo especialmente útil en entornos con RAM/VRAM limitada y almacenamiento NVMe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer mezcla de expertos), base Qwen4-35B-A3B; el add-on almacena deltas de bajo rango (rank 32) sobre matrices de atención |
| Parametros totales | 35B (modelo base); complemento de 51 MB (variante rank-64 de 102 MB) |
| Parametros activos | 3B (modelo base, nomenclatura A3B) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen4-35B-A3B; no especificada en la información proporcionada) |
| Tipos de cuantizacion | Complemento redondeado a 16 bits; el archivo base ZeroDRAM usa cuantización propia del formato `.zdram` (no detallada) |
| Idiomas soportados | en, zh, it, fr, de, es |
| Licencia | Apache-2.0 |
| Formato de pesos | `.zdram` (formato propietario de ZeroDRAM; solo funciona con ZeroDRAM 3.8.1+) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE) de 35B parámetros totales y 3B activos. Sobre él, UkisAI publicó Swift-Qwen4-35B-A3B, un ajuste fino que modifica únicamente las matrices de atención para reducir la verbosidad del razonamiento interno (etiquetas think más breves). El autor original no detalla en la información disponible el dataset ni el procedimiento de entrenamiento de ese ajuste.

Este repositorio no contiene pesos entrenados de nuevo: calcula la diferencia entre los pesos de Swift-Qwen4-35B-A3B y Qwen4-35B-A3B, la reduce a las 32 direcciones dominantes de cada matriz (rango 32, o 64 en la carpeta `rank-64`) y la almacena en 16 bits. Según la model card, en una prueba pequeña con dos respuestas de Qwen4 (376 tokens) la divergencia respecto al Swift publicado baja de 0,0247 (Qwen4 sin complemento) a 0,0132 con el add-on de 51 MB, y a 0,0120 con la variante rank-64 de 102 MB; la coincidencia del token más probable pasa de 96,3% a 97,1% y 97,6% respectivamente. El autor advierte que parte de la diferencia residual proviene del redondeo a 16 bits de los pesos publicados y del redondeo propio del archivo ZeroDRAM de Qwen4, y que no se han repetido los benchmarks de Swift.

## Capacidades

- Generación de texto en seis idiomas: inglés, chino, italiano, francés, alemán y español.
- Modo de razonamiento con etiquetas think, activable mediante el flag `--think` en el cliente ZeroDRAM.
- Razonamiento con menor verbosidad interna que el modelo base, gracias al ajuste fino de las matrices de atención de Swift.
- Conversación multiturno (pipeline `chat` de ZeroDRAM).
- Ejecución con presupuesto de memoria configurable (`--memory 8000` en el ejemplo de la model card) apoyada en offload a SSD.
- Capacidades de tool calling y function calling: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Razonamiento en equipos con poca memoria: el modelo se ejecuta con el runtime ZeroDRAM y offload a SSD, permitiendo usar un MoE de 35B en máquinas cuyo presupuesto de memoria es el parámetro `--memory`, sin necesidad de GPU con 70+ GB de VRAM.
- Asistentes de chat en local con respuestas de razonamiento compactas: el ajuste de Swift reduce los tokens dedicados a las etiquetas think, lo que acorta las respuestas y ahorra tiempo de generación en un modelo que de otro modo sería más verboso.
- Distribución de ajustes finos en entornos con ancho de banda limitado: al ser un add-on de 51 MB (o 102 MB en rank-64) sobre un archivo base ya presente, se puede actualizar el comportamiento del modelo sin descargar 17,8 GB de pesos nuevos.
- Evaluación de técnica de compresión de deltas: investigadores interesados en actualizaciones de bajo rango sobre checkpoints cuantizados pueden medir la divergencia (0,0132 frente a 0,0247 sin complemento en la prueba del autor) como referencia metodológica.
- Despliegue en portátiles con macOS, Windows o Linux: la model card indica programas nativos para los tres sistemas y una interfaz web alternativa a la línea de comandos, adecuada para prototipos sin servidor.
- Experimentación multilingüe en español, italiano, francés y alemán: el soporte declarado de seis idiomas permite probar el modelo en tareas de generación y chat en esos idiomas, siempre que se instale el runtime y el archivo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una medida de fidelidad del complemento respecto al modelo afinado (divergencia de 0,0132 y 97,1% de coincidencia en el token más probable, en una prueba de 376 tokens) y advierte explícitamente de que no se han repetido los benchmarks de Swift-Qwen4-35B-A3B, por lo que no deben esperarse las mismas cifras.

## Requisitos de hardware

- Almacenamiento: 51 MB para el add-on (102 MB en rank-64) más el archivo base `qwen4-35b.zdram` del repositorio zerodram/Qwen4-35B-A3B-ZeroDRAM (tamaño no especificado en la información disponible; los pesos originales del modelo base ocupan unos 17,8 GB).
- Memoria: la model card indica que la memoria requerida es la misma que para Qwen4 35B, ya que todo el resto se comparte; el ejemplo de uso fija `--memory 8000` (8 GB como presupuesto de memoria).
- GPU recomendadas: no disponibles; el runtime ZeroDRAM está orientado a bajo consumo de memoria con offload a SSD, por lo que el requisito principal es almacenamiento NVMe rápido y no una GPU concreta.
- Cabe en GPU de consumo: el puente SSD permite desacoplar la VRAM del tamaño total del modelo; no se especifican modelos concretos de GPU (RTX 4090, etc.).
- Opciones de despliegue: exclusivamente ZeroDRAM 3.8.1 o superior (CLI `zerodram chat` y página web). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-ZeroDRAM (este) | 35B totales / 3B activos (add-on de 51 MB) | no disponible | Apache-2.0 | `.zdram`, solo ZeroDRAM 3.8.1+ | Deltas rank 32 sobre Qwen4-35B-A3B |
| Swift-Qwen4-35B-A3B (UkisAI) | 35B / 3B activos | no disponible | Apache-2.0 | pesos completos de Hugging Face | Modelo afinado de referencia; benchmarks no repetidos en este add-on |
| Qwen4-35B-A3B (Qwen) | 35B / 3B activos | no disponible | Apache-2.0 | pesos completos | Modelo base sin el ajuste de razonamiento breve |
| Qwen4-35B-A3B-ZeroDRAM | 35B / 3B activos | no disponible | Apache-2.0 | `.zdram`, ZeroDRAM | Archivo base sobre el que se aplica este complemento |

No se dispone de datos de rendimiento comparativo ni de otros modelos de referencia en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el archivo `qwen4-35b.zdram` en la misma carpeta y ZeroDRAM 3.8.1 o superior; no funciona con otros runtimes.
- No son los pesos originales: el add-on solo contiene la diferencia reducida a rangos 32/64, por lo que la fidelidad al Swift publicado es aproximada (divergencia 0,0132 en una prueba de solo 376 tokens).
- La prueba de fidelidad es pequeña y el autor indica que se reemplazará por una mayor; los números actuales no son concluyentes.
- No se han reproducido los benchmarks del modelo Swift; cualquier cifra de rendimiento atribuida a Swift no debe darse por válida para esta variante.
- El modelo no está fabricado ni verificado por UkisAI, Alibaba ni el equipo Qwen.
- Riesgo de alucinación y sesgos: no hay información específica en la documentación proporcionada; aplican los del modelo base Qwen4-35B-A3B.
- Cobertura idiomática declarada en seis idiomas; el rendimiento fuera de ellos no está documentado.
- Licencia Apache-2.0, sin restricciones comerciales conocidas; se debe conservar el aviso de licencia y los cambios indicados por el autor.
- Verificar la integridad de los archivos con los SHA-256 publicados en la model card antes del despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dgjy/Swift-Qwen4-35B-A3B-ZeroDRAM
- Modelo base de este complemento (ZeroDRAM): https://huggingface.co/zerodram/Qwen4-35B-A3B-ZeroDRAM
- Swift-Qwen4-35B-A3B (UkisAI): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Qwen4-35B-A3B (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio y programas de ZeroDRAM: https://github.com/zerodram/zerodram
- Herramientas de conversión de modelos grandes en ZeroDRAM: https://github.com/zerodram/zerodram/tree/main/large
