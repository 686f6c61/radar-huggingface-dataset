# dendriteholdings/Ingot-XVIII-9B-MLX-2bit

## Resumen

Ingot-XVIII-9B-MLX-2bit es una cuantizacion ternaria de 2 bits del modelo Prism ML Ternary Bonsai 2 9B, empaquetada en formato MLX para Apple Silicon. Lo publica el usuario dendriteholdings como espejo publico de un modelo que gano en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que mas se aproxima a el. No se trata, por tanto, de un modelo entrenado desde cero, sino de un refinamiento de pesos ternarios cuyo objetivo es minimizar la divergencia respecto al profesor.

El modelo parte de los mismos codigos ternarios de Ternary Bonsai 2 9B y reajusta el resto de pesos para acercarse a Qwen3.5-9B, que actua como referencia de calidad. El resultado son 9.410.903.280 parametros almacenados a 2,25 bits por peso (codigos de 2 bits con escala fp16 y sesgo por cada bloque de 128 pesos), lo que deja el repositorio en 3,46 GB. La torre de vision, la configuracion, el tokenizer y los vectores de signo de Hadamard provienen del paquete original de Prism ML.

Su relevancia es doble: por un lado, demuestra que es posible comprimir un modelo de 9B a poco mas de 3 GB manteniendo una fidelidad medible frente al profesor en BF16; por otro, ilustra un mecanismo de evaluacion descentralizada (subnet de Bittensor) aplicado a la cuantizacion. La contrapartida es un ecosistema de ejecucion muy restringido: el layout `prism_hadamard_qwen35` no lo carga mlx-lm y requiere herramientas especificas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B), pesos ternarios con layout `prism_hadamard_qwen35` |
| Parametros totales | 9.410.903.280 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits ternario (2,25 bits por peso: codigos de 2 bits, escala fp16 y sesgo por bloque de 128 pesos) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX affine 2-bit); existe un gemelo GGUF en dendriteholdings/Ingot-XVIII-9B-Q2 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-9B, un transformer denso de aproximadamente 9.400 millones de parametros. Sobre esa base, Prism ML aplico una cuantizacion ternaria (Ternary Bonsai 2) que representa cada peso con codigos de 2 bits mas una escala fp16 y un sesgo de valor −d por cada bloque de 128 pesos, junto con una transformacion de Hadamard (vectores de signo) que reduce el error de cuantizacion. El minero de Ingot reajusto los pesos restantes para minimizar la divergencia respecto al profesor, sin cambiar los codigos ternarios ni los componentes estructurales aportados por Prism.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. El criterio de seleccion del minero no fue un benchmark convencional, sino la divergencia KL entre las distribuciones de siguiente token del modelo cuantizado y las del profesor en BF16, promediada por dominio y ponderada por la proporcion de muestras de cada uno. La conversion a MLX es sin perdida: cada bloque de 128 pesos conserva sus codigos ternarios y su escala fp16, y cada peso decodifica al mismo valor numerico que usa el kernel GGUF. El paquete no incluye cabeza de borrador MTP, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas de la arquitectura Qwen3.5-9B.
- Razonamiento y matematicas: capacidad esperable por el modelo base, aunque degradada por la cuantizacion ternaria y no verificada con benchmarks publicos en esta ficha.
- Generacion de codigo: presumible por herencia del modelo base; sin datos de HumanEval ni similares.
- Vision: el paquete incluye la torre de vision de Prism ML, por lo que el modelo es multimodal en origen, si bien no se documenta su comportamiento tras la cuantizacion.
- Tool calling y function calling: no documentado en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no disponibles; no se especifican idiomas soportados.
- Modo thinking: no documentado.

## Casos de uso

- Inferencia local en Mac con memoria unificada limitada: con 3,46 GB de pesos, el modelo cabe holgadamente en equipos Apple Silicon de 16 GB, lo que permite ejecutar un modelo de 9B en portatiles sin GPU dedicada.
- Prototipado de aplicaciones conversacionales en local: sirve para validar flujos de chat y prompts antes de desplegar la version BF16 en produccion, gracias a su bajo coste de almacenamiento y a la API compatible con OpenAI que expone MTPLX.
- Investigacion sobre cuantizacion extrema: util como referencia reproducible para estudiar la relacion entre bits por peso y divergencia KL frente a un profesor, ya que el autor publica la metrica exacta (KL de 0,06901).
- Evaluacion de mecanismos de consenso descentralizado: el modelo sirve como caso de estudio de subnets de Bittensor aplicados a compresion de modelos, comparando la submission ganadora con la que quedo segunda (KL de 0,07117).
- Despliegue en entornos con restricciones de ancho de banda o almacenamiento: el tamano de 3,46 GB facilita la distribucion del modelo en dispositivos edge o redes con cuotas estrictas.
- Experimentacion con el layout `prism_hadamard_qwen35`: util para desarrolladores que quieran integrar este formato en sus propias herramientas de inferencia o comparar su comportamiento con el gemelo GGUF en el fork de llama.cpp de Dendrite.
- Fine-tuning o destilacion sobre pesos ternarios: como base para investigar tecnicas de ajuste que preserven los codigos ternarios.

