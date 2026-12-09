# dendriteholdings/Ingot-XLVI-27B-Q2

## Resumen

Ingot-XLVI-27B-Q2 es un modelo de lenguaje de 26.900 millones de parametros publicado por dendriteholdings como espejo publico del modelo ganador de Ingot, la subred 97 de Bittensor dedicada a la cuantizacion competitiva de modelos ternarios. El modelo parte de Prism ML Ternary Bonsai 2 27B y aplica un reajuste de los pesos no ternarios para acercar las distribuciones de salida a las de Qwen3.8-27B, que actua como profesor de referencia en la competicion.

La particularidad del modelo es su representacion: los pesos ternarios originales se mantienen intactos y el resto se ha reentrenado, de modo que el artefacto resultante ocupa entre 5,95 GB (1,75 bits por peso) y 7,21 GB (2,125 bits por peso en contenedor de 2 bits). Esto permite ejecutar un modelo de casi 27.000 millones de parametros en una unica GPU consumer de gama alta o en un Mac Studio, algo impensable con pesos en BF16.

Es relevante ahora porque demuestra que la cuantizacion extrema (por debajo de 2 bits por peso) puede acercarse a la distribucion del profesor original: el modelo reporta una divergencia KL de 0,08144 frente al profesor BF16, ligeramente mejor que la del rey anterior (0,08321). No obstante, su licencia no esta declarada y requiere un fork especifico de llama.cpp, lo que limita su adopcion directa en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion lineal y rotacion Hadamard (heredada de Ternary Bonsai 2) |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria con escalas fp16; PTQ1_0 a 1,75 bits por peso y PQ2_0 a 2,125 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Ternary Bonsai 2 27B de Prism ML: un transformer con atencion lineal y una rotacion Hadamard aplicada en el pipeline de cuantizacion, que reduce el error de redondeo al proyectar los pesos sobre codigos ternarios. Los pesos ternarios (los codigos) se conservan byte a byte del modelo base; lo que el minero reajusta es el resto de pesos (escalas y componentes no ternarios) mediante un proceso de destilacion contra Qwen3.8-27B, que actua como profesor en la evaluacion de Ingot.

El entrenamiento no se describe en detalle en la informacion disponible: no se especifica el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable es el repack sin perdida de los pesos ternarios en formato PTQ1_0 (1,75 bits por peso), que reproduce byte a byte el fichero PTQ1_0 publicado por Prism ML a partir del PQ2_0 original. Ademas, el autor publica un drafter de decodificacion especulativa (DFlash 2) que acelera la generacion entre 1,3x y 1,8x.

## Capacidades

- Generacion de texto conversacional en ingles (el modelo base es de proposito general, aunque no se detallan idiomas).
- Razonamiento de un solo turno y multi-turno, segun el pipeline de text-generation declarado.
- Soporte de vision opcional mediante el tower mmproj de Ternary Bonsai 2 (no probado con estos pesos).
- Compatibilidad con el servidor llama.cpp y su API compatible con OpenAI (`--jinja`).
- Decodificacion especulativa mediante el drafter DFlash 2 del mismo autor.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso.
- No se documenta modo thinking ni etiquetas think en la informacion disponible.

## Casos de uso

- Despliegue en una unica GPU consumer: con 7,21 GB en PQ2_0 y 5,95 GB en PTQ1_0, el modelo cabe en tarjetas de 12-16 GB y permite servir un modelo de 27B en hardware de gama alta sin multi-GPU.
- Inferencia en Mac Studio: el autor reporta 56,4 tok/s de decodificacion en un M3 Ultra con el fork de Dendrite, lo que hace viable un asistente local en estaciones de trabajo Apple Silicon.
- Experimentacion con cuantizacion ternaria: util para investigadores que quieran medir el impacto de la cuantizacion sub-2-bit en tareas de generacion, comparando con el profesor BF16.
- Chat conversacional de baja latencia: con 137-145 tok/s en una RTX PRO 6000 Blackwell, el modelo sirve para prototipos de atencion al cliente o asistentes internos donde el coste por token importa.
- Generacion aumentada por recuperacion (RAG) en local: el tamano reducido permite ejecutar el modelo junto a un indice vectorial en la misma maquina sin desbordar VRAM.
- Reproduccion de la competicion Ingot: sirve como referencia para mineros que quieran comparar su propio ajuste contra el modelo coronado en la ronda XLVI.
- Evaluacion de decodificacion especulativa: con el drafter DFlash 2 se puede medir la ganancia de throughput en pipelines de generacion greedy o con sampling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta la divergencia KL frente al profesor BF16 y metricas de velocidad.

