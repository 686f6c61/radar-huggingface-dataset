# dendriteholdings/Ingot-XXI-9B-MLX-2bit

## Resumen

Ingot-XXI-9B-MLX-2bit es un modelo de lenguaje de 9.410.903.280 parametros publicado por dendriteholdings, un mirror publico de una submission ganadora en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo maestro fijo y el validador corona la copia que mas se aproxima a el. El modelo parte de Prism ML Ternary Bonsai 2 9B y aplica un reajuste de pesos sobre los mismos codigos ternarios para acercarlo al maestro Qwen3.5-9B.

La relevancia del modelo es fundamentalmente experimental: demuestra una metodologia de cuantizacion competitiva (codigos ternarios de 2 bits con escala fp16 cada 128 pesos) empaquetada para Apple Silicon mediante el layout `prism_hadamard_qwen35` y la libreria MLX. No es un modelo de proposito general pensado para produccion, sino un artefacto de investigacion sobre compresion extrema y fidelidad al maestro.

El repo ocupa 3.46 GB en un unico `model.safetensors` con 2.25 bits por peso efectivos. No se dispone de informacion sobre licencia, idiomas soportados ni benchmarks estandar en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B via Prism Ternary Bonsai 2), con layout `prism_hadamard_qwen35` |
| Parametros totales | 9.410.903.280 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria 2-bit (codigos ternarios + escala fp16 y bias por bloque de 128 pesos; 2.25 bits por peso) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX affine 2-bit); existe un gemelo en GGUF en el repo Ingot-XXI-9B-Q2 |
| Tamano del repo | 3.46 GB |
| Modelo base | prism-ml/Ternary-Bonsai-2-9B-mlx-2bit (finetune) |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Prism ML Ternary Bonsai 2 9B, a su vez derivada de Qwen3.5-9B. La innovacion central es la representacion ternaria: cada bloque de 128 pesos conserva sus codigos ternarios y una escala fp16 con bias igual a menos la escala, de forma que cada peso decodifica al mismo valor numerico que usa el kernel GGUF. El pack MLX convierte la submission del minero sin perdida, mapeando esos valores a affine 2-bit de MLX.

El proceso de "entrenamiento" en este caso es el refinamiento realizado por el minero (hotkey `5EHe4d6ZLFNZLeqNndKaxRjsqntNWTjKcwZCa82PEG5wLkTR`, uid 227) sobre los pesos de Bonsai 2 para acercarlos al maestro Qwen3.5-9B, medido por divergencia KL de las distribuciones del siguiente token. La torre de vision, la configuracion, el tokenizer y los vectores de signo de Hadamard provienen intactos de Prism ML y no se modifican en la competicion. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo heredados del maestro Qwen3.5-9B, sujetos a la degradacion propia de la cuantizacion ternaria.
- Capacidades de vision potenciales por la torre de vision heredada de Prism, aunque no se documenta su estado tras el reajuste.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explicito de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles en la informacion proporcionada.
- No se menciona modo thinking ni etiquetas think en la model card.

## Casos de uso

- Investigacion en cuantizacion extrema: servir como referencia reproducible de un pipeline ternario de 2 bits con fidelidad medida por KL frente al maestro, util para comparar tecnicas de compresion.
- Despliegue en Apple Silicon con memoria unificada limitada: con 3.46 GB de pesos, cabe en Macs con 8 GB o mas, permitiendo inferencia local de un modelo de 9B en hardware de consumo.
- Experimentos de destilacion y ajuste fino: el par (maestro Qwen3.5-9B, copia ternaria) sirve para estudiar hasta donde llega la fidelidad con 2.25 bits por peso.
- Evaluacion de fidelidad de distribuciones: usar la metrica KL documentada (0.06329) como baseline en estudios de cuantizacion post-entrenamiento.
- Prototipado de APIs compatibles con OpenAI en local: MTPLX expone el modelo como endpoint OpenAI-compatible, util para pruebas de integracion sin coste de GPU en cloud.
- Reproduccion de competiciones descentralizadas: validar el flujo de Ingot (subnet de Bittensor) y comparar submissions de mineros sobre el mismo maestro.

## Benchmarks y rendimiento

La unica metrica publicada es la divergencia KL por token de respuesta frente al maestro BF16, ponderada por dominio:

| Metrica | Este modelo | El "king" que supero |
|---|---|---|
| KL(maestro ‖ modelo) | 0.06329 | 0.06556 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 3.46 GB solo para pesos en 2-bit; el overhead de MLX y del contexto anade memoria adicional no cuantificada en la documentacion.
- Cabe en GPU de consumo con 8 GB o mas (RTX 3060 Ti, RTX 4060, etc.) y en Apple Silicon con memoria unificada de 8 GB en adelante.
- GPU recomendadas para mayor throughput: no disponibles; el modelo esta empaquetado especificamente para Apple Silicon (MLX).
- Despliegue: MTPLX (`pip install mtplx`, `mtplx serve --model ... --generation-mode ar`) como API compatible con OpenAI. El gemelo GGUF funciona en el fork de llama.cpp de Dendrite.
- No carga en mlx-lm estandar por el layout `prism_hadamard_qwen35`.
- Latencia y throughput: no disponibles. El repo no incluye cabeza draft MTP, por lo que MTPLX decodifica un token por paso (sin decodificacion especulativa).

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-XXI-9B-MLX-2bit | 9.41B | Ternaria 2-bit (2.25 bpw) | no disponible | no disponible | Hugging Face (MLX) |
| prism-ml/Ternary-Bonsai-2-9B-mlx-2bit | ~9B | Ternaria 2-bit | no disponible | no disponible | Hugging Face |
| dendriteholdings/Ingot-XXI-9B-Q2 | 9.41B | Ternaria 2-bit (GGUF) | no disponible | no disponible | Hugging Face |
| Qwen3.5-9B (maestro) | ~9B | BF16 | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Cuantizacion ternaria agresiva: la fidelidad al maestro es alta pero no perfecta (KL 0.06329), con degradacion esperable en tareas sensibles a precision como matematicas o codigo complejo.
- Sin datos de licencia: no se puede confirmar el uso comercial; verificar la licencia del modelo base (Prism Ternary Bonsai 2) antes de cualquier despliegue productivo.
- Sin informacion sobre idiomas: no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion inherente a los modelos de 9B, agravado por la cuantizacion de 2 bits.
- Dependencia de tooling no estandar: requiere MTPLX o el fork de llama.cpp de Dendrite; no funciona en mlx-lm ni en vLLM/TGI convencionales.
- Sin cabeza draft MTP: no hay decodificacion especulativa, lo que limita el throughput.
- Artefacto de competicion: su proposito principal es la fidelidad al maestro en el subnet Ingot, no el rendimiento en tareas de usuario final.
- Sin benchmarks estandar publicados: la unica metrica es KL frente al maestro, insuficiente para estimar calidad en tareas concretas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XXI-9B-MLX-2bit
- Gemelo GGUF: https://huggingface.co/dendriteholdings/Ingot-XXI-9B-Q2
- Modelo base Prism ML: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-mlx-2bit
- Prism ML Ternary Bonsai 2 (GGUF): https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
- MTPLX (runtime MLX): https://github.com/youssofal/mtplx
- Fork de llama.cpp de Dendrite: https://github.com/DendriteLabs/llama.cpp
