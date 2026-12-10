# dendriteholdings/Ingot-LI-27B-MLX-2bit

## Resumen

Ingot-LI-27B-MLX-2bit es un modelo de lenguaje de 27.359.638.768 parametros (27,36 mil millones) publicado por dendriteholdings como espejo publico de una submission ganadora en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que mas se aproxima a el. El modelo parte de Prism ML Ternary Bonsai 2 27B, un transformer con pesos ternarios, y aplica un reajuste fino de los pesos no ternarios para acercar la distribucion de salida a la de Qwen3.8-27B, que actua como referencia.

La relevancia de esta ficha es doble: por un lado documenta un caso real de cuantizacion competitiva a 2 bits (codigos ternarios con escala fp16 y bias por bloque de 128 pesos, 2,25 bits por peso efectivos), y por otro ofrece una implementacion nativa para Apple Silicon mediante MLX con el layout propietario `prism_hadamard_qwen35`. El repositorio ocupa 8,6 GB en un unico `model.safetensors` y se sirve con MTPLX como API compatible con OpenAI.

No se dispone de informacion sobre licencia, idiomas soportados ni composicion del dataset de entrenamiento en la informacion proporcionada. El modelo esta pensado para generacion de texto y conversacion, y su interes practico esta en el equilibrio entre huella de memoria (8,6 GB) y calidad respecto al profesor BF16, medido con divergencia KL de 0,07579 frente a 0,07703 del rey anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Prism ML Ternary Bonsai 2 27B, pesos ternarios; layout `prism_hadamard_qwen35`) |
| Parametros totales | 27.359.638.768 (27,36 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit ternario (codigos ternarios + escala fp16 y bias por bloque de 128 pesos; 2,25 bits por peso) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX affine 2-bit); existe variante GGUF en el modelo gemelo |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27,36 mil millones de parametros cuyos pesos se almacenan en formato ternario: cada bloque de 128 pesos conserva sus codigos ternarios y una escala fp16, de modo que cada peso decodifica al mismo valor numerico que emplea el kernel GGUF del modelo gemelo. La conversion a MLX affine 2-bit usa escala d y bias -d, sin perdida respecto al upload original del minero. La torre de vision, la configuracion, el tokenizer y los vectores de signo de Hadamard provienen de prism-ml/Ternary-Bonsai-2-27B-mlx-2bit y no son modificados por la competicion.

El entrenamiento consiste en un ajuste fino sobre el modelo base Ternary Bonsai 2 27B orientado a minimizar la divergencia KL respecto a Qwen3.8-27B (el profesor de referencia en el subnet). La evaluacion reportada mide, por token de respuesta y frente al profesor BF16 leyendo la misma respuesta, la KL de las distribuciones del siguiente token ponderada por dominio. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta a instrucciones heredados del modelo base y del profesor Qwen3.8-27B.
- Generacion de codigo: el autor reporta mediciones especificas sobre prompts de codigo y velocidades superiores en respuestas de codigo con el drafter especulativo.
- Capacidades de vision: la torre de vision proviene del modelo base Prism, aunque no se detalla su comportamiento en esta variante cuantizada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible; no se mencionan etiquetas think en la model card.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo cabe en 8,6 GB y se sirve con MTPLX en un Mac Studio M3 Ultra a 55,3 tok/s (servidor) o 59,9 tok/s (in-process), lo que permite desplegar un modelo de 27B en hardware de escritorio con memoria unificada.
- Asistente de codigo en estacion de trabajo: con el drafter DFlash 2 se alcanzan unos 90 tok/s en respuestas de codigo, suficiente para autocompletado interactivo y revision de parches en local sin GPU dedicada.
- Servicio de API compatible con OpenAI: MTPLX expone el modelo en el puerto 8080 con `--no-auth`, lo que facilita integrarlo en prototipos y herramientas que ya consumen la API de OpenAI.
- Evaluacion de tecnicas de cuantizacion: el modelo sirve como referencia reproducible para comparar esquemas ternarios (MLX affine 2-bit frente a GGUF Q2) midiendo KL contra el profesor BF16.
- Investigacion sobre destilacion y ajuste fino: la relacion con Qwen3.8-27B y la metrica KL documentada permiten estudiar como el reajuste de pesos no ternarios acerca la distribucion a un profesor concreto.
- Despliegue en entornos con memoria limitada: 8,6 GB de pesos permiten ejecutar un 27B en GPUs consumer de 12-16 GB o en sistemas con memoria unificada, a costa de la perdida de calidad inherente a 2 bits.
- Reproduccion de resultados de competicion: al ser un espejo publico de una submission ganadora, permite verificar la evaluacion del subnet Ingot y auditar el proceso de cuantizacion.