| Metrica | Este modelo | Rey anterior | Notas |
|---|---|---|---|
| KL(profesor ‖ modelo) | 0,08144 | 0,08321 | Menor es mejor; evaluacion de Ingot |

| Hardware | Fichero | Decodificacion (tok/s) | Prompt (tok/s) |
|---|---|---|---|
| RTX PRO 6000 Blackwell 96 GB | PQ2_0 | 137 | 3.865 |
| RTX PRO 6000 Blackwell 96 GB | PTQ1_0 | 145 | 3.865 |
| Mac Studio M3 Ultra, fork Dendrite | PQ2_0 | 56,4 | 432 |
| Mac Studio M3 Ultra, fork Dendrite | PTQ1_0 | 52,8 | 368 |
| Mac Studio M3 Ultra, fork stock | PQ2_0 | 44,5 | 432 |
| Mac Studio M3 Ultra, fork stock | PTQ1_0 | 43,1 | 368 |

Prism ML reporta 142 tok/s para Bonsai 2 PQ2_0 en una RTX 5090, aunque el autor no ha medido otras tarjetas.

## Requisitos de hardware

- VRAM estimada: unos 7,2 GB para PQ2_0 y 5,95 GB para PTQ1_0, mas overhead de contexto y cache KV. Con el drafter DFlash 2 hay que sumar aproximadamente 6 GB adicionales.
- GPU recomendadas: RTX PRO 6000 Blackwell (medida por el autor), RTX 5090 (dato de Prism ML para el modelo base), RTX 4090 y tarjetas con 16 GB o mas para PQ2_0 con contexto moderado.
- Cabe en GPU consumer de gama alta (RTX 4080/4090/5090) y en Apple Silicon con 32 GB o mas de memoria unificada.
- Despliegue: requiere el fork de Dendrite de llama.cpp en el commit `40e2018`; llama.cpp estandar no ejecuta el modelo. No se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y throughput: 137-145 tok/s de decodificacion y 3.865 tok/s de prompt en RTX PRO 6000 Blackwell; 52,8-56,4 tok/s de decodificacion en M3 Ultra con el fork de Dendrite.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-XLVI-27B-Q2 | 26,9B | no disponible | Ternaria 1,75-2,125 bpw | no disponible | GGUF en HF |
| prism-ml/Ternary-Bonsai-2-27B-gguf | 27B | no disponible | Ternaria (PQ2_0 y PTQ1_0) | no disponible | GGUF en HF |
| dendriteholdings/Ingot-genesis-27B-Q2 | 27B | no disponible | Ternaria Q2 | no disponible | GGUF en HF |

La comparativa con modelos densos convencionales de 27B en BF16 no es directa: estos ultimos requieren 54 GB solo para pesos, mientras que Ingot-XLVI ocupa menos de 8 GB. La contrapartida es la perdida de fidelidad frente al profesor, cuantificada en la KL reportada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido sin consultar al autor.
- Requiere un fork especifico de llama.cpp; no funciona con llama.cpp estandar ni con la mayoria de runners populares.
- La evaluacion de Ingot solo puntua el modelo de texto; la calidad con vision no esta probada con estos pesos.
- El modelo es un ajuste de destilacion contra Qwen3.8-27B, no un entrenamiento desde cero: puede heredar sesgos y limitaciones del profesor y del modelo base.
- Riesgo de alucinacion inherente a la cuantizacion ternaria: la divergencia KL de 0,08144 implica una distribucion de salida distinta a la del profesor BF16.
- Idiomas soportados no documentados; no se recomienda asumir buen rendimiento en castellano sin evaluacion previa.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin verificacion empirica.
- El drafter DFlash 2 anade unos 6 GB de VRAM y solo acelera en el fork de Dendrite.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XLVI-27B-Q2
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Modelo genesis del mismo autor: https://huggingface.co/dendriteholdings/Ingot-genesis-27B-Q2
- Drafter DFlash 2: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2
- Fork de llama.cpp: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluacion: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
- Proyecto Ingot: https://theingot.ai/
