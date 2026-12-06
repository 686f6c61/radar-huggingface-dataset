# ansarbuilds/Sirius-Small-Video-ONNX

## Resumen

Sirius-Small-Video-ONNX es un clasificador de texto ligero publicado por el usuario ansarbuilds bajo el identificador Sirius-YouTube v3. Se trata de un cross-encoder derivado de BAAI/bge-small-en-v1.5, cuantizado a int8 y exportado a ONNX, cuyo cometido es decidir si un vídeo de YouTube resulta útil para el aprendizaje (tutoriales prácticos, clases, walkthroughs de código o fiscalidad) o si, por el contrario, cae en la categoría de procrastinación productiva, gaming, música regional, comedia o clickbait. El modelo forma parte de un sistema de enrutado dual junto con Sirius-Core, un modelo mayor destilado de Qwen3-32B.

El interés técnico del artefacto está en su tamaño y latencia: unos 33 millones de parámetros, 32,49 MB en int8 ONNX y una latencia p50 de 6,03 ms en CPU Apple M4 con ventana de 256 tokens. Eso lo convierte en un componente viable para filtrar contenido en el propio navegador o en un servicio de borde, sin depender de GPU. La relevancia práctica se orienta a herramientas de foco y bienestar digital, en particular para perfiles con TDAH que quieren separar consumo intencionado de deriva algorítmica.

