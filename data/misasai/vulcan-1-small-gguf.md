# MisasAI/Vulcan-1-small-GGUF

## Resumen

Vulcan-1-small-GGUF es un modelo de lenguaje de 2,5 mil millones de parametros orientado a codigo, razonamiento y matematicas, publicado por MisasAI en formato GGUF. Se construye como un merge derivado de DRUPEs/CherryPit-1.2-2B (modelo base con etiqueta MinicPM) mediante una tecnica propia que el autor denomina "Integer Space Artificial Selection": no hay entrenamiento desde cero, sino una seleccion iterativa de pesos en espacio entero usando como unidad de trabajo el propio archivo GGUF. El resultado es un modelo pequeno, ejecutable en local, con licencia Apache 2.0.

El punto diferencial es metodologico: el autor afirma haber generado y evaluado alrededor de 30 modelos en una tarde sobre una GPU de 6 GB de VRAM, sin cluster ni entrenamientos largos, y que la seleccion se hizo directamente sobre cuantizaciones Q4_K_M, lo que a su juicio favorece a esa cuantizacion concreta frente a otras. El modelo incluye etiquetas think para modo de razonamiento extendido y declara soporte de llama.cpp, LM Studio y Ollama.

La relevancia actual es que se posiciona como una alternativa de 2,5B parametros para despliegue on-device con capacidad de razonamiento matematico, un nicho donde la mayoria de modelos pequenos rinden mal. No obstante, la documentacion es autoinformada, con benchmarks parciales y sin verificacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (merge de DRUPEs/CherryPit-1.2-2B, etiquetado MinicPM); no se detalla la arquitectura interna |
| Parametros totales | 2.516.756.480 (2,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; los benchmarks se ejecutan con hasta 24K tokens generados con thinking activado |
| Tipos de cuantizacion | Q4_K_M (unico archivo activo, 1,56 GB); el autor indica que otras cuantizaciones no funcionan correctamente en este modelo |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors anunciado como "coming soon") |

## Arquitectura y entrenamiento

El modelo no se entrena de cero: parte de DRUPEs/CherryPit-1.2-2B, un modelo de 2,5B parametros con base etiquetada como MinicPM, y aplica un proceso de merge y seleccion en espacio entero. El autor describe la tecnica como "Integer Space Artificial Selection", una suerte de seleccion evolutiva sobre pesos cuantizados: se generan muchas variantes, se evaluan en una liga de preguntas propias (codigo dificil, matematicas, tareas agenticas, conocimiento general y razonamiento) y se conservan las mejores. Los elementos ausentes en el modelo base se habrian anadido mediante parches y ejecuciones cortas de entrenamiento, unicamente para que la seleccion posterior pudiera encontrar esas capacidades.

La innovacion destacable es que la seleccion se realiza sobre el archivo GGUF Q4_K_M, no sobre pesos en precision completa. Segun el autor, esto explica que Q4_K_M rinda mejor que Q8_0 en sus mediciones y que otras cuantizaciones degraden el modelo. La model card reporta metricas de fidelidad de la cuantizacion frente a precision completa: KL medio de 0,0615 y acuerdo top-1 del 91,6%, medidos sobre 40 secuencias de 512 tokens held-out. No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con foco en codigo y razonamiento.
- Modo de razonamiento extendido mediante etiquetas think, con generaciones de hasta 24K tokens en los benchmarks de matematicas.
- Resolucion de problemas matematicos de competicion (AIME 2025 y AIME 2026 reportados).
- Generacion y edicion de codigo, con enfasis en preguntas de programacion dificiles segun la liga de seleccion del autor.
- Soporte de tool calling: no disponible de forma explicita; los benchmarks se ejecutaron sin herramientas, por lo que no hay evidencia publicada de function calling.
- Capacidades agenticas y de razonamiento multi-paso: incluidas en la liga de evaluacion interna, pero sin resultados publicos desglosados.
- Capacidades multilingues: limitadas al ingles segun los metadatos del Hub.
- Sin capacidades de vision ni audio declaradas.

## Casos de uso

- Asistente de programacion local en portatil: con 1,56 GB en Q4_K_M cabe en GPU de 6 GB y permite autocompletado, explicacion de codigo y generacion de tests sin conexion, usando llama.cpp, LM Studio u Ollama.
- Resolucion de problemas matematicos paso a paso: el modo thinking con hasta 24K tokens permite cadenas de razonamiento largas para problemas de tipo olimpiada, util en entornos educativos o de investigacion sin acceso a API externa.
- Integracion en pipelines de CI/CD para revision estatica asistida: el modelo puede analizar diffs y proponer correcciones en un contenedor con recursos limitados, aunque sin tool calling verificado la integracion debe hacerse por texto plano.
- Prototipado rapido de agentes en local: al ejecutarse en hardware consumer y con etiquetas think, sirve para experimentar con bucles de razonamiento multi-paso antes de escalar a modelos mayores.
- Generacion de documentacion tecnica y comentarios de codigo en ingles: tarea de bajo riesgo donde el sesgo hacia codigo y el contexto de 24K tokens son suficientes.
- Evaluacion comparativa de tecnicas de merge y cuantizacion: el propio modelo y su liga de seleccion son un caso de estudio reproducible para investigadores interesados en seleccion evolutiva de pesos en espacio entero.
- Despliegue en dispositivos edge con RAM limitada: el archivo Q4_K_M de 1,56 GB es adecuado para placas con 8 GB de RAM o moviles de gama alta, siempre que la tarea sea en ingles.

