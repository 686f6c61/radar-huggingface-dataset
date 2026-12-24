# huzaifh02/shayar-gpt

## Resumen
Shayar-GPT es un modelo de lenguaje de tipo GPT a nivel de caracter, entrenado desde cero por el autor huzaifh02 sobre 103.511 pareados (copas) de poesía en urdu y persa. Sigue la metodología de "Let's build GPT" de Karpathy y se distribuye con pesos en PyTorch y un grafo ONNX Runtime con KV cache y visor de atención. Su propósito es la generación de ghazal y poesía clásica en los estilos de Ghalib, Meer e Iqbal.

El modelo es muy pequeño: 10,89 millones de parámetros, 6 capas, 6 cabezas, 384 canales y una ventana de contexto de 512 caracteres, con un vocabulario de 64 caracteres. La pérdida de validación es de 1,1219 de entropía cruzada por carácter (incluyendo etiquetas). Es relevante como ejemplo didáctico reproducible (código, pipeline de datos y cuaderno de entrenamiento públicos) más que como sistema desplegable en producción.

El acceso es libre bajo licencia MIT, con un tamaño de repositorio de 0,3 GB y soporte de los idiomas urdu (ur) y persa (fa), aunque la ficha de Hugging Face solo declara ur. El propio autor advierte de que la gramática, el significado y la métrica poetica no son fiables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT, decoder-only, a nivel de caracter |
| Parametros totales | 10,89 M (6 capas, 6 cabezas, 384 canales) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 512 caracteres |
| Tipos de cuantizacion | No disponible (no se distribuyen versiones cuantizadas; el grafo ONNX usa float32) |
| Idiomas soportados | Urdu (ur) y persa (fa) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`shayar-gpt.pt` con configuración y vocabulario) y ONNX Runtime (`model.onnx` + `meta.json`) |

## Arquitectura y entrenamiento
Transformer decoder-only de 6 capas, 6 cabezas de atención y 384 canales de embedding, con una ventana de contexto de 512 tokens a nivel de carácter y un vocabulario de 64 caracteres. El entrenamiento sigue el enfoque de Karpathy ("Let's build GPT"), es decir, preentrenamiento autoregresivo sobre caracteres sin fases documentadas de RLHF, DPO ni ajuste supervisado.

Los datos son 103.511 pareados de urdu y persa recogidos por la Rekhta Foundation. Cada pareado se prefija con una etiqueta por estilo y idioma (por ejemplo, `<غالب|ur>`) más un salto de línea; existe una etiqueta especial `<...|مقطع>` para el último pareado. La pérdida de validación de 1,1219 de entropía cruzada por carácter incluye dichas etiquetas. En la variante ONNX se implementa una KV cache explícita (entrada `past` con forma `[layers, 2, heads, P, head_size]`, salida `present`) y se expone la atención de la última posición.

## Capacidades
- Generacion de texto poético a nivel de caracter en urdu y persa.
- Generacion de ghazal condicionada por etiqueta de estilo/poeta: Ghalib, Meer e Iqbal.
- Etiqueta especial para marcar el último pareado de la composicion.
- Inferencia autoregresiva con KV cache mediante ONNX Runtime; el grafo acepta `idx` (int64, `[1, T]`) y `past` (float32) y devuelve `logits`, `present` y la `attention` de la última posición.
- Visualizacion de la atención por paso (attention viewer) en el grafo ONNX.
- No dispone de tool calling, agentes, vision, audio ni modo de razonamiento; tampoco genera ni sigue instrucciones conversacionales.

