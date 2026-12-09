# dendriteholdings/Ingot-X-27B-MLX-2bit

## Resumen

Ingot-X-27B-MLX-2bit es un modelo de lenguaje de 27.359.638.768 parametros (27,36 mil millones) publicado por dendriteholdings, resultado de un fine-tune ternario sobre Prism ML Ternary Bonsai 2 27B. El modelo nace de Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo profesor fijo (Qwen3.8-27B) y el validador premia la copia que mas se aproxima a el. Este repositorio es el espejo publico del empaquetado MLX del modelo ganador, es decir, los mismos pesos ternarios reescritos para Apple Silicon con el layout `prism_hadamard_qwen35`.

Tecnicamente, el modelo mantiene los codigos ternarios del profesor y reajusta las escalas por bloque y los pesos de normalizacion para acercarse mas a Qwen3.8-27B. Cada bloque de 128 pesos conserva su codigo ternario y su escala fp16, empaquetados como valores afines 2-bit de MLX (escala d, sesgo -d), de modo que cada peso decodifica al mismo numero que usa el kernel gguf. El resultado ocupa 8,60 GB en safetensors, con 2,25 bits por peso efectivos.

Su relevancia es doble: por un lado demuestra que la cuantizacion ternaria extrema (2-bit) puede mantener una fidelidad razonable frente al profesor (KL de 0,09425 frente a 0,09586 del modelo que gano en la evaluacion previa); por otro, es un ejemplo de modelo distribuido via Bittensor con empaquetado especifico para Apple Silicon y soporte de decodificacion especulativa mediante un drafter DFlash 2 separado. La licencia no esta disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B, layout `prism_hadamard_qwen35`), pesos ternarios 2-bit |
| Parametros totales | 27.359.638.768 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit ternario (2,25 bits por peso: codigos 2-bit, escala fp16 y sesgo por cada 128 pesos); existe variante GGUF Q2 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX); existe gemelo en GGUF |
| Tamano del repositorio | 8,60 GB |
| Modelo base | prism-ml/Ternary-Bonsai-2-27B-mlx-2bit |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27,36 mil millones de parametros cuyos pesos han sido cuantizados a ternario (2-bit) y posteriormente refinados por un minero del subnet Ingot. La innovacion central es el esquema de cuantizacion: cada bloque de 128 pesos conserva sus codigos ternarios y una escala fp16 mas un sesgo (-d), empaquetados como valores afines 2-bit de MLX. El fine-tune del minero reajusta las escalas por bloque y los pesos de normalizacion para acercar la distribucion de salida a la del profesor Qwen3.8-27B, sin alterar los codigos ternarios originales de Ternary Bonsai 2.

El entrenamiento no es un preentrenamiento clasico sino un proceso de destilacion/refinamiento guiado por evaluacion: el validador de Ingot mide la divergencia KL entre las distribuciones del siguiente token del modelo y del profesor BF16, ademas de la distancia de estados ocultos normalizada promediada sobre cada octava capa. Los pesos de vision, config, tokenizer y los vectores de signo Hadamard provienen de Prism ML y no se modifican en la competicion. No se dispone de informacion sobre el volumen de datos de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, `conversational`).
- Razonamiento y respuesta a instrucciones heredados del profesor Qwen3.8-27B, con fidelidad medida por KL frente a el.
- Capacidades multimodales potenciales: el repositorio incluye una torre de vision heredada de Prism ML, aunque la model card no detalla su alcance funcional.
- Generacion de codigo: la model card reporta mediciones especificas sobre prompts de codigo (hasta unos 90 tok/s con el drafter especulativo).
- Decodificacion especulativa mediante un drafter DFlash 2 externo (`dendriteholdings/Ingot-27B-DFlash2-MLX`), que propone varios tokens y el modelo los verifica.
- Servido como API compatible con OpenAI a traves de MTPLX.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo esta empaquetado especificamente para MLX y cabe en 8,60 GB, por lo que se puede ejecutar en equipos con memoria unificada de gama alta (por ejemplo, Mac Studio M3 Ultra) sin GPU dedicada, sirviendo como API compatible con OpenAI mediante MTPLX.
- Generacion de codigo asistida en local: con el drafter DFlash 2 se alcanzan unos 90 tok/s en respuestas de codigo, lo que permite integrar el modelo en asistentes de programacion que corren en el propio portatil o estacion de trabajo.
- Experimentacion con cuantizacion ternaria: util para investigadores que quieran estudiar el impacto de la cuantizacion 2-bit en la fidelidad frente al profesor, comparando KL y distancia de estados ocultos con otras variantes del subnet.
- Evaluacion de pipelines de destilacion distribuida: sirve como referencia para entender como funciona el subnet Ingot y como se seleccionan los modelos ganadores por proximidad al profesor.
- Prototipado de chatbots conversacionales de bajo coste: el pipeline `conversational` y el servido via MTPLX permiten montar un endpoint de chat sin infraestructura GPU dedicada.
- Benchmarking de decodificacion especulativa: el modelo y su drafter DFlash 2 permiten medir el impacto de la decodificacion especulativa (de 59 a unos 73 tok/s en decodificacion greedy de un solo flujo) en un modelo ternario de 27B.
- Comparativa de motores de inferencia: el mismo conjunto de pesos existe en MLX y en GGUF, lo que permite comparar rendimiento entre MTPLX/mlx-lm, el fork de llama.cpp de Dendrite y GPUs como la RTX PRO 6000 (137 tok/s).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta metricas de fidelidad frente al profesor y velocidad de decodificacion:

