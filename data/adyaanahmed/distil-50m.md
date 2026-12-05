# adyaanahmed/distil-50m

## Resumen

distil-50m es un modelo de lenguaje decoder-only de 51,5 millones de parámetros entrenado desde cero mediante destilación de conocimiento por el usuario adyaanahmed. El profesor es Qwen2.5-0.5B, un modelo aproximadamente diez veces mayor, y el alumno ve alrededor de 1.000 millones de tokens (unas 19 tokens por parámetro), seguido de un breve ajuste por instrucciones destilado de Qwen2.5-0.5B-Instruct. Todo el entrenamiento se realizó en 2 GPU Tesla T4 del nivel gratuito de Kaggle, con un coste total de 66,2 GPU-horas.

El modelo emplea una arquitectura transformer de tipo "profunda y estrecha" al estilo MobileLLM: 18 capas con una anchura de 512, atención de consultas agrupadas (GQA) con 8 cabezas de consulta y 2 de clave/valor, FFN SwiGLU con tamaño oculto 1280, normalización RMSNorm, codificación posicional RoPE y embeddings factorizados y atados. La longitud de contexto es de solo 512 tokens y el vocabulario de 32.768 entradas es un subconjunto del de Qwen2.5, reutilizando su tokenizador mediante un mapa de identificadores.

Se trata de un proyecto de investigación y aprendizaje, no de un modelo de producción. Es fluido en inglés, pero inventa hechos con frecuencia y no puede realizar aritmética ni razonamiento complejo. Su interés radica en demostrar que la destilación de conocimiento desde un profesor modesto (0,5B) mejora de forma medible a un alumno muy pequeño en comparación con un entrenamiento con entropía cruzada pura, y en hacerlo con un presupuesto de hardware mínimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso, estilo MobileLLM (profundo y estrecho), GQA, SwiGLU, RoPE, RMSNorm |
| Parametros totales | 51.532.544 (47,2M en bloques transformer, 4,3M en embeddings) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos fp16; el autor no documenta GGUF ni otras cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp16, 99 MB por checkpoint) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 18 capas con d_model 512, diseñado con una relación profundidad/anchura propia de MobileLLM. La atención usa GQA con 8 cabezas de consulta y 2 de clave/valor, dimensión de cabeza 64 y QK-norm por cabeza, lo que reduce la caché KV a 9 KB por token en fp16 (4,5 MB para el contexto completo de 512 tokens) y el coste computacional a unos 0,1 GFLOPs por token generado. La FFN es SwiGLU con tamaño oculto 1280, y los embeddings están factorizados (32.768 x 128) y atados, proyectados hacia arriba hasta 512. El vocabulario es un subconjunto de 32.767 tokens de Qwen2.5 más un token UNK, gestionado mediante `vocab.json`.

El preentrenamiento usa una pérdida de destilación de `0,7 x T^2 x KL(profesor || alumno) + 0,3 x entropía cruzada` con T = 1, restringiendo los logits del profesor al subconjunto de vocabulario del alumno. Los datos son aproximadamente 1.020 millones de tokens: un 64 % de Cosmopedia v2 (texto sintético estilo libro de texto) y un 36 % de FineWeb-Edu (puntuación educativa igual o superior a 3); se vieron 0,98B tokens, cerca de una época. El optimizador es Muon para los pesos 2-D del transformer y AdamW para el resto, con tasa de aprendizaje máxima 1,5e-3, 400 pasos de calentamiento, una fase plana y una decadencia 1-sqrt en el 20 % final. Se realizaron 15.000 pasos de 65.536 tokens en fp16 con escalado de pérdida y DDP en 2 GPU.

El ajuste por instrucciones consistió en 3.996 pasos sobre los primeros turnos de 150.000 ejemplos de smol-smoltalk, con la pérdida destilada de Qwen2.5-0.5B-Instruct (alpha 0,5). El coste total fue de 60,5 GPU-horas de T4 para el preentrenamiento y 5,7 para el ajuste por instrucciones, es decir, 66,2 GPU-horas en total, repartidas en varias sesiones de Kaggle con reanudación desde checkpoint. Un experimento de control con un modelo gemelo entrenado sin profesor (misma semilla, datos, pasos y optimizador) muestra que la destilación mejora en las cuatro pruebas de referencia y en texto retenido, a cambio de triplicar el cómputo (66,2 frente a 22,3 GPU-horas).

