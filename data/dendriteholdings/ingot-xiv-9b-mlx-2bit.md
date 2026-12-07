# dendriteholdings/Ingot-XIV-9B-MLX-2bit

## Resumen

Ingot-XIV-9B-MLX-2bit es un modelo de lenguaje de 9.410.903.280 parametros (aproximadamente 9,4 mil millones) publicado por dendriteholdings como espejo publico de una submission ganadora en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo maestro fijo y el validador premia la copia que mas se aproxima a el. El modelo parte de Prism ML Ternary Bonsai 2 9B, un modelo ternario de la familia Qwen3.5, cuyos pesos el minero reajusto para acercarlos mas al profesor Qwen3.5-9B. Esta version concreta es el empaquetado MLX, pensado para Apple Silicon, del mismo conjunto de pesos ternarios que su gemelo GGUF.

La relevancia del modelo es doble. Por un lado, demuestra una via de compresion agresiva: cada bloque de 128 pesos conserva codigos ternarios con una escala fp16, lo que da 2,25 bits por peso y un fichero de solo 3,46 GB para un modelo de 9,4 mil millones de parametros. Por otro, es un ejemplo de entrenamiento competitivo descentralizado: el ajuste fino se evaluo midiendo la divergencia KL frente a las distribuciones del profesor BF16, y la version ganadora obtuvo KL 0,07799 frente al 0,08080 del modelo que destrono.

El modelo se distribuye con la libreria mlx y el layout propietario `prism_hadamard_qwen35`, que mlx-lm no carga de forma nativa; requiere MTPLX para servirlo como API compatible con OpenAI. No se han publicado datos de licencia, idiomas ni benchmarks estandar en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (base Ternary Bonsai 2 9B), pesos ternarios con escala fp16 por bloque de 128 pesos; layout `prism_hadamard_qwen35` |
| Parametros totales | 9.410.903.280 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit ternario con escala y bias fp16 por cada 128 pesos (2,25 bits por peso) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX affine 2-bit); existe un gemelo GGUF en otro repositorio |

## Arquitectura y entrenamiento

La arquitectura es un transformer derivado de Qwen3.5-9B, destilado y cuantizado a representacion ternaria por Prism ML en su modelo Ternary Bonsai 2 9B. Sobre esa base, el minero de Ingot reajusto los pesos no ternarios para acercar el comportamiento del modelo al del profesor Qwen3.5-9B en BF16. La cuantizacion mantiene, por cada bloque de 128 pesos, los codigos ternarios y una escala fp16, de modo que cada peso decodifica al mismo valor numerico que usa el kernel GGUF original. La torre de vision, la configuracion, el tokenizer y los vectores de signo de Hadamard proceden del modelo base de Prism y no los modifica la competicion.