| Metrica | Este modelo | Rey al que supero |
|---|---|---|
| KL(profesor ‖ modelo), por token de respuesta | 0,09425 | 0,09586 |
| Distancia de estados ocultos normalizada (promedio cada 8 capas) | 0,3138 | 0,3186 |

Velocidad de decodificacion (Mac Studio M3 Ultra, 80 nucleos GPU, 512 GB, batch 1):

| Motor | Modo | tok/s |
|---|---|---|
| MTPLX 2.12 (mlx 0.32) servidor | plain | 55,3 |
| mlx-lm 0.31 con kernels ternarios de MTPLX, in-process | plain | 59,9 |
| Con drafter DFlash 2 (greedy, un flujo) | especulativo | ~73 (hasta ~90 en codigo) |
| Gemelo GGUF en fork de llama.cpp (mismo Mac) | plain | 56,4 |
| Gemelo GGUF en RTX PRO 6000 | plain | 137 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8,60 GB de pesos en safetensors; con overhead de ejecucion y KV cache, se recomienda al menos 16 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon de gama alta (Mac Studio M3 Ultra con 80 nucleos GPU y 512 GB es la referencia medida); el gemelo GGUF se ha medido en una RTX PRO 6000.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente (MacBook Pro M-series con 16-32 GB o superior); en GPU dedicadas de consumo no esta soportado de forma nativa por el layout MLX.
- Opciones de despliegue: MTPLX (`mtplx serve`, API compatible con OpenAI), mlx-lm 0.31 con kernels ternarios de MTPLX, y el fork de llama.cpp de DendriteLabs para la variante GGUF.
- Latencia y throughput: 55,3 tok/s en servidor MTPLX, 59,9 tok/s in-process con mlx-lm, ~73 tok/s con drafter especulativo (hasta ~90 en codigo), 56,4 tok/s en GGUF sobre el mismo Mac y 137 tok/s en RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-X-27B-MLX-2bit (este) | 27,36B | no disponible | 2-bit ternario MLX | no disponible | Hugging Face, MLX + GGUF |
| dendriteholdings/Ingot-X-27B-Q2 | 27,36B | no disponible | 2-bit ternario GGUF | no disponible | Hugging Face, GGUF |
| prism-ml/Ternary-Bonsai-2-27B-mlx-2bit | 27,36B | no disponible | 2-bit ternario MLX | no disponible | Hugging Face, MLX |
| prism-ml/Ternary-Bonsai-2-27B-gguf | 27,36B | no disponible | 2-bit ternario GGUF | no disponible | Hugging Face, GGUF |

No se dispone de datos de rendimiento estandar (MMLU, HumanEval, GSM8K) para ninguno de estos modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y disponibilidad.

## Limitaciones y advertencias

- La licencia no esta disponible en la informacion proporcionada; es imprescindible verificar los terminos antes de cualquier uso comercial.
- El modelo es un fine-tune ternario de 2 bits: la cuantizacion extrema puede degradar tareas que requieran precision numerica fina (matematicas complejas, calculo exacto), aunque la KL frente al profesor sea baja.
- La fidelidad se ha medido exclusivamente frente al profesor Qwen3.8-27B; no hay evaluaciones independientes de calidad en tareas reales.
- Riesgo de alucinacion inherente a los modelos de lenguaje y potencialmente amplificado por la cuantizacion; no se han publicado evaluaciones de factualidad.
- Idiomas soportados no documentados; se desconoce el comportamiento en castellano y en idiomas distintos del ingles.
- Longitud de contexto no documentada; no se puede garantizar el manejo de conversaciones o documentos largos.
- El layout `prism_hadamard_qwen35` no lo carga mlx-lm directamente; requiere MTPLX o el fork de llama.cpp de Dendrite, lo que limita la portabilidad.
- El repositorio no incluye cabecera de borrador MTP, por lo que MTPLX decodifica un token por paso salvo que se use el drafter DFlash 2 externo.
- Modelo distribuido via un subnet de Bittensor con 22 descargas y 0 likes en el momento de la consulta; no hay garantia de mantenimiento ni soporte de la comunidad.
- La torre de vision esta heredada de Prism ML pero no se detalla su comportamiento funcional ni su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-X-27B-MLX-2bit
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-mlx-2bit
- Modelo base GGUF: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Variante GGUF de este modelo: https://huggingface.co/dendriteholdings/Ingot-X-27B-Q2
- Drafter especulativo DFlash 2: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2-MLX
- MTPLX (servidor MLX): https://github.com/youssofal/mtplx
- Fork de llama.cpp de DendriteLabs: https://github.com/DendriteLabs/llama.cpp