## Capacidades

- Generación de texto en inglés con fluidez estilística, especialmente en dominios educativos y de texto tipo libro de texto.
- Continuación de texto sin formato (checkpoint `student_pretrained`).
- Conversación de un solo turno con el formato de prompt `### Question:\n{query}\n\n### Answer:\n` (checkpoint `student_chat`).
- Conocimiento factual limitado y poco fiable: responde con la forma correcta pero inventa detalles.
- Sin capacidad de aritmética ni de razonamiento de múltiples pasos (HellaSwag cercano al azar).
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Sin capacidades de visión ni audio.
- Sin modo de razonamiento explícito ni etiquetas think.
- Multilingüismo nulo: solo inglés; el texto fuera de los 32.767 tokens conservados se descarta como UNK.

## Casos de uso

- Investigación sobre destilación de conocimiento: el modelo sirve como caso de estudio reproducible de destilación desde un profesor de 0,5B a un alumno de 51,5M, con un modelo de control sin profesor publicado para comparar el efecto de la señal del docente en pruebas y en bits por byte.
- Docencia y experimentación con arquitecturas pequeñas: su diseño profundo y estrecho con GQA, embeddings factorizados y Muon permite estudiar el impacto de cada decisión arquitectónica en un presupuesto de 2 GPU T4.
- Generación de texto educativo sintético de estilo libro de texto: al haberse entrenado mayoritariamente con Cosmopedia v2, puede producir párrafos con registro enciclopédico para prototipos de relleno o aumento de datos, siempre con revisión humana.
- Pruebas de pipelines de inferencia en CPU: el script `chat_local.py` y los 99 MB en fp16 permiten validar flujos de tokenización, streaming y decodificación en hardware muy limitado.
- Experimentos de eficiencia de caché KV: sus 9 KB por token en fp16 (4,5 MB para 512 tokens) lo hacen útil para medir el ahorro de GQA frente a atención multi-cabeza completa en entornos con memoria restringida.
- Demostraciones de ajuste por instrucciones destilado: el checkpoint `student_chat` ilustra cómo un ajuste breve (3.996 pasos) sobre smol-smoltalk transfiere el estilo conversacional del profesor sin apenas conservar su conocimiento factual.
- Evaluación de robustez y alucinación en modelos minúsculos: sirve como línea base extrema para estudiar cómo degradan las métricas de fidelidad factual al reducir el tamaño en dos órdenes de magnitud.

## Benchmarks y rendimiento

Resultados de bits por byte en conjuntos retenidos (menor es mejor; comparables entre tokenizadores):

| Conjunto | Alumno | Profesor (Qwen2.5-0.5B) | Alumno / profesor |
|---|---|---|---|
| Cosmopedia | 0,666 | 0,572 | 1,16x |
| FineWeb-Edu | 1,078 | 0,835 | 1,29x |
| WikiText (fuera de dominio) | 1,270 | 0,905 | 1,40x |

Acuerdo con la predicción top-1 del profesor: 66 % (Cosmopedia), 60 % (FineWeb-Edu), 57 % (WikiText).

Pruebas zero-shot con 1.000 ejemplos cada una (margen aproximado de más o menos 1,5 puntos):

| Benchmark | Base (preentrenado) | Chat (tras SFT) | Azar |
|---|---|---|---|
| ARC-Easy (acc_norm) | 45,1 | 41,9 | 25 |
| SciQ (acc) | 67,4 | 62,0 | 25 |
| HellaSwag (acc_norm) | 30,6 | 29,6 | 25 |
| LAMBADA (acc) | 23,0 | 16,3 | 0 |

