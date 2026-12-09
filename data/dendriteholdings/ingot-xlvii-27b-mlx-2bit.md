# dendriteholdings/Ingot-XLVII-27B-MLX-2bit

## Resumen

Ingot-XLVII-27B-MLX-2bit es un modelo de lenguaje de 27.359.638.768 parámetros (27,36 mil millones) publicado por dendriteholdings como espejo público del ganador de la competición Ingot, una subred de Bittensor en la que los mineros cuantizan un modelo profesor fijo y el validador corona la copia que más se le aproxima. El modelo deriva de prism-ml/Ternary-Bonsai-2-27B-mlx-2bit, un modelo ternario de Prism ML construido sobre la familia Qwen3.8-27B, y ha sido refinado por el minero para acercar sus pesos al profesor en BF16.

La relevancia del modelo es doble. Por un lado, demuestra que es posible comprimir un modelo de 27B a 2,25 bits por peso (códigos ternarios con escala y sesgo fp16 por cada bloque de 128 pesos) manteniendo una divergencia KL de 0,08213 frente al profesor, inferior a la del rey anterior (0,08378). Por otro, está empaquetado específicamente para Apple Silicon mediante el layout `prism_hadamard_qwen35` y la librería MLX, con un tamaño de repositorio de 8,6 GB que cabe en la memoria unificada de un Mac de gama alta.

El modelo se distribuye sin cabecera de borrador MTP, de modo que decodifica un token por paso, aunque existe un drafter especulativo DFlash 2 separado que eleva el rendimiento. La licencia y los idiomas soportados no están declarados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8-27B), pesos ternarios con layout `prism_hadamard_qwen35` |
| Parámetros totales | 27.359.638.768 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 2 bits ternarios (2,25 bits por peso: códigos 2-bit, escala y sesgo fp16 por bloque de 128 pesos) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (MLX affine 2-bit) |

## Arquitectura y entrenamiento

El modelo es un transformer de 27,36 mil millones de parámetros con pesos ternarios. Cada bloque de 128 pesos conserva sus códigos ternarios y una escala fp16 junto con un sesgo de −d, de forma que cada peso decodifica al mismo número que usa el kernel gguf. La torre de visión, la configuración, el tokenizador y los vectores de signo de Hadamard provienen del modelo base de Prism ML y no son modificados por la competición.

El entrenamiento combina dos fases. Primero, Prism ML produce Ternary Bonsai 2 27B a partir de Qwen3.8-27B mediante cuantización ternaria. Después, el minero de Ingot (hotkey `5CoGa1kwYBwHZCgXScukDm4Uj1EX71BXZb31jZynCinaVdzp`, uid 191) reajusta el resto de pesos para acercarlos al profesor en BF16, manteniendo los mismos códigos ternarios. La evaluación se realiza midiendo la divergencia KL entre las distribuciones del siguiente token del profesor y del modelo sobre los tokens de respuesta de cada dominio, ponderadas por su cuota de muestras. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno en el pipeline `text-generation`.
- Razonamiento y respuesta a instrucciones heredados de la familia Qwen3.8-27B.
- Capacidad de visión, ya que la torre de visión forma parte del paquete (aunque no se detalla su funcionamiento en la model card).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.
- Decodificación especulativa opcional mediante el drafter DFlash 2 publicado por separado.

## Casos de uso

- Inferencia local en Apple Silicon: el paquete de 8,6 GB cabe en la memoria unificada de un Mac Studio M3 Ultra (512 GB) y se sirve con MTPLX como API compatible con OpenAI, lo que permite desplegar un modelo de 27B en hardware de escritorio sin GPU dedicada.
- Generación de código en local: con el drafter DFlash 2 las respuestas de código alcanzan unos 90 tok/s en un M3 Ultra, adecuado para asistentes de programación que requieren baja latencia y no pueden enviar código a la nube.
- Prototipado de agentes conversacionales: el servidor MTPLX expone una API compatible con OpenAI, lo que facilita integrar el modelo en frameworks de agentes existentes sin cambios de código.
- Investigación en cuantización extrema: el modelo sirve como referencia reproducible para estudiar la relación entre bits por peso (2,25) y divergencia KL frente al profesor (0,08213), útil en trabajos sobre compresión de modelos.
- Evaluación de pipelines de Bittensor: permite reproducir el flujo de validación de la subred Ingot comparando las distribuciones del siguiente token con el profesor en BF16.
- Despliegue en entornos con restricciones de memoria: los 2,25 bits por peso reducen el modelo a 8,6 GB, lo que posibilita ejecutarlo en equipos con 16-24 GB de memoria unificada, aunque el rendimiento no está medido en esa configuración.
- Fine-tuning ligero o experimentación: al ser un espejo público con pesos en safetensors, puede cargarse en MLX para experimentos de ajuste sobre la representación ternaria.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye una métrica de fidelidad al profesor y mediciones de velocidad.

