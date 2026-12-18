# Drop-by-Drop/Qwen3-0.6B-DbyD-24W-2to4-FT

## Resumen

Qwen3-0.6B-DbyD-24W-2to4-FT es un checkpoint cuantizado de forma multi-bitwidth del modelo Qwen3-0.6B de Alibaba Qwen, publicado por Drop-by-Drop. Su particularidad es que un unico fichero de pesos puede ejecutarse a 2, 3 o 4 bits por peso sin recuantizar: las precisiones menores son prefijos de las mayores, de modo que el usuario puede cambiar de bitwidth en caliente mediante `set_bits()`.

El modelo forma parte del trabajo "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks", aceptado en ICLR 2027 (arXiv:2606.12876), y aplica cuantizacion aditiva con cuatro codebooks de 8 bits, rotacion Block-Hadamard de bloque 256 con signos aleatorios, calibracion por capas sobre WikiText-2 y un ajuste fino Matryoshka KL a 2 y 4 bits. Con 378 millones de parametros en el checkpoint y un repositorio de 0,6 GB, esta pensado para despliegues con restricciones severas de memoria donde interese ajustar la precision dinamicamente.

Es relevante ahora porque demuestra que un modelo de menos de mil millones de parametros puede ofrecer granularidad de precision por debajo de 4 bits manteniendo una degradacion controlada a 4 bits (perplejidad 19,60 frente a 19,17 del base en FP16 sobre WikiText-2), algo poco habitual en el ecosistema de cuantizacion de LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-0.6B), cuantizacion aditiva multi-bitwidth |
| Parametros totales | 378.085.376 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (contexto de evaluacion; el base Qwen3-0.6B soporta contextos mayores) |
| Tipos de cuantizacion | 2, 3 y 4 bits por peso en un mismo checkpoint (prefijos anidados), 4 codebooks aditivos de 8 bits, grupos de 8 pesos, rotacion Block-Hadamard (bloque 256, signos aleatorios) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; script `dbyd_hf.load_dbyd`) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen3-0.6B, un transformer decoder-only denso de 378 millones de parametros. Sobre el se aplica el metodo Drop-by-Drop, una cuantizacion aditiva que representa cada peso como la suma de codigos extraidos de cuatro codebooks de 8 bits, agrupados en bloques de 8 pesos. Antes de la cuantizacion se aplica una rotacion Block-Hadamard con bloque de 256 y signos aleatorios, que reduce los valores atipicos y mejora la robustez de la cuantizacion.

El proceso de obtencion del checkpoint combina calibracion capa por capa sobre el conjunto de entrenamiento de WikiText-2 (1024 secuencias de 4096 tokens) con un ajuste fino Matryoshka KL a 2 y 4 bits. La propiedad Matryoshka hace que la representacion a 2 bits sea un prefijo de la de 3 bits, y esta a su vez del de 4 bits, permitiendo cambiar la precision en tiempo de ejecucion sin recargar ni recuantizar los pesos. No se documenta en la informacion disponible el volumen de tokens de preentrenamiento del modelo base ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3-0.6B.
- Cambio dinamico de precision en inferencia: 2, 3 o 4 bits por peso con `set_bits()`.
- Compatibilidad con text-generation-inference y endpoints compatibles segun los tags del Hub.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling, agentes y modo thinking: no disponible en la informacion proporcionada (dependera del modelo base).

## Casos de uso

