# allenai/olmicro-2.7b-base

## Resumen

Olmicro 2.7B Base es el modelo de mayor tamano de la familia Olmicro, una suite de cinco modelos base de lenguaje desarrollada por el Allen Institute for AI (Ai2). Todos los modelos de la familia comparten una misma arquitectura hibrida, una misma mezcla de datos y una misma receta de entrenamiento, lo que la convierte en un banco de pruebas controlado para investigacion en modelado de lenguaje. El modelo esta disenado como base (no instruido) y su proposito principal es servir de plataforma reproducible para experimentacion, no como asistente listo para produccion.

La arquitectura intercala capas de Gated DeltaNet (un mecanismo de atencion lineal con estado recurrente) y capas de atencion completa en una proporcion 4:1, sin codificacion posicional explicita. El modelo tiene 2.688.613.632 parametros totales (2.53B no-embedding), 30 capas y una longitud de contexto de 65.536 tokens. Se entrena sobre Dolma 3 con un total de 5.27T tokens repartidos en tres etapas: preentrenamiento, mid-training y extension de contexto largo.

Su relevancia actual radica en la apertura completa: pesos en Hugging Face, 638 checkpoints intermedios accesibles como ramas, estado completo de entrenamiento (incluido optimizador) en un bucket publico y codigo para reproducir el preentrenamiento. Todo ello bajo licencia Apache 2.0, lo que facilita su uso comercial y su estudio academico sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet + atencion completa en proporcion 4:1, sin codificacion posicional |
| Parametros totales | 2.688.613.632 (2.69B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en bfloat16; el repo usa safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); checkpoints Olmo-core con estado de optimizador en bucket aparte |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida que intercala 24 capas de Gated DeltaNet y 6 capas de atencion completa (30 capas en total) con una proporcion 4:1. La dimension de cabeza es 128, el hidden size es 1.536, hay 16 cabezas de query y 8 de key-value, y la capa feed-forward tiene un tamano oculto de 12.288. Una caracteristica destacable es la ausencia de codificacion posicional explicita, lo que junto al uso de Gated DeltaNet reduce el coste del cache KV a 24 KiB por token en 16 bits. El modelo requiere el paquete `flash-linear-attention` para usar los kernels rapidos de Gated DeltaNet; sin el, cae a una ruta PyTorch mucho mas lenta.

El entrenamiento se divide en tres etapas. El preentrenamiento usa Dolma 3 (`allenai/dolma3_mix-6T`) con 5.07T tokens y secuencias de 8.192 tokens. El mid-training usa Dolma 3 Dolmino (`allenai/dolma3_dolmino_mix-100B-1025`) con 100B tokens a 8.192 tokens. La extension de contexto largo usa Dolma 3 Longmino (`allenai/dolma3_longmino_mix-50B-1025`) con 100B tokens a 65.536 tokens. En total, 5.27T tokens y 8,0 × 10^22 FLOPs (6ND). El modelo se entrena con aproximadamente 2.000 tokens por parametro no-embedding en preentrenamiento, unas 100 veces la cantidad optima segun Chinchilla. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion; se trata de un modelo base sin ajuste de seguridad.

## Capacidades

- Generacion de texto autoregresiva en ingles, como modelo base sin instrucciones.
- Razonamiento y modelado de lenguaje general derivado del preentrenamiento a gran escala (5.27T tokens).
- Capacidad de contexto largo: ventana de 65.536 tokens, entrenada explicitamente en la etapa de extension.
- Soporte de tool calling / function calling: no disponible (modelo base, sin ajuste para ello).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa (modelo base).
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: ninguna declarada (sin thinking mode, vision ni audio).
- Uso como base para fine-tuning e investigacion: es su proposito principal declarado.

## Casos de uso