La información publicada es escasa en cuanto a composición del corpus, idiomas y evaluación estándar. La model card declara entrenamiento exclusivo con plantillas sintéticas deterministas y ausencia de registros de navegación personales, lo que reduce riesgos de privacidad pero limita la generalización a dominios no cubiertos por esas plantillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (cross-encoder), base BAAI/bge-small-en-v1.5 |
| Parametros totales | ~33 M (según model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (ventana declarada en la model card) |
| Tipos de cuantizacion | int8 (ONNX cuantizado); otros formatos no disponibles |
| Idiomas soportados | no disponible (el modelo base es inglés; la model card no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | ONNX (int8); el repo ocupa 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en BAAI/bge-small-en-v1.5, un encoder BERT pequeño orientado originalmente a embeddings y reordenación. Aquí se reutiliza como clasificador binario o multiclase de intención de contenido, con dos etiquetas principales descritas en la model card: ON_TASK (contenido formativo genuino) y RABBIT_HOLE (contenido de deriva). La salida se acompaña de un umbral de decisión fijado en 0,81 para el benchmark principal.

El entrenamiento se realizó exclusivamente con plantillas sintéticas deterministas (helpful_videos.py, build_v2_dataset.py, build_v3_dataset.py) y con replay por divergencia KL (train_v3_local.py) partiendo de Sirius-Core, un modelo destilado de Qwen3-32B bajo licencia Apache-2.0. La model card afirma explícitamente que no se usaron registros de navegación personales ni salidas de OpenAI, Anthropic o Google/Gemma. No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset más allá de la naturaleza sintética.

## Capacidades

- Clasificación de texto orientada a enrutado de contenido de YouTube: distingue tutoriales, clases y walkthroughs de código o fiscalidad frente a vlogs, gaming, música regional, comedia y clickbait.
- Funciona como segundo componente de un router dual junto con Sirius-Core, aportando la señal específica de dominio para youtube.com.
- Inferencia en CPU con latencia baja: p50 de 6,03 ms y p95 de 11,59 ms en Apple M4 con ventana de 256 tokens.
- Despliegue en formato ONNX int8, apto para entornos sin GPU y para ejecución en el borde.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio; es un clasificador, no un modelo generativo.
- Capacidades multilingües: no disponibles según la información publicada.

## Casos de uso

- Filtrado de foco en el navegador: una extensión puede enviar el título y la descripción del vídeo al clasificador y ocultar o marcar resultados RABBIT_HOLE antes de que el usuario haga clic, con latencia de milisegundos en CPU.
- Herramientas de bienestar digital para TDAH: integración en paneles que registran cuánto tiempo se dedica a contenido ON_TASK frente a deriva, usando la etiqueta y la probabilidad como señal de auditoría personal.
- Enrutado en un sistema dual: Sirius-Core decide la intención general y Sirius-YouTube v3 resuelve el caso específico de YouTube; el pipeline combinado reporta 91,3 % de precisión y 96,0 % de recall en el benchmark realworld v3.
- Moderación de recomendaciones en productos educativos: filtrar listas de reproducción sugeridas para que solo contengan material formativo verificado por el clasificador.
- Investigación sobre consumo de contenido: etiquetar corpus de metadatos de YouTube a gran escala con un coste computacional mínimo, dado el tamaño de 32,49 MB y la ejecución en CPU.
- Servicio de borde o serverless: desplegar el ONNX en una función con poca memoria y sin GPU para clasificar en tiempo real peticiones de una API de curación de contenido.
- Preprocesado en pipelines de datos: separar automáticamente vídeos útiles de ruido antes de alimentar un sistema de recuperación o un índice de búsqueda.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| helpful_bench.json (174 vídeos generales de YouTube) | 89,7 % (156/174) |
| Router dual (Sirius-Core v3 + Sirius-YouTube v3) en v3_realworld_bench.json (231 filas) | 91,3 % precisión / 96,0 % recall (95/99) |
| Router dual en sirius_bench.json, split de test bloqueado (364 filas) | 94,9 % recall (148/156), 0 falsos positivos ON_TASK |
| Tamano ONNX int8 cuantizado | 32,49 MB |
| Latencia en CPU M4 en caliente (p50 / p95) | 6,03 ms / 11,59 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; los datos anteriores son métricas internas del autor sobre conjuntos propios.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la práctica; el modelo corre en CPU. En GPU, el peso int8 de 32,49 MB cabe en cualquier tarjeta con más de 1 GB de memoria.
- GPU recomendadas: no se especifican; cualquier GPU consumer moderna (RTX 3060 o superior) puede ejecutarlo, aunque el diseño está pensado para CPU.
- Cabe en GPU consumer y también en CPU de portátil y dispositivos de borde; la model card reporta latencias en Apple M4.
- Opciones de despliegue: ONNX Runtime es la vía natural; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un clasificador de este tipo.
- Latencia y throughput: p50 de 6,03 ms y p95 de 11,59 ms en M4 con ventana de 256 tokens; el throughput no se publica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sirius-Small-Video-ONNX | ~33 M | 256 tokens | Clasificación de contenido YouTube (ON_TASK vs RABBIT_HOLE) | MIT | Hugging Face, ONNX int8 |
| BAAI/bge-small-en-v1.5 (base) | ~33 M | 512 tokens | Embeddings y reordenación general | MIT | Hugging Face |
| Cross-encoders BERT pequeños genéricos | 30-110 M | 256-512 tokens | Clasificación y reordenación | variable | Hugging Face |

La comparación con alternativas específicas de filtrado de contenido de YouTube no está disponible en la información proporcionada. Frente a su modelo base, Sirius-Small-Video-ONNX añade una cabeza de clasificación especializada y cuantización int8, a costa de una ventana de contexto menor (256 frente a 512 tokens).

## Limitaciones y advertencias

- Entrenamiento exclusivamente sintético: la generalización a vídeos reales fuera de las plantillas puede degradarse, y el propio autor reporta un 89,7 % en el benchmark general, no un rendimiento cercano al 100 %.
- Umbral de decisión fijado en 0,81; cambiarlo altera el equilibrio entre precisión y recall y requiere recalibración sobre datos propios.
- Ventana de 256 tokens: títulos y descripciones largas pueden truncarse y perder señal.
- Idiomas no declarados; el modelo base es inglés, por lo que el comportamiento en castellano u otros idiomas no está garantizado.
- Riesgo de falsos negativos en contenido formativo con formatos atípicos (por ejemplo, tutoriales con títulos ambiguos o clickbait legítimo).
- Sesgos conocidos: no se documentan análisis de sesgo; al entrenar con plantillas sintéticas, puede reproducir los sesgos de esas plantillas.
- Licencia MIT, que permite uso comercial, pero conviene verificar las obligaciones heredadas del modelo base BAAI/bge-small-en-v1.5.
- No es un modelo generativo: no debe emplearse para resumir, responder preguntas ni generar texto.
- La model card declara ausencia de datos personales y de salidas de proveedores propietarios, pero no se aportan detalles sobre el volumen ni la diversidad del corpus sintético.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ansarbuilds/Sirius-Small-Video-ONNX
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Modelo complementario Sirius-Core: https://huggingface.co/ansarbuilds/Sirius-Core
- Perfil del autor: https://huggingface.co/ansarbuilds
