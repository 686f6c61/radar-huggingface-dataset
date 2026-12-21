# Drop-by-Drop/Mistral-7B-v0.3-DbyD-24W-2to4-FT

## Resumen

Mistral-7B-v0.3-DbyD-24W-2to4-FT es una cuantizacion de precision variable (any-precision) del modelo Mistral-7B-v0.3, desarrollada por el grupo Drop-by-Drop (Liza Babaoglu, Shuangyi Chen y Ashish Khisti). Su caracteristica principal es que un unico checkpoint puede ejecutarse a 2, 3 o 4 bits por peso sin recuantizar: las precisiones menores son prefijos de las mayores, de modo que el cambio de bitwidth se hace en tiempo de ejecucion mediante `set_bits()`.

El metodo, denominado DbyD (Drop-by-Drop), combina cuantizacion aditiva con 4 codebooks aditivos, codigos de 8 bits y grupos de 8 pesos, junto con una rotacion Block-Hadamard (bloque de 256, signos aleatorios) y un ajuste fino Matryoshka KL sobre 2 y 4 bits tras una calibracion por capas. El checkpoint resultante ocupa 4,0 GB en el Hub y declara 3.762.819.072 parametros en los metadatos.

Es relevante porque permite desplegar un mismo modelo Mistral-7B-v0.3 en un rango de presupuestos de memoria y latencia (de 4 a 2 bits por peso) sin mantener multiples artefactos, algo util en entornos con VRAM limitada o con requisitos variables de calidad. Acompana al articulo "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks", aceptado en ICLR 2027 (arXiv:2606.12876).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Mistral-7B-v0.3) con cuantizacion aditiva any-precision |
| Parametros totales | 3.762.819.072 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 (contexto evaluado en la model card) |
| Tipos de cuantizacion | 2, 3 y 4 bits por peso en un mismo checkpoint (any-precision); FP16 como base de referencia |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; carga via `load_dbyd`) |

## Arquitectura y entrenamiento

El modelo parte de Mistral-7B-v0.3, un transformer decoder-only de 7.000 millones de parametros. Sobre esa base se aplica el esquema DbyD: cuantizacion aditiva con 4 codebooks aditivos, codigos de 8 bits y agrupacion en grupos de 8 pesos, mas una rotacion Block-Hadamard con bloque de 256 y signos aleatorios para reducir valores atipicos. La calibracion se realiza sobre el conjunto de entrenamiento de WikiText-2 (1024 secuencias de 4096 tokens).

Tras la calibracion capa por capa, se aplica un ajuste fino Matryoshka KL sobre 2 y 4 bits, lo que da lugar al sufijo "FT" del checkpoint. La propiedad any-precision se consigue porque las representaciones de menor bitwidth son prefijos de las de mayor bitwidth, permitiendo conmutar entre 2, 3 y 4 bits sin recargar pesos. El checkpoint se evalua con contexto de 4096 tokens.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas heredados de Mistral-7B-v0.3 (idiomas exactos no disponibles).
- Razonamiento y respuesta a instrucciones basicas heredadas del modelo base.
- Generacion de codigo y matematicas segun las capacidades del modelo base (no se detallan evaluaciones especificas en la informacion disponible).
- Ejecucion a precision variable (2, 3 o 4 bits por peso) en tiempo de ejecucion con `set_bits()`.
- Carga en GPU mediante la utilidad `load_dbyd` del repositorio GitHub de Drop-by-Drop.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Despliegue con VRAM limitada: ejecutar el modelo a 2 bits por peso (medido 2,01 bits/peso) para reducir la huella de memoria en GPUs consumer o entornos con presupuesto ajustado, aceptando el aumento de perplejidad (6,52 en WikiText-2 frente a 4,95 en FP16).
- Servicio con calidad adaptativa: usar 4 bits por defecto (perplejidad 5,04 en WikiText-2) y bajar a 3 o 2 bits bajo carga alta para aumentar el throughput sin recargar el checkpoint.
- Evaluacion de metodos de cuantizacion: servir como referencia reproducible del metodo DbyD para comparar perplejidad y bits efectivos por peso frente a otros esquemas.
- Prototipado en investigacion: cargar el checkpoint con `load_dbyd` en notebooks o scripts para estudiar el comportamiento de la cuantizacion aditiva a distintos bitwidths.
- Generacion de texto en produccion ligera: tareas de resumen, redaccion o chat con contexto de hasta 4096 tokens en entornos donde no cabe una version FP16.
- Benchmarking de inferencia: medir latencia y memoria a 2, 3 y 4 bits sobre el mismo artefacto para dimensionar infraestructura.

## Benchmarks y rendimiento

Perplejidad del checkpoint (menor es mejor), contexto 4096, segun la model card:

| Bits | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 4,95 | 7,48 |
| 4 | 4,01 | 5,04 | 7,66 |
| 3 | 3,01 | 5,39 | 8,21 |
| 2 | 2,01 | 6,52 | 10,21 |

Los datos provienen de una unica ejecucion segun el autor. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,0 GB de pesos a 4 bits (tamano del repo 4,0 GB); a 3 y 2 bits la huella de pesos es menor, aunque no se proporcionan cifras exactas de memoria total con activaciones y cache KV.
- GPU recomendadas: no se especifican en la informacion disponible; el ejemplo de uso emplea `device="cuda"`.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8 GB o mas a 4 bits, aunque no se confirma en la documentacion.
- Opciones de despliegue: carga via `hf.dbyd_hf.load_dbyd` con la libreria transformers; el tag del Hub incluye `text-generation-inference` y `endpoints_compatible`, pero no se detallan instrucciones para vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-v0.3-DbyD-24W-2to4-FT | 3.762.819.072 | 4096 | 2, 3 y 4 bits (any-precision) | Apache 2.0 | Hugging Face (90 descargas) |
| mistralai/Mistral-7B-v0.3 | 7B | no disponible en esta informacion | FP16/BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Mistral-7B-v0.3 (p. ej. 4-bit) | 7B | no disponible | 4 bits fijos | Apache 2.0 | no disponible |

No se dispone de datos comparativos de rendimiento frente a alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- La perplejidad aumenta de forma notable a 2 bits (6,52 en WikiText-2 frente a 4,95 en FP16), por lo que 2 bits puede degradar tareas sensibles a la precision.
- Los resultados de perplejidad provienen de una unica ejecucion segun el autor; no hay evaluaciones exhaustivas publicadas en la informacion disponible.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos; hereda los del modelo base Mistral-7B-v0.3.
- No se especifican los idiomas soportados ni limitaciones de contexto mas alla de los 4096 tokens evaluados.
- La licencia Apache 2.0 permite uso comercial, pero los pesos han sido modificados por cuantizacion y el metodo requiere codigo adicional (`load_dbyd`) para cargarse.
- El modelo tiene pocas descargas (90) y ningun like en el Hub, lo que sugiere un uso limitado y poca validacion comunitaria.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Drop-by-Drop/Mistral-7B-v0.3-DbyD-24W-2to4-FT
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Repositorio GitHub del metodo: https://github.com/liza-babaoglu/Drop-by-Drop
- Articulo (arXiv): https://arxiv.org/abs/2606.12876
