# Axon-A1/KUTE-300M

## Resumen

KUTE-300M es un modelo de lenguaje de pequeno tamano desarrollado por Axon-A1 y publicado en Hugging Face bajo el identificador `Axon-A1/KUTE-300M`. Con 337.176.576 parametros totales (segun los pesos en safetensors), se situa en la categoria de los Mini LLM, pensados para tareas de generacion de texto con requisitos de computo reducidos y posibilidad de ejecucion en hardware de consumo. El autor lo etiqueta explicitamente como "Mini LLM" e "Ai" y declara soporte para rumano, ruso e ingles.

La model card publicada es extremadamente escueta: unicamente incluye metadatos de licencia, idiomas y etiquetas, sin descripcion de arquitectura, datos de entrenamiento, benchmarks ni instrucciones de uso. Esto limita seriamente la evaluacion tecnica del modelo y obliga a tratar muchos apartados de esta ficha como "no disponible". El repositorio ocupa 326,3 GB, un tamano desproporcionado para un modelo de 337 millones de parametros, lo que sugiere la presencia de multiples checkpoints, estados de optimizador u otros artefactos de entrenamiento ademas de los pesos finales.

El modelo resulta relevante por su caracter abierto y su reducido tamano, que lo hacen candidato a experimentacion en entornos con recursos limitados y a tareas de ajuste fino. No obstante, la ausencia de documentacion y de resultados publicados implica que cualquier uso en produccion deberia ir precedido de una evaluacion propia rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer decoder-only, sin confirmar) |
| Parametros totales | 337.176.576 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican versiones GGUF) |
| Idiomas soportados | rumano (ro), ruso (ru), ingles (en) |
| Licencia | other (terminos no especificados en la model card) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo. El autor no detalla si se trata de un transformer decoder-only clasico, un modelo con atencion lineal, una arquitectura hibrida o cualquier otra variante. Tampoco se especifica el numero de capas, la dimension del modelo, el numero de cabezas de atencion ni la funcion de activacion empleada. Dado el tamano (337 millones de parametros) y la nomenclatura "Mini LLM", lo mas plausible es un transformer decoder-only de escala reducida, pero esto es una inferencia y no un dato confirmado.

Respecto al entrenamiento, la model card no aporta ningun dato: se desconoce el volumen de tokens utilizado, la composicion del corpus, si hubo fases de ajuste supervisado, RLHF o DPO, y si se aplicaron tecnicas como decodificacion especulativa o atencion con ventana deslizante. La unica informacion relevante es la declaracion de tres idiomas de soporte (rumano, ruso e ingles), lo que sugiere un corpus multilingue centrado en Europa del Este, pero sin cifras que lo confirmen.

## Capacidades

- Generacion de texto en rumano, ruso e ingles, segun los idiomas declarados en la model card.
- Razonamiento basico y respuesta a instrucciones: no confirmado por el autor, pero esperable en un modelo de esta categoria; requiere validacion empirica.
- Generacion de codigo: no documentada.
- Matematicas: no documentada.
- Vision: no soportada (no se mencionan capacidades multimodales).
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas a los tres idiomas declarados; no se especifica el nivel de competencia en cada uno.
- Modo de razonamiento explicito (etiquetas think): no documentado.

## Casos de uso

