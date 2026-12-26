# Drop-by-Drop/Qwen2.5-0.5B-Instruct-DbyD-35W-3to5

## Resumen

Qwen2.5-0.5B-Instruct-DbyD-35W-3to5 es una version cuantizada del modelo instructivo Qwen2.5-0.5B-Instruct (362.118.016 parametros) desarrollada por Drop-by-Drop mediante la tecnica de cuantizacion Drop-by-Drop (DbyD) basada en codebooks aditivos. El modelo destaca porque un unico checkpoint permite inferencia a 3, 4 o 5 bits por peso: las precisiones inferiores son prefijos de las superiores, de modo que es posible cambiar el nivel de cuantizacion en tiempo de ejecucion sin recuantizar ni recargar los pesos.

La tecnica combina cinco codebooks aditivos con codigos de 8 bits y grupos de 8 pesos, una rotacion de Block-Hadamard (bloque 128 con signos aleatorios) y calibracion capa a capa sobre WikiText-2 sin ajuste fino extremo a extremo. El trabajo acompanante, "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks", fue aceptado en ICLR 2027 (arXiv:2606.12876).

Es relevante ahora porque ofrece un mecanismo practico de precision variable para despliegue: un mismo artefacto sirve para entornos con restricciones de memoria distintas (5 bits en GPU modestas, 3 bits en dispositivos muy limitados) manteniendo coherencia de pesos entre modos. Su licencia Apache 2.0 y su compatibilidad con el ecosistema transformers facilitan su integracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2) cuantizado con codebooks aditivos Drop-by-Drop, precision variable 3/4/5 bits por peso |
| Parametros totales | 362.118.016 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 (contexto de evaluacion en la model card) |
| Tipos de cuantizacion | Additive quantization (any-precision): 3, 4 y 5 bits por peso, codigos de 8 bits, grupos de 8 pesos |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer denso de 0,5 mil millones de parametros de la familia Qwen2. La cuantizacion se realiza con el metodo Drop-by-Drop: cinco codebooks aditivos con codigos de 8 bits sobre grupos de 8 pesos, una rotacion de Block-Hadamard con bloque 128 y signos aleatorios para reducir valores atipicos en las activaciones, y calibracion capa a capa sobre WikiText-2 (1024 secuencias de 4096 tokens). No hay ajuste fino extremo a extremo.

La innovacion central es la jerarquia de prefijos: los codigos de menor precision constituyen prefijos de los de mayor precision, por lo que un mismo conjunto de pesos puede operarse a 3, 4 o 5 bits. El precio en perplexity respecto a FP16 es medible: a 5 bits practicamente se conserva el rendimiento base, mientras que a 3 bits el degradado es apreciable.

## Capacidades

- Generacion de texto en modo conversacional (destilacion instructiva heredada del base).
- Cambio de precision en inferencia sin recargar ni recuantizar: 3, 4 o 5 bits por peso.
- Ejecucion a distinta huella de memoria segun el bitwidth seleccionado.
- Razonamiento basico y respuesta a instrucciones propias de modelos instructivos pequenos.
- Generacion de codigo simple (capacidad limitada por el tamano del modelo).
- Integracion con transformers y text-generation-inference.
- No se documentan capacidades de vision, audio, tool calling especifico ni modo "thinking".

## Casos de uso

