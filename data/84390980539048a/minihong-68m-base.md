# 84390980539048a/miniHong-68M-Base

## Resumen

miniHong-68M-Base es un modelo de lenguaje en chino, preentrenado desde cero por el autor independiente 84390980539048a, con 68.408.993 parametros fisicos y una ventana de entrenamiento de aproximadamente 1.500 millones de tokens en chino de alta densidad. Su propuesta no es competir en tamano, sino explorar combinaciones de arquitecturas eficientes en el rango de los 70M de parametros: un transformer con nucleo recurrente (looped transformer), LoRA por iteracion de bucle, una memoria condicional basada en tablas hash de n-gramas (Engram), conexiones residuales sobre variedades (mHC) y el optimizador NorMuon.

El modelo se distribuye como base puro, sin ajuste por instrucciones ni alineamiento, bajo licencia MIT. Esto lo hace directamente utilizable como punto de partida para SFT, DPO o destilacion, y como objeto de estudio para quienes investigan arquitecturas eficientes en regimenes de pocos parametros.

Su relevancia actual radica en que reporta una eficiencia de modelado del chino notable para su tamano: 1,3264 BPB en un conjunto externo de C-Eval con cero solapamiento con el entrenamiento, frente a modelos de 1,5 a 2 veces su tamano como UER-GPT2-Chinese-102M, MiniMind2-104M o SmolLM2-135M. Todos los datos de rendimiento proceden de la model card del autor y no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con nucleo recurrente (Prelude 2 + Core 6 x 4 loops + Coda 2 = 28 capas efectivas), GQA, QK-Norm, ReLU² MLP, Engram y mHC |
| Parametros totales | 68.408.993 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precision original) |
| Idiomas soportados | chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El diseno combina un vocabulario compartido y factorizado de 32.768 entradas proyectadas a 640 dimensiones, lo que reduce el peso del embedding y eleva la proporcion de parametros dedicados a computo por encima del 85%. El cuerpo es un transformer recurrente: dos capas de preludio, un nucleo de seis capas que se repite cuatro veces y dos capas de coda, dando 28 capas efectivas con solo 68M de parametros fisicos. Cada iteracion del bucle lleva su propia LoRA de rango 8 con escalado residual 1/sqrt(R), lo que evita el conflicto de compartir pesos entre vueltas. Se anaden modulos Engram (tablas hash deterministas de 2-gramas y 3-gramas con 32.768 ranuras, compuerta contextual y convolucion causal corta) para memorizar colocaciones chinas en O(1), y conexiones mHC con residuales de doble flujo Sinkhorn-Knopp y agregacion de atencion entre bucles.

La atencion usa GQA con 10 cabezas de consulta y 2 de clave/valor, QK-Norm, compuerta de salida G1 por cabeza y RMSNorm tipo sandwich. El entrenamiento cubre 1.499.987.968 tokens (1.275B en fase estable y 225M en fase de decaimiento de alta densidad), con prediccion multi-token de 2 pasos (t+1 y t+2), una compuerta de salida temprana tipo Ouro y el optimizador NorMuon con actualizacion ortogonal Newton-Schulz y normalizacion por filas de neuronas, junto con un schedule WSD. El autor afirma que esta combinacion mejora mas de 2x la eficiencia por token frente a AdamW con un Llama estandar, segun su ablacion isoparametrica con 20M de tokens.

## Capacidades

- Generacion de texto en chino: continuacion de prosa, listas y respuestas expositivas, segun los ejemplos nativos de la model card.
- Modelado de lenguaje base: calculo de verosimilitud y perplejidad, util para evaluacion y filtrado de corpus.
- Razonamiento de sentido comun y conocimiento factual de nivel basico, limitado por sus 68M de parametros.
- Memoria de colocaciones y frases hechas en chino gracias al modulo Engram.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa (es un base sin alineamiento).
- Capacidades multilingues: solo chino; no se reporta cobertura de otros idiomas.
- Modo thinking, vision o audio: no disponible.
- Capacidad de early exit en inferencia mediante la compuerta Ouro, segun describe el autor.

## Casos de uso

- Punto de partida para SFT en chino: al ser un base puro con licencia MIT, se puede afinar en dominios concretos (atencion al cliente, documentacion tecnica) sin restricciones comerciales; su tamano permite iterar en una sola GPU de consumo.
- Modelado y filtrado de corpus chinos: calcular BPB o perplejidad por documento para detectar texto de baja calidad o fuera de dominio en pipelines de limpieza de datos.
- Generacion de texto asistida en dispositivos con recursos muy limitados: con 68M de parametros, es viable en CPU o en GPUs integradas para autocompletado o borradores.
- Investigacion en arquitecturas eficientes: sirve como referencia reproducible para estudiar transformers recurrentes, LoRA por bucle y memorias Engram en regimenes de pocos parametros.
- Destilacion de modelos mayores: usar sus salidas o sus representaciones como estudiante en un esquema de destilacion hacia chino.
- Generacion de datos sinteticos de bajo coste: producir continuaciones de texto en chino para aumentar corpus de entrenamiento de modelos mayores, con revision posterior.
- Educacion e investigacion academica: experimentos de ablacion y comparativas de eficiencia por token sin necesidad de infraestructura grande.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente). BPB menor es mejor; exactitud C-Eval mayor es mejor.

