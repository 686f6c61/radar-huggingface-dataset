# mradermacher/Nanbeige4.3-3B-Abliterated-i1-GGUF

## Resumen

Nanbeige4.3-3B-Abliterated-i1-GGUF es una cuantizacion en formato GGUF, generada con el metodo imatrix (i1) por el usuario mradermacher, del modelo shima-ai/Nanbeige4.3-3B-Abliterated. El modelo base pertenece a la familia Nanbeige 4.3, una serie de modelos de ~3B parametros construida sobre una arquitectura de transformer con bucles (looped transformer), orientada a tareas de agente y conversacion en ingles y chino. La variante "Abliterated" implica que se ha aplicado una tecnica de abliteracion para eliminar los mecanismos de rechazo del modelo.

Esta ficha cubre especificamente la version cuantizada i1-GGUF, que pone el modelo al alcance de hardware de consumo mediante una amplia gama de niveles de cuantizacion (desde IQ1_S de 1,3 GB hasta Q6_K de 3,5 GB). El repositorio ocupa 50,8 GB en total porque agrupa todas las variantes de cuantizacion. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

La relevancia actual de esta publicacion radica en que ofrece un modelo de 4.169.800.704 parametros de pesos completos (segun metadatos del Hub) con soporte para agentes, ejecutable en GPU consumer mediante llama.cpp/Ollama, y con la particularidad de la abliteracion, que interesa a quienes necesitan un modelo sin filtros de rechazo para investigacion o aplicaciones donde las negativas del modelo son un obstaculo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (transformer con bucles) |
| Parametros totales | 4.169.800.704 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, ademas de fichero imatrix |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion i1 / imatrix) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B-Abliterated emplea una arquitectura de transformer con bucles (looped transformer), una variante en la que ciertas capas se ejecutan repetidamente con pesos compartidos para aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros. El modelo esta etiquetado como orientado a agentes, lo que sugiere entrenamiento especifico para tareas de razonamiento multi-paso y uso de herramientas.

La variante "Abliterated" ha sido modificada mediante tecnicas de abliteracion, que consisten en identificar y suprimir direcciones de activacion asociadas al rechazo de peticiones, de modo que el modelo deja de negarse a responder ante determinados contenidos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion i1 de mradermacher utiliza un fichero imatrix (matriz de importancia) generado a partir de datos de calibracion para ponderar la precision de cada tensor, lo que habitualmente mejora la calidad de las cuantizaciones de baja precision frente a las estaticas. El autor indica que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamano similar.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y tareas de agente, segun las etiquetas del modelo ("agent").
- Soporte de conversaciones multi-turno (etiqueta "conversational").
- Capacidad de function calling / tool calling: no disponible explicitamente en la informacion proporcionada, aunque la etiqueta "agent" sugiere soporte para uso en pipelines de agentes.
- Capacidad de razonamiento multi-paso: no disponible en detalle.
- Vision, audio y otras modalidades: no disponible.
- Modo de pensamiento (etiquetas think): no disponible.
- La abliteracion elimina los mecanismos de rechazo, lo que permite respuestas sin negativas ante contenido sensible.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo abliterado permite estudiar el comportamiento de un LLM sin filtros de rechazo, comparando sus respuestas con las del modelo original para analizar que direcciones de activacion controlan el rechazo. Es adecuado porque la abliteracion esta documentada en las etiquetas del modelo.
- Generacion de codigo y asistencia tecnica en local: con cuantizaciones Q4_K_M (2,7 GB) o Q5_K_M (3,1 GB) el modelo cabe en GPU consumer de 8 GB y puede usarse como asistente de codigo offline en entornos sin acceso a la nube.
- Agentes autonomos en entornos controlados: la etiqueta "agent" y el soporte de conversacion multi-turno permiten integrar el modelo en bucles de agente (planificacion, ejecucion de herramientas) donde se prefiere un modelo pequeno y local para reducir costes y latencia.
- Atencion al cliente en chino e ingles: el modelo soporta ambos idiomas, por lo que puede desplegarse para conversaciones de soporte bilingues en mercados asiaticos o internacionales, con la advertencia de que la abliteracion puede producir respuestas inapropiadas sin filtro.
- Prototipado rapido con Ollama o llama.cpp: al estar en GGUF, cualquier desarrollador puede descargar una cuantizacion Q4_K_S (2,6 GB) y ejecutarla en un portatil con GPU integrada o CPU para validar ideas antes de escalar a modelos mayores.
- Educacion e investigacion academica: el modelo puede usarse como banco de pruebas para estudiar transformers con bucles (looped transformers) y comparar su eficiencia frente a transformers estandar de tamano similar.
- Generacion de texto creativo sin restricciones: para aplicaciones de escritura donde las negativas del modelo original interrumpen el flujo, la version abliterada evita rechazos, aunque requiere revision humana por el riesgo de contenido inapropiado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (pesos + overhead de contexto):
  - i1-IQ1_S (1,3 GB): ~2 GB de VRAM.
  - i1-IQ2_M (1,8 GB): ~2,5 GB de VRAM.
  - i1-Q3_K_M (2,3 GB): ~3 GB de VRAM.
  - i1-Q4_K_M (2,7 GB): ~3,5-4 GB de VRAM.
  - i1-Q5_K_M (3,1 GB): ~4-4,5 GB de VRAM.
  - i1-Q6_K (3,5 GB): ~5 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente; para mayor throughput, A100 o H100 aunque el modelo es demasiado pequeno para aprovecharlas plenamente.