| Métrica | Valor |
|---|---|
| KL(profesor ‖ modelo) en la evaluación ganadora | 0,08213 |
| KL(profesor ‖ rey anterior) en la misma evaluación | 0,08378 |
| Decode tok/s, MTPLX 2.12 (mlx 0.32) servidor, batch 1 | 55,3 |
| Decode tok/s, mlx-lm 0.31 con kernels ternarios de MTPLX, en proceso | 59,9 |
| Decode tok/s con drafter DFlash 2, greedy single-stream | ~73 |
| Decode tok/s con drafter DFlash 2, respuestas de código | ~90 |
| Decode tok/s del gemelo gguf en fork de llama.cpp (mismo Mac) | 56,4 |
| Decode tok/s del gemelo gguf en RTX PRO 6000 | 137 |

Las mediciones de velocidad se realizaron en un Mac Studio M3 Ultra con GPU de 80 núcleos y 512 GB de memoria. Los números del servidor corresponden a 256 tokens generados sobre un prompt de código medidos por HTTP; los números en proceso, a 128 tokens sin servidor.

## Requisitos de hardware

- VRAM/memoria estimada: 8,6 GB para los pesos en 2,25 bits; se recomienda al menos 16 GB de memoria unificada para margen de contexto y overhead.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (Mac Studio M3 Ultra con 80 núcleos de GPU y 512 GB es la configuración medida). Para el gemelo gguf se reportan 137 tok/s en una RTX PRO 6000.
- GPU de consumo: no se han publicado mediciones en RTX 4090, 3090 u otras GPU de consumo; el paquete MLX está pensado para Apple Silicon.
- Opciones de despliegue: MTPLX (servidor compatible con OpenAI), mlx-lm 0.31 con los kernels ternarios de MTPLX, y el fork de llama.cpp de Dendrite para el gemelo gguf.
- Latencia y throughput: 55,3-59,9 tok/s en decodificación plana en M3 Ultra; ~73 tok/s con DFlash 2 en modo greedy y ~90 tok/s en código.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-XLVII-27B-MLX-2bit | 27,36 B | 2,25 bits ternarios | No disponible | No disponible | Hugging Face (MLX) |
| Ingot-XLVII-27B-Q2 (gemelo gguf) | 27,36 B | 2 bits (gguf) | No disponible | No disponible | Hugging Face (gguf) |
| prism-ml/Ternary-Bonsai-2-27B-mlx-2bit (base) | 27 B aprox. | 2 bits ternarios | No disponible | No disponible | Hugging Face (MLX) |
| Qwen3.8-27B (profesor) | 27 B aprox. | BF16 | No disponible | No disponible | No disponible en la información |

No se dispone de datos de benchmarks estándar para comparar el rendimiento de tarea entre estos modelos; la única métrica comparable es la divergencia KL frente al profesor, donde este modelo (0,08213) supera al rey anterior (0,08378).

## Limitaciones y advertencias

- La licencia no está declarada, por lo que no puede confirmarse el uso comercial; es imprescindible verificar los términos del modelo base de Prism ML y del profesor Qwen3.8-27B antes de desplegarlo en producción.
- Los idiomas soportados no están documentados; el rendimiento fuera del inglés (o de los idiomas del profesor) es desconocido.
- La cuantización ternaria a 2,25 bits introduce degradación respecto al profesor en BF16; la KL de 0,08213 cuantifica esa divergencia y puede traducirse en errores en tareas de razonamiento fino o generación de código complejo.
- El modelo no incluye cabecera de borrador MTP, por lo que decodifica un token por paso salvo que se use el drafter DFlash 2 externo.
- El layout `prism_hadamard_qwen35` no lo carga mlx-lm de forma nativa; requiere MTPLX o los kernels específicos, lo que limita la portabilidad a otros stacks.
- No se han publicado evaluaciones de sesgo, alucinación ni robustez; al ser un refinamiento de un modelo ternario, los sesgos del profesor Qwen3.8-27B probablemente se heredan.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-09; se trata de una publicación muy reciente y sin validación comunitaria independiente.
- La longitud de contexto no está especificada, lo que impide planificar cargas de trabajo con ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XLVII-27B-MLX-2bit
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-mlx-2bit
- Modelo base gguf: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Gemelo gguf: https://huggingface.co/dendriteholdings/Ingot-XLVII-27B-Q2
- Drafter especulativo DFlash 2: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2-MLX
- Servidor MTPLX: https://github.com/youssofal/mtplx
- Fork de llama.cpp de Dendrite: https://github.com/DendriteLabs/llama.cpp