## Benchmarks y rendimiento

La unica metrica publicada es la divergencia KL frente al profesor en BF16, calculada por token de respuesta y ponderada por dominio. No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Ingot-XVIII-9B-MLX-2bit | Modelo rey anterior (misma evaluacion) |
|---|---|---|
| KL(profesor ‖ modelo) | 0,06901 | 0,07117 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,5 GB solo para pesos; con overhead de ejecucion (KV cache, buffers) cabe en 8 GB de memoria unificada o VRAM.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el formato MLX; no es ejecutable de forma nativa en CUDA sin conversion.
- Cabe en GPU de consumo: si, en cualquier Mac con al menos 8 GB de memoria unificada; en el ecosistema NVIDIA requeriria conversion previa a otro formato.
- Opciones de despliegue: MTPLX (`pip install mtplx`, servidor compatible con OpenAI), que es el unico runtime documentado que carga el layout `prism_hadamard_qwen35`. mlx-lm no lo soporta. El gemelo GGUF funciona en el fork de llama.cpp de Dendrite.
- Latencia y throughput: no disponibles. El autor indica que, al no incluir cabeza MTP, MTPLX decodifica un token por paso, sin decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-XVIII-9B-MLX-2bit | 9,41B | 2-bit ternario (2,25 bpw) | no disponible | no disponible | MLX via MTPLX; GGUF en fork de llama.cpp |
| prism-ml/Ternary-Bonsai-2-9B-mlx-2bit | ~9,4B | 2-bit ternario | no disponible | no disponible | MLX (modelo base) |
| dendriteholdings/Ingot-XVIII-9B-Q2 | ~9,4B | 2-bit ternario | no disponible | no disponible | GGUF via fork de Dendrite llama.cpp |
| Qwen3.5-9B (profesor de referencia) | ~9,4B | BF16 | no disponible | no disponible | Ecosistema estandar (transformers, vLLM, llama.cpp) |

La comparativa se limita a los modelos de la misma familia y al profesor citado; no se dispone de datos de benchmarks que permitan contrastar calidad con alternativas de otros autores.

## Limitaciones y advertencias

- La cuantizacion ternaria de 2 bits introduce degradacion frente al modelo BF16; el propio autor cuantifica esa distancia con una KL de 0,06901, que no es cero.
- El layout `prism_hadamard_qwen35` no es compatible con mlx-lm; solo MTPLX lo carga, lo que limita la portabilidad y la madurez del ecosistema de herramientas.
- No hay cabeza MTP, por lo que se pierde la decodificacion especulativa y el throughput por paso es menor.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial; debe verificarse antes de cualquier despliegue en produccion.
- No se especifican idiomas soportados ni longitud de contexto, dos datos criticos para dimensionar aplicaciones reales.
- No hay benchmarks convencionales publicados; la unica metrica es la divergencia KL, insuficiente para estimar rendimiento en tareas concretas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje y potencialmente amplificado por la cuantizacion agresiva; no hay evaluaciones de factualidad.
- Sesgos: no documentados; se heredan los del modelo base y los del proceso de cuantizacion.
- El modelo proviene de un proceso competitivo (subnet de Bittensor) sin revision editorial convencional; la trazabilidad depende de la documentacion del minero.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XVIII-9B-MLX-2bit
- Modelo base (Prism ML, MLX): https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-mlx-2bit
- Modelo base (Prism ML, GGUF): https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
- Gemelo GGUF del mismo autor: https://huggingface.co/dendriteholdings/Ingot-XVIII-9B-Q2
- Runtime MTPLX: https://github.com/youssofal/mtplx
- Fork de llama.cpp de Dendrite: https://github.com/DendriteLabs/llama.cpp
