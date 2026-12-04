# d9beuD/Qwen4-35B-A3B-oQ3.5h-mtp

## Resumen

Qwen4-35B-A3B-oQ3.5h-mtp es una cuantización MLX del modelo multimodal Qwen4-35B-A3B, desarrollada por el usuario d9beuD mediante la herramienta oQh (oMLX v0.8.5). El modelo base, de tipo qwen4_moe, es un transformer con mezcla de expertos (MoE) que acepta entradas de imagen y texto (pipeline image-text-to-text) y que incorpora una cabeza de predicción multi-token (MTP) para decodificación especulativa. La cuantización reduce el modelo a un tamaño efectivo de aproximadamente 4,47 bits por peso, ocupando unos 32 GB de pesos en safetensors MLX.

La relevancia de esta ficha radica en que se trata de un artefacto de cuantización muy específico: combina rotación de Hadamard (oQh) sobre las proyecciones de los expertos enrutados, calibración con matriz de importancia (imatrix) y una asignación de precisión mixta por capas (8, 6, 5, 4 y 3 bits). El resultado es un modelo que, conservando la funcionalidad del original (texto, visión y decodificación especulativa MTP), cabe en equipos Apple Silicon con memoria unificada de 48 GB o superior.

No obstante, su utilidad práctica está fuertemente condicionada por la compatibilidad: requiere oMLX v0.8.5 o superior y no funciona con mlx-lm ni mlx-vlm estándar. Además, el repositorio no incluye datos de benchmarks ni de rendimiento, y el número de parámetros reportado en safetensors (28.484.631.187) difiere del que sugiere el nombre del modelo base (35B), lo que conviene tener en cuenta al evaluarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo qwen4_moe) con cabeza MTP y codificador de visión |
| Parametros totales | 28.484.631.187 (según safetensors); el nombre del modelo base indica 35B |
| Parametros activos | No disponible (modelo MoE, pero no se especifica el número de expertos activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX oQ 3.5: 3 bits por defecto, mixta con 8, 6, 5, 4 y 3 bits; tamaño efectivo ~4,47 bits por peso; group size 64 (algunos módulos 32 o 128) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (bfloat16 para pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de tipo qwen4_moe que procesa entradas multimodales de imagen y texto. Incluye un codificador de visión, una tabla de embeddings N-gram y una cabeza de predicción multi-token (MTP) con `mtp_num_hidden_layers: 1`, que permite decodificación especulativa. La tokenización emplea el codificador de chat oficial de Qwen4 (`tokenization_qwen4.py`, `encoding_qwen4.py`, `tiktoken.model`), que requiere `trust_remote_code=True`.

La cuantización se realizó con oQh (oMLX v0.8.5) en dos fases complementarias. Primero, una calibración con matriz de importancia sobre el conjunto `oqe_code_multilingual` (1.024 muestras de 512 tokens, con recolección adaptativa de 128 a 1.024 muestras en 8 rondas), transmitiendo una capa decodificadora a la vez desde el checkpoint bf16 sin modelo proxy; se activaron 31.476 de 31.488 expertos enrutados (99,96%), quedando 12 expertos sin tokens de calibración. Segundo, una rotación de Walsh-Hadamard con signos aleatorios fijos sobre bloques de 256 canales de entrada aplicada a 120 proyecciones de expertos enrutados (`switch_mlp` gate/up/down de cada capa); las activaciones se rotan al vuelo en los kernels de oMLX, de modo que el modelo computa la misma función. El error ponderado por Hessiana de esta rotación es un 23,9% inferior al redondeo simple en los tensores rotados. El mapa de sensibilidad por capas se midió directamente sobre el checkpoint bf16.

## Capacidades

- Generación de texto y razonamiento sobre entradas de texto.
- Comprensión de imágenes (pipeline image-text-to-text) mediante el codificador de visión incluido.
- Decodificación especulativa mediante la cabeza MTP preservada, que acelera la generación en oMLX.
- Capacidades multilingües: no disponibles en la información proporcionada (el conjunto de calibración se denomina `oqe_code_multilingual`, lo que sugiere cobertura de código en varios idiomas, pero no se detalla).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac Apple Silicon: el modelo está pensado para ejecutarse en oMLX v0.8.5 o superior en equipos con al menos 48 GB de memoria unificada, lo que permite desplegar un MoE multimodal de gran tamaño sin GPU dedicada.
- Análisis de documentos con imágenes: al aceptar entradas image-text-to-text, puede emplearse para extraer información de capturas, diagramas o documentos escaneados junto con instrucciones en texto.
- Generación de código asistida: el conjunto de calibración orientado a código multilingüe sugiere un uso previsto en tareas de programación; puede integrarse en asistentes de código locales siempre que el entorno sea oMLX.
- Prototipado de investigación en cuantización: sirve como referencia para estudiar el efecto de la rotación de Hadamard y la calibración imatrix en modelos MoE multimodales, comparándolo con las variantes oQe y oQ del mismo autor.
- Evaluación comparativa de decodificación especulativa: la conservación de la cabeza MTP permite medir el impacto de la decodificación multi-token en latencia dentro de oMLX.
- Experimentación con cuantización mixta: la distribución de bits (85,2% en 4 bits, 11,5% en 3 bits, y el resto en 5, 6 y 8 bits) permite analizar el compromiso entre tamaño y calidad en un modelo de ~32 GB.
- Despliegue de asistentes multimodales sin conexión: al ser un artefacto local con licencia Apache 2.0, puede usarse en entornos aislados donde no se permite enviar datos a servicios en la nube, sujeto a la compatibilidad con oMLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una métrica interna de cuantización: el error ponderado por Hessiana de la rotación de Hadamard es un 23,9% inferior al redondeo simple sobre los tensores rotados. No se ofrecen datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 32 GB de pesos; se recomienda un Mac con más de 32 GB de memoria unificada, por ejemplo 48 GB.
- GPU recomendadas: no aplica GPU dedicada; el formato MLX está orientado a Apple Silicon (series M). No se especifican modelos concretos de chip.
- Cabe en GPU de consumo: no en el sentido habitual (NVIDIA/AMD); requiere Apple Silicon con memoria unificada suficiente.
- Opciones de despliegue: exclusivamente oMLX v0.8.5 o superior, que sirve `qwen4_moe` mediante su motor Qwen4 (texto, imagen y decodificación especulativa MTP). mlx-lm y mlx-vlm estándar no soportan esta arquitectura; otros cargadores rechazan los tensores oQh (`.oqh_scales`, `.oqh_signs`) por diseño.
- Latencia y throughput: no disponibles. La model card advierte que, en oMLX v0.8.5, los tensores oQh aún no usan los kernels fusionados de decodificación MoE, por lo que la decodificación puede ser algo más lenta que la variante oQe del mismo nivel.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d9beuD/Qwen4-35B-A3B-oQ3.5h-mtp (este) | 28,48B (safetensors) | No disponible | MLX oQ 3.5 con rotación Hadamard, ~4,47 bits/peso, 32 GB | Apache 2.0 | Hugging Face, requiere oMLX v0.8.5+ |
| d9beuD/Qwen4-35B-A3B-oQ3.5e-mtp | Mismo tamaño que este | No disponible | MLX oQ 3.5 sin rotación, ~32 GB | Apache 2.0 | Hugging Face, oMLX |
| d9beuD/Qwen4-35B-A3B-oQ3.5-mtp | No disponible | No disponible | MLX oQ 3.5 estándar | Apache 2.0 | Hugging Face, oMLX |
| Qwen/Qwen4-35B-A3B (base) | 35B (según nombre) | No disponible | bf16 sin cuantizar | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo autor y al modelo base, ya que la información proporcionada no incluye otros modelos de la misma categoría con datos verificables. No se dispone de métricas de rendimiento para comparar calidad entre variantes.

## Limitaciones y advertencias

- Compatibilidad muy restringida: solo funciona en oMLX v0.8.5 o superior; mlx-lm, mlx-vlm y otros cargadores no soportan la arquitectura qwen4_moe ni los tensores oQh.
- Requiere `trust_remote_code=True` para cargar el tokenizador oficial de Qwen4, lo que implica ejecutar código personalizado del repositorio.
- Los kernels oQh no usan todavía los kernels fusionados de decodificación MoE en oMLX v0.8.5, lo que puede reducir el throughput frente a la variante oQe.
- Discrepancia en el recuento de parámetros: safetensors reporta 28,48B mientras el nombre del modelo base indica 35B; conviene verificar antes de dimensionar el hardware.
- No hay datos publicados de benchmarks, evaluación de calidad tras la cuantización, sesgos, tasas de alucinación ni cobertura de idiomas.
- La cuantización a ~4,47 bits por peso, con un 11,5% de parámetros en 3 bits, puede degradar la calidad en tareas sensibles; no se aportan métricas que lo cuantifiquen.
- Doce expertos enrutados no recibieron tokens de calibración, lo que podría afectar a su precisión en dominios poco representados en el conjunto `oqe_code_multilingual`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.
- Licencia Apache 2.0 heredada del modelo base, que permite uso comercial, pero la viabilidad práctica queda limitada por la dependencia de oMLX y del hardware Apple Silicon.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ3.5h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante oQe (mismo tamaño, sin rotación): https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ3.5e-mtp
- Variante oQ estándar: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ3.5-mtp
- Herramienta oQh / oMLX: https://github.com/jundot/omlx
- Informe de calibración imatrix: `oq_imatrix_report.json` (incluido en el repositorio)
- Documentación del tokenizador: `README-tokenizer.md` (incluido en el repositorio)
- Plantilla de chat y tokenizador rápido de compatibilidad: carpeta `tokenizer-compat/` del repositorio
