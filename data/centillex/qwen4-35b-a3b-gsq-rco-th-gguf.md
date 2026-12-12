# centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-TH-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B (arquitectura MoE, 35B parametros totales y aproximadamente 3B activos), publicada por el usuario centillex a partir del checkpoint intermedio ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF. Su proposito no es reentrenar el modelo, sino corregir un defecto concreto de fuga de escritura tailandesa (caracteres hanzi, cirilicos, japoneses o coreanos que aparecen dentro de texto en tailandes, y subpalabras inglesas pegadas) mediante un parche quirurgico sobre un unico tensor.

El ajuste se aplica con una herramienta propia llamada Wisp v3.5, que modifica exclusivamente `output.weight` mediante una regresion ridge en forma cerrada de rango 3 (lambda = 16000), sin fine-tuning ni LoRA. Los otros 910 tensores del modelo permanecen bit a bit identicos al upstream. Tras el parche, cada shard se recuantiza in-place al mismo tipo ggml original (Q5_K o Q6_K) para conservar exactamente el tamano de bytes y el rendimiento del modelo de partida.

El resultado son cuatro builds (IQ2_S, Q2_K_XL, IQ3_XXS e IQ3_S) que comparten una segunda shard con la tabla n-gram cuantizada en Q8_0. Es relevante para quienes despliegan Qwen4 en entornos tailandeses con llama.cpp y necesitan eliminar fugas de escritura sin pagar un coste apreciable en perplejidad (incrementos medidos de entre +0,25 % y +0,39 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la nomenclatura A3B del modelo base |
| Parametros totales | 20.480.458.752 (dato real de safetensors); el nombre comercial indica 35B-A3B, no disponible la discrepancia explicita |
| Parametros activos | Aproximadamente 3B (indicado por el sufijo A3B del nombre) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de llama-server de la model card) |
| Tipos de cuantizacion | IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S; shard compartida en Q8_0 |
| Idiomas soportados | Tailandes (th), ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards por build; la segunda es la tabla n-gram compartida) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos de la familia Qwen4, con 35B parametros totales y unos 3B activos por token. Esta ficha no cubre el entrenamiento original del modelo base, que no se detalla en la informacion disponible; el autor de esta publicacion no realiza entrenamiento adicional. La intervencion consiste en un parche en forma cerrada sobre el tensor `output.weight` de forma `[248320, 2048]`, aplicado con tres canales ortogonales: uno que suprime escrituras no tailandesas en prosa tailandesa estricta, otro que relaja la restriccion dentro de traducciones entre parentesis y suprime subpalabras inglesas pegadas, y un tercero que evita la fuga de cadena de pensamiento preservando nombres de empresa chinos exactos y peticiones explicitas de traduccion al chino.

Tras el parche, cada shard se recuantiza in-place al tipo ggml exacto del upstream (Q5_K para IQ2_S; Q6_K para Q2_K_XL, IQ3_XXS e IQ3_S), de modo que el tamano de bytes y la velocidad de inferencia coinciden con el modelo de partida. La model card reporta que 910 de 911 tensores son identicos bit a bit al upstream y que no hay degradacion de perplejidad significativa. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en tailandes, ingles y chino, con supresion de fugas de escritura no tailandesa en prosa tailandesa.
- Razonamiento en modo thinking con preservacion de entidades y supresion de fuga de cadena de pensamiento hacia la respuesta final.
- Traduccion y transliteracion bilinguee, incluyendo terminos ingleses entre parentesis dentro de texto tailandes.
- Preservacion de nombres propios y entidades chinas exactas (por ejemplo, nombres de empresa) incluso en contextos tailandeses.
- Generacion de codigo y documentacion tecnica, con perplejidad practicamente identica al upstream en estos dominios.
- Soporte de contexto largo de hasta 32.768 tokens en la configuracion recomendada.
- Inferencia local mediante llama.cpp con soporte de tabla n-gram compartida para decodificacion asistida.

## Casos de uso

- Atencion al cliente en tailandes: el modelo puede mantener conversaciones multi-turno de hasta 32.768 tokens sin que aparezcan caracteres hanzi o cirilicos espurios en las respuestas, un defecto frecuente en cuantizaciones agresivas de modelos multilingues.
- Generacion de contenido editorial en tailandes: redaccion de articulos y documentacion donde la pureza de escritura es critica, gracias al canal ch0 que suprime fugas de escritura no tailandesa.
- Traduccion tecnica th-en y th-zh: el canal ch1 relaja la restriccion dentro de parentesis para permitir terminos ingleses entre corchetes sin que se cuelen subpalabras pegadas.
- Procesamiento de documentos corporativos con entidades chinas: el canal ch2 preserva nombres de empresa exactos y peticiones explicitas de traduccion al chino, util en entornos con socios comerciales chinos.
- Despliegue en hardware de consumo: las builds IQ2_S (13,4 GB) e IQ3_XXS (15,5 GB) caben en GPUs de 16-24 GB, permitiendo servir el modelo en local sin infraestructura de datacenter.
- Razonamiento con cadena de pensamiento en produccion: el modo thinking con supresion de fuga (cot=0 % reportado en las pruebas) es adecuado para pipelines que separan el razonamiento interno de la respuesta al usuario.
- Generacion de codigo y documentacion tecnica: la perplejidad en ingles, codigo y documentacion tecnica se mantiene practicamente identica al upstream, por lo que sirve para asistentes de programacion en entornos tailandeses.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K) del modelo base. Los datos disponibles son de perplejidad y de pureza de escritura tailandesa:

| Metrica | Upstream GSQ-RCO | Wisp v3.5 Exact | Variacion |
|---|---:|---:|---:|
| Perplejidad IQ2_S (Q5_K, 10.240 tokens) | 3,8233 ± 0,1444 | 3,8328 ± 0,1449 | +0,25 % (0,06 sigma) |
| Perplejidad IQ3_XXS (Q6_K, 10.240 tokens) | 3,2224 ± 0,1145 | 3,2350 ± 0,1152 | +0,39 % (0,11 sigma) |
| Pureza de escritura IQ2_S (fuzz 120) | no disponible | 117/120 | glued=0,00 %, entity=100 % |
| Pureza de escritura Q2_K_XL (fuzz 120) | 39/120 (glued=50,59 %) | 119/120 | glued=0,00 %, entity=100 % |
| Pureza de escritura IQ3_XXS (fuzz 120) | 44/120 (glued=41,18 %) | 118/120 | glued=0,00 %, entity=100 % |
| Pureza de escritura IQ3_S (fuzz 120) | no disponible | 119/120 | glued=0,00 %, think_glued=0,00 % |
| Conjunto completo 500 (Q2_K_XL) | no disponible | 491/500 | clean=100 %, zh_req=100 % |
| Modo thinking 100 (Q2_K_XL) | no disponible | 95/100 | cot=0 % |
| Reproduccion quirurgica 18 (Q2_K_XL, IQ3_XXS, IQ3_S) | no disponible | 18/18 | glued=0,00 %, entity=100 % |

## Requisitos de hardware

- VRAM estimada para inferencia: IQ2_S ocupa 13,39 GB, Q2_K_XL 14,46 GB, IQ3_XXS 15,54 GB e IQ3_S 16,61 GB, mas la shard n-gram compartida de 21,76 GB. El total por build ronda entre 35 y 38 GB si se carga la tabla n-gram completa en memoria.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB) para las builds IQ2_S e IQ3_XXS con contexto reducido; las builds Q2_K_XL e IQ3_S requieren al menos 24 GB y margen adicional para la shard n-gram.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y GPUs de 24 GB, con la salvedad de que la tabla n-gram de 21,76 GB puede exceder la VRAM si no se gestiona con offloading a CPU.
- Opciones de despliegue: llama.cpp (llama-server) es el unico soportado explicitamente en la model card; Ollama y vLLM no se mencionan.
- Latencia y throughput: no disponibles. La model card indica que el parche no anade sobrecoste de velocidad y que los tiempos de pared medidos en las pruebas de perplejidad mejoraron ligeramente (12,39 s a 11,36 s en IQ2_S; 13,08 s a 12,00 s en IQ3_XXS).

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base Qwen4-35B-A3B en la informacion proporcionada, por lo que la comparativa se limita a las variantes de cuantizacion de esta misma publicacion y a su upstream:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ-RCO-TH (esta ficha) | 35B totales / 3B activos | 32.768 | IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S | Apache 2.0 | Hugging Face |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (upstream) | 35B totales / 3B activos | no disponible | mismas builds sin parche tailandes | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (modelo base original) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | no disponible |

La comparativa con alternativas de otros fabricantes (por ejemplo, modelos MoE de tamano similar) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El parche esta especializado en escritura tailandesa; no corrige fugas de escritura en otros idiomas ni mejora el rendimiento general del modelo.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; el modelo hereda el riesgo del base Qwen4-35B-A3B, no cuantificado en la informacion disponible.
- La supresion de fuga de cadena de pensamiento puede eliminar contenido legitimo del razonamiento si el prompt depende de exponerlo; conviene revisar el comportamiento en produccion.
- La shard n-gram compartida (21,76 GB) es obligatoria para los cuatro builds y debe enlazarse con el nombre de la segunda shard; omitirla impide la carga del modelo.
- El contexto recomendado es de 32.768 tokens; no se documenta si el modelo base soporta ventanas mayores ni como se comporta mas alla de ese limite.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el upstream pueden tener condiciones adicionales no detalladas en esta ficha.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.
- Las recomendaciones de muestreo (temperatura 0,6-0,7, top_p 0,95, presence_penalty 1,5) son necesarias para evitar bucles de repeticion en modo thinking.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF
- Modelo base upstream: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Herramienta Wisp: https://centillex-labs.github.io/wisp/
- Script de parche: `qwen4_thai_fix_v35.wisp` (incluido en el repositorio)
- Certificado de verificacion: `certificate.wisp` (incluido en el repositorio)