El criterio de seleccion del modelo ganador fue la divergencia KL media, por token de respuesta, entre las distribuciones del siguiente token del profesor BF16 y las del candidato, ponderada por la cuota de cada dominio en el conjunto de evaluacion. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El repositorio no incluye cabecera de borrador MTP, por lo que la decodificacion avanza un token por paso.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado `text-generation` y la etiqueta `conversational`.
- Razonamiento y codigo heredados de la familia Qwen3.5, aunque no se documentan resultados especificos.
- Capacidad de vision: la model card menciona explicitamente una torre de vision procedente del modelo base de Prism.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo esta empaquetado en MLX y ocupa 3,46 GB, por lo que puede ejecutarse en Macs con memoria unificada de gama alta sin GPU dedicada, sirviendose mediante MTPLX como API compatible con OpenAI.
- Prototipado de asistentes conversacionales en portatiles: al caber en memoria de un solo equipo, permite iterar sobre prompts y flujos conversacionales sin infraestructura cloud.
- Investigacion sobre cuantizacion ternaria: sirve como referencia reproducible para estudiar la degradacion de un modelo de 9,4 mil millones de parametros comprimido a 2,25 bits por peso, comparando su KL frente al profesor.
- Evaluacion de destilacion y ajuste fino competitivo: util para replicar el criterio de seleccion por divergencia KL y comparar variantes de mineros en el subnet Ingot.
- Despliegue de bajo consumo en entornos con restricciones de memoria: el tamano del fichero permite cargar el modelo en dispositivos con 8-16 GB de memoria unificada, aunque con latencia mayor al decodificar un token por paso.
- Tareas de vision y texto combinadas: la presencia de torre de vision habilita experimentos de descripcion de imagenes o respuesta a preguntas visuales, siempre que se valide el comportamiento real del modelo.
- Baseline para pipelines de Bittensor: los mineros pueden usarlo como punto de partida para generar nuevas submissions y medir su KL frente al profesor.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo destronado (king) |
|---|---|---|
| KL(profesor ‖ modelo) en la evaluacion ganadora | 0,07799 | 0,08080 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 3,46 GB solo para los pesos; hay que sumar la memoria del runtime MLX y del contexto, por lo que en la practica conviene disponer de al menos 8 GB.
- GPU recomendadas: Apple Silicon con memoria unificada (series M1 Pro/Max en adelante, M2/M3/M4); no se documenta soporte para GPU NVIDIA o AMD en esta version MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 8 GB o mas de memoria unificada; el gemelo GGUF esta pensado para el fork de llama.cpp de Dendrite.
- Opciones de despliegue: MTPLX (`mtplx serve`) como API compatible con OpenAI; mlx-lm no carga el layout `prism_hadamard_qwen35`. Para el gemelo GGUF, el fork de llama.cpp de Dendrite.
- Latencia y throughput: no disponibles; la model card indica que, al no incluir cabecera MTP, la decodificacion es de un token por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-XIV-9B-MLX-2bit | 9,41 mil millones | no disponible | 2-bit ternario (2,25 bpw) | no disponible | Hugging Face (MLX) |
| dendriteholdings/Ingot-XIV-9B-Q2 | no disponible | no disponible | 2-bit (GGUF) | no disponible | Hugging Face (GGUF) |
| prism-ml/Ternary-Bonsai-2-9B-mlx-2bit | no disponible | no disponible | 2-bit ternario | no disponible | Hugging Face (MLX) |
| Qwen3.5-9B (profesor) | aproximadamente 9 mil millones | no disponible | BF16 | no disponible | no disponible |

No se dispone de datos de rendimiento comparables mas alla del KL frente al profesor.

## Limitaciones y advertencias

- La cuantizacion ternaria a 2,25 bits por peso introduce degradacion respecto al profesor BF16; el KL de 0,07799 cuantifica esa distancia y no es cero.
- Riesgo de alucinacion: no se documenta ningun mecanismo de mitigacion ni evaluacion de veracidad.
- Idiomas soportados no declarados; no se puede garantizar un comportamiento correcto fuera del ingles o del castellano sin validacion previa.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribucion; conviene contactar con el autor antes de usarlo en produccion.
- El layout `prism_hadamard_qwen35` no es compatible con mlx-lm; requiere MTPLX o el fork de llama.cpp, lo que limita las opciones de despliegue y el soporte de la comunidad.
- Sin cabecera MTP, la decodificacion es de un token por paso, lo que reduce el throughput frente a variantes con decodificacion especulativa.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion independiente.
- El ajuste fino se realizo contra un profesor concreto (Qwen3.5-9B); el comportamiento fuera de la distribucion de evaluacion del subnet no esta caracterizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XIV-9B-MLX-2bit
- Gemelo GGUF: https://huggingface.co/dendriteholdings/Ingot-XIV-9B-Q2
- Modelo base (GGUF): https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
- Modelo base (MLX): https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-mlx-2bit
- Runtime MTPLX: https://github.com/youssofal/mtplx
- Fork de llama.cpp de Dendrite: https://github.com/DendriteLabs/llama.cpp
