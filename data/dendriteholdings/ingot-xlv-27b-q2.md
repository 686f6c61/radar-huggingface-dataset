# dendriteholdings/Ingot-XLV-27B-Q2

## Resumen

Ingot-XLV-27B-Q2 es un modelo de lenguaje de 26.900 millones de parametros publicado por dendriteholdings como espejo publico de una submission ganadora en Ingot, una subred de Bittensor en la que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que mas se aproxima a el. El modelo parte de Ternary Bonsai 2 27B de Prism ML y conserva sus codigos ternarios, mientras que el resto de pesos han sido reajustados por el minero para acercar la distribucion de salida a la de Qwen3.8-27B.

Se distribuye en formato GGUF con dos ficheros que contienen exactamente los mismos pesos ternarios: uno empaquetado a 1,75 bits por peso (5,95 GB) y otro en contenedor de 2 bits (7,21 GB) que decodifica mas rapido en GPU. No es un modelo entrenado desde cero ni un fine-tune convencional: es el resultado de un proceso de cuantizacion competitiva evaluado por divergencia KL frente al profesor, con un KL de 0,08382 en su evaluacion ganadora frente al 0,08735 del rey al que supero.

Su relevancia practica esta en que demuestra que un modelo de ~27.000 millones de parametros puede ejecutarse en menos de 8 GB de pesos, con decodificacion de 137-145 tokens por segundo en una GPU Blackwell de 96 GB y 44-56 tokens por segundo en un Mac Studio M3 Ultra, manteniendo una fidelidad medible al modelo de referencia. Requiere, eso si, un fork especifico de llama.cpp mantenido por DendriteLabs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion lineal y rotacion Hadamard (heredada de Ternary Bonsai 2); pesos ternarios |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria: PTQ1_0 a 1,75 bits por peso y PQ2_0 a 2,125 bits por peso (mismos pesos en ambos) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda de Ternary Bonsai 2 27B una arquitectura transformer que combina atencion lineal con una rotacion Hadamard aplicada sobre las activaciones, un esquema que el fork de llama.cpp de DendriteLabs fusiona en Metal para mejorar el rendimiento en Apple Silicon. Los pesos son ternarios: cada bloque de 128 pesos conserva sus codigos y una escala fp16, de modo que cada peso decodifica a un valor discreto. El fichero PTQ1_0 es un reempaquetado sin perdida del fichero original del minero en el formato de Prism, y el reempaquetado equivalente del fichero PQ2_0 de Bonsai 2 reproduce byte a byte el PTQ1_0 publicado por Prism, lo que sirve como verificacion de que la conversion no altera los pesos.

No hay informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El proceso que produce este modelo no es un entrenamiento supervisado clasico: el minero reajusta los pesos no ternarios para minimizar la divergencia KL entre las distribuciones de siguiente token del modelo y las del profesor BF16, evaluada por dominio y ponderada por la proporcion de muestras de cada uno. La metrica reportada es KL(profesor ‖ modelo) por token de respuesta, con 0,08382 para este modelo en su evaluacion ganadora.

## Capacidades

- Generacion de texto conversacional en modo texto, con pipeline declarado de text-generation.
- Razonamiento y respuesta multi-turno, segun el tag "conversational" del repositorio.
- Soporte de plantillas de chat via `--jinja` en llama-server.
- Entrada de imagenes opcional: requiere anadir el proyector multimodal de Ternary Bonsai 2 (mmproj en Q8_0 o BF16) y cargarlo con `--mmproj`; la calidad visual no esta validada para estos pesos.
- Decodificacion especulativa mediante el drafter DFlash 2 de DendriteLabs, con aceleracion de aproximadamente 1,8x en modo greedy y 1,3-1,4x con muestreo.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Despliegue en hardware de gama alta con VRAM limitada: con 5,95-7,21 GB de pesos, el modelo cabe holgadamente en una RTX 5090 o en una RTX PRO 6000, dejando el resto de memoria para cache KV y contexto largo; util para servir un modelo de ~27B en una sola GPU.
- Inferencia local en Apple Silicon: en un Mac Studio M3 Ultra con el fork de Dendrite se obtienen 52,8-56,4 tokens/s de decodificacion, suficiente para asistentes interactivos y generacion de documentos en estacion de trabajo sin GPU dedicada.
- Chat conversacional de baja latencia: con `llama-server --jinja` y el drafter DFlash 2 se alcanza aproximadamente 1,8x de velocidad en modo greedy, adecuado para interfaces de chat en tiempo real con un solo usuario.
- Procesamiento por lotes de texto a gran escala: el bajo coste por token en disco y memoria permite ejecutar pipelines de clasificacion, resumen o extraccion sobre corpus grandes en hardware modesto.
- Experimentacion e investigacion en cuantizacion extrema: el modelo es un caso de estudio reproducible de cuantizacion ternaria competitiva, con metrica KL frente al profesor y verificacion byte a byte del reempaquetado, util para quienes investigan compresion de modelos.
- Base para fine-tuning o destilacion posteriores: al ser un GGUF ternario con fidelidad medida a Qwen3.8-27B, sirve como punto de partida para estudiar el impacto de la cuantizacion en tareas concretas antes de invertir en pesos completos.
- Evaluacion comparativa de infraestructura: los numeros de `llama-bench` publicados (tg128 y pp512 en GPU y Metal) permiten usarlo como referencia para medir el rendimiento de nuevos forks o parches de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica de fidelidad reportada es la divergencia KL frente al profesor:

| Metrica | Este modelo | Rey al que supero |
|---|---|---|
| KL(profesor ‖ modelo) por token de respuesta, ponderada por dominio | 0,08382 | 0,08735 |