- Investigacion en arquitecturas hibridas: el modelo permite estudiar el comportamiento de Gated DeltaNet frente a atencion completa en una proporcion 4:1, con checkpoints intermedios para analizar la evolucion del entrenamiento.
- Reproduccion de experimentos: al publicarse el codigo, los datos y el estado completo de entrenamiento (incluido optimizador), se puede reanudar o replicar el preentrenamiento para validar resultados academicos.
- Fine-tuning especifico de dominio en ingles: su licencia Apache 2.0 y su tamano de 2.7B permiten ajustarlo en una unica GPU para tareas como clasificacion, extraccion o generacion especializada.
- Procesamiento de documentos largos: con 65.536 tokens de contexto y un cache KV de solo 24 KiB por token, es adecuado para resumir o analizar contratos, informes o articulos extensos en ingles.
- Base para modelos instruidos: sirve como punto de partida para aplicar SFT y DPO y construir asistentes conversacionales, dado que no incorpora alineacion.
- Despliegue en entornos con recursos limitados: sus 2.7B parametros y su bajo coste de cache KV lo hacen viable en GPUs de consumo para inferencia y prototipado.
- Evaluacion comparativa de recetas de entrenamiento: al compartir receta con los otros cuatro tamanos de la familia, permite estudiar el escalado de 275M a 2.7B con variables controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que Olmicro rinde de forma competitiva con modelos abiertos de tamano similar usando menos computo de entrenamiento, y enlaza a un bucket de evaluaciones (`allenai/olmicro-evaluations`), pero no se incluyen cifras concretas (MMLU, HumanEval, GSM8K, etc.) en los datos proporcionados. Tampoco se ofrecen resultados numericos de la evaluacion de seguridad mas alla de la descripcion cualitativa de las metricas (BBQ, Do-Anything-Now, HarmBench, StrongReject, WildJailbreak, WildGuard, XSTest, WMDP).

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 5,4 GB solo para pesos (2.69B × 2 bytes), mas cache KV y activaciones. Con cuantizacion a 8 bits rondaria los 2,7 GB y a 4 bits los 1,4 GB, aunque la model card no publica recetas de cuantizacion.
- Cache KV: 24 KiB por token en 16 bits, lo que a 65.536 tokens supone unos 1,5 GiB adicionales por secuencia.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, cabe en GPUs de consumo como RTX 3090, RTX 4090 o superiores en bfloat16; para contexto completo conviene margen adicional de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB o mas segun cuantizacion y longitud de contexto.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), vLLM mediante los plugins del repositorio de codigo, y carga sin `trust_remote_code` usando dichos plugins. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. Se recomienda instalar `flash-linear-attention==0.5.2` para usar los kernels rapidos; sin el, el rendimiento cae notablemente por la ruta PyTorch.
- Dependencias: `torch==2.11.0`, `transformers>=5.12,<5.16`, `flash-linear-attention==0.5.2`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, dentro de la propia familia Olmicro existen los tamanos 275M, 450M, 810M y 1.4B, que comparten arquitectura, datos y receta, y que permiten comparar el escalado. Para alternativas externas de tamano similar (por ejemplo, modelos abiertos de 1-3B parametros), la comparativa queda como "no disponible" al no contar con cifras verificables en los datos facilitados.

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones ni alineacion: no responde de forma conversacional ni sigue instrucciones de manera fiable sin fine-tuning.
- No incorpora ajuste de seguridad; la model card advierte explicitamente que las puntuaciones de seguridad son una linea base y no indican que el modelo sea seguro para desplegar.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado tasas concretas.
- Sesgos sociales: se evalua con BBQ, pero no se ofrecen resultados numericos en la informacion disponible.
- Soporte unicamente de ingles; el uso en castellano u otros idiomas no esta garantizado.
- Requiere `trust_remote_code=True` para cargarse con transformers, lo que implica ejecutar codigo del autor; existe una alternativa mediante plugins para evitarlo.
- Dependencia de `flash-linear-attention` para un rendimiento aceptable; sin ella la inferencia es mucho mas lenta.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo base sin alineacion, el desarrollador asume la responsabilidad de cualquier ajuste y salvaguarda.
- El repositorio ocupa 3.430,7 GB, lo que refleja la presencia de numerosos checkpoints intermedios; conviene descargar solo la revision necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/olmicro-2.7b-base
- Paper: https://allenai.org/papers/olmicro
- Codigo: https://github.com/allenai/olmicro
- Coleccion Olmicro: https://huggingface.co/collections/allenai/olmicro-6afa148b120d5e7cae0286e1
- Checkpoints de entrenamiento: https://huggingface.co/buckets/allenai/olmicro-2.7b-base
- Evaluaciones: https://huggingface.co/buckets/allenai/olmicro-evaluations
- Dataset Dolma 3: https://huggingface.co/datasets/allenai/dolma3_mix-6T
- Dataset Dolma 3 Dolmino: https://huggingface.co/datasets/allenai/dolma3_dolmino_mix-100B-1025
- Dataset Dolma 3 Longmino: https://huggingface.co/datasets/allenai/dolma3_longmino_mix-50B-1025
