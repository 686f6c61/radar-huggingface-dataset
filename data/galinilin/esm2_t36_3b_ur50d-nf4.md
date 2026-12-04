# galinilin/esm2_t36_3B_UR50D-nf4

## Resumen

ESM-2 3B en NF4 es una versión cuantizada a 4 bits del modelo de lenguaje de proteínas ESM-2 de Meta (Lin et al., *Science* 2023), publicada por el usuario galinilin. El modelo original, con 2.839 millones de parámetros y arquitectura transformer tipo BERT entrenada con enmascaramiento de residuos (masked language modelling) sobre secuencias de proteínas, se ha convertido aquí mediante bitsandbytes: las capas lineales se almacenan en formato NF4 con bloques de 64 y cómputo en fp16, mientras que la cabeza de masked-LM y la cabeza de contactos permanecen en precisión completa.

El objetivo es claro: reducir el peso de 5,4 GB en fp16 a 1,4 GB, permitiendo ejecutar un modelo de proteínas de 3B parámetros en GPUs de consumo como una T4 de Colab con un pico de memoria de 2,0 GB. Esto abre la puerta a la extracción de embeddings de proteínas y la predicción de propiedades en entornos con recursos limitados, algo relevante para investigación bioinformática y docencia.

La relevancia actual radica en que la cuantización de modelos científicos de gran tamaño permite democratizar su uso sin renunciar (casi) a la calidad: el autor documenta una pérdida de correlación de Spearman de aproximadamente 0,005 en la tarea Meltome, con intervalos de confianza pareados que confirman que la degradación es pequeña pero real. La licencia MIT del modelo original se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (ESM-2), masked language modelling |
| Parametros totales | 2.839.005.666 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de uso emplea secuencias de hasta 4.096 tokens por lote) |
| Tipos de cuantizacion | NF4 4-bit (bitsandbytes, bloques de 64, cómputo fp16); el modelo base admite fp16 e int8 según la model card |
| Idiomas soportados | No aplica (modelo de secuencias de aminoácidos, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,6 GB; carpeta de 1,5 GB) |

## Arquitectura y entrenamiento

El modelo base es ESM-2 (Evolutionary Scale Modeling 2), un transformer encoder de 36 capas y 3B parámetros entrenado por Meta con masked language modelling sobre secuencias de proteínas de UniRef. La innovación principal del trabajo original de Lin et al. (2023) fue el escalado de modelos de lenguaje de proteínas hasta 15B parámetros, demostrando que la perplejidad en masked-LM correlaciona con la calidad de las representaciones aprendidas y permite predecir estructura tridimensional de proteínas a partir de secuencias.

Esta versión cuantizada no reentrena el modelo: aplica cuantización post-entrenamiento con bitsandbytes. Las capas lineales se almacenan en NF4 (NormalFloat4, una cuantización de 4 bits optimizada para distribuciones aproximadamente normales) con bloques de 64 valores y cómputo en fp16. Las cabezas de masked-LM y de contactos se mantienen en precisión completa para preservar la calidad de las predicciones. No se documentan datos de entrenamiento adicionales, RLHF ni DPO; se trata exclusivamente de una conversión de pesos.

## Capacidades

- Generación de embeddings de proteínas por secuencia (mean pooling de hidden states) para predicción de propiedades.
- Masked language modelling: predicción de residuos enmascarados en secuencias de aminoácidos (top-1 de acuerdo del 97-100% frente a fp16 en las tres proteínas probadas).
- Predicción de mapas de contactos entre residuos (cabeza de contactos en precisión completa).
- Extracción de hidden states intermedios para análisis y visualización de representaciones.
- Inferencia en GPU CUDA con bitsandbytes y transformers 5.22.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües de lenguaje natural: es un modelo específico de proteínas.

## Casos de uso

- Predicción de propiedades de proteínas (temperatura de fusión, estabilidad, solubilidad): se extraen embeddings medios por proteína y se entrena una regresión ridge encima, como demuestra el autor con el conjunto Meltome (Spearman 0,641 en NF4).
- Análisis de similitud y agrupamiento de proteínas: los embeddings permiten calcular distancias coseno entre secuencias para clustering funcional o detección de homólogos, con un coste de memoria de solo 2,0 GB de GPU.
- Docencia y formación en bioinformática: al caber en una T4 de Colab, permite que estudiantes ejecuten un modelo de proteínas de 3B parámetros sin infraestructura dedicada.
- Preprocesamiento en pipelines de anotación funcional: generar representaciones de grandes librerías de secuencias en GPUs de consumo antes de pasarlas a clasificadores ligeros.
- Búsqueda de variantes y análisis de mutaciones: comparar embeddings de proteína wild-type frente a mutantes para priorizar variantes de interés, usando la cabeza de masked-LM para puntuar sustituciones.
- Prototipado rápido de modelos de proteínas: servir como baseline cuantizado antes de escalar a la versión fp16 o a modelos mayores, validando pipelines con bajo coste de memoria.
- Predicción de contactos residuo-residuo: la cabeza de contactos en precisión completa permite obtener mapas de contactos útiles para plegamiento aproximado.

