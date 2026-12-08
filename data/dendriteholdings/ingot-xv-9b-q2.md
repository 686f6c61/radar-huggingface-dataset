# dendriteholdings/Ingot-XV-9B-Q2

## Resumen

Ingot-XV-9B-Q2 es un modelo de lenguaje de 8.953.803.264 parametros publicado por dendriteholdings como espejo publico de una submission ganadora en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que mas se aproxima a el. El modelo parte de prism-ml/Ternary-Bonsai-2-9B-gguf y aplica un reajuste de los pesos no ternarios para acercar la distribucion de salida a la del profesor Qwen3.5-9B.

La caracteristica definitoria es su compresion extrema: los pesos se almacenan como codigos ternarios con escalas fp16 por bloque de 128 pesos, lo que da lugar a ficheros de 1,75 y 2,125 bits por peso (2,00 GB y 2,42 GB respectivamente). Esta pensado para inferencia en llama.cpp, aunque requiere un fork especifico (DendriteLabs/llama.cpp en el commit 61c84bc) que implementa el layout, el tokenizer y la rotacion de Hadamard del formato.

Su relevancia es doble: por un lado demuestra que es viable llevar un modelo de ~9B a menos de 2 bits por peso manteniendo una divergencia KL de 0,06979 frente al profesor BF16; por otro, documenta un mecanismo de evaluacion descentralizada (subnet Ingot) orientado especificamente a la cuantizacion. No dispone de descargas ni likes en el momento de la consulta y la licencia no esta declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Ternary Bonsai 2 / Qwen3.5-9B), pesos ternarios con escalas fp16 por bloque de 128 |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ1_0 (1,75 bpw, 2,00 GB) y PQ2_0 (2,125 bpw, 2,42 GB); ambos contienen los mismos pesos ternarios |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); tambien disponible un pack MLX 2-bit en dendriteholdings/Ingot-XV-9B-MLX-2bit |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint ternario Ternary Bonsai 2 9B de Prism ML. Conserva los codigos ternarios originales (cada bloque de 128 pesos mantiene sus codigos y su escala fp16) y el minero reajusta el resto de pesos para reducir la divergencia respecto al profesor Qwen3.5-9B. El resultado se empaqueta en dos contenedores: PQ2_0 (2,125 bpw) y PTQ1_0 (1,75 bpw), un reempaquetado sin perdida en el que cada peso decodifica al mismo valor. Segun la model card, el mismo reempaquetado aplicado al fichero PQ2_0 de Bonsai 2 reproduce byte a byte el PTQ1_0 publicado por Prism.

El entrenamiento no se describe en terminos de tokens, composicion del dataset ni uso de RLHF/DPO; la informacion disponible se limita al proceso de seleccion del subnet: el modelo fue coronado a partir de la submission ff5bd690-33a0-48a5-8e70-afdb18d5a0d7 del hotkey 5Coe42bVMofTRzS518Bj5vNHyrzQ6xSzGeg6wbioMf7TsDmT (uid 8). La metrica de seleccion es la divergencia KL por token de respuesta entre las distribuciones del modelo y las del profesor BF16, ponderada por dominio. No se documentan innovaciones como decodificacion especulativa o atencion lineal; la innovacion principal es el propio esquema de cuantizacion ternaria con rotacion de Hadamard.

## Capacidades

- Generacion de texto conversacional (pipeline_tag: text-generation, tag conversational).
- Razonamiento y respuesta multi-turno, heredados de la base Ternary Bonsai 2 9B.
- Capacidad de vision opcional: requiere anadir el tower visual de prism-ml/Ternary-Bonsai-2-9B-gguf como proyector (mmproj Q8_0 o BF16); la calidad de imagen no esta validada para estos pesos.
- Soporte de tool calling y plantillas de chat mediante el flag --jinja de llama-server (no confirmado explicitamente en la model card).
- Capacidades multilingues: no disponibles.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Ejecucion en Apple Silicon mediante el pack MLX 2-bit asociado.

## Casos de uso

