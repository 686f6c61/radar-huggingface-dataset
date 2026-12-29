# mradermacher/lexi-1.6B-i1-GGUF

## Resumen

`mradermacher/lexi-1.6B-i1-GGUF` es un repositorio de cuantizaciones GGUF generadas por el usuario mradermacher a partir del modelo base `Reallexi-llc/lexi-1.6B`. El repositorio no contiene pesos nuevos ni un modelo entrenado desde cero: es un conjunto de ficheros derivados del modelo original en formato GGUF, listos para su uso con motores de inferencia compatibles con llama.cpp, como Ollama o llama-server.

La relevancia de este repositorio es puramente operativa: permite ejecutar el modelo original en hardware moderado o en CPU mediante cuantizacion de 8 a 1 bit, reduciendo el espacio en disco y la VRAM necesaria. El nombre indica un tamano de aproximadamente 1,6 mil millones de parametros, aunque los metadatos del Hub informan de 1.093.290 parametros de pesos completos, dato que no es coherente con la nomenclatura y no permite confirmar el tamano real.

No se dispone de informacion sobre la arquitectura, el proceso de entrenamiento, los idiomas soportados ni la licencia del modelo base, por lo que esta ficha refleja unicamente lo que consta en los metadatos y en la model card del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | aproximadamente 1,6B segun el nombre; metadatos del Hub: 1.093.290 (incoherente) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q2_K, Q2_K_S, IQ4_XS, small-IQ4_NL, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de cuantizaciones derivado de `Reallexi-llc/lexi-1.6B`, convertido desde HF) |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura del modelo base `Reallexi-llc/lexi-1.6B`: no se indica si es un transformer denso, MoE, SSM o hibrido, ni el numero de capas, atencion ni dimensiones del modelo. Tampoco se documentan los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplico RLHF, DPO u otra tecnica de alineacion.

El unico detalle tecnico verificable es el proceso de cuantizacion: los comentarios de la model card indican `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf` y el uso de cuantizaciones ponderadas con matriz de importancia (`weighted/imatrix quants`), que es la tecnica estandar de llama.cpp para generar cuantizaciones de baja precision (IQ1 a Q6_K) preservando mejor la calidad en las capas mas sensibles. El repositorio incluye variantes desde ~1,5-2 bits hasta 6 bits, lo que permite elegir el compromiso entre tamano y calidad.

## Capacidades

- Generacion de texto en el modelo base, en la medida en que la conversacion GGUF lo soporta; no se especifica ninguna capacidad concreta.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta capacidad multilingue.
- No se documenta modo thinking, vision, audio ni otras capacidades especiales.
- Ejecucion local con llama.cpp, Ollama y otros motores compatibles con GGUF.

## Casos de uso

- Despliegue en portatil o mini-PC sin GPU: las cuantizaciones Q4_K_M o Q3_K_M de un modelo de ~1,6B caben en menos de 1 GB de RAM y permiten inferencia en CPU a velocidad interactiva, util para pruebas locales.
- Prototipado de aplicaciones de chat offline: el repositorio ofrece el peso en formato listo para `llama-cli` o `ollama run` sin necesidad de convertir el modelo a GGUF.
- Evaluacion rapida de un modelo candidato en un entorno de investigacion: las cuantizaciones de 4 bits permiten medir calidad y latencia antes de invertir en el modelo base en formato safetensors.
- Integracion en aplicaciones de escritorio con requisitos minimos de almacenamiento: las variantes IQ2_M o IQ1_M reducen el fichero por debajo de ~1 GB, aptas para dispositivos con poco espacio.
- Uso como componente de ejemplo en tutoriales y pruebas de integracion continua de motores GGUF: validar que llama.cpp carga y responde correctamente con un modelo de tamano pequeno.
- Fine-tuning o distillation en etapas posteriores: no directamente sobre GGUF, pero el usuario puede descargar el modelo base y usar esta repo solo para validar el comportamiento de las cuantizaciones antes de ajustar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,8 GB para IQ2/IQ3, ~1,0-1,2 GB para Q4_K_M y ~1,5-1,8 GB para Q6_K, estimando un modelo de ~1,6B (cifras orientativas; el tamano real no esta confirmado).
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM, como GTX 1050 Ti, RTX 3050 o superiores. No es necesario A100 ni H100.
- Cabe en consumer GPU: si, practicamente en cualquier GPU moderna (incluso integradas con 2 GB compartidos) y en CPU con 2-4 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, llama-server, Jan, KoboldCpp y cualquier runtime que acepte GGUF; tambien es posible con vLLM solo si se dispone de una conversion compatible, no confirmada en esta repo.
- Latencia y throughput estimados: no disponibles. En una GPU consumer moderna se espera un throughput alto para 1,6B en Q4_K_M (del orden de decenas a cientos de tokens por segundo), pero no hay mediciones publicadas en la informacion disponible.

## Comparativa con modelos similares

No hay datos suficientes para establecer una comparativa rigurosa: no se conocen parametros reales, arquitectura ni licencia del modelo base. Como referencia de categoria, los modelos de ~1,5-2B en GGUF (por ejemplo Qwen2.5-1.5B-Instruct, Llama-3.2-1B-Instruct o SmolLM2-1.7B-Instruct) presentan tamanos y cuantizaciones similares, pero no se dispone de resultados comparativos.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| lexi-1.6B (este repo) | ~1,6B (no confirmado) | no disponible | no disponible | si |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K | Apache-2.0 | si |
| Llama-3.2-1B-Instruct | 1,2B | 128K | Llama 3.2 Community License | si |
| SmolLM2-1.7B-Instruct | 1,7B | 8K | Apache-2.0 | si |

La comparativa anterior es meramente estructural, ya que no existen datos de rendimiento ni de licencia para el modelo aqui tratado.

## Limitaciones y advertencias

- No se ha publicado licencia: no se recomienda su uso comercial ni en produccion sin confirmar primero los terminos del modelo base `Reallexi-llc/lexi-1.6B`.
- Los metadatos del Hub (1.093.290 parametros de pesos completos) no son coherentes con el nombre `1.6B` ni con los tamanos de cuantizacion habituales; conviene verificar el modelo base antes de asumir prestaciones.
- No hay informacion sobre sesgos, idiomas, contexto ni riesgo de alucinacion; al ser un modelo pequeno y sin datos de evaluacion, el riesgo de alucinacion y de errores facticos es alto.
- El repositorio tiene 0 descargas y 0 likes, lo que impide validar la calidad o la integridad del proceso de cuantizacion por parte de la comunidad.
- Las cuantizaciones de 1 y 2 bits (IQ1_S, IQ1_M, IQ2_S) degradan notablemente la calidad; se recomienda Q4_K_M o superiores para uso general.
- La inferencia con llama.cpp sobre CPU puede ser lenta en dispositivos antiguos; solo apta para uso interactivo en hardware moderno.
- No se documenta el contexto maximo, por lo que no se debe asumir una ventana de contexto superior a la del modelo base sin verificarla.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/lexi-1.6B-i1-GGUF
- Modelo base: https://huggingface.co/Reallexi-llc/lexi-1.6B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