## Benchmarks y rendimiento

Datos medidos por el autor en una Colab T4 frente al mismo modelo en fp16.

| Metrica | fp16 | NF4 |
|---|---|---|
| Spearman (Meltome, 3.134 proteinas test) | 0,647 [0,621; 0,672] | 0,641 [0,615; 0,667] |
| Diferencia pareada NF4 - fp16 | — | [-0,010; -0,001] |
| Pesos | 5,4 GB | 1,4 GB |
| Pico de memoria GPU | 5,9 GB | 2,0 GB |
| Proteinas por segundo (512 Meltome, hasta 4.096 tokens) | 5,7 | 5,4 |

| Metrica de fidelidad (3 proteinas: ubiquitina, lisozima, tiorredoxina) | Valor |
|---|---|
| Coseno de embedding medio NF4 vs fp16 | 0,998-0,999 |
| Acuerdo top-1 en residuo enmascarado | 97-100% |

Para referencia, el autor indica que int8 (2,7 GB de pesos) igualó a fp16 dentro de ±0,002 en todos los tamaños de ESM-2 probados hasta 650M, con 6,2 proteínas/s y 3,2 GB de pico de memoria.

## Requisitos de hardware

- VRAM estimada: 2,0 GB de pico en NF4 (frente a 5,9 GB en fp16) para lotes de hasta 4.096 tokens.
- GPU recomendadas: cualquier GPU CUDA con al menos 2-3 GB de VRAM; probado en NVIDIA T4 (Colab). Funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más de VRAM; el límite práctico es la longitud de secuencia y el tamaño de lote.
- Opciones de despliegue: transformers con bitsandbytes (requiere CUDA); no se documenta soporte para llama.cpp, Ollama, vLLM ni TGI, ya que la cuantización NF4 de bitsandbytes está ligada a PyTorch/CUDA.
- Latencia y throughput: 5,4 proteínas/s en T4 con lotes de hasta 4.096 tokens; ligeramente inferior a fp16 (5,7 proteínas/s) e int8 (6,2 proteínas/s).
- Dependencias: transformers 5.22 y bitsandbytes 0.50 (versiones probadas por el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pesos | Licencia | Notas |
|---|---|---|---|---|---|
| galinilin/esm2_t36_3B_UR50D-nf4 | 2,84B | No disponible | 1,4 GB (NF4) | MIT | Cuantizado 4-bit, 2,0 GB pico GPU |
| facebook/esm2_t36_3B_UR50D | 2,84B | No disponible | 5,4 GB (fp16) | MIT | Modelo original, referencia de calidad |
| ESM-2 650M (int8, según model card) | 650M | No disponible | 2,7 GB (int8) | MIT | Igualó a fp16 dentro de ±0,002; menor capacidad |
| ESM-2 150M | 150M | No disponible | No disponible | MIT | Alternativa ligera para tareas simples |

La comparativa se limita a la familia ESM-2 porque la información proporcionada no incluye otros modelos de proteínas (p. ej., ProtBert, ProstT5) con datos verificables.

## Limitaciones y advertencias

- La cuantización NF4 introduce una degradación pequeña pero medible: la diferencia pareada de Spearman en Meltome queda por debajo de cero ([-0,010; -0,001]). Para tareas sensibles a la precisión, el autor recomienda int8.
- Modelo no evaluado para usos distintos de la representación de proteínas con fines de investigación; explícitamente no apto para uso clínico.
- No es un modelo de lenguaje natural: no procesa texto, no soporta tool calling, agentes ni capacidades multilingües.
- Riesgo de alucinación en el sentido de predicciones de residuos o contactos poco fiables en secuencias fuera de la distribución de entrenamiento (proteínas atípicas, secuencias muy cortas o largas).
- Requiere GPU CUDA y bitsandbytes; no funciona en CPU de forma práctica ni con runtimes alternativos como llama.cpp.
- Sesgos potenciales heredados del corpus UniRef: sobrerrepresentación de proteínas bien estudiadas y sesgo hacia organismos modelo.
- La licencia MIT permite uso comercial, pero el autor restringe la intención de uso a investigación; conviene citar Lin et al. 2023.
- El repositorio tiene muy poca tracción (13 descargas, 0 likes) y fue creado en una fecha futura según los metadatos, lo que sugiere verificar la integridad de los pesos antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/galinilin/esm2_t36_3B_UR50D-nf4
- Modelo base: https://huggingface.co/facebook/esm2_t36_3B_UR50D
- Paper ESM-2 (Lin et al., Science 2023): https://www.science.org/doi/10.1126/science.ade2574
- Repositorio ESM de Meta: https://github.com/facebookresearch/esm
- bitsandbytes: https://github.com/bitsandbytes-foundation/bitsandbytes
- Conjunto de datos FLIP Meltome: https://github.com/J-SNACKKB/FLIP