- Experimentacion academica con modelos pequenos: el reducido numero de parametros (337 M) permite entrenar, ajustar y evaluar el modelo en una unica GPU de consumo, lo que lo hace util como banco de pruebas para tecnicas de ajuste fino (LoRA, QLoRA) y para estudiar el comportamiento de modelos multilingues de baja escala.
- Generacion de texto asistida en rumano y ruso: para aplicaciones de redaccion, resumen o parafraseo en estos idiomas donde no se requiera la calidad de un modelo grande y se priorice el coste de inferencia bajo.
- Prototipado rapido de pipelines de NLP: al ser un modelo pequeno y con pesos en safetensors, se puede integrar en prototipos con la libreria Transformers para validar arquitecturas de aplicacion antes de escalar a modelos mayores.
- Clasificacion y etiquetado de texto mediante generacion: tareas de categorizacion simple o extraccion de informacion en ingles, rumano o ruso, siempre que se valide la calidad con un conjunto de evaluacion propio.
- Filtrado y preprocesado de datos multilingues: uso como modelo auxiliar para generar o puntuar textos en los tres idiomas declarados dentro de pipelines de curación de datos.
- Educacion y demostraciones: su tamano permite desplegarlo en portatiles o entornos docentes para ilustrar el funcionamiento de un LLM sin necesidad de infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 0,7 GB solo para los pesos (337 M de parametros x 2 bytes), mas el overhead de activaciones y cache KV, que depende de la longitud de contexto (no disponible).
- VRAM estimada en cuantizacion de 8 bits: en torno a 0,35 GB para los pesos; en 4 bits, alrededor de 0,2 GB. No se publican versiones cuantizadas oficiales.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM deberia ser suficiente para inferencia en precision reducida; una RTX 3060, RTX 4060 o superior ofrece margen holgado. Para entrenamiento o ajuste fino completo se recomienda una GPU con 16 GB o mas (RTX 4090, A100).
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna e incluso en CPU para inferencia con poca latencia.
- Opciones de despliegue: Transformers con PyTorch es la via natural dado el formato safetensors; no se han publicado pesos GGUF, por lo que llama.cpp u Ollama requeririan conversion previa. vLLM y TGI son viables si el modelo es compatible con sus implementaciones, algo no confirmado.
- Latencia y throughput estimados: no disponibles. Por el tamano, se espera una latencia muy baja en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KUTE-300M (Axon-A1) | 337 M | no disponible | ro, ru, en | other (no especificada) | Hugging Face |
| Qwen2.5-0.5B | 494 M | 32 768 tokens | multilingue (incluye en) | Apache 2.0 | Hugging Face, amplia documentacion |
| SmolLM2-360M | 362 M | 8 192 tokens | principalmente en | Apache 2.0 | Hugging Face, benchmarks publicados |
| TinyLlama-1.1B | 1,1 B | 2 048 tokens | en | Apache 2.0 | Hugging Face, benchmarks publicados |

La comparacion se limita a parametros, contexto y licencia, ya que no existen resultados de benchmarks publicados para KUTE-300M. Frente a alternativas como SmolLM2-360M o Qwen2.5-0.5B, KUTE-300M carece de documentacion tecnica y de evaluaciones, lo que dificulta una comparacion de rendimiento rigurosa.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no se describen arquitectura, datos de entrenamiento ni proceso de alineacion, lo que impide evaluar sesgos y calidad de forma fundamentada.
- Riesgo elevado de alucinacion: en modelos de este tamano es habitual que la generacion de hechos sea poco fiable; no hay evaluaciones que lo cuantifiquen.
- Sesgos desconocidos: al no publicarse la composicion del corpus, no es posible identificar sesgos de genero, etnicos, politicos o culturales; es probable que el entrenamiento multilingue (ro, ru, en) introduzca sesgos especificos de esas comunidades.
- Limitaciones de idioma: solo se declaran tres idiomas; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Licencia "other": los terminos no estan detallados en la model card, por lo que el uso comercial es incierto y requiere contactar con el autor o revisar el repositorio antes de cualquier despliegue en produccion.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas que requieran ventanas largas sin una evaluacion previa.
- Tamano del repositorio desproporcionado (326,3 GB): la descarga completa es costosa; conviene descargar solo los archivos de pesos necesarios.
- Sin versiones cuantizadas oficiales: el despliegue en CPU o en entornos con poca memoria requiere conversion manual a GGUF u otros formatos.
- Madurez del proyecto: con 256 descargas y 1 like, la comunidad es practicamente inexistente, lo que reduce las probabilidades de soporte y de correccion de errores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Axon-A1/KUTE-300M
- No se han encontrado en la busqueda web papers, blogs, repositorios de codigo ni demos adicionales asociados al modelo.