- Cabe en GPU consumer sin problema: si, incluso en GPUs de gama de entrada con 4 GB usando cuantizaciones Q3 o IQ3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El repositorio incluye la etiqueta "endpoints_compatible", lo que sugiere compatibilidad con endpoints de inferencia tipo TGI o vLLM (aunque GGUF es mas propio de llama.cpp).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Abliterated-i1-GGUF (este) | 4.169.800.704 | no disponible | Apache 2.0 | GGUF (i1) | Looped transformer, abliterado, en/zh |
| shima-ai/Nanbeige4.3-3B-Abliterated | no disponible | no disponible | Apache 2.0 | safetensors (presumiblemente) | Modelo base sin cuantizar |
| mradermacher/Nanbeige4.3-3B-Abliterated-GGUF | no disponible | no disponible | Apache 2.0 | GGUF (estatico) | Cuantizaciones estaticas del mismo modelo |
| Otros modelos de ~3B (p. ej. Llama 3.2 3B, Qwen2.5 3B) | ~3B | 128K (Llama 3.2) / 32K (Qwen2.5) | Llama 3.2 Community / Apache 2.0 | safetensors, GGUF | No abliterados; contexto y benchmarks publicados |

La comparativa con modelos de la misma categoria es limitada porque no se dispone de datos de contexto ni benchmarks del modelo Nanbeige. La principal diferencia frente a alternativas como Llama 3.2 3B o Qwen2.5 3B es la abliteracion y la arquitectura de transformer con bucles, ademas del soporte bilingue en/zh.

## Limitaciones y advertencias

- La abliteracion elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido inapropiado, ofensivo o peligroso sin filtros. No es apto para produccion orientada al publico sin una capa de moderacion externa.
- Riesgo de alucinacion: como todo LLM de ~3-4B, el riesgo de inventar informacion es alto, especialmente en tareas de conocimiento factual.
- Limitaciones de contexto: no se dispone de la longitud de contexto del modelo base; no debe asumirse una ventana larga.
- Limitaciones de idioma: solo ingles y chino; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la abliteracion puede entrar en conflicto con las politicas de uso de algunas plataformas o con requisitos regulatorios de moderacion de contenido.
- Caveat de calidad de cuantizacion: las cuantizaciones IQ1/IQ2 tienen calidad muy baja (el autor las marca como "for the desperate" o "mostly desperate"); para produccion se recomienda Q4_K_M o superior.
- El modelo base es una modificacion no oficial de Nanbeige; no se dispone de informacion sobre la calidad del proceso de abliteracion ni de evaluaciones que midan su impacto en el rendimiento.
- El repositorio ocupa 50,8 GB por incluir todas las cuantizaciones; descargar solo el fichero GGUF necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mradermacher/Nanbeige4.3-3B-Abliterated-i1-GGUF
- Modelo base: https://huggingface.co/shima-ai/Nanbeige4.3-3B-Abliterated
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Nanbeige4.3-3B-Abliterated-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Nanbeige4.3-3B-Abliterated-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