- Despliegue en dispositivos de borde: con 378 millones de parametros y pesos de 2 a 4 bits, el checkpoint ocupa aproximadamente entre 95 y 190 MB, lo que permite ejecutarlo en moviles, Raspberry Pi o mini-PC sin GPU dedicada.
- Servidores de bajo coste con precision adaptativa: un mismo proceso puede atender peticiones a 4 bits para tareas de calidad y bajar a 2 bits bajo picos de carga, reduciendo el consumo de memoria sin recargar el modelo.
- Prototipado de investigacion en cuantizacion: el checkpoint sirve como referencia reproducible del metodo DbyD para comparar perplejidad a 2, 3 y 4 bits frente a otras tecnicas (GPTQ, AWQ, QuIP#) en un modelo pequeno.
- Generacion de texto en entornos con presupuesto de memoria estricto, como contenedores de 256 MB o funciones serverless con limite de RAM, donde un modelo de 0,6 GB en FP16 no cabria.
- Educacion y demos interactivas: el modelo cabe en cualquier portatil y permite ilustrar el efecto de la precision en la calidad de generacion midiendo perplejidad en tiempo real.
- Filtrado y clasificacion de texto a gran escala: con throughput alto por su tamano reducido, puede usarse para etiquetado, moderacion o enrutamiento previo a modelos mayores.
- Evaluacion de pipelines de inferencia (vLLM, TGI) con modelos cuantizados de precision variable, validando el comportamiento de `set_bits()` en produccion.

## Benchmarks y rendimiento

Perplejidad medida por el autor con contexto de 4096 tokens (menor es mejor):

| Precision | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 19,17 | 23,83 |
| 4 bits | 4,07 | 19,60 | 25,29 |
| 3 bits | 3,06 | 32,47 | 39,83 |
| 2 bits | 2,04 | 59,89 | 82,94 |

Los datos provienen de una unica ejecucion segun la model card. A 4 bits la degradacion es moderada (2,2 % en WikiText-2, 6,1 % en C4), mientras que a 3 y 2 bits la perplejidad se dispara, lo que sugiere que el regimen util en produccion es el de 4 bits. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,1 GB a 2 bits, 0,15 GB a 3 bits y 0,2 GB a 4 bits para los pesos, mas overhead de activaciones y KV cache (contexto 4096 con 378M de parametros suele anadir menos de 0,5 GB).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060); tambien A100, H100 o L4 para despliegues en servidor, aunque el modelo esta muy sobredimensionado para ellas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: transformers con el script `dbyd_hf.load_dbyd`, text-generation-inference (tag `text-generation-inference`) y endpoints compatibles. No se menciona soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-0.6B-DbyD-24W-2to4-FT | 378 M | 4096 (evaluado) | 2/3/4 bits en un checkpoint | Apache 2.0 | Perplejidad WT2 19,60 a 4 bits |
| Qwen3-0.6B (base) | 378 M | no disponible en esta ficha | FP16/BF16 | Apache 2.0 | Perplejidad WT2 19,17 |
| Qwen3-0.6B-GGUF (cuantizaciones comunitarias) | 378 M | no disponible | Q4_K_M, Q8_0, etc. | Apache 2.0 | Requiere ficheros separados por precision |
| SmolLM2-360M | 360 M | no disponible | FP16 y GGUF | Apache 2.0 | Alternativa de tamano similar de Hugging Face |

La ventaja diferencial de DbyD frente a cuantizaciones GGUF o GPTQ es la granularidad sin recuantizar: un unico fichero cubre tres precisiones, algo que las alternativas resuelven con checkpoints independientes.

## Limitaciones y advertencias

- La perplejidad a 3 bits (32,47 en WikiText-2) y a 2 bits (59,89) es muy superior a la del base, por lo que en produccion conviene usar 4 bits salvo que la degradacion sea aceptable.
- Los resultados provienen de una unica ejecucion y de un contexto de evaluacion de 4096 tokens; no hay validacion independiente publicada.
- El modelo base Qwen3-0.6B tiene un conocimiento limitado por su tamano y tiende a alucinar en tareas factuales o de razonamiento complejo.
- No se documentan idiomas soportados ni sesgos conocidos en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el checkpoint es una modificacion por cuantizacion del base y hereda sus terminos.
- El script de carga `dbyd_hf` es codigo del autor distribuido dentro del repositorio; conviene revisarlo antes de usarlo en produccion.
- No hay soporte documentado para llama.cpp, Ollama o vLLM, lo que limita las opciones de despliegue estandar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Drop-by-Drop/Qwen3-0.6B-DbyD-24W-2to4-FT
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Paper (arXiv): https://arxiv.org/abs/2606.12876
- Publicacion en ICLR 2027 (referencia en la model card): International Conference on Learning Representations (ICLR), 2027
