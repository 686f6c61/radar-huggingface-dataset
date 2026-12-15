# BTX24/BTX24-Bilge-Embedding-1B-INT2-G256

## Resumen

BTX24-Bilge-Embedding-1B-INT2-G256 es una version cuantizada a 2 bits del modelo de embeddings turco Bilge-embedding-1B, desarrollado originalmente por TUBITAK BILGEM y adaptado por BTX24. El modelo transforma texto en turco en vectores densos de 2048 dimensiones normalizados en L2, pensados para tareas de recuperacion de informacion y busqueda semantica. La cuantizacion reduce el peso en disco de 2418,64 MiB (BF16) a 311,91 MiB, un 87,10 % menos, mediante codigos de 2 bits con agrupacion de 256 valores por escala FP16.

Se trata de una version experimental y de proposito muy especifico: maximizar la compresion manteniendo cierta utilidad en recuperacion documental en turco. Los propios datos del autor muestran una degradacion notable frente al modelo original (MRR@5 de 0,7083 frente a 0,7500 en la variante G128, y un nDCG@10 en TQuAD muy inferior al BF16), por lo que su interes practico esta en entornos con restricciones fuertes de memoria o almacenamiento, no en aplicaciones donde la precision de recuperacion sea critica.

La relevancia actual del modelo radica en que explora un regimen de compresion extrema (2 bits por peso) para modelos de embeddings, un tipo de modelo que suele desplegarse a gran escala en sistemas de busqueda y RAG donde el coste de almacenamiento y de memoria importa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (encoder de embeddings, modelo base Bilge-embedding-1B) |
| Parametros totales | 1B (aproximadamente, segun el nombre del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (las evaluaciones se hicieron con limite de 512 tokens) |
| Tipos de cuantizacion | INT2 con agrupacion G256 (codigos de 2 bits en niveles -3, -1, +1, +3 y escala FP16 compartida por cada 256 valores consecutivos de una fila) |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (licencia "other" con condiciones comunitarias) |
| Formato de pesos | Safetensors con codigo personalizado (custom_code, modulo `bilge_lowbit`) |
| Dimension del embedding | 2048 (vectores normalizados en L2) |
| Tamano en disco | 311,91 MiB (0,3 GB en el repositorio) |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo parte de BILGEM-AI/Bilge-embedding-1B, un modelo de embeddings en turco de aproximadamente 1B de parametros con arquitectura transformer de tipo Llama. Sobre esa base, BTX24 aplica una cuantizacion post-entrenamiento a 2 bits (INT2) con agrupacion G256: cada peso se codifica en uno de cuatro niveles (-3, -1, +1, +3) y cada grupo de 256 valores consecutivos de una fila comparte una unica escala FP16, determinada mediante cuatro actualizaciones de minimos cuadrados. En una fila de 2048 columnas hay, por tanto, 8 escalas; un grupo completo ocupa 64 bytes de codigos mas 2 bytes de escala.

La cuantizacion se aplica a las capas lineales y a la tabla de embeddings de tokens; el resto de tensores se conserva en la precision original. En tiempo de inferencia, el runtime PyTorch de `bilge_lowbit` descomprime cada matriz lineal a coma flotante cuando es necesario y, en la tabla de embeddings, solo materializa las filas utilizadas. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de embeddings de texto en turco: convierte consultas y documentos en vectores de 2048 dimensiones normalizados en L2.
- Soporte de tareas diferenciadas: el codificador acepta el parametro `task` con valores `query` y `document`, lo que permite codificar consultas y documentos de forma asimetrica, habitual en recuperacion.
- Busqueda semantica y recuperacion de informacion: los vectores se comparan mediante similitud coseno para ordenar documentos por relevancia.
- Compresion extrema: pesos de 2 bits con agrupacion G256 que reducen el tamano en disco un 87,10 % respecto a BF16.
- Ejecucion en CPU o GPU con PyTorch: el runtime descomprime bajo demanda, lo que permite cargar el modelo en entornos con poca memoria.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni modo de pensamiento; es exclusivamente un modelo de extraccion de caracteristicas.
- Capacidad multilingue limitada al turco segun la model card.

## Casos de uso

- Busqueda semantica en turco con recursos muy limitados: el modelo permite montar un indice vectorial de documentos turcos en un servidor con poca RAM, ya que los pesos ocupan menos de 312 MiB en disco y se descomprimen bajo demanda, lo que lo hace adecuado para prototipos o despliegues en dispositivos con restricciones de memoria.
- Recuperacion aumentada por generacion (RAG) en turco en entornos de bajo presupuesto: puede usarse como recuperador en un pipeline RAG cuando el almacenamiento y la memoria son la restriccion principal, aceptando una perdida de precision frente al modelo BF16.
- Clasificacion y agrupacion de documentos turcos: los embeddings de 2048 dimensiones sirven para clustering, deduplicacion o clasificacion mediante similitud coseno en corpus pequenos o medianos.
- Filtrado previo en sistemas de busqueda de dos etapas: al ser tan ligero, puede actuar como primera etapa de recuperacion rapida que reduce el conjunto de candidatos antes de aplicar un reranker mas pesado.
- Experimentacion academica con cuantizacion de 2 bits: el modelo y su codigo `bilge_lowbit` sirven para estudiar el impacto de la cuantizacion extrema en modelos de embeddings, con metricas publicadas de referencia (MRR@5, nDCG@10, Hit@1).
- Demostraciones y pruebas de concepto en entornos sin GPU: al caber en memoria de un portatil y soportar ejecucion en PyTorch sobre CPU, permite validar ideas de recuperacion semantica en turco sin infraestructura dedicada.

## Benchmarks y rendimiento

El autor publica dos evaluaciones. La primera es una prueba de recuperacion con cuatro consultas y cinco documentos, codificados con `task="query"` y `task="document"` y ordenados por similitud coseno:

| Version | Pesos (MiB) | Documento correcto primero | Mismo primero que BF16 | Coseno consulta | Coseno documento | MRR@5 |
|---|---:|---:|---:|---:|---:|---:|
| BF16 | 2418,64 | 4/4 | 4/4 | 1,000000 | 1,000000 | no disponible |
| INT2-G32 | 378,04 | 3/4 | 3/4 | 0,389536 | 0,497616 | 0,875000 |
| INT2-G64 | 340,26 | 2/4 | 2/4 | 0,307231 | 0,435654 | no disponible |
| INT2-G128 | 321,36 | 2/4 | 2/4 | 0,290951 | 0,409074 | 0,750000 |
| INT2-G256 | 311,91 | 2/4 | 2/4 | 0,238826 | 0,416953 | 0,708333 |

La segunda evaluacion es sobre TQuAD, con 892 consultas y 275 documentos, limite de 512 tokens y ejecucion en Tesla T4. La tabla publicada aparece truncada en la informacion disponible; los datos recogidos son:

| Modelo | Pesos (MiB) | nDCG@10 | Diferencia vs BF16 (puntos) | Recall@10 | MRR@10 | Hit@1 |
|---|---:|---:|---:|---:|---:|---:|
| BF16 fuente | 2418,64 | 86,4782 | 0,0000 | 97,7578 | 82,8293 | 74,8879 |
| INT8 | 1211,39 | 86,3481 | -0,1301 | 97,7578 | 82,6620 | 74,6637 |
| INT3-G32 (fila truncada) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Segun el texto del autor, INT2-G256 obtiene el nDCG@10 y el Hit@1 mas bajos entre las versiones INT medidas: solo 191 consultas colocan el documento relevante en primera posicion y su nDCG@10 queda 50,9282 puntos por debajo del BF16 fuente.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en disco ocupan 311,91 MiB; durante la inferencia el runtime descomprime matrices lineales bajo demanda, por lo que el pico de memoria es mayor que el tamano en disco pero muy inferior al de un modelo de 1B en BF16 (2418,64 MiB). No se publica una cifra exacta de VRAM pico.
- GPU recomendadas: no se especifican; la evaluacion del autor se realizo en una Tesla T4.
- Compatibilidad con GPU de consumo: por el tamano reducido de los pesos, es previsible que quepa en GPU de consumo como RTX 3060, RTX 4060 o superiores, aunque no se aportan mediciones concretas.
- Ejecucion en CPU: el codigo de ejemplo usa PyTorch y `snapshot_download`, sin requerir CUDA de forma explicita.
- Opciones de despliegue: el modelo usa codigo personalizado (`bilge_lowbit.TextEncoder`) y no se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI. La unica via documentada es PyTorch con `transformers==4.57.1`, `accelerate`, `safetensors` y `huggingface_hub<1`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pesos (MiB) | nDCG@10 (TQuAD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BF16 fuente (Bilge-embedding-1B) | ~1B | no disponible | 2418,64 | 86,4782 | bilge-community-1.0 | Hugging Face |
| INT8 | ~1B | no disponible | 1211,39 | 86,3481 | bilge-community-1.0 | Hugging Face |
| INT2-G128 | ~1B | no disponible | 321,36 | no disponible (MRR@5 0,750000 en la prueba de 4 consultas) | bilge-community-1.0 | Hugging Face |
| INT2-G256 (este modelo) | ~1B | no disponible | 311,91 | 50,9282 puntos por debajo del BF16 | bilge-community-1.0 | Hugging Face |

La comparativa se limita a las variantes cuantizadas de la misma familia publicadas por el autor; no se dispone de datos de otros modelos de embeddings en turco en la informacion proporcionada.

## Limitaciones y advertencias

- Version experimental: el propio autor la califica como experimental; en la prueba de cuatro consultas, dos de ellas colocaron el documento incorrecto en primera posicion.
- Degradacion de precision: en TQuAD, el nDCG@10 queda 50,9282 puntos por debajo del BF16 fuente y solo 191 de 892 consultas aciertan el documento relevante en primera posicion.
- Similitud coseno baja frente al BF16: el coseno medio entre vectores del mismo texto es 0,238826 para consultas y 0,416953 para documentos, lo que indica una deriva considerable en el espacio de embeddings.
- Idioma: solo turco; no hay soporte declarado para otros idiomas.
- Contexto: las evaluaciones se hicieron con un limite de 512 tokens; no se documenta la longitud de contexto maxima del modelo base.
- Licencia: bilge-community-1.0 con condiciones comunitarias y requisitos de atribucion (LICENSE, NOTICE y TRADEMARK.md en el repositorio); es necesario revisar las restricciones antes de un uso comercial.
- Dependencia de codigo personalizado: requiere cargar el modulo `bilge_lowbit` desde el repositorio y versiones concretas de dependencias (`transformers==4.57.1`, `huggingface_hub<1`), lo que complica la integracion en stacks estandar.
- No apto para generacion de texto ni tareas generativas: es un modelo de extraccion de caracteristicas.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de recuperar documentos irrelevantes por la perdida de calidad de los embeddings.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT2-G256
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Revision del modelo base utilizada: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B/tree/fe3d333f21dca7dc28d62bffc9d9a8660f2efd16
- Licencia Bilge: https://bilge.gov.tr/license/
- Resultados de recuperacion (JSON): ./retrieval_results.json (relativo al repositorio del modelo)