- Despliegue en hardware muy limitado: con 2,00-2,42 GB de pesos, el modelo cabe en GPUs de gama baja y en equipos con poca VRAM, lo que permite servir un 9B en entornos donde un modelo de ese tamano en fp16 seria inviable.
- Investigacion sobre cuantizacion extrema: sirve como referencia reproducible para estudiar el impacto de 1,75-2,125 bpw en la calidad, comparando la KL frente al profesor BF16.
- Evaluacion de subnets de Bittensor: util para replicar el pipeline de validacion de Ingot y verificar como se puntua una submission frente al profesor Qwen3.5-9B.
- Prototipado de asistentes conversacionales en local: el formato GGUF y el servidor llama.cpp permiten levantar una API compatible con endpoints en una sola maquina.
- Pruebas de pipelines de inferencia con llama.cpp: al requerir un fork concreto (DendriteLabs, commit 61c84bc), es adecuado para validar integraciones con versiones parcheadas del runtime.
- Experimentos multimodales exploratorios: combinando el mmproj de Bonsai 2 se puede probar entrada de imagen, asumiendo que la calidad no esta garantizada.
- Reproduccion de resultados: los dos ficheros permiten comparar el rendimiento de decodificacion del contenedor de 1,75 bpw frente al de 2 bits en GPU.

## Benchmarks y rendimiento

La model card solo publica la metrica de seleccion del subnet (divergencia KL por token de respuesta frente al profesor BF16, ponderada por dominio):

| Metrica | Valor |
|---|---|
| KL(profesor ‖ modelo), evaluacion ganadora | 0,06979 |
| KL(profesor ‖ modelo), rey anterior en la misma evaluacion | 0,07254 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,0 GB con PTQ1_0 y 2,4 GB con PQ2_0 solo para los pesos; hay que sumar el contexto KV cache, que depende de la longitud de contexto configurada (no documentada).
- GPU recomendadas: cualquier GPU con al menos 3-4 GB de VRAM para contexto corto; el fichero de 2 bits decodifica mas rapido en GPU segun la model card.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.) y en Apple Silicon via MLX.
- Opciones de despliegue: llama.cpp con el fork DendriteLabs en el commit 61c84bc9aed0f84a59abdedf13bc964fef36b22b; llama-server con -ngl 99 -fa on --jinja. Stock llama.cpp no ejecuta el modelo. El pack MLX 2-bit cubre Apple Silicon. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / bpw | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-XV-9B-Q2 | 8,95 B | no disponible | GGUF, 1,75-2,125 bpw | no disponible | Hugging Face (0 descargas) |
| prism-ml/Ternary-Bonsai-2-9B-gguf (base) | ~9 B | no disponible | GGUF ternario (PQ2_0/PTQ1_0) | no disponible | Hugging Face |
| dendriteholdings/Ingot-genesis-9B-Q2 | ~9 B | no disponible | GGUF, 2 bits | no disponible | Hugging Face |
| Qwen3.5-9B (profesor de referencia) | ~9 B | no disponible | BF16 | no disponible | no disponible |

Los datos de contexto, licencia y rendimiento de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere un fork no estandar de llama.cpp (DendriteLabs, commit 61c84bc); stock llama.cpp no carga el modelo, lo que complica el mantenimiento y la portabilidad.
- Licencia no declarada: no hay autorizacion explicita para uso comercial; conviene contactar con el autor antes de desplegarlo en produccion.
- Idiomas soportados no documentados; el comportamiento fuera del ingles (o de los idiomas del profesor) es incierto.
- Longitud de contexto no disponible, lo que impide planificar cargas de contexto largo.
- Riesgo de alucinacion y degradacion por la cuantizacion ternaria a 1,75-2,125 bpw; la KL de 0,06979 frente al profesor indica una divergencia medible, no despreciable.
- La capacidad de vision es experimental: el proyector mmproj fue entrenado para genesis, no para estos pesos, y el subnet solo evalua el modelo de texto.
- Sesgos: no documentados, pero heredados del profesor y del dataset de ajuste del minero.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; sin validacion independiente de la comunidad.
- El proceso de seleccion (subnet Ingot) optimiza la cercania al profesor, no necesariamente la calidad absoluta en tareas downstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XV-9B-Q2
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
- Proyector visual Q8_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf/blob/82265ccc78ddaac4700286a35e9badcc32376dd9/Ternary-Bonsai-2-9B-mmproj-Q8_0.gguf
- Proyector visual BF16: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf/blob/82265ccc78ddaac4700286a35e9badcc32376dd9/Ternary-Bonsai-2-9B-mmproj-BF16.gguf
- Pack MLX 2-bit: https://huggingface.co/dendriteholdings/Ingot-XV-9B-MLX-2bit
- Modelo genesis relacionado: https://huggingface.co/dendriteholdings/Ingot-genesis-9B-Q2
- Fork de llama.cpp: https://github.com/DendriteLabs/llama.cpp
- Commit de referencia: https://github.com/DendriteLabs/llama.cpp/commit/61c84bc9aed0f84a59abdedf13bc964fef36b22b
