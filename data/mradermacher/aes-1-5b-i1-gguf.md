# mradermacher/AES-1.5B-i1-GGUF

## Resumen

AES-1.5B es un modelo de lenguaje de 1.777 millones de parametros orientado al razonamiento matematico y entrenado mediante aprendizaje por refuerzo (reinforcement learning). El modelo original ha sido desarrollado por el usuario jerryjiang-hit y esta disponible en Hugging Face bajo el identificador `jerryjiang-hit/AES-1.5B`. La ficha que nos ocupa corresponde a la version cuantizada en formato GGUF realizada por mradermacher, un conocido creador de cuantizaciones para llama.cpp.

Esta publicacion concreta (`mradermacher/AES-1.5B-i1-GGUF`) ofrece cuantizaciones con metodo imatrix, que aplican una matriz de importancia para preservar mejor la calidad en niveles de compresion bajos. El repositorio incluye un amplio abanico de variantes que van desde IQ1_S (0,6 GB) hasta Q6_K (1,6 GB), lo que permite ejecutar el modelo en hardware muy modesto, incluidas GPU de consumo e incluso CPU.

Su relevancia radica en que permite desplegar un modelo de razonamiento matematico de 1.777 millones de parametros en entornos con recursos limitados, con soporte para conversacion y con la posibilidad de ejecutarlo localmente mediante llama.cpp u Ollama. El modelo esta etiquetado como compatible con endpoints y su idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer segun metadatos de transformers) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | imatrix (i1): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); modelo base en formato transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `jerryjiang-hit/AES-1.5B` mas alla de que se distribuye a traves de la libreria `transformers` y que su pipeline declarado es `reinforcement-learning`. Los metadatos indican que el entrenamiento se ha realizado con tecnicas de aprendizaje por refuerzo, lo cual es coherente con las etiquetas `reasoning`, `math` y `reinforcement-learning` del repositorio. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas adicionales como RLHF o DPO.

