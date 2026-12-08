# dendriteholdings/Ingot-XVII-9B-MLX-2bit

## Resumen

Ingot-XVII-9B-MLX-2bit es un modelo de lenguaje de 9.410.903.280 parámetros (9,4 mil millones) cuantizado a 2 bits en formato ternario, empaquetado para Apple Silicon mediante la librería MLX. Lo publica el usuario dendriteholdings como espejo de un modelo ganador en Ingot, una subred de Bittensor en la que los mineros compiten por producir la cuantización que más se aproxima a un modelo profesor fijo. El modelo deriva de prism-ml/Ternary-Bonsai-2-9B-mlx-2bit, a su vez una versión ternaria de un modelo de 9B de la familia Qwen3.5, y añade un reajuste de los pesos no ternarios para acercarse más al profesor.

La propuesta del modelo es inusual: no busca maximizar capacidades absolutas, sino minimizar la divergencia respecto a un profesor BF16. Según la model card, el modelo alcanza un KL de 0,06968 frente al profesor, mejor que el 0,07196 del modelo que ostentaba el título en la misma evaluación. El repositorio ocupa 3,5 GB y el único archivo de pesos pesa 3,46 GB, con 2,25 bits efectivos por peso (códigos de 2 bits más escala y sesgo en fp16 cada 128 pesos).

Es relevante para desarrolladores que trabajan en Mac con Apple Silicon y necesitan ejecutar un modelo de 9B con requisitos de memoria muy reducidos, a costa de una fidelidad limitada y de un ecosistema de despliegue restringido (requiere MTPLX o el fork de llama.cpp de Dendrite, no funciona con mlx-lm estándar).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (layout prism_hadamard_qwen35, derivado de Qwen3.5-9B), con pesos ternarios cuantizados |
| Parametros totales | 9.410.903.280 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit ternario (2,25 bits por peso: códigos de 2 bits, escala fp16 y sesgo -d por bloque de 128 pesos) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX affine 2-bit); existe un gemelo en GGUF (Ingot-XVII-9B-Q2) |
| Tamano del repo | 3,5 GB (model.safetensors: 3,46 GB) |
| Modelo base | prism-ml/Ternary-Bonsai-2-9B-mlx-2bit |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo es un transformer de 9,4 mil millones de parámetros cuyos pesos se almacenan en códigos ternarios de 2 bits, con una escala fp16 y un sesgo de -d por cada bloque de 128 pesos, de modo que cada peso decodifica al mismo valor que emplea el kernel GGUF. La torre de visión, la configuración, el tokenizador y los vectores de signo de Hadamard provienen del modelo de Prism ML y no se modifican en la competición. El layout se denomina prism_hadamard_qwen35 y no es cargable por mlx-lm estándar.

El entrenamiento no es un preentrenamiento convencional: parte de Ternary-Bonsai-2-9B y un minero de la subred Ingot reajusta los pesos no ternarios para acercar la distribución de salida a la del profesor Qwen3.5-9B en BF16. La evaluación se realiza midiendo la divergencia KL por token de respuesta frente al profesor, ponderando cada dominio por su peso en la muestra. No se dispone de información sobre el volumen de datos, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y generación de código heredados del modelo base Qwen3.5-9B, sujetos a la degradación propia de una cuantización ternaria.
- Capacidad de visión potencial, ya que la torre de visión forma parte del paquete heredado de Prism ML, aunque la model card no documenta su funcionamiento en esta variante.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas (idiomas no disponibles).
- Modo thinking: no documentado.
- Inferencia en Apple Silicon mediante MTPLX con API compatible con OpenAI.

## Casos de uso

- Inferencia local en Mac con memoria unificada limitada: el modelo ocupa 3,46 GB en disco y, gracias a los 2,25 bits por peso, puede residir en equipos con 8-16 GB de memoria unificada, permitiendo ejecutar un modelo de 9B donde un BF16 equivalente no cabría.
- Experimentación con cuantización ternaria: sirve como referencia para investigadores que estudian la degradación de modelos al pasar a 2 bits y quieren medir la divergencia KL respecto a un profesor BF16.
- Evaluación de subredes Bittensor: útil para quienes analizan el funcionamiento de Ingot y quieren reproducir la métrica de fidelidad al profesor con el modelo coronado.
- Prototipado de asistentes conversacionales en local: con MTPLX se levanta una API compatible con OpenAI en el puerto 8080, lo que permite integrar el modelo en aplicaciones de chat sin depender de la nube.
- Pruebas de pipelines de generación de texto en entornos sin GPU dedicada: al ejecutarse sobre Apple Silicon, encaja en flujos de desarrollo en portátiles Mac.
- Comparación de fidelidad entre cuantizaciones: el gemelo GGUF y esta versión MLX permiten contrastar el mismo modelo en dos runtimes distintos (fork de llama.cpp de Dendrite frente a MTPLX).

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo coronado anterior (misma eval) |
|---|---|---|
| KL(profesor ‖ modelo) por token de respuesta | 0,06968 | 0,07196 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 3,5 GB para los pesos en 2 bits; el overhead de ejecución depende del runtime y de la longitud de contexto.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada suficiente; no está pensado para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en equipos Apple con 8 GB o más de memoria unificada, aunque se recomienda 16 GB para contexto largo.
- Opciones de despliegue: MTPLX (`pip install mtplx`, `mtplx serve`) como API compatible con OpenAI; el gemelo GGUF funciona en el fork de llama.cpp de Dendrite. mlx-lm estándar no carga este layout.
- Latencia y throughput: no disponibles. La model card indica que este repositorio no incluye cabeza de borrador MTP, por lo que MTPLX decodifica un token por paso (sin decodificación especulativa).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-XVII-9B-MLX-2bit | 9,41B | no disponible | 2-bit ternario (2,25 bpw) | no disponible | Hugging Face (MLX) |
| prism-ml/Ternary-Bonsai-2-9B-mlx-2bit | 9B (aproximado) | no disponible | 2-bit ternario | no disponible | Hugging Face (MLX) |
| dendriteholdings/Ingot-XVII-9B-Q2 | 9,41B (mismo modelo) | no disponible | 2-bit ternario | no disponible | Hugging Face (GGUF) |

No se dispone de datos de rendimiento comparativo frente a alternativas de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización ternaria de 2 bits degrada la fidelidad respecto al profesor: el KL de 0,06968 implica una divergencia medible en la distribución de salida, con posible pérdida de precisión en tareas de razonamiento y código.
- Riesgo de alucinación no cuantificado en la información disponible; la degradación por cuantización puede amplificarlo.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor o al modelo base.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe.
- Longitud de contexto no disponible.
- El layout prism_hadamard_qwen35 no es compatible con mlx-lm estándar; requiere MTPLX o el fork de llama.cpp de Dendrite, lo que limita las opciones de despliegue.
- Sin cabeza de borrador MTP: decodificación de un token por paso, con throughput potencialmente inferior al de variantes con decodificación especulativa.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validación comunitaria muy limitados.
- El modelo proviene de una competición de cuantización, no de un entrenamiento orientado a producto; su comportamiento en producción no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XVII-9B-MLX-2bit
- Modelo base (Prism ML, MLX): https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-mlx-2bit
- Modelo base (Prism ML, GGUF): https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
- Gemelo GGUF del mismo autor: https://huggingface.co/dendriteholdings/Ingot-XVII-9B-Q2
- MTPLX (runtime MLX con API OpenAI): https://github.com/youssofal/mtplx
- Fork de llama.cpp de Dendrite: https://github.com/DendriteLabs/llama.cpp