- Despliegue en hardware con memoria muy restringida: seleccionando 3 bits se reduce la huella de pesos a aproximadamente 3,06 bits por peso, lo que permite ejecutar un modelo instructivo en dispositivos con poca VRAM o RAM.
- Balanceo dinamico de precision en produccion: el operario puede servir peticiones en 5 bits en picos de calidad y bajar a 4 o 3 bits en horarios de carga, usando el mismo checkpoint.
- Prototipado de pipelines de inferencia: la precision variable permite medir el compromiso calidad/latencia (perplexity 13,32 a 5 bits frente a 21,86 a 3 bits en WikiText-2) antes de fijar configuraciones definitivas.
- Educacion e investigacion en cuantizacion: es un ejemplo ejecutable de cuantizacion any-precision con codigo de carga en GitHub (liza-babaoglu/Drop-by-Drop).
- Generacion de texto auxiliar a baja escala: resumenes, reformulaciones o etiquetado simple en sistemas empotrados o edge.
- Evaluacion de tecnicas de calibracion: replicar el protocolo (WikiText-2, 1024 secuencias de 4096 tokens, calibracion capa a capa) sobre otros modelos comparando bitwidths.

## Benchmarks y rendimiento

Perplexity del checkpoint, contexto 4096 (menor es mejor):

| Bits | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 13,06 | 17,41 |
| 5 | 5,09 | 13,32 | 17,87 |
| 4 | 4,08 | 15,51 | 19,92 |
| 3 | 3,06 | 21,86 | 26,67 |

Datos de una unica ejecucion; la model card remite al articulo para varianza entre ejecuciones, metricas adicionales y comparativas con metodos state-of-the-art. No se publican en la informacion disponible resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- Huella de pesos estimada: a 5 bits, unos 0,23 GB (362,1M x 5,09 bits); a 4 bits, unos 0,18 GB; a 3 bits, unos 0,14 GB. Hay que anadir cache KV y overhead del runtime.
- Repo de 0,5 GB: contiene el checkpoint completo con los cinco codebooks y permite operar en los tres bitwidths.
- Cabe con holgura en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090; incluso en iGPU y CPUs si el runtime lo permite.
- Opciones de despliegue: transformers con el codigo `hf.dbyd_hf` (`load_dbyd`, `set_bits`) del repositorio GitHub; compatible con text-generation-inference y endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Drop-by-Drop/Qwen2.5-0.5B-Instruct-DbyD-35W-3to5 | 362,1M | 4096 (evaluacion) | 3/4/5 bits variables en un checkpoint | Apache 2.0 | Hugging Face + codigo GitHub |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 362,1M | 32768 (Qwen2.5) | FP16/BF16 | Apache 2.0 | Hugging Face |
| Cuantizaciones GGUF/AWQ típicas de Qwen2.5-0.5B | 362,1M | igual que base | fija (4/8 bits) por fichero | Apache 2.0 | Hugging Face / llama.cpp |

La diferencia clave es la precision variable sin recuantizar en el checkpoint DbyD, a costa de un formato propietario que requiere la libreria `hf.dbyd_hf`.

## Limitaciones y advertencias

- Sesgos: no documentados en la informacion disponible; el base Qwen2.5-0.5B-Instruct hereda los sesgos tipicos de su entrenamiento.
- Alucinacion: al ser un modelo de 0,5B, la tasa de alucinacion es alta, especialmente en tareas de conocimiento y razonamiento complejo.
- Contexto: la evaluacion se realiza a 4096 tokens; el base soporta 32768, pero el comportamiento cuantizado a contexto mas largo no esta documentado.
- Idiomas: no disponibles; la cuantizacion puede afectar de forma desigual al rendimiento multilingue del base.
- Licencia: Apache 2.0, uso comercial permitido con las obligaciones de atribucion.
- Caveat de produccion: la carga y el cambio de bitwidth requieren el paquete `hf.dbyd_hf` del repositorio externo; el checkpoint no es directamente utilizable solo con AutoModelForCausalLM estandar.
- El rendimiento a 3 bits degrada de forma notable la perplexity (21,86 frente a 13,06 en FP16 en WikiText-2).

## Enlaces

- Modelo: https://huggingface.co/Drop-by-Drop/Qwen2.5-0.5B-Instruct-DbyD-35W-3to5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Codigo de carga: https://github.com/liza-babaoglu/Drop-by-Drop
- Paper (ICLR 2027): https://arxiv.org/abs/2606.12876