## Casos de uso
- Generacion didactica de ghazal: se introduce la etiqueta del poeta (por ejemplo `<غالب|ur>`) y una línea de prefijo y el modelo completa el pareado; útil en talleres y demos para estudiar como un transformer pequeño produce estructura verse.
- Reproduccion del entrenamiento: el repositorio de GitHub incluye pipeline de datos y cuaderno, por lo que sirve para replicar un entrenamiento desde cero y medir comunicación, memoria y pérdida por carácter en un entorno consumidor.
- Enseñanza de arquitectura de transformers: al tener 10,89 M de parámetros y vocabulario de 64 caracteres, se puede instrumentar y trazar la atención paso a paso con el visor ONNX.
- Evaluacion de conjuntos de datos literarios: permite medir la calidad estadistica (entropía por carácter, repetición de estribillos) sobre el corpus de Rekhta en tareas de investigación sobre lengua y métrica.
- Prototipado de servidores de inferencia ONNX: el grafo con `past`/`present` es un caso de prueba pequeno para integrar una KV cache en un pipeline de ONNX Runtime sin requerir GPU.
- Generacion de variantes estilísticas: comparar las condiciones de Ghalib, Meer e Iqbal con distintos prefijos permite estudiar la separacion de estilos aprendida por el modelo.
- Uso experimental en aplicaciones de bajo coste: al ser caracter-level y de 0,3 GB de repo, cabe en dispositivos con CPU para experimentos de autocompletado de versos con revisión humana obligatoria.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Unico dato de rendimiento: pérdida de validación de 1,1219 de entropía cruzada por carácter (incluyendo etiquetas).

## Requisitos de hardware
- Inferencia: el modelo tiene 10,89 M de parámetros; los pesos en float32 ocupan aproximadamente 44 MB y la KV cache para contexto 512 (6 capas, 2 direcciones, 6 cabezas, 384/6=64 de dimensión de cabeza) es inferior a 1 MB, por lo que la memoria total es minima (debajo de 0,5 GB incluyendo runtime).
- GPU: no requiere GPU dedicada; cualquier CPU funciona. No aplica comparar con A100, H100 o RTX 4090 por escala.
- Cabe sin problemas en GPU de consumo (RTX 3050, RTX 3060, RTX 4090, etc.) y en portátiles modestos.
- Opciones de despliegue: ONNX Runtime con el grafo `model.onnx` + `meta.json` (con KV cache) y PyTorch cargando `shayar-gpt.pt` mediante `sample.load_model` del repositorio de GitHub. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No disponible: no se han documentado comparaciones con otros modelos poéticos de urdu/persa o con modelos de arquitectura similar en la informacion proporcionada.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| Shayar-GPT (huzaifh02) | 10,89 M | 512 caracteres | ur, fa | MIT | Disponible en Hugging Face y ONNX |
| Modelos comparables de poesia en urdu/persa | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Calidad linguistica: el autor advierte de que la gramática, el significado y la métrica no son fiables.
- Repetición: el modelo repite a menudo el estribillo (refrain) de la ghazal, lo que indica colapso en degeneración sobre contextos largos.
- Entrenamiento a nivel de carácter: el vocabulario de 64 caracteres limita la generacion a texto literal y carece de controlamiento de coherencia global.
- Alucinacion: al ser un modelo generativo de 10,89 M de parámetros, no posee conocimiento factual; cualquier uso informativo en poemas es plausible pero no verificado.
- Cobertura de idiomas declarada de forma inconsistente: la ficha de Hugging Face solo lista `ur`, mientras que la model card declara `[ur, fa]`; conviene verificar el comportamiento real en persa.
- Licencia MIT, sin restricciones de uso comercial, aunque la model card aclara que es un proyecto educativo y no comercial y que los datos fueron recogidos por la Rekhta Foundation; se recomienda revisar las condiciones de uso de esa fuente y citarla.
- Contexto limitado a 512 caracteres: no es apto para textos largos ni para tareas multi-turno.
- Sin datos de benchmarks, latencia ni throughput; no hay evidencia de calidad cuantitativa fuera de la pérdida de validación.
- No dispone de interfaz de chat, tool calling ni adherencia a instrucciones; no debe integrarse en APIs de asistencia sin capa de control adicional.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/huzaifh02/shayar-gpt
- Demo (Space): https://huggingface.co/spaces/huzaifh02/shayar-gpt
- Codigo, pipeline de datos y cuaderno: https://github.com/huzaifh02/shayar-gpt
- Fuente de datos citada: https://www.rekhta.org
- Licencia: MIT (https://opensource.org/licenses/MIT)
- Referencia metodologica: A. Karpathy, "Let's build GPT: from scratch" (referida en la model card; no se proporciona URL directa)
