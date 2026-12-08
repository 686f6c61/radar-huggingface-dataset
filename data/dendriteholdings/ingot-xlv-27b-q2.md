# dendriteholdings/Ingot-XLV-27B-Q2

## Resumen

Ingot-XLV-27B-Q2 es un modelo de lenguaje de 26.896 millones de parametros publicado por dendriteholdings como espejo publico de una submission ganadora en Ingot, una subnet de Bittensor en la que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que mas se aproxima a el. El modelo parte de Prism ML Ternary Bonsai 2 27B (una variante ternaria de Qwen3.8-27B) y conserva sus codigos ternarios, mientras que el resto de pesos han sido reajustados por el minero para acercarse mas al profesor Qwen3.8-27B en BF16.

La relevancia es doble. Por un lado, demuestra una via poco habitual de produccion de modelos: cuantizacion competitiva evaluada por divergencia KL contra el profesor, con un resultado de 0,08382 frente al 0,08735 del rey anterior en la misma evaluacion. Por otro lado, ofrece pesos ternarios reales en formato GGUF de 1,75 y 2,125 bits por peso, con tamanos de 5,95 GB y 7,21 GB respectivamente, que caben en GPUs de consumo y se ejecutan con un fork especifico de llama.cpp (DendriteLabs) que anade soporte para la rotacion Hadamard y la atencion lineal de esta familia.

