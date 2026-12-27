# joaosump/DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw-v4

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw-v4 es una cuantizacion del modelo DeepSeek-V4.1-Flash-1214 (desarrollado por DeepSeek, licencia MIT) publicada por el usuario joaosump. Se trata de una version comprimida de un modelo de mezcla de expertos (MoE) multimodal —acepta imagen y texto como entrada y produce texto— pensada para ejecutarse en el motor de inferencia Luma (Linux, NVIDIA), con un presupuesto de memoria de 56 GB de VRAM mas 128 GB de RAM para una ventana de contexto de 1 millon de tokens.

La cuantizacion emplea EXL3 a 2,244 bits por peso de media para los expertos enrutados (1,5, 2, 2,5 o 3 bits segun la frecuencia de uso de cada experto) y 6 bits para la mitad densa (atencion, expertos compartidos y cabeza). Incluye un modelo borrador ("draft model") en `dspark/` para decodificacion especulativa, entrenado con texto publico y recortado a 64 de los 384 expertos a 2 bits.

Su relevancia radica en que permite ejecutar un modelo de esta escala en hardware de consumo combinado (por ejemplo, RTX 5090 32 GB + RTX 3090 24 GB) a 123 tok/s en conversaciones reales, con un KL de divergencia de 0,106 frente al modelo original en QuantMark (70 textos publicos), uno de los valores mas bajos entre las cuantizaciones publicadas de este modelo. La etiqueta de aviso de la model card indica que la subida seguia en curso en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) multimodal; etiqueta `deepseek_v41` / `deepseek` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 de tokens (segun la model card; probado con prompt de 1.048.231 tokens) |
| Tipos de cuantizacion | EXL3 a 1,5 / 2 / 2,5 / 3 bits por experto (media 2,244 bpw); dense en EXL3 a 6 bits y copia Q8_0 en el GGUF; modelo borrador a 2 bits |
| Idiomas soportados | no disponibles en la ficha; la model card evalua textos multilingues en QuantMark |
| Licencia | MIT |
| Formato de pesos | GGUF (layout EXL3 propio de Luma), safetensors (dense EXL3 y vision) |
| Tamano del repositorio | 18,0 GB en Hugging Face; descarga completa de la cuantizacion: 171 GB |
| Tamano de la cuantizacion | 163 GB (162,6 GB en los 5 archivos GGUF) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Pipeline | image-text-to-text |
| Capas de vision | `vision.safetensors`, 1,0 GB, precision BF16 |
| Motor de inferencia | Luma 1.9.4 o superior (Linux x86-64 con AVX2, NVIDIA) |

## Arquitectura y entrenamiento

El modelo original es un transformer de mezcla de expertos con 384 expertos por capa enrutada (la model card menciona 15.360 expertos cuantizados en total). Esta cuantizacion asigna anchos variables a cada experto en funcion de su frecuencia de uso: 1,5, 2, 2,5 o 3 bits, con una media de 2,244 bits por peso y 152,5 GB para el conjunto de expertos enrutados. El cuantizador empleado es ExLlamaV3 1.7.4 con la variante `mul1`. Los expertos densos (atencion, expertos compartidos y cabeza) se cuantizan a 6 bits EXL3 (5,4 GB) y tambien se incluye una copia Q8_0 dentro del GGUF.

6.405 de los 15.360 expertos se cuantizaron de nuevo respecto a la version v3, cada uno calibrado con los tokens que le fueron enrutados, usando 524.288 tokens de calibracion (mitad texto publico generado por el propio modelo, el resto conversaciones agenticas de programacion y la mezcla por defecto de ExLlamaV3). El resultado frente a v3 es un KL entre un 3 % y un 4 % inferior en los textos publicos de QuantMark y sin cambios en los de Lucebox.