Rendimiento de inferencia publicado (batch 1, `llama-bench`, tg128 y pp512, `-ngl 99 -fa 1`):

| Hardware | Fichero | Decodificacion (tok/s) | Prompt (tok/s) |
|---|---|---|---|
| RTX PRO 6000 Blackwell 96 GB | PQ2_0 (2 bits) | 137 | 3.865 |
| RTX PRO 6000 Blackwell 96 GB | PTQ1_0 (1,75 bits) | 145 | 3.865 |
| Mac Studio M3 Ultra, fork Prism stock | PQ2_0 | 44,5 | 432 |
| Mac Studio M3 Ultra, fork Prism stock | PTQ1_0 | 43,1 | 368 |
| Mac Studio M3 Ultra, fork Dendrite con parche Metal | PQ2_0 | 56,4 | 432 |
| Mac Studio M3 Ultra, fork Dendrite con parche Metal | PTQ1_0 | 52,8 | 368 |

Dato adicional de PrismML: 142 tok/s para Bonsai 2 PQ2_0 en una RTX 5090, no medido por el autor de este modelo.

## Requisitos de hardware

- VRAM para pesos: 5,95 GB con el fichero PTQ1_0 y 7,21 GB con el PQ2_0; hay que sumar cache KV, buffers de contexto y el proyector multimodal si se usa vision.
- VRAM adicional con decodificacion especulativa: aproximadamente 6 GB mas para el drafter DFlash 2 en Q8_0.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) con 137-145 tok/s; RTX 5090 con aproximadamente 142 tok/s segun PrismML para el modelo base; cualquier GPU con al menos 8-12 GB libres deberia poder cargar los pesos, aunque no se han publicado medidas en tarjetas de gama media.
- Consumer GPU: si, cabe en tarjetas de consumo con 8 GB o mas de VRAM para los pesos, aunque el rendimiento real en modelos como RTX 4060 o 4070 no esta documentado.
- Apple Silicon: Mac Studio M3 Ultra (80 nucleos de GPU, 512 GB) con 44,5-56,4 tok/s de decodificacion y 368-432 tok/s de prompt, segun fork y fichero.
- Opciones de despliegue: llama.cpp exclusivamente, y no la version estandar. Requiere el fork de DendriteLabs en el commit `40e2018879d328e41cb0695ecaa862755172612c`, compilado con `-DGGML_CUDA=ON` para GPU o con el parche Metal para Apple Silicon. Se sirve con `llama-server -m <fichero> -ngl 99 -fa on --jinja`.
- vLLM, TGI, Ollama y otros runners: no disponibles para este formato segun la informacion proporcionada.
- Latencia y throughput: ver tabla de benchmarks; el modo greedy con drafter alcanza aproximadamente 1,8x la velocidad base en chat de un solo flujo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Ingot-XLV-27B-Q2 | 26,9 B | no disponible | GGUF ternario, 5,95-7,21 GB | no disponible | Requiere fork de DendriteLabs; KL 0,08382 frente a Qwen3.8-27B |
| Ternary Bonsai 2 27B (Prism ML) | 27 B | no disponible | GGUF ternario PQ2_0 / PTQ1_0 | no disponible | Modelo base; 142 tok/s en RTX 5090 segun PrismML; soporte multimodal con mmproj |
| Ingot-genesis-27B-Q2 (dendriteholdings) | 27 B | no disponible | GGUF ternario | no disponible | Mismo layout, tokenizer y rotacion Hadamard; predecesor de este modelo en la misma familia |

No se dispone de datos de benchmarks de calidad que permitan comparar estos modelos en tareas estandar; la comparacion disponible se limita a la metrica KL frente al profesor y al rendimiento de inferencia.

## Limitaciones y advertencias

- Licencia no declarada: no hay informacion sobre permisos de uso comercial, lo que impide asumir que sea apto para produccion sin consultar al autor y al modelo base.
- Dependencia de un fork no estandar: la version estandar de llama.cpp no ejecuta el fichero; hay que usar el fork de DendriteLabs en un commit concreto, lo que anade riesgo de mantenimiento y de compatibilidad futura.
- Calidad multimodal no validada: el proyector de vision pertenece a Ternary Bonsai 2 y fue creado para genesis, no para estos pesos; Ingot solo evalua el modelo de texto.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de tasas de alucinacion; la cuantizacion ternaria agresiva puede degradar tareas que requieran precision fina.
- Idiomas no declarados: se desconoce la cobertura multilingue real y el rendimiento fuera del ingles.
- Contexto no declarado: no se conoce la longitud maxima de contexto soportada, lo que limita el diseno de aplicaciones con documentos largos.
- Ausencia de benchmarks de calidad: no hay datos de MMLU, HumanEval, GSM8K ni similares, por lo que la idoneidad para tareas concretas debe validarse empiricamente.
- Proceso de origen poco convencional: los pesos provienen de una competicion de cuantizacion en Bittensor, no de un entrenamiento documentado; la reproducibilidad del ajuste del minero no esta descrita.
- Sesgos: no se ha publicado ninguna evaluacion de sesgos ni de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XLV-27B-Q2
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Predecesor de la familia: https://huggingface.co/dendriteholdings/Ingot-genesis-27B-Q2
- Drafter de decodificacion especulativa: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2
- Fork de llama.cpp de DendriteLabs: https://github.com/DendriteLabs/llama.cpp
- Commit de referencia: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
- Proyector multimodal Q8_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf
- Proyector multimodal BF16: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-BF16.gguf
