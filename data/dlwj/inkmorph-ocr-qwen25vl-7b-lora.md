# dlwj/inkmorph-ocr-qwen25vl-7b-lora

## Resumen

InkMorph v3 es un adaptador LoRA de rango 16 sobre el modelo vision-lenguaje Qwen2.5-VL-7B-Instruct, desarrollado por el usuario dlwj y publicado en Hugging Face. Su proposito es el reconocimiento optico de caracteres (OCR) de escritura manual libre en ingles y chino, ademas de la generacion de JSON estructurado a partir de bocetos o prompts visuales. Forma parte de la primera etapa del pipeline InkMorph v3 y se apoya en un modelo base con licencia Apache-2.0, lo que permite un stack completo con esa misma licencia.

El adaptador pesa 53,70 MiB e introduce ajustes en las proyecciones de atencion tanto del modulo de lenguaje (q_proj, k_proj, v_proj, o_proj) como del modulo de vision (qkv, proj). Se entreno sobre 6.400 muestras reales de escritura humana, combinando 3.200 palabras en ingles del dataset GNHK y 3.200 caracteres y palabras en chino de CASIA-OLHWDB.

Es relevante porque ofrece una mejora medible frente al modelo base congelado en una evaluacion estrictamente disjunta por escritor: +13,5 puntos en exactitud global y +21 puntos en chino cursivo, manteniendo un 100% de JSON valido. El autor senala ademas que existe un sucesor, InkMorph v4 sobre Qwen2.5-VL-3B, con menor huella de VRAM y mayor exactitud en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer vision-lenguaje Qwen2.5-VL-7B-Instruct |
| Parametros totales | No disponible (el adaptador LoRA pesa 53,70 MiB; el modelo base tiene 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json (PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 (lora_alpha=32, lora_dropout=0.05, bias="none") aplicado sobre Qwen2.5-VL-7B-Instruct. Los modulos objetivo son las proyecciones de atencion del bloque de lenguaje (q_proj, k_proj, v_proj, o_proj) y las proyecciones del bloque de vision (qkv, proj), de modo que el ajuste afecta tanto a la compresion visual como a la generacion textual. El adaptador se puede fusionar con el modelo base mediante merge_and_unload() para obtener un unico modelo de inferencia.

El entrenamiento (experimento EXP-078) utilizo 6.400 muestras reales de escritura humana: 3.200 palabras manuscritas en ingles de GNHK y 3.200 caracteres y palabras manuscritas en chino de CASIA-OLHWDB. La evaluacion se realizo de forma estrictamente disjunta por escritor, con 100 palabras inglesas no vistas y 100 caracteres y palabras chinas no vistas. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- OCR de escritura manual libre en ingles y chino, incluyendo caligrafia cursiva.
- Generacion de JSON estructurado a partir de la interpretacion de bocetos o prompts visuales.
- Procesamiento de imagenes y texto (pipeline image-text-to-text).
- Salida consistente en JSON valido (100% en la evaluacion reportada).
- Capacidades bilingues limitadas a ingles y chino.
- Ajuste conjunto de vision y lenguaje, lo que mejora la lectura de trazos manuscritos irregulares.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Digitalizacion de formularios manuscritos: el adaptador transcribe palabras y caracteres escritos a mano en ingles y chino, lo que permite convertir documentos fisicos escaneados en texto estructurado para su volcado en bases de datos.
- Procesamiento de notas y apuntes de campo: al estar ajustado sobre escritura libre real (GNHK y CASIA-OLHWDB), es adecuado para transcribir cuadernos y notas con caligrafia variable.
- Extraccion de datos en JSON para pipelines downstream: la salida en JSON valido (100%) facilita la integracion directa en sistemas de gestion documental o ETL sin postprocesado costoso.
- Reconocimiento de caracteres chinos cursivos: la mejora de +21 puntos en chino cursivo frente al modelo base lo hace util en entornos donde la caligrafia china es habitual, como digitalizacion de archivos historicos o administrativos.
- Prototipado en espacios ZeroGPU: el adaptador se usa en el Space publico dlwj/inkmorph-v3, lo que demuestra su viabilidad en entornos de demostracion con recursos limitados.
- Investigacion en OCR bilingue: sirve como punto de partida para experimentos de ajuste fino con LoRA sobre modelos vision-lenguaje, dado su bajo peso (53,70 MiB) y su licencia permisiva.

## Benchmarks y rendimiento

Evaluacion sellada de 200 muestras disjuntas por escritor (100 palabras inglesas de GNHK + 100 caracteres y palabras chinas de CASIA-OLHWDB, EXP-078):

| Modelo | VRAM pesos (BF16) | Exact global (200) | Exact EN (100) | Exact ZH (100) | JSON valido | Fugas ZH→EN |
|---|---:|---:|---:|---:|---:|---:|
| dlwj/inkmorph-ocr-qwen25vl-7b-lora (v3) | 16,60 GB | 78,0% (+13,5 pts vs 7B congelado) | 72,0% | 84,0% (+21 pts en ZH cursivo) | 100,0% | 1 |
| dlwj/inkmorph-ocr-qwen25vl-3b-lora (v4) | 8,01 GB | 81,0% | 78,0% | 84,0% | 100,0% | 0 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,60 GB solo para los pesos, segun la tabla de benchmarks del autor; habria que anadir el coste de activaciones y cache KV.
- GPU recomendadas: A100, H100 o GPU con al menos 24 GB de VRAM para BF16 con margen; una RTX 4090 (24 GB) podria ser suficiente en BF16 con cuidado en la gestion de memoria.
- En GPU de consumo: cabe en RTX 4090 y posiblemente en RTX 3090 (24 GB) en BF16; para GPUs con menos VRAM seria necesaria cuantizacion del modelo base.
- Opciones de despliegue: transformers + peft (merge_and_unload), con posibilidad de exportar a vLLM, TGI o llama.cpp tras fusionar el adaptador con el modelo base; el Space oficial usa ZeroGPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | VRAM BF16 | Exact global | Exact EN | Exact ZH | Licencia |
|---|---|---:|---:|---:|---:|---|
| InkMorph v3 7B LoRA | 7B (base) | 16,60 GB | 78,0% | 72,0% | 84,0% | Apache-2.0 |
| InkMorph v4 3B LoRA | 3B (base) | 8,01 GB | 81,0% | 78,0% | 84,0% | Apache-2.0 (segun model card del sucesor) |
| Qwen2.5-VL-7B-Instruct congelado | 7B | 16,60 GB | 64,5% (inferido de +13,5 pts) | No disponible | 63,0% (inferido de +21 pts) | Apache-2.0 |

La comparativa se limita a los modelos reportados en la model card; no se dispone de datos de otros sistemas OCR comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor recomienda el sucesor v4 (3B) por menor VRAM (2,1 veces menos) y mayor exactitud en ingles (81,0% frente a 78,0%), por lo que v3 queda como opcion secundaria.
- La exactitud en ingles es del 72,0%, inferior a la del chino (84,0%); el rendimiento en caligrafia inglesa muy variable puede degradarse.
- Se reporta 1 fuga ZH→EN en la evaluacion, lo que indica que el modelo puede confundir ocasionalmente caracteres entre idiomas.
- El ambito linguistico se limita a ingles y chino; no se documenta soporte para otras lenguas.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion en la generacion de JSON ni sobre el comportamiento fuera del dominio de escritura manual.
- La licencia Apache-2.0 del adaptador y del modelo base permite uso comercial, pero conviene verificar las condiciones de los datasets de entrenamiento (GNHK y CASIA-OLHWDB) para usos derivados.
- La longitud de contexto no esta documentada en la informacion disponible, lo que limita la planificacion de cargas con imagenes de gran resolucion o multiples paginas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dlwj/inkmorph-ocr-qwen25vl-7b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Sucesor v4 (3B): https://huggingface.co/dlwj/inkmorph-ocr-qwen25vl-3b-lora
- Space de demostracion: https://huggingface.co/spaces/dlwj/inkmorph-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/dlwj/inkmorph-freehand-dataset-v3