El modelo borrador incluido en `dspark/` (1,5 GB) proviene de las propias capas DSpark del checkpoint, recortado a 64 de 384 expertos a 2 bits y reentrenado con texto publico para la forma en que Luma muestrea. Solo propone tokenes que el modelo principal verifica, de modo que no altera la calidad; requiere una RTX 50 como primera GPU. No se dispone de informacion sobre el numero de tokens de preentrenamiento del modelo base ni sobre si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en multi-turno con ventana de contexto de 1 millon de tokens.
- Entrada multimodal imagen-texto (`image-text-to-text`); las capas de vision estan en `vision.safetensors` a BF16.
- Razonamiento y generacion de codigo; la cuantizacion obtiene 0,048 de KL en los 7 textos de codigo de QuantMark, el mejor resultado entre las cuantizaciones comparadas.
- Decodificacion especulativa mediante el modelo borrador `dspark/`, con verificacion por parte del modelo principal.
- Capacidades de agente y programacion agentica: parte de los tokens de calibracion proceden de conversaciones agenticas de codigo.
- Capacidades multilingues presentes (evaluadas en QuantMark, KL de 0,166), aunque por detras de otras cuantizaciones.
- Soporte de tool calling / function calling: no disponible explicitamente en la informacion proporcionada.
- Modo de razonamiento extendido o thinking: no disponible en la informacion proporcionada.
- Audio: no disponible.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con contexto de hasta 1 millon de tokens permiten mantener historiales largos y documentacion de producto sin truncar; la model card reporta 123 tok/s en conversaciones reales de 28.877 tokens de respuestas con temperatura 1.
- Analisis de documentos extensos: lectura de prompts de hasta 1.048.231 tokens en 117 segundos en una RTX 5090 + RTX 3090, adecuado para resumir o consultar repositorios, expedientes o libros completos.
- Generacion de codigo en produccion: es el punto mas fuerte de la cuantizacion (KL 0,048 en textos de codigo), por lo que es apto para asistencia de programacion y revision de codigo en pipelines internos.
- Pipelines agenticos de programacion: la calibracion incluye conversaciones agenticas de codigo y el modelo soporta decodificacion especulativa, lo que reduce la latencia en ciclos de varios pasos.
- Procesamiento de imagenes con texto asociado: al ser un modelo image-text-to-text, puede extraer y describir contenido de capturas, diagramas o documentos escaneados junto a instrucciones textuales.
- Despliegue en estacion de trabajo con memoria heterogenea: para equipos con 24 GB o mas de VRAM, 128 GB de RAM y unos 375 GB de SSD rapido, permite ejecutar un MoE de gran escala sin infraestructura de centro de datos.
- Evaluacion comparativa de cuantizaciones: util como referencia reproducible en QuantMark por sus KL publicados frente a otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos cuantitativos son de divergencia KL en QuantMark (70 textos publicos, 71.874 tokens puntuados; menor es mejor) y de velocidad en Luma:

| Cuantizacion | Tamano | Codigo (7 textos) | Todos los 70 textos |
|---|---:|---:|---:|
| v4 (este repo) | 163 GB | 0,048 | 0,106 |
| EXLR8 K2 | 145 GB | 0,072 | 0,098 |
| Maya-M | 172 GB | 0,077 | 0,102 |
| Unsloth UD-IQ2_XXS | 165 GB | 0,083 | 0,106 |
| Maya-S | 149 GB | 0,111 | 0,146 |
| Xylolabs 256GB | 159 GB | 0,124 | 0,157 |
| AtomicChat AD-IQ1_M | 151 GB | 0,164 | 0,200 |

Rendimiento medido en Luma 1.9.4, RTX 5090 32 GB + RTX 3090 24 GB, CPU de 16 nucleos, 128 GB DDR5:

| Metrica | Valor |
|---|---:|
| Decodificacion, conversaciones reales | 123 tok/s |
| Decodificacion con 268-298K tokens de contexto | 127 tok/s |
| Lectura de un prompt de 1.048.231 tokens | 117 s |

Advertencias de la propia model card sobre estos datos: la medicion de KL de v4 la realizo el autor en Luma contra el modelo "teacher" publicado por QuantMark (media de dos colocaciones de expertos: 0,1059 y 0,1067; acuerdo top-1 del 86,8 %) y no es una entrada oficial; en textos multilingues (0,166) y razonamiento (0,074) queda por detras de EXLR8 K2, Maya-M y Unsloth UD-IQ2_XXS; el conjunto de calibracion mas reciente comparte un 0,7 % de ventanas de 13 tokens con los textos de codigo de QuantMark y un 9-10 % con los agenticos y de sesion, por lo que el autor no reclama resultados en esas dos categorias; y siete textos son pocos para extraer conclusiones firmes sobre codigo.

## Requisitos de hardware