## Benchmarks y rendimiento

| Benchmark | Resultado | Configuracion | Notas |
|---|---|---|---|
| AIME 2025 | 21/30 = 70,0% | thinking on, hasta 24K tokens, temperatura 1,0, 1 muestra, Q8_0 | Medido sobre el export BF16 Q8_0 anterior, no sobre el Q4_K_M publicado; repeticion pendiente |
| AIME 2026 (run 1) | 23/30 = 76,7% | thinking on, hasta 24K tokens, temperatura 1,0, 1 muestra, Q4_K_M | Benchmarking harness, sin herramientas |
| AIME 2026 (run 2) | 21/30 = 70,0% | thinking on, hasta 24K tokens, temperatura 1,0, 1 muestra, Q8_0 | Medido sobre el export BF16 Q8_0 anterior; repeticion pendiente |
| Fidelidad Q4_K_M vs precision completa | KL medio 0,0615; acuerdo top-1 91,6% | 40 x 512 tokens held-out | Metrica de cuantizacion, no de capacidad |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. El autor indica que los benchmarks de codigo "pueden llegar pronto" y que el modelo no ha sido probado ni entrenado a fondo despues de la seleccion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB para el archivo Q4_K_M de 1,56 GB, mas overhead de contexto; con 24K tokens de contexto la KV cache anade varios cientos de MB adicionales.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM; el propio autor lo genero y evaluo en una GPU de 6 GB. Funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problemas de capacidad.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 6 GB o mas, y tambien en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama; el Hub marca endpoints_compatible. No se menciona soporte de vLLM ni TGI.
- Latencia y throughput estimados: no disponible; no se publican mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vulcan-1-small-GGUF | 2,5B | no disponible (uso hasta 24K con thinking) | AIME 2026 76,7% (Q4_K_M, 1 muestra) | Apache 2.0 | GGUF en HF; safetensors anunciado |
| DRUPEs/CherryPit-1.2-2B (base) | 2,5B | no disponible | Baseline en la liga del autor, por debajo de Vulcan | no disponible | HF |
| Qwen2.5-Coder-3B | 3B | 32K | no comparado en la informacion disponible | Apache 2.0 | safetensors y GGUF en HF |
| Llama-3.2-3B-Instruct | 3B | 128K | no comparado en la informacion disponible | Llama 3.2 Community License | safetensors y GGUF en HF |

La comparativa con Qwen2.5-Coder-3B y Llama-3.2-3B-Instruct se ofrece como referencia de categoria (modelos de 2-3B orientados a codigo y razonamiento), pero no hay datos de benchmarks cruzados en la informacion proporcionada. El unico punto de comparacion directo publicado es frente a CherryPit 1.2, donde Vulcan queda primero en la liga de seleccion interna del autor.

## Limitaciones y advertencias

- Los benchmarks son autoinformados, con una sola muestra por problema y sin verificacion independiente; los resultados de AIME 2026 varian entre 70,0% y 76,7% segun la cuantizacion.
- El autor advierte explicitamente que el modelo "no ha sido probado ni entrenado a fondo despues de la seleccion" y que "puede tener fallos o problemas", citando como ejemplo una ocasion en que genero una secuencia de simbolos.
- Solo funciona correctamente en Q4_K_M segun el autor; otras cuantizaciones degradan el rendimiento de forma no estandar, lo que complica el despliegue en entornos que requieran otra precision.
- El modelo esta limitado al ingles; no hay soporte multilingue declarado.
- No hay evidencia publicada de tool calling ni function calling; los benchmarks se ejecutaron sin herramientas.
- La liga de seleccion interna uso preguntas generadas por Claude, ChatGPT, DeepSeek y el propio autor, no benchmarks oficiales; el autor reconoce que las preguntas "no fueron suficientes para encontrar resultados verdaderamente representativos".
- La tecnica de construccion ("Integer Space Artificial Selection") no esta publicada en detalle; el autor indica que la publicara mas adelante, lo que impide reproducir el proceso.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base CherryPit 1.2 tiene licencia no disponible en la informacion proporcionada, lo que conviene verificar antes de un despliegue comercial.
- El repositorio ocupa 37,6 GB pese a que el unico archivo activo pesa 1,56 GB, probablemente por archivos retirados o historial; conviene descargar solo el GGUF Q4_K_M.

## Enlaces

- Hugging Face: https://huggingface.co/MisasAI/Vulcan-1-small-GGUF
- Modelo base: https://huggingface.co/DRUPEs/CherryPit-1.2-2B
- Analisis de Q4_K_M del autor: https://huggingface.co/MisasAI/Vulcan-1-small-GGUF#analysis
- Matriz de importancia (imatrix): https://huggingface.co/MisasAI/Vulcan-1-small-GGUF/tree/main/imatrix
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
