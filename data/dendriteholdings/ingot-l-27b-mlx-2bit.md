# dendriteholdings/Ingot-L-27B-MLX-2bit

## Resumen

Ingot-L-27B-MLX-2bit es un modelo de lenguaje de 27.359 millones de parametros con pesos ternarios (codigos de 2 bits mas escala y sesgo en fp16 por cada 128 pesos) empaquetado para Apple Silicon mediante la libreria MLX. Lo publica el usuario dendriteholdings como espejo publico de una submission ganadora del subnet Ingot de Bittensor, una competicion en la que distintos mineros cuantizan un modelo profesor fijo (Ternary Bonsai 2 27B de Prism ML) y el validador premia la copia que mas se aproxima a la distribucion del profesor original, Qwen3.8-27B.

El modelo parte de los mismos codigos ternarios que Ternary Bonsai 2 27B, pero el minero reajusto el resto de pesos para acercarse mas al profesor. El resultado ocupa 8,60 GB en un unico fichero safetensors con un promedio de 2,25 bits por peso, lo que permite ejecutar un modelo de 27B en hardware de Apple con memoria unificada relativamente modesta.

Su relevancia es doble: por un lado demuestra que la cuantizacion ternaria agresiva puede mantener una divergencia KL baja respecto al profesor (0,07823 frente a 0,07944 del rey anterior); por otro, ilustra un caso practico de competicion descentralizada de cuantizacion sobre Bittensor. La ficha tecnica es escasa: no hay datos publicados sobre composicion del dataset de entrenamiento, idiomas soportados ni licencia explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (layout `prism_hadamard_qwen35`, derivado de Qwen3.5); pesos ternarios con transformada de Hadamard |
| Parametros totales | 27.359.638.768 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits ternario (codigos de 2 bits, escala fp16 y sesgo -d por cada 128 pesos); 2,25 bits por peso efectivos |
| Idiomas soportados | no disponible (heredados del modelo base, presumiblemente multilingue) |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX affine 2-bit), 8,60 GB en un unico fichero |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer derivado de Qwen3.5 (el layout se denomina `prism_hadamard_qwen35`), con una torre de vision, configuracion, tokenizer y vectores de signo de Hadamard heredados de prism-ml/Ternary-Bonsai-2-27B-mlx-2bit. Los pesos estan cuantizados a ternario: cada bloque de 128 pesos conserva sus codigos ternarios y una escala fp16 con sesgo -d, de modo que cada peso decodifica al mismo valor numerico que usa el kernel gguf equivalente. La transformada de Hadamard sobre los pesos es la innovacion clave que permite mantener calidad con tan solo 2 bits por peso.

El "entrenamiento" en este caso es un proceso de refinamiento de cuantizacion: el minero partio de los codigos ternarios del profesor Ternary Bonsai 2 27B y reajusto los pesos restantes para minimizar la divergencia respecto a Qwen3.8-27B. No hay informacion publica sobre el numero de tokens utilizados en ese refinamiento, la composicion del dataset, ni si se aplico RLHF o DPO. La evaluacion se realiza mediante la divergencia KL por token de respuesta entre el modelo y el profesor BF16 sobre los tokens de respuesta de cada dominio, ponderada por la cuota de muestras de cada dominio.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta a instrucciones, heredado del modelo base Qwen3.5.
- Capacidad de vision: el pack incluye la torre de vision de Prism, aunque la model card no detalla su uso.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente.
- Capacidades multilingues: presumiblemente heredadas del base, pero no documentadas.
- Modo thinking: no documentado; el modelo base no lo menciona en la informacion proporcionada.
- Decodificacion especulativa opcional mediante un drafter DFlash 2 externo (dendriteholdings/Ingot-27B-DFlash2-MLX), que acelera la generacion.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el modelo ocupa 8,60 GB, por lo que cabe en equipos Apple Silicon de gama alta (probado en un Mac Studio M3 Ultra con 512 GB) y permite ejecutar un 27B en local sin GPU dedicada.
- Servicio de API compatible con OpenAI: MTPLX expone el modelo como servidor HTTP (`mtplx serve`), lo que facilita integrarlo en aplicaciones existentes que ya consumen la API de OpenAI.
- Prototipado de asistentes conversacionales: el pipeline `text-generation` y el tag `conversational` lo orientan a dialogos multi-turno; su tamano contenido permite iterar rapidamente en local.
- Evaluacion de tecnicas de cuantizacion: sirve como referencia para estudiar el impacto de la cuantizacion ternaria en la calidad, comparando su KL (0,07823) con el rey anterior (0,07944) y con el profesor BF16.
- Investigacion en competiciones descentralizadas: util para reproducir el flujo de Ingot (Bittensor) y analizar como distintos mineros optimizan la fidelidad al profesor.
- Generacion de codigo asistida: la model card reporta velocidades especificas para prompts de codigo (hasta ~90 tok/s con el drafter DFlash 2), lo que lo hace viable para autocompletado o generacion de fragmentos en local.
- Despliegue en entornos con restricciones de memoria: al promediar 2,25 bits por peso, permite servir un 27B en hardware donde un modelo BF16 equivalente no cabria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica de calidad reportada es la divergencia KL respecto al profesor:

| Metrica | Este modelo | Rey anterior |
|---|---|---|
| KL(profesor ‖ modelo) en la evaluacion ganadora | 0,07823 | 0,07944 |

Rendimiento de decodificacion (batch 1, Mac Studio M3 Ultra, 80 nucleos GPU, 512 GB):

| Motor | Modo | tok/s |
|---|---|---|
| MTPLX 2.12 (mlx 0.32) servidor | plain | 55,3 |
| mlx-lm 0.31 con kernels ternarios de MTPLX, en proceso | plain | 59,9 |
| Con drafter DFlash 2 (greedy, un solo stream) | especulativo | ~73 (hasta ~90 en codigo) |
| Gemelo gguf en fork Dendrite llama.cpp (mismo Mac) | plain | 56,4 |
| Gemelo gguf en RTX PRO 6000 | plain | 137 |

## Requisitos de hardware

- VRAM/memoria estimada: 8,60 GB de pesos en safetensors; en la practica se necesita algo mas para el estado de activaciones y KV cache, por lo que conviene disponer de al menos 12-16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con GPU integrada (probado en M3 Ultra de 80 nucleos); no se documenta soporte CUDA para este pack MLX concreto (el gemelo gguf si corre en RTX PRO 6000 a 137 tok/s).
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama alta (M2/M3/M4 Pro, Max y Ultra con suficiente memoria unificada); no se documenta para GPUs NVIDIA consumer con este formato.
- Opciones de despliegue: MTPLX (servidor compatible con OpenAI), mlx-lm 0.31 con kernels ternarios, y el drafter DFlash 2 para decodificacion especulativa. El gemelo gguf requiere el fork Dendrite llama.cpp.
- Latencia y throughput: ~55-60 tok/s en decodificacion plana en M3 Ultra; ~73 tok/s con drafter y hasta ~90 tok/s en prompts de codigo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-L-27B-MLX-2bit (este) | 27,36B | no disponible | 2 bits ternario (2,25 bpw) | no disponible | MLX, safetensors |
| Ingot-L-27B-Q2 (gemelo gguf) | 27,36B | no disponible | 2 bits ternario | no disponible | gguf, fork llama.cpp |
| prism-ml/Ternary-Bonsai-2-27B-mlx-2bit (base) | 27B aprox. | no disponible | 2 bits ternario | no disponible | MLX |
| Qwen3.8-27B (profesor) | 27B aprox. | no disponible | BF16 | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en benchmarks estandar entre estos modelos; la unica comparacion publicada es la KL frente al profesor, donde este modelo supera ligeramente al rey anterior (0,07823 frente a 0,07944).

## Limitaciones y advertencias

- La cuantizacion ternaria de 2 bits introduce perdida de calidad respecto al profesor BF16; la KL de 0,07823 es baja pero no nula.
- No hay informacion publica sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor o al modelo base.
- Idiomas soportados no documentados; el comportamiento multilingue es incierto.
- Longitud de contexto no disponible; no se puede planificar su uso en tareas de contexto largo sin verificacion empirica.
- El pack MLX requiere MTPLX o kernels especificos; mlx-lm estandar no carga el layout `prism_hadamard_qwen35`.
- Este repo no incluye cabecera MTP de borrador, por lo que la decodificacion especulativa requiere descargar el drafter DFlash 2 por separado.
- El modelo es un espejo de una submission de competicion; su procedencia y proceso de refinamiento no estan auditados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-L-27B-MLX-2bit
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-mlx-2bit
- Modelo base (gguf): https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Gemelo gguf: https://huggingface.co/dendriteholdings/Ingot-L-27B-Q2
- Drafter DFlash 2: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2-MLX
- Repositorio MTPLX: https://github.com/youssofal/mtplx
- Fork Dendrite de llama.cpp: https://github.com/DendriteLabs/llama.cpp