- VRAM: 56 GB para que todos los expertos enrutados quepan en GPU con contexto de 1M; minimo 24 GB de VRAM en una GPU NVIDIA para el modo con menos memoria, en el que los expertos menos usados se leen desde SSD.
- RAM: aproximadamente 128 GB.
- Almacenamiento: unos 375 GB de SSD rapido (171 GB de la cuantizacion v4 mas 203 GB de las tablas Engram del modelo base).
- GPU recomendadas: RTX 5090 32 GB como primera GPU (requerida tambien si se usa el modelo borrador `dspark/`) acompañada de una segunda tarjeta de 24 GB, como una RTX 3090; no se confirma soporte en A100 u H100.
- CPU y sistema: Linux x86-64 con AVX2, CPU de 16 nucleos en la configuracion medida.
- Despliegue: exclusivamente en Luma 1.9.4 o superior. ExLlamaV3, TabbyAPI y llama.cpp no pueden cargar los expertos EXL3 en el layout GGUF de Luma; para el layout nativo de ExLlamaV3 existe la version v3.
- Latencia y throughput medidos: 123 tok/s en conversaciones reales, 127 tok/s a 268-298K tokens de contexto y 117 s para leer un prompt de 1.048.231 tokens.
- Con menos memoria del indicada, la caida de rendimiento se debe a la lectura de expertos desde SSD; Luma reordena los expertos segun su uso en la siguiente ejecucion.

## Comparativa con modelos similares

| Cuantizacion | Tamano | KL todos (70 textos) | KL codigo | Licencia | Motor de carga |
|---|---:|---:|---:|---|---|
| v4 (este repo) | 163 GB | 0,106 | 0,048 | MIT | Luma 1.9.4+ |
| EXLR8 K2 | 145 GB | 0,098 | 0,072 | no disponible | no disponible |
| Maya-M | 172 GB | 0,102 | 0,077 | no disponible | no disponible |
| Unsloth UD-IQ2_XXS | 165 GB | 0,106 | 0,083 | no disponible | llama.cpp (formato GGUF) |
| Maya-S | 149 GB | 0,146 | 0,111 | no disponible | no disponible |
| Xylolabs 256GB | 159 GB | 0,157 | 0,124 | no disponible | no disponible |
| AtomicChat AD-IQ1_M | 151 GB | 0,200 | 0,164 | no disponible | no disponible |

Todas las alternativas son cuantizaciones del mismo modelo base (DeepSeek-V4.1-Flash-1214) entre 145 y 175 GB. La tabla refleja los KL publicados por QuantMark frente al KL medido por el autor de este repositorio en Luma; las columnas de licencia y motor de carga de las alternativas no estan disponibles en la informacion proporcionada. La comparativa con modelos de otros fabricantes de la misma categoria no esta disponible.

## Limitaciones y advertencias

- La model card incluye una advertencia de que la subida estaba en curso y los archivos no habian sido verificados en el momento de la publicacion; el repositorio ocupa 18,0 GB frente a los 171 GB de la descarga completa, lo que es coherente con una subida incompleta.
- Compatibilidad restringida: los archivos solo funcionan en Luma 1.9.4 o superior (Linux, NVIDIA). ExLlamaV3, TabbyAPI y llama.cpp no pueden cargarlos.
- El modelo borrador `dspark/` exige una RTX 50 como primera GPU; sin el, se pierde la ventaja de la decodificacion especulativa.
- Riesgo de alucinacion propio de un modelo cuantizado a 2,244 bpw, mayor que en precisones superiores; el acuerdo top-1 frente al modelo teacher es del 86,8 % en QuantMark.
- Rendimiento inferior a otras cuantizaciones en textos multilingues (KL 0,166) y razonamiento (KL 0,074); el rendimiento en codigo se basa en solo 7 textos y el autor lo califica de tendencia.
- Solapamiento entre el conjunto de calibracion y QuantMark: 0,7 % de ventanas en textos de codigo y 9-10 % en agenticos y de sesion; el autor no reclama resultados en estas dos ultimas categorias.
- Los idiomas soportados no estan declarados en la ficha del repositorio.
- Los requisitos de memoria son elevados (56 GB de VRAM, 128 GB de RAM, 375 GB de SSD) y el rendimiento cae cuando los expertos se leen desde disco.
- La licencia MIT del modelo base permite uso comercial, pero el despliegue depende de Luma y de su propia licencia, no detallada en la informacion proporcionada.
- Repositorio con 0 descargas y 0 "likes" en el momento de la consulta; no hay validacion de terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/joaosump/DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw-v4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Organizacion DeepSeek: https://huggingface.co/deepseek-ai
- Luma (motor de inferencia): https://github.com/joaosump/luma y https://github.com/joaosump/luma#install
- Version v3 (layout de ExLlamaV3): https://huggingface.co/joaosump/DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw-v3
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- QuantMark: https://github.com/kindlingai/quantmark
- Cuantizacion de lucataco (creditos de los expertos de la capa 19): https://huggingface.co/lucataco/DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw
- dsx (origen de Luma): https://github.com/lxe/dsx