| Modelo | Parametros | C-Eval BPB (0 solapamiento) | C-Eval 15 materias (208 preguntas) |
|---|---:|---:|---:|
| Qwen2.5-0.5B (referencia superior) | 494,0M | 1,0087 | 37,50% |
| miniHong-68M-Base | 68,4M | 1,3264 | 28,37% |
| UER-GPT2-Chinese-102M | 102,1M | 1,5185 | 23,56% |
| MiniMind2-104M | 104,0M | 1,6231 | 25,96% |
| Wenzhong-GPT2-110M | 124,5M | 1,6836 | 27,88% |
| MiniMind3-64M | 63,9M | 1,7685 | 29,81% |
| MiniMind3-MoE-200M | 198,4M | 1,8333 | 25,96% |
| SmolLM2-135M | 134,5M | 2,0178 | 20,19% |
| Pythia-70M-Deduped | 70,4M | 2,7313 | 24,04% |

En validacion interna con fuga controlada, el autor reporta BPB 0,9435 (PPL 27,64) en prosa y BPB 0,8652 (PPL 13,44) en preguntas y respuestas. En la ablacion isoparametrica con 20M de tokens, el modelo obtiene BPB 1,8037 en prosa frente a 2,0756 de un Llama estandar de 69,65M con AdamW, y BPB 1,9342 en QA frente a 2,2309.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, unos 274 MB de pesos; en fp16/bf16, unos 137 MB; en int8, unos 68 MB. El repositorio ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM sirve; T4, RTX 3060, RTX 4090, A100 o H100 son sobradas. El autor entreno en Kaggle con T4 x2 en unas 24 horas.
- Cabe en GPU de consumo y en CPU: si, con margen amplio, incluidas GPUs integradas y Raspberry Pi en cuantizacion de 8 bits.
- Opciones de despliegue: PyTorch nativo (script generate.py del repositorio); llama.cpp, Ollama, vLLM o TGI requeririan conversion y no se documentan en la informacion disponible.
- Latencia y throughput: no disponibles de forma medida; por tamano, se espera decodificacion en decenas o cientos de tokens por segundo en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | C-Eval BPB | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| miniHong-68M-Base | 68,4M | no disponible | 1,3264 | MIT | Hugging Face |
| MiniMind3-64M | 63,9M | no disponible | 1,7685 | no disponible en la informacion | Hugging Face (SFT) |
| UER-GPT2-Chinese-102M | 102,1M | no disponible | 1,5185 | no disponible en la informacion | Hugging Face |
| SmolLM2-135M | 134,5M | no disponible | 2,0178 | no disponible en la informacion | Hugging Face |

Frente a MiniMind3-64M, de tamano casi identico, miniHong reporta mejor BPB pero peor exactitud en C-Eval (28,37% frente a 29,81%); conviene tener en cuenta que MiniMind3 se distribuye como modelo ajustado por instrucciones. Frente a UER-GPT2-Chinese-102M, un 50% mas grande, la ventaja en BPB es clara. La comparacion con SmolLM2-135M es menos justa porque este ultimo esta entrenado principalmente en ingles.

## Limitaciones y advertencias

- Es un modelo base sin alineamiento: no sigue instrucciones de forma fiable, no tiene formato de chat ni rechazo de peticiones daninas.
- Riesgo alto de alucinacion y de afirmaciones factuales incorrectas por su capacidad limitada (68M de parametros).
- Sesgos derivados del corpus de preentrenamiento chino, no auditados ni documentados por el autor.
- Cobertura linguistica restringida al chino; el rendimiento en otros idiomas no esta evaluado.
- Longitud de contexto no publicada; no debe asumirse una ventana larga.
- Los benchmarks son autoinformados, con metodologia descrita pero sin replicacion independiente; tratar las cifras con cautela.
- Licencia MIT permite uso comercial, modificacion y redistribucion, pero el autor no ofrece garantias ni soporte.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ); el despliegue en llama.cpp u Ollama requiere conversion propia.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/84390980539048a/miniHong-68M-Base
- Resultados de ablacion citados en la model card: eval_results/ablation_20m_iso_param.json (ruta dentro del repositorio)
- Informe de benchmarks entre pares: eval_results/peer_bench_report.json (ruta dentro del repositorio)
- Script de evaluacion: scripts/bench_peer_models.py (ruta dentro del repositorio)
- Conjunto de evaluacion C-Eval: https://github.com/hkust-nlp/ceval
- Paper de referencia sobre Engram: no disponible en la informacion proporcionada
- Paper de referencia sobre NorMuon: no disponible en la informacion proporcionada