La innovacion tecnica principal de esta ficha es la cuantizacion imatrix realizada por mradermacher, que genera una matriz de importancia (`imatrix`) a partir de datos de calibracion para ponderar los tensores durante la cuantizacion. Esto produce cuantizaciones de mayor calidad que las estaticas equivalentes en tamano, especialmente en niveles bajos (IQ1, IQ2, IQ3). El repositorio incluye el propio fichero imatrix (`AES-1.5B.imatrix.gguf`, 0,1 GB) para que otros usuarios puedan generar sus propias cuantizaciones. No se dispone de informacion sobre innovaciones arquitectonicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno (etiqueta `conversational`).
- Razonamiento matematico, segun las etiquetas `math` y `reasoning` del modelo.
- Entrenamiento orientado a razonamiento mediante aprendizaje por refuerzo.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte multilingue limitado al ingles (`en`); no se declaran otros idiomas.
- No se dispone de informacion sobre soporte de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Resolucion de problemas matematicos en local: el modelo puede emplearse para resolver ejercicios y explicar pasos intermedios gracias a su entrenamiento con refuerzo en tareas de razonamiento, ejecutandose en un portatil o equipo de sobremesa con cuantizaciones Q4_K_M (1,2 GB).
- Generacion de codigo asistida en entornos sin conexion: al ser un modelo de 1.777 millones de parametros cuantizado en GGUF, puede integrarse en editores o scripts locales mediante llama.cpp para autocompletado y explicacion de fragmentos de codigo, sin depender de servicios en la nube.
- Prototipado rapido de asistentes conversacionales: su etiqueta `conversational` y su compatibilidad con endpoints permiten montar un chatbot de pruebas en minutos usando Ollama o llama.cpp server, ideal para validar flujos antes de invertir en modelos mayores.
- Educacion y tutoria de matematicas: el modelo puede desplegarse en aulas o plataformas educativas con hardware modesto para ofrecer explicaciones paso a paso, aprovechando su enfoque en razonamiento y su bajo requisito de VRAM.
- Evaluacion de tecnicas de cuantizacion: al ofrecer un abanico completo de variantes imatrix (de IQ1_S a Q6_K), este repositorio sirve como banco de pruebas para investigadores que quieran medir el impacto de la cuantizacion en tareas de razonamiento matematico.
- Despliegue en dispositivos perifericos o embebidos: las variantes IQ2 e IQ3 (0,7-1,0 GB) permiten ejecutar el modelo en Raspberry Pi, mini-PC o moviles con llama.cpp, habilitando asistentes de calculo offline.
- Fine-tuning ligero o destilacion: al estar disponible el modelo base en transformers, se puede partir de el para ajustes especificos en dominios matematicos o educativos antes de cuantizar de nuevo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,6 GB (IQ1_S) y 1,6 GB (Q6_K) solo para pesos; anadir aproximadamente 0,5-1 GB adicional para la cache KV segun la longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM puede ejecutar las cuantizaciones Q4_K_M o inferiores; RTX 3060, RTX 4060, GTX 1660 o superiores son suficientes con margen. En GPU de datacenter (A100, H100) el modelo ocupa una fraccion minima de memoria y puede ejecutarse con lotes grandes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (incluso integradas con 2-4 GB de VRAM compartida) usando cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con la API de OpenAI mediante llama.cpp server. Al ser GGUF, no es directamente compatible con vLLM o TGI en su forma cuantizada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (1.777 millones de parametros), en una RTX 4090 se esperan decenas de tokens por segundo, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| AES-1.5B (i1-GGUF) | 1.777 millones | no disponible | no disponible | GGUF (imatrix) | Hugging Face, 4332 descargas |
| AES-1.5B (base) | 1.777 millones | no disponible | no disponible | transformers | Hugging Face (`jerryjiang-hit/AES-1.5B`) |
| AES-1.5B-GGUF (estatico) | 1.777 millones | no disponible | no disponible | GGUF estatico | Hugging Face (`mradermacher/AES-1.5B-GGUF`) |

No se dispone de informacion sobre modelos comparables de otros autores en la documentacion proporcionada. Las alternativas mas directas son las otras dos distribuciones del mismo modelo base (version transformers y version GGUF estatica), que difieren en el metodo de cuantizacion y en el formato de pesos, no en capacidades.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al estar entrenado unicamente en ingles y con foco en matematicas, es probable que presente sesgos linguisticos y de dominio.
- Riesgo de alucinacion: como todo modelo de lenguaje de 1.777 millones de parametros, tiene una capacidad limitada de verificacion factual; su uso en produccion para tareas factuales requiere validacion externa.
- Limitaciones de contexto o idioma: el idioma declarado es solo ingles; no se especifica la longitud de contexto, lo que impide planificar aplicaciones que requieran ventanas largas.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar si permite uso comercial; es imprescindible consultar el repositorio del modelo base antes de desplegarlo en produccion.
- Caveat importante: las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "mostly desperate". Para uso real se recomienda Q4_K_M o superior.
- El modelo no declara soporte de tool calling ni capacidades de agente, por lo que no es adecuado para flujos que dependan de function calling.
- El pipeline declarado (`reinforcement-learning`) es inusual para un modelo de generacion de texto y puede indicar que la ficha del modelo base no esta completamente estandarizada; conviene revisar la model card original.

## Enlaces

- Repositorio Hugging Face (esta ficha): https://huggingface.co/mradermacher/AES-1.5B-i1-GGUF
- Modelo base: https://huggingface.co/jerryjiang-hit/AES-1.5B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/AES-1.5B-GGUF
- Pagina de resumen del modelo cuantizado: https://hf.tst.eu/model#AES-1.5B-i1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Paper referenciado en etiquetas (arXiv 2611.11901): https://arxiv.org/abs/2611.11901