## Benchmarks y rendimiento

| Metrica | Este modelo | Rey anterior (misma eval) |
|---|---|---|
| KL(teacher ‖ model) por token de respuesta | 0,07579 | 0,07703 |

| Motor | Modo | Decode tok/s (Mac Studio M3 Ultra, batch 1) |
|---|---|---|
| MTPLX 2.12 (mlx 0.32) servidor | plain | 55,3 |
| mlx-lm 0.31 con kernels ternarios de MTPLX, in-process | plain | 59,9 |
| Gemelo GGUF en fork de llama.cpp (referencia) | plain | 56,4 |
| Gemelo GGUF en RTX PRO 6000 (referencia) | plain | 137 |
| Con drafter DFlash 2 (greedy, single-stream) | especulativo | ~73 (hasta ~90 en codigo) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 8,6 GB para los pesos en 2-bit; el consumo real anade overhead de activaciones y cache KV, no cuantificado en la informacion disponible.
- GPU recomendadas: Apple Silicon con memoria unificada (medido en Mac Studio M3 Ultra, GPU de 80 nucleos, 512 GB); el gemelo GGUF se ha medido en RTX PRO 6000.
- GPU consumer: cabe en GPUs con 12 GB o mas de VRAM para la variante GGUF; en Apple Silicon basta con memoria unificada suficiente para 8,6 GB mas overhead.
- Opciones de despliegue: MTPLX (servidor compatible con OpenAI), mlx-lm con kernels ternarios de MTPLX, fork de llama.cpp de Dendrite para la variante GGUF, y el runner del drafter DFlash 2.
- Latencia y throughput: 55,3-59,9 tok/s en decode plain en M3 Ultra; ~73 tok/s con decodificacion especulativa y ~90 tok/s en codigo; 137 tok/s en RTX PRO 6000 con el gemelo GGUF.
- Nota: este repositorio no incluye cabeza draft MTP, por lo que MTPLX decodifica un token por paso salvo que se use el drafter externo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-LI-27B-MLX-2bit | 27,36 mil millones | no disponible | 2-bit ternario MLX | no disponible | Hugging Face (MLX) |
| Ingot-LI-27B-Q2 (gemelo GGUF) | 27,36 mil millones | no disponible | 2-bit ternario GGUF | no disponible | Hugging Face (GGUF) |
| prism-ml/Ternary-Bonsai-2-27B-mlx-2bit (base) | 27,36 mil millones | no disponible | 2-bit ternario MLX | no disponible | Hugging Face (MLX) |
| Qwen3.8-27B (profesor de referencia) | ~27 mil millones | no disponible | BF16 | no disponible | no disponible en la informacion |

La comparativa se limita a las variantes del mismo linaje; no se dispone de datos de benchmarks estandar ni de licencia para comparar con alternativas de otros autores.

## Limitaciones y advertencias

- La cuantizacion a 2 bits introduce perdida de calidad respecto al profesor BF16; la KL reportada (0,07579) cuantifica esa divergencia, no la ausencia de ella.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad en la informacion disponible.
- Licencia no disponible: no puede confirmarse el uso comercial sin consultar al autor.
- Idiomas soportados no disponibles; no se garantiza un comportamiento multilingue.
- Longitud de contexto no disponible; no se puede planificar su uso en tareas de contexto largo.
- El layout `prism_hadamard_qwen35` no lo carga mlx-lm de serie; requiere MTPLX o kernels especificos, lo que limita la portabilidad.
- Este repositorio no incluye cabeza draft MTP: la decodificacion especulativa exige descargar el drafter DFlash 2 por separado.
- El modelo proviene de una competicion de cuantizacion; no se documentan sesgos especificos ni procesos de alineacion adicionales.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-LI-27B-MLX-2bit
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-mlx-2bit
- Modelo base GGUF: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Gemelo GGUF: https://huggingface.co/dendriteholdings/Ingot-LI-27B-Q2
- Drafter especulativo DFlash 2: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2-MLX
- MTPLX: https://github.com/youssofal/mtplx
- Fork de llama.cpp de Dendrite: https://github.com/DendriteLabs/llama.cpp
