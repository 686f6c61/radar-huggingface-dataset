# DannielYu/Qwen4-35B-A3B-N20B-GSQ-GGUF

## Resumen

Qwen4-35B-A3B-N20B-GSQ-GGUF es una cuantizacion GGUF de precision mixta del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, publicada por el usuario DannielYu. No se trata de una cuantizacion uniforme de 2 bits: los tensores de los expertos del Mixture-of-Experts se comprimen a aproximadamente 2,56 bits por peso (bpw) mediante IQ2_S, mientras que atencion, SSM, experto compartido y capa de salida se mantienen en Q8_0. El resultado es un archivo de unos 25,26 GB que representa los 55.518.065.792 parametros del modelo original con un promedio de 3,64 bpw.

El modelo base es una variante "OBLITERATED" derivada de la familia Qwen4, de arquitectura MoE con 35B parametros totales y 3B activos por token (de ahi el sufijo A3B), aunque la medicion real de safetensors arroja 55,5B parametros totales, lo que sugiere una discrepancia entre el nombre comercial y el recuento efectivo. La publicacion es relevante porque demuestra una estrategia de asignacion de bits por capa que permite ejecutar un modelo de gran tamano en hardware modesto (dos Tesla V100 de 16 GB) manteniendo la coherencia textual.

La ficha se basa exclusivamente en la model card del autor y en los metadatos de Hugging Face. No hay informacion publicada sobre datos de entrenamiento, benchmarks estandarizados ni composicion del dataset, por lo que muchos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts) con componentes SSM y atencion; 40 capas (blk.0–blk.39) |
| Parametros totales | 55.518.065.792 (segun safetensors); el nombre indica 35B-A3B |
| Parametros activos | 3B (segun denominacion A3B); no verificado en la informacion disponible |
| Longitud de contexto | no disponible (la validacion uso -c 4096, pero no se confirma como maximo) |
| Tipos de cuantizacion | Precision mixta: IQ2_S (expertos capas 1–38), IQ4_XS (expertos blk.0 y blk.39), IQ4_NL (per_layer_token_embd), Q8_0/F32/BF16/F16 (atencion, SSM, experto compartido, embed, output) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards: 00001-of-00002 y 00002-of-00002) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con 40 capas (blk.0 a blk.39), donde los tensores de expertos (gate, up, down) constituyen la mayor parte de los parametros: 32.212.254.720 en total. La model card menciona explicitamente componentes SSM (State Space Model) junto a atencion, lo que apunta a una arquitectura hibrida. Ademas, el modelo incluye un tensor singular llamado per_layer_token_embd.weight con 20.480.458.752 parametros (un tercio del total), que se mantiene en IQ4_NL a 4,50 bpw y se conserva byte a byte de la revision anterior del repositorio.

La cuantizacion se realizo con llama.cpp mediante una importance matrix calculada sobre el propio modelo (llama-imatrix con 32 chunks de calibracion c4, 372 MB de imatrix, ~115 s por pasada con 32 hilos). La asignacion de tipos por tensor sigue el esquema de TensorFold/Qwen4-35B-A3B-TFQ-2.50, con dos diferencias declaradas: las capas de borde (blk.0 y blk.39) usan IQ4_XS a 4,25 bpw en lugar de ~3,05, y los tensores no-MoE se mantienen en Q8_0/BF16 en lugar de BF16 completo, lo que anade ~2,8 GiB pero reduce el error en atencion y SSM.

El paso no estandar es la construccion del contenedor: el shard 1 se escribio como GGUF independiente sin el tensor PLE y luego se reescribio su cabecera con un script local para anadir tres pares clave/valor (split.no, split.count, split.tensors.count) y emparejarlo con el shard del PLE. Los archivos no se generaron con llama-gguf-split. El autor verifico que los 881 tensores del shard 1 son byte identicos antes y despues de la reescritura (0 discrepancias) y que llama.cpp carga el par correctamente (882 tensores). No hay informacion sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional: la model card incluye la etiqueta "conversational" y la validacion produjo 4029 caracteres de contenido coherente sobre Swift/Metal.
- Razonamiento y codigo: la prueba de humo genero contenido tecnico de programacion (Swift/Metal) sin marcadores de repeticion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidad especial: el modelo base es una variante "OBLITERATED", lo que sugiere un ajuste orientado a eliminar restricciones de rechazo, aunque la model card no lo detalla.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia en hardware de gama alta con VRAM limitada: el archivo de 13,7 GB del shard principal cabe en dos GPU de 16 GB (validado en 2x Tesla V100-SXM2-16GB con ~13,5 GiB de VRAM total), lo que permite desplegar un modelo de 55,5B parametros en equipos que no soportarian los pesos completos.
- Generacion de codigo en local: la validacion produjo contenido coherente de Swift/Metal durante 1023 tokens, adecuado para asistentes de programacion en entornos sin conexion.
- Prototipado de pipelines con llama.cpp: al ser un GGUF compatible con llama.cpp (v1.1.0-dev, build CUDA), se integra en flujos existentes de inferencia local sin necesidad de infraestructura adicional.
- Experimentacion con cuantizacion de precision mixta: sirve como referencia practica para estudiar el impacto de IQ2_S en expertos frente a Q8_0 en atencion, con datos medidos de bpw y VRAM.
- Despliegue en estaciones de trabajo con multiples GPU consumer: el reparto automatico de llama.cpp coloca el shard principal en las GPU y mantiene el tensor PLE en memoria host, lo que facilita configuraciones con 2x RTX 4090 o similares.
- Investigacion sobre modelos sin censura: la variante OBLITERATED puede usarse para estudiar comportamientos de rechazo y alineacion, aunque requiere revision etica y de licencia.
- Generacion de texto conversacional multi-turno: la etiqueta "conversational" y la coherencia observada en 1023 tokens permiten usarlo en chat local, aunque el contexto maximo no esta confirmado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas de validacion en llama.cpp:

| Metrica | Valor | Condiciones |
|---|---|---|
| Throughput de evaluacion | 76,31 t/s (13,10 ms/token) | Run de 200 tokens, 2x Tesla V100-SXM2-16GB, -ngl 99, temp 0.7, top-p 0.95, top-k 20, seed 1234 |
| Throughput de prompt eval | 41,75 t/s | Mismas condiciones |
| VRAM utilizada | CUDA0 6842 MiB + CUDA1 6646 MiB (~13,5 GiB) | Run de 200 tokens |
| Throughput con -ot per_layer_token_embd=CPU | 6,90 t/s | Run de 1023 tokens, 11x mas lento |
| Repeticiones en 1023 tokens | 0 marcadores "let me recall", 0 "Hmm" | Run de 1023 tokens |

## Requisitos de hardware

- VRAM estimada para inferencia: ~13,5 GiB en el run validado (shard principal de 13,7 GB repartido en dos GPU; tensor PLE de 11,5 GB en memoria host).
- GPU recomendadas: 2x Tesla V100-SXM2-16GB (validado); por tamano, 2x RTX 4090 (24 GB cada una) o 1x A100 40GB / H100 podrian alojar el shard principal, aunque no esta verificado en la informacion disponible.
- Cabe en consumer GPU: si, en configuracion multi-GPU con al menos ~14 GB de VRAM agregada para el shard principal, mas memoria host para el PLE.
- Opciones de despliegue: llama.cpp (v1.1.0-dev, build CUDA) es el unico validado; vLLM, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: 76,31 t/s de evaluacion y 41,75 t/s de prompt eval en 2x V100; no se debe usar -ot per_layer_token_embd=CPU (reduce a 6,90 t/s).
- Nota critica: ambos shards son obligatorios y deben conservar sus nombres; llama.cpp localiza el shard hermano por nombre de archivo.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | bpw / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-N20B-GSQ-GGUF (este) | 55.518.065.792 | no disponible | 3,64 bpw / 25,26 GB | Apache 2.0 | Hugging Face, 2212 descargas |
| TensorFold/Qwen4-35B-A3B-TFQ-2.50 | no disponible | no disponible | ~2,53–3,05 bpw (referencia citada) | no disponible | Hugging Face (referenciado en la model card) |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 55.518.065.792 (base) | no disponible | pesos completos (Q8_0 fuente) | Apache 2.0 (heredada) | Hugging Face (modelo base) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Contenedor ensamblado manualmente: el shard 1 no se genero con llama-gguf-split, sino reescribiendo la cabecera con un script local. El autor recomienda reconstruir desde el GGUF fuente con llama-quantize si el pipeline no acepta contenedores parcheados.
- Dependencia de ambos shards: si se renombra o se pierde uno de los dos archivos, llama.cpp no cargara el modelo.
- No usar -ot per_layer_token_embd=CPU: degrada el rendimiento 11x (de 76,31 a 6,90 t/s) en el hardware validado.
- Precision muy baja en expertos: IQ2_S a 2,5625 bpw en 38 capas puede introducir degradacion en tareas de razonamiento complejo; no hay benchmarks que cuantifiquen esta perdida.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la validacion se limita a coherencia y ausencia de repeticiones en un prompt de codigo.
- Idiomas soportados no declarados: no se puede garantizar calidad multilingue.
- Contexto maximo no confirmado: la validacion uso -c 4096, pero no se indica si es el limite del modelo.
- Licencia Apache 2.0 permite uso comercial, pero la variante OBLITERATED puede carecer de las salvaguardas del modelo original; el usuario asume la responsabilidad etica y legal del contenido generado.
- Sin datos de sesgos: no disponible.
- Modelo base distinto de OpenUncensored: los pesos no son intercambiables, segun advierte el autor.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/DannielYu/Qwen4-35B-A3B-N20B-GSQ-GGUF
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Referencia de asignacion de bits: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-2.50
- llama.cpp (repositorio): https://github.com/ggerganov/llama.cpp
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
