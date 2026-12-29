# 7ucina/yaruo-aa-lm

## Resumen

`yaruo-aa-lm` es una familia de dos modelos de lenguaje a nivel de caracter entrenados desde cero para generar arte ASCII japones (AA) en codificacion Shift_JIS, desarrollada por el usuario 7ucina. El objetivo es un dominio muy especifico: las ilustraciones de texto que se publican en foros japoneses como 2ch, un formato que no cubren los modelos generalistas. El entrenamiento se realizo sobre el dataset `1anon8anon1/yaruo-mlt-aa`, con 1.660 millones de caracteres distribuidos en 2,38 millones de piezas de AA.

La familia incluye dos variantes: `yaruo-aa-195m` (195,1 M de parametros totales, 184,1 M sin embeddings) y `yaruo-aa-63m` (62,9 M totales, 55,6 M sin embeddings). Ambas usan un transformer denso con RoPE bidimensional calibrado sobre las metricas reales de la fuente MS PGothic, atencion residual por bloques en profundidad y normalizacion QK por cabeza. La relevancia radica en la especializacion: el modelo aprende la geometria de la rejilla de caracteres, no solo la secuencia de texto.

El 195M alcanza 1,3187 BPC en validacion (perplejidad por caracter de 2,494) tras 1,51 mil millones de tokens en una H100 SXM5 durante 3,86 horas; el 63M alcanza 1,3946 BPC (2,629 de perplejidad) tras 1,44 mil millones de tokens en una A100 PCIe en 3,23 horas. El repositorio pesa 0,5 GB e incluye los scripts de entrenamiento, muestreo y renderizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso a nivel de caracter con RoPE 2D, Block Attention Residuals (S_depth = 2), QK-Norm por cabeza y FFN SwiGLU |
| Parametros totales | 195,1 M (195m) / 62,9 M (63m); sin embeddings: 184,1 M / 55,6 M |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (no se indica la ventana de entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (libreria: pytorch); no se indica safetensors ni GGUF |

Detalles de configuracion por variante:

| Modelo | d_model | Cabezas | Capas | d_ff | RoPE 2D | QK-Norm | Doc-Mask | Tokens / epocas |
|---|---|---|---|---|---|---|---|---|
| `yaruo-aa-195m` | 768 | 12 | 24 | 2048 | `2d_mspgothic` (px/5,5) | Si | p = 0,25 | 1,51 B (0,91 ep) |
| `yaruo-aa-63m` | 512 | 8 | 16 | 1408 | `2d_eaw` (1/2) | No | 0,0 | 1,44 B (0,87 ep) |

## Arquitectura y entrenamiento

El modelo principal (`yaruo-aa-195m`) es un transformer denso con normalizacion QK por cabeza y FFN SwiGLU. Su innovacion central es la posicion codificada con RoPE bidimensional `2d_mspgothic`: la mitad de las dimensiones de RoPE codifican el indice de fila vertical `r` y la otra mitad el avance horizontal en pixeles `c`, medido con las anchuras reales de los glifos de `Saitamaar.ttf` (equivalente libre de MS PGothic) escaladas por 1/5,5, de modo que un espacio de medio ancho equivale aproximadamente a 1,0 y uno de ancho completo a 2,0. Segun la model card, este esquema sustituye al ancho Este Asiatico por defecto del modelo 63M (`2d_eaw`) y mejora el BPC de validacion en 0,015. Ademas, incorpora atencion residual por bloques en profundidad (`DepthMix`, con S_depth = 2) sobre bloques de capas cacheados y puertas sigmoideas por cabeza.

El entrenamiento usa el optimizador Moonlight Muon (actualizaciones ortogonalizadas con Newton-Schulz sobre pesos ocultos 2D) combinado con AdamW para embeddings, cabeza LM y normas, con un calendario Warmup-Stable-Decay de tipo 1 - sqrt en `bfloat16`. La mascara de mezcla de documentos con p = 0,25 permite aprender contextos entre poses consecutivas de AA el 75 % del tiempo y respetar fronteras `<BOS>` estrictas el 25 % restante, lo que habilita una tasa de aprendizaje MUON pico mas alta (3,5e-3). El 195M se entreno en una H100 SXM5 durante 3,86 h con un pico de VRAM de unos 70 GB; el 63M, durante 3,23 h en una A100 PCIe con 20 GB de pico. El corpus de partida tiene 2,38 M de piezas de AA y 1,66 mil millones de caracteres.

## Capacidades

- Generacion de arte ASCII japones en Shift_JIS a nivel de caracter, con capacidad de continuar a partir de un prompt de categoria y variante (por ejemplo, `"2ch/モナー派生/クマー | クマー04（その他派生）"`).
- Generacion no condicionada (sin prompt) de nuevas piezas de AA, demostrada con `yaruo-aa-63m`.
- Condicionamiento por ruta o etiqueta de categoria de personaje para controlar el estilo y el pose generado.
- Generacion de galerias de 8 piezas con semilla configurable y reproduccion de galerias de referencia.
- Renderizado fidelizado de la salida a PNG mediante la fuente `Saitamaar.ttf` a 16 px de cuerpo y 18 px de interlineado.
- Decodificacion configurable con temperatura, min-p, top-p y semilla, con ajustes documentados para evitar bucles de espacios.
- No se documentan capacidades de razonamiento general, generacion de codigo, matematicas, tool calling, uso de agentes, vision ni audio; el alcance del modelo es la generacion de AA japones.

## Casos de uso

- Generacion de piezas de AA para foros japoneses: a partir de un prompt de categoria, el modelo produce piezas de Shift_JIS listas para pegar en 2ch o en tablones equivalentes, un formato que los modelos generalistas no reproducen por su geometria y codificacion particulares.
- Creacion de galerias tematicas: `generate_gallery.py` genera conjuntos de 8 piezas a partir de una semilla; util para archivar poses por personaje o comparar variaciones estilisticas.
- Renderizado de AA a PNG: con `render.py` y `Saitamaar.ttf` se convierte la salida a imagen con las metricas MS PGothic, lo que sirve para publicar ilustraciones o crear assets para blogs y visual novels.
- Exploracion combinatoria de poses: la generacion no condicionada con el 63M permite descubrir arquetipos nuevos de AA y ampliar catalogos de personajes sin partir de un prompt.
- Investigacion en modelado de arte basado en texto: el RoPE 2D calibrado por glifos y las Attention Residuals en profundidad son un banco de pruebas reproducible para probar codificaciones posicionales especificas de rejilla.
- Educacion y enseno de generacion de texto a nivel de caracter: el modelo usa una unica capa de embeddings de caracter y script completos de entrenamiento, lo que facilita experimentos docentes sobre tokenizacion nula y posiciones 2D.
- Preservacion y aumento de datos: generar variantes infinitas de AA a partir de las categorias del dataset puede servir para ampliar corpus de entrenamiento o archivos historicos de la cultura AA japonesa.

## Benchmarks y rendimiento

Evaluacion sobre 512 ventanas de validacion no solapadas (1.048.576 tokens):

| Metrica | `yaruo-aa-195m` | `yaruo-aa-63m` |
|---|---|---|
| Val BPC (512 ventanas) | 1,3187 | 1,3946 |
| Perplejidad por caracter | 2,494 | 2,629 |
| Art-Only BPC | 1,3526 | 1,4320 |
| Tokens de entrenamiento | 1,51 B (0,91 epocas) | 1,44 B (0,87 epocas) |
| Hardware y tiempo | 1x H100 SXM5, 3,86 h | 1x A100 PCIe, 3,23 h |

No hay datos publicados de benchmarks generales (MMLU, HumanEval, GSM8K) ni comparaciones con modelos externos de AA en la informacion disponible.

## Requisitos de hardware

- Inferencia con `yaruo-aa-195m`: el entrenamiento consumio 70 GB de VRAM pico; no consta una medicion de inferencia. Por tamano de pesos en `bfloat16` (unos 390 MB) cabria en GPUs consumer, pero no esta documentado.
- Inferencia con `yaruo-aa-63m`: entrenamiento con 20 GB de VRAM pico. Los pesos en `bfloat16` ocupan unos 126 MB y el modelo deberia caber con holgura en cualquier GPU consumer con 8 GB o mas, aunque no hay datos de inferencia publicados.
- GPU recomendadas: la familia se valida en NVIDIA A100 de 80 GB y H100 SXM5 para entrenamiento. Para inferencia no hay cafe sin pruebas del autor.
- Opciones de despliegue: el repositorio proporciona `sample.py` (muestreo con cache KV y descarga automatica desde Hugging Face) y `generate_gallery.py`. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Entrenamiento: los scripts `train_195m.sh` y `train_63m.sh` reproducen los modelos en H100 de 80 GB (3,86 h) y A100 de 80 GB (3,23 h) respectivamente; `train.py` admite `--grad-ckpt` para GPUs menores.

## Comparativa con modelos similares

| Modelo | Parametros | Dominio | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yaruo-aa-195m` | 195,1 M | AA japones Shift_JIS | No disponible | MIT | Pesos y codigo en Hugging Face |
| `yaruo-aa-63m` | 62,9 M | AA japones Shift_JIS | No disponible | MIT | Pesos y codigo en Hugging Face |
| Modelos de LM genericos de tamano similar (p. ej. Pythia 160M/70M, GPT-2) | 70-160 M | Texto general | No disponible aqui | Mit o Apache 2.0 segun modelo | Disponibles |

No se han identificado en la informacion disponible otros modelos publicos especializados en generacion de AA japones, por lo que no es posible una comparativa de rendimiento especifica del dominio.

## Limitaciones y advertencias

- El modelo unicamente esta entrenado para AA japones en Shift_JIS a nivel de caracter; no maneja otros idiomas ni codificaciones fuera de su dominio.
- Riesgo alto de bucles de espacios horizontales y copia vertical de filas con temperaturas bajas (T <= 0,93) o top-p agresivos (<= 0,92); la model card recomienda T = 1,03 con min_p = 0,03 o T = 0,97 con min_p = 0,018.
- Puede generar caracteres corruptos o de ancho incorrecto si se usa con fuentes distintas a MS PGothic o `Saitamaar.ttf`; el renderizado fiel depende de esa fuente.
- No se documenta la longitud de ventana maxima del modelo, por lo que el comportamiento con prompts largos no esta garantizado.
- Sesgos: el corpus proviene de un dataset de un tercero (`1anon8anon1/yaruo-mlt-aa`) con piezas de AA de foro; pueden aparecer estereotipos o contenido propio de esa cultura sin filtrado documentado.
- No se documenta ninguna evaluacion de seguridad, alineacion ni filtrado de contenido.
- Licencia MIT: permite uso comercial con atribucion de copyright e inclusion del texto de licencia; no se informan restricciones adicionales de datos mas alla de las del dataset de origen, que no se detallan en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/7ucina/yaruo-aa-lm
- Dataset de entrenamiento: https://huggingface.co/datasets/1anon8anon1/yaruo-mlt-aa
- Fuente Saitamaar (incluida en el repositorio): fonts/Saitamaar.ttf