El modelo es de tipo base/finetune sobre Ternary Bonsai 2 27B, con licencia no disponible en la informacion proporcionada y sin idiomas declarados. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; la unica metrica de calidad publicada es la KL frente al profesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion lineal y rotacion Hadamard, pesos ternarios (base: Prism ML Ternary Bonsai 2 27B) |
| Parametros totales | 26.895.998.464 (26,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria: PTQ1_0 (1,75 bits por peso) y PQ2_0 (2,125 bits por peso, mismo contenido ternario en contenedor de 2 bits) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Prism ML Ternary Bonsai 2 27B: un transformer de aproximadamente 27.000 millones de parametros con pesos ternarios y mecanismos de atencion lineal, e incorpora una rotacion Hadamard que el fork de llama.cpp de Dendrite fusiona con la actualizacion de estado de la atencion lineal en Metal. Los codigos ternarios son los de Bonsai 2; el minero reajusto el resto de pesos (escalas y componentes no ternarios) para minimizar la divergencia respecto al profesor Qwen3.8-27B en BF16. El proceso de seleccion es una evaluacion tipo torneo: la KL por token de respuesta frente al profesor, ponderada por dominio, determina que submission gana.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La unica innovacion tecnica documentada es el repack lossless de PTQ1_0: cada bloque de 128 pesos conserva sus codigos y su escala fp16, de modo que cada peso decodifica al mismo valor que en el fichero original del minero. El mismo repack aplicado al fichero PQ2_0 de Bonsai 2 reproduce byte a byte el PTQ1_0 publicado por Prism. Ademas, existe un drafter de decodificacion especulativa (DFlash 2) entrenado para esta familia, que acelera la decodificacion aproximadamente 1,8x en modo greedy y 1,3-1,4x con sampling, a cambio de unos 6 GB adicionales de VRAM.

## Capacidades

- Generacion de texto conversacional y de proposito general, heredada del profesor Qwen3.8-27B.
- Razonamiento y conocimiento general en la medida en que lo preserve la cuantizacion ternaria; no hay benchmarks publicados que lo cuantifiquen.
- Capacidad de vision opcional mediante el tower mmproj de Ternary Bonsai 2 27B (Q8_0 o BF16); la calidad de imagen no esta probada y el modelo fue entrenado para genesis, no para estos pesos.
- Soporte de decodificacion especulativa mediante el drafter DFlash 2 de la misma familia.
- Compatibilidad con `llama-server` y `--jinja`, lo que habilita plantillas de chat y tool calling en la medida en que el tokenizer y la plantilla del modelo base lo permitan (no documentado explicitamente).
- Multilingue: no disponible; no se declaran idiomas.
- No se documentan modos de razonamiento explicito ni etiquetas think en la informacion disponible.

## Casos de uso

- Despliegue en GPU de consumo: con 5,95 GB (PTQ1_0) o 7,21 GB (PQ2_0) el modelo cabe en tarjetas de 8-12 GB, lo que permite servir un modelo de 27B en hardware asequible para prototipos y demos.
- Experimentacion con cuantizacion ternaria: util para investigadores que quieran estudiar el impacto de la cuantizacion a 1,75-2,125 bits por peso sobre un modelo de 27B, comparando la KL frente al profesor y el comportamiento cualitativo.
- Chat local de un solo flujo: con el drafter DFlash 2 y el fork de Dendrite, la decodificacion greedy alcanza aproximadamente 1,8x de velocidad, adecuada para asistentes personales en Mac Studio o estaciones con RTX PRO 6000.
- Evaluacion de pipelines de Bittensor/Ingot: sirve como referencia reproducible de una submission ganadora, con hotkey, submission ID y commit de llama.cpp documentados, para validar el proceso de evaluacion por KL.
- Servicio de inferencia con llama-server: integrable en un backend compatible con la API de endpoints de llama.cpp, con `-ngl 99 -fa on --jinja` para habilitar plantillas de chat.
- Pruebas de vision cualitativas: añadiendo el mmproj de Ternary Bonsai 2 se puede explorar entrada de imagenes, aunque sin garantias de calidad al no haber sido evaluado en ese dominio.
- Base para fine-tuning o distillation: al estar en GGUF ternario, sirve como punto de partida para estudiar tecnicas de ajuste sobre pesos de baja precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica de calidad publicada es la divergencia KL frente al profesor:

| Metrica | Valor |
|---|---|
| KL(profesor ‖ modelo), este modelo en su evaluacion ganadora | 0,08382 |
| KL(profesor ‖ modelo), rey anterior en la misma evaluacion | 0,08735 |

Rendimiento medido (llama-bench, batch 1, `-ngl 99 -fa 1`):

| Hardware | Fichero | Decode tok/s | Prompt tok/s |
|---|---|---|---|
| RTX PRO 6000 Blackwell (96 GB) | PQ2_0 | 137 | 3.865 |
| RTX PRO 6000 Blackwell (96 GB) | PTQ1_0 | 145 | 3.865 |
| Mac Studio M3 Ultra (80-core GPU), fork PrismML stock | PQ2_0 | 44,5 | 432 |
| Mac Studio M3 Ultra, fork PrismML stock | PTQ1_0 | 43,1 | 368 |
| Mac Studio M3 Ultra, fork Dendrite con parche Metal | PQ2_0 | 56,4 | 432 |
| Mac Studio M3 Ultra, fork Dendrite con parche Metal | PTQ1_0 | 52,8 | 368 |

PrismML reporta 142 tok/s para Bonsai 2 PQ2_0 en una RTX 5090; el autor no ha medido otras tarjetas.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 6 GB para PTQ1_0 y 7,2 GB para PQ2_0, mas overhead de contexto y KV cache; con el drafter DFlash 2 hay que sumar unos 6 GB adicionales.
- GPU recomendadas: RTX PRO 6000 Blackwell (medida), RTX 5090 (referencia de PrismML para Bonsai 2), y en general cualquier GPU con 8-12 GB o mas para los ficheros base.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas para el fichero de 5,95 GB, y de 12 GB o mas para el de 7,21 GB; con drafter se recomienda 16 GB o mas.
- Opciones de despliegue: exclusivamente el fork de llama.cpp de DendriteLabs en el commit `40e2018` (o posterior compatible); llama.cpp stock no ejecuta estos ficheros. Con `llama-server` y `--jinja` para plantillas de chat.
- Latencia y throughput: 137-145 tok/s de decodificacion en RTX PRO 6000 Blackwell y 52,8-56,4 tok/s en Mac Studio M3 Ultra con el fork de Dendrite; el drafter DFlash 2 multiplica por aproximadamente 1,8x en greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / bits | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-XLV-27B-Q2 | 26,9 B | no disponible | GGUF ternario, 1,75-2,125 bpw | no disponible | Hugging Face (dendriteholdings) |
| Prism ML Ternary Bonsai 2 27B | 27 B | no disponible | GGUF ternario (PQ2_0, PTQ1_0) | no disponible | Hugging Face (prism-ml) |
| dendriteholdings/Ingot-genesis-27B-Q2 | no disponible | no disponible | GGUF ternario | no disponible | Hugging Face (dendriteholdings) |
| Qwen3.8-27B (profesor, BF16) | 27 B | no disponible | safetensors BF16 | no disponible | no disponible |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento de terceros para establecer una comparacion cuantitativa mas alla de la KL frente al profesor.

## Limitaciones y advertencias

- Solo se ejecuta con el fork de llama.cpp de DendriteLabs en el commit `40e2018`; llama.cpp stock no lo soporta, lo que limita su integracion en pipelines estandar (vLLM, TGI, Ollama).
- Licencia no disponible: no se puede confirmar el uso comercial; hay que contactar con el autor antes de desplegarlo en produccion.
- Idiomas no declarados: el comportamiento multilingue es incierto.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin verificacion empirica.
- Riesgo de alucinacion y sesgos: no evaluados; al ser un finetune de cuantizacion sobre Qwen3.8-27B, hereda los sesgos del profesor, pero no hay analisis publicado.
- La calidad solo esta medida por KL frente al profesor (0,08382); no hay benchmarks de tareas que confirmen rendimiento real en codigo, matematicas o razonamiento.
- La vision es opcional y no probada: el mmproj fue entrenado para genesis, no para estos pesos, y Ingot solo evalua el modelo de texto.
- El drafter DFlash 2 anade unos 6 GB de VRAM y solo acelera en el fork de Dendrite.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni reportes independientes.
- El modelo es un espejo de una submission de Bittensor; su procedencia y el proceso de seleccion dependen de la subnet Ingot y no de una revision editorial externa.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XLV-27B-Q2
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Modelo de referencia de layout: https://huggingface.co/dendriteholdings/Ingot-genesis-27B-Q2
- Drafter DFlash 2: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2
- Fork de llama.cpp: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluacion: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
- Vision tower Q8_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf
- Vision tower BF16: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-BF16.gguf
