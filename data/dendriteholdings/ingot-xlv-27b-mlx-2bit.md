# dendriteholdings/Ingot-XLV-27B-MLX-2bit

## Resumen

Ingot-XLV-27B-MLX-2bit es un modelo de lenguaje de 27.359.638.768 parámetros (27,36 mil millones) en formato ternario de 2 bits, empaquetado para Apple Silicon mediante la librería MLX. Lo publica el usuario dendriteholdings como espejo público de una submission ganadora en Ingot, una subred de Bittensor en la que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que más se aproxima a él. El modelo deriva de prism-ml/Ternary-Bonsai-2-27B-mlx-2bit, que a su vez es una refinación de Qwen3.8-27B.

La propuesta técnica es la cuantización extrema: cada bloque de 128 pesos conserva sus códigos ternarios y una escala fp16, de modo que el modelo completo ocupa 8,60 GB en un único archivo safetensors con 2,25 bits por peso. El minero reajustó los pesos restantes para acercarse al profesor Qwen3.8-27B, y la model card reporta una divergencia KL de 0,08382 frente al profesor en BF16, mejor que la del rey al que desplazó (0,08735).

Su relevancia es doble: por un lado demuestra que un modelo de 27B puede servirse en hardware de consumo Apple con un consumo de memoria inferior a 9 GB; por otro, ilustra un mecanismo de competencia descentralizada (Bittensor) aplicado a la compresión de modelos. La licencia y los idiomas soportados no están declarados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B, empaquetado MLX con layout prism_hadamard_qwen35) |
| Parámetros totales | 27.359.638.768 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Ternaria de 2 bits (códigos 2-bit con escala fp16 y bias por bloque de 128 pesos; 2,25 bits por peso efectivos) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX affine 2-bit), 8,60 GB en un único archivo |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27,36 mil millones de parámetros heredado de Qwen3.8-27B a través de la cadena Ternary Bonsai 2. La innovación central no está en la arquitectura sino en el esquema de cuantización: cada bloque de 128 pesos mantiene sus códigos ternarios y una escala fp16, representados como valores affine 2-bit de MLX (escala d, bias −d), de forma que cada peso decodifica al mismo número que emplea el kernel GGUF. El resultado son 2,25 bits por peso y un archivo de 8,60 GB.

El entrenamiento del que surge este checkpoint es un proceso de destilación competitiva: el minero de la subred Ingot (hotkey 5HgNtZpqVKznoKxCyweRCbXYcFW2EoMoL9hCiFphCHD4b5NG, uid 77) reajustó los pesos no ternarios de Ternary Bonsai 2 para minimizar la divergencia KL respecto al profesor Qwen3.8-27B en BF16. La torre de visión, la configuración, el tokenizador y los vectores de signo de Hadamard provienen de prism-ml/Ternary-Bonsai-2-27B-mlx-2bit y no se modifican en la competición. No se dispone de datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y generación de código: la model card mide latencia específicamente sobre un prompt de código y reporta velocidades superiores en respuestas de código con el drafter especulativo.
- Capacidades de visión: la torre de visión procede del modelo base de Prism ML, aunque la model card no detalla su funcionamiento en este empaquetado.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Decodificación especulativa opcional mediante el drafter DFlash 2 (dendriteholdings/Ingot-27B-DFlash2-MLX), que eleva el decode de 59 a unos 73 tok/s en modo greedy.
- No incorpora cabecera MTP draft, por lo que sin drafter externo decodifica un token por paso.

## Casos de uso

- Inferencia local en Mac de gama alta: con 8,60 GB de pesos, el modelo cabe holgadamente en un Mac Studio o MacBook Pro con Apple Silicon y 16 GB o más de memoria unificada, lo que permite ejecutar un modelo de 27B en local sin GPU dedicada.
- Prototipado de asistentes conversacionales en escritorio: MTPLX sirve el modelo como API compatible con OpenAI en el puerto 8080, de modo que se puede integrar en aplicaciones existentes sin reescribir clientes.
- Evaluación de técnicas de cuantización: investigadores que estudien el impacto de la cuantización ternaria pueden comparar este checkpoint con su profesor BF16 usando la métrica KL reportada (0,08382) como referencia reproducible.
- Generación de código asistida en local: la velocidad de decode en respuestas de código (unos 90 tok/s con drafter DFlash 2) hace viable un autocompletado interactivo en el propio portátil.
- Investigación sobre Bittensor e incentivos descentralizados: el modelo sirve como caso de estudio de cómo una subred premia la fidelidad a un profesor y produce artefactos reutilizables.
- Despliegue de bajo consumo en entornos con restricciones de memoria: 2,25 bits por peso reducen el footprint a menos de un tercio de lo que ocuparía el mismo modelo en BF16, útil en dispositivos con memoria unificada limitada.
- Servicio de API ligera en un solo equipo: MTPLX con modo ar y sin autenticación permite levantar un endpoint interno para pruebas de integración.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K). El único dato de calidad es la divergencia KL frente al profesor BF16:

| Métrica | Este modelo | Rey al que desplazó |
|---|---|---|
| KL(profesor ‖ modelo) por token de respuesta | 0,08382 | 0,08735 |

Rendimiento de decodificación en Mac Studio M3 Ultra (GPU de 80 núcleos, 512 GB), batch 1:

| Motor | Modo | tok/s |
|---|---|---|
| MTPLX 2.12 (mlx 0.32), servidor | plain | 55,3 |
| mlx-lm 0.31 con kernels ternarios de MTPLX, in-process | plain | 59,9 |
| Con drafter DFlash 2 (greedy, single-stream) | especulativo | ~73 (hasta ~90 en código) |
| GGUF gemelo en fork de llama.cpp (misma Mac) | plain | 56,4 |
| GGUF gemelo en RTX PRO 6000 | plain | 137 |

## Requisitos de hardware

- VRAM/memoria: 8,60 GB solo para los pesos; con overhead de contexto y runtime, se recomienda un mínimo de 12-16 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (M3 Ultra probado; M2/M3/M4 Max y Pro deberían funcionar con menor throughput). Para el gemelo GGUF, RTX PRO 6000 alcanza 137 tok/s.
- Cabe en GPU de consumo: sí, en cualquier Mac con 16 GB o más de memoria unificada; en GPU dedicadas de consumo sería necesario el formato GGUF del gemelo, no este empaquetado MLX.
- Opciones de despliegue: MTPLX (soporta el layout prism_hadamard_qwen35 y expone API compatible con OpenAI); mlx-lm no carga este layout de forma nativa. Para el gemelo GGUF, el fork DendriteLabs/llama.cpp.
- Latencia y throughput: 55,3 tok/s en servidor MTPLX y 59,9 tok/s in-process en M3 Ultra; unos 73 tok/s con drafter especulativo y hasta ~90 en código.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Memoria | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ingot-XLV-27B-MLX-2bit | 27,36B | Ternaria 2-bit (2,25 bpw) | 8,60 GB | no disponible | no disponible | MLX, Apple Silicon |
| Ingot-XLV-27B-Q2 (gemelo GGUF) | 27,36B | Ternaria 2-bit | ~8,6 GB | no disponible | no disponible | GGUF, fork llama.cpp |
| prism-ml/Ternary-Bonsai-2-27B-mlx-2bit | 27,36B | Ternaria 2-bit | ~8,6 GB | no disponible | no disponible | MLX |
| Qwen3.8-27B (profesor, BF16) | ~27B | BF16 | ~54 GB | no disponible | no disponible | no disponible |

La comparativa se limita a los modelos de la propia cadena de derivación, ya que la información disponible no incluye alternativas externas con datos verificables.

## Limitaciones y advertencias

- La cuantización ternaria de 2 bits introduce pérdida de fidelidad respecto al profesor BF16; la KL reportada de 0,08382 cuantifica esa brecha y conviene evaluarla en la tarea concreta antes de producción.
- Sin cabecera MTP draft, la decodificación es de un token por paso salvo que se acople el drafter DFlash 2 externo.
- El layout prism_hadamard_qwen35 no lo carga mlx-lm de forma nativa; el despliegue queda atado a MTPLX o a implementaciones compatibles.
- Licencia no declarada: no se puede asumir permiso para uso comercial sin verificar los términos de los modelos base (prism-ml y Qwen3.8-27B).
- Idiomas soportados no declarados; el comportamiento multilingüe no está documentado.
- Longitud de contexto no especificada en la información disponible.
- El modelo es una submission de competición optimizada para minimizar KL frente al profesor, no para seguridad o alineación; no hay datos sobre sesgos ni filtros.
- Riesgo de alucinación inherente a los modelos de lenguaje; la cuantización agresiva puede amplificarlo en tareas de razonamiento largo.
- Cero descargas y cero likes en el momento de la ficha: no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XLV-27B-MLX-2bit
- Modelo base (Prism ML, MLX): https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-mlx-2bit
- Modelo base (Prism ML, GGUF): https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Gemelo GGUF de esta submission: https://huggingface.co/dendriteholdings/Ingot-XLV-27B-Q2
- Drafter especulativo DFlash 2: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2-MLX
- MTPLX (runtime MLX con soporte del layout): https://github.com/youssofal/mtplx
- Fork de llama.cpp para el gemelo GGUF: https://github.com/DendriteLabs/llama.cpp