Comparación con el gemelo sin profesor (modelos base): ARC-Easy 45,1 frente a 42,8; SciQ 67,4 frente a 62,8; HellaSwag 30,6 frente a 28,4; LAMBADA 23,0 frente a 20,9; FineWeb-Edu 1,078 frente a 1,117 bits por byte; WikiText 1,270 frente a 1,325 bits por byte. El modelo sin profesor es ligeramente mejor en el dominio de entrenamiento (Cosmopedia 0,655 frente a 0,666). El autor advierte que hay una sola ejecución por rama, por lo que las diferencias pequeñas son indicativas. La exportación a fp16 cambia la entropía cruzada retenida en menos de 0,0001 respecto al checkpoint fp32.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 99 MB de pesos en fp16 más la caché KV (4,5 MB para el contexto completo de 512 tokens) y las activaciones; cabe holgadamente en cualquier GPU con 1 GB o más.
- GPU recomendadas: cualquier GPU moderna sirve; el autor entrenó en 2 Tesla T4 de Kaggle. Para inferencia, una T4, una RTX 3060 o incluso CPU son suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con al menos 1 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: el autor proporciona `chat_local.py` (PyTorch + safetensors + tokenizers, con salida en streaming y ejecución en CPU). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni pesos en GGUF.
- Latencia y throughput estimados: no disponibles. El autor solo indica el coste computacional de unos 0,1 GFLOPs por token generado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| distil-50m | 51,5M | 512 | Apache 2.0 | Destilado de Qwen2.5-0.5B; solo inglés; ARC-Easy 45,1, SciQ 67,4, HellaSwag 30,6, LAMBADA 23,0 |
| distil-50m-no-teacher | 51,5M (misma arquitectura) | 512 | Apache 2.0 | Control sin destilación; ARC-Easy 42,8, SciQ 62,8, HellaSwag 28,4, LAMBADA 20,9 |
| Qwen2.5-0.5B (profesor) | 0,5B | 32.768 | Apache 2.0 | Multilingüe, con tool calling; bits por byte 0,572 en Cosmopedia y 0,835 en FineWeb-Edu |
| MobileLLM (referencia arquitectónica) | 125M-1,5B | no disponible | no disponible | Inspiración del diseño profundo y estrecho; sin datos comparativos en la información disponible |

No se dispone de datos de benchmarks de otros modelos de 50M en la información proporcionada para una comparación más amplia.

## Limitaciones y advertencias

- Hechos poco fiables: responde con el estilo adecuado pero inventa detalles con frecuencia; el autor cita ejemplos como explicar la lluvia como "actividad tectónica" o errar el autor de *Romeo y Julieta*.
- Sin aritmética ni razonamiento: HellaSwag está cerca del azar (30,6 frente a 25 de adivinar).
- Un solo turno y contexto de 512 tokens: no hay memoria de conversación y la ventana es muy corta.
- Repetición: las salidas largas pueden entrar en bucle; el autor recomienda una penalización de repetición de aproximadamente 1,15 y temperatura de 0,4 a 0,6.
- Solo inglés, entrenado con texto sintético y web educativo; no está ajustado en seguridad ni sometido a red-teaming. El autor desaconseja explícitamente usarlo para cualquier cosa que importe.
- Tokenizador de Qwen2.5: el texto fuera de los 32.767 tokens conservados se descarta como UNK.
- El ajuste por instrucciones reduce la precisión en las pruebas (por ejemplo, LAMBADA cae de 23,0 a 16,3); el autor recomienda citar las cifras del modelo base.
- Licencia Apache 2.0, que permite uso comercial, pero las limitaciones técnicas hacen inviable su uso en producción real.
- Los resultados comparativos con el modelo sin profesor provienen de una sola ejecución por rama, por lo que las diferencias pequeñas no deben considerarse concluyentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adyaanahmed/distil-50m
- Modelo de control sin profesor: https://huggingface.co/adyaanahmed/distil-50m-no-teacher
- Modelo profesor: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Modelo profesor ajustado por instrucciones: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset Cosmopedia v2: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
