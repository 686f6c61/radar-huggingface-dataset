# Bread1337j/gregbot-qwen3.5-9b-GGUF

## Resumen

GregBot Qwen3.5-9B (GGUF) es un ajuste fino de tipo aficionado del modelo base Qwen/Qwen3.5-9B, publicado por el usuario Bread1337j. El modelo ha sido entrenado sobre el texto de la wiki Greglore (IGBLoN Gregtech Cinematic Universe) mediante LoRA de 16 bits con Unsloth, a partir de paginas de la wiki y pares pregunta/respuesta generados por el propio modelo base. Se distribuye unicamente en cuantizacion GGUF Q4_K_M, orientada a inferencia local con Ollama.

Se trata de un modelo conversacional de generacion de texto en ingles, sin capacidades multimodales declaradas y entrenado con el modo de razonamiento extendido desactivado. Su relevancia es limitada fuera de su nicho: sirve como ejemplo de ajuste fino ligero sobre una wiki comunitaria y como demostracion del flujo Unsloth + LoRA + GGUF + Ollama, pero el propio autor advierte de que el modelo inventa hechos y de que sus datos de entrenamiento son de calidad muy baja.

El modelo base Qwen3.5-9B pertenece a la familia Qwen 3.5 de Alibaba, con 9.000 millones de parametros y licencia Apache 2.0. El ajuste hereda la arquitectura del base, aunque la model card no detalla arquitectura, contexto ni datos de entrenamiento mas alla de la descripcion del LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-9B; el autor no detalla configuracion) |
| Parametros totales | 9.000 millones (segun el identificador del modelo base) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (archivo greglore.gguf) + Modelfile para Ollama |

## Arquitectura y entrenamiento

El ajuste parte de Qwen/Qwen3.5-9B, un modelo de 9.000 millones de parametros con licencia Apache 2.0. Sobre ese base se aplico un LoRA de 16 bits entrenado con Unsloth, una biblioteca de entrenamiento optimizada para reducir memoria y acelerar el ajuste fino. No se especifican hiperparametros como rango del LoRA, tasa de aprendizaje, numero de pasos ni numero total de tokens de entrenamiento.

Los datos de entrenamiento proceden de la wiki Greglore, textos de sus paginas y pares pregunta/respuesta generados sinteticamente por el propio modelo base a partir de esos textos. No se menciona RLHF, DPO ni ninguna etapa de alineacion adicional. El modelo se entreno con el modo de pensamiento desactivado, por lo que la model card recomienda ejecutarlo con la opcion de razonamiento desactivada en Ollama. No se documenta ninguna innovacion tecnica adicional mas alla del uso de LoRA y Unsloth.

## Capacidades

- Generacion de texto conversacional en ingles, con formato de chat (pipeline text-generation, etiqueta conversational).
- Capacidad de responder preguntas sobre el contenido de la wiki Greglore, segun el autor.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- Multilingue: no; solo ingles.
- No se declara vision, audio ni otras modalidades.
- Modo de pensamiento: el modelo base lo soporta, pero este ajuste se entreno con el modo desactivado y la model card indica ejecutarlo con la opcion think desactivada (etiquetas think).

## Casos de uso

- Chat de consulta sobre la wiki Greglore: el modelo puede responder preguntas sobre lore, recetas o paginas de esa wiki comunitaria, que es precisamente el corpus con el que se ajusto. Es su unico caso de uso defendible con fidelidad.
- Demostracion del flujo Unsloth + LoRA + GGUF: util para desarrolladores que quieran replicar un ajuste fino ligero y empaquetarlo en GGUF para Ollama en un flujo de trabajo completo.
- Pruebas de inferencia local de bajo coste: al estar en Q4_K_M y disponer de Modelfile para Ollama, sirve para validar pipelines de despliegue local en equipos de consumo.
- Prototipado de asistentes tematicos: puede usarse como base para bots de nicho sobre universos ficticios, siempre con revision humana de las respuestas.
- Evaluacion de riesgos de alucinacion: el propio autor avisa de que el modelo inventa hechos, por lo que puede servir como caso de estudio para medir tasas de alucinacion en ajustes con datos ruidosos.
- Experimentos academicos sobre calidad de datos: entrenado con textos calificados por el autor como basura incomprensible, es un ejemplo de como el ruido en el corpus degrada la salida del modelo.
- Generacion de texto creativo en ingles: por su naturaleza conversacional, puede usarse para textos narrativos sobre la tematica de la wiki, sin garantias de coherencia factual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: aproximadamente 5,8 GB de pesos (tamano del repo), mas overhead de contexto y KV cache; en la practica, entre 6 y 8 GB de VRAM para contextos moderados.
- GPU recomendadas: no hay datos especificos del autor. Por tamano, cabria en GPUs de consumo con 8 GB o mas como RTX 3060 Ti, RTX 4060 Ti 16 GB o RTX 4070, y en GPUs de datacenter como A100 o H100 sin necesidad de paralelismo.
- Cabe en GPU de consumo: si, en modelos con al menos 8 GB de VRAM a Q4_K_M, aunque el contexto maximo no esta documentado.
- Opciones de despliegue: Ollama es la opcion documentada por el autor (archivo Modelfile incluido). Al estar en GGUF, tambien es compatible con llama.cpp y con cualquier runtime que consuma GGUF; no hay datos de soporte en vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GregBot Qwen3.5-9B (GGUF) | 9.000 M (base) | No disponible | Sin benchmarks publicados; el autor advierte de alucinaciones | CC BY-SA 4.0 | GGUF en Hugging Face, 731 descargas |
| Qwen/Qwen3.5-9B | 9.000 M | No disponible en la informacion proporcionada | Modelo base oficial, sin datos en esta ficha | Apache 2.0 | Pesos oficiales en Hugging Face |
| Otros ajustes de 9B | No disponible | No disponible | No disponible | Variable | No disponible |

El unico comparable claro es el modelo base Qwen/Qwen3.5-9B, del que GregBot hereda arquitectura y tamano pero al que anade un ajuste sobre datos comunitarios de calidad baja y una licencia mas restrictiva (CC BY-SA 4.0 frente a Apache 2.0). No se dispone de datos de benchmarks ni de otros ajustes comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion grave: la model card afirma explicitamente que el modelo inventa cosas y que su salida refleja datos de entrenamiento de baja calidad. No debe usarse en produccion para contenido factual.
- Sesgos: al entrenarse sobre una wiki comunitaria muy especifica, puede reproducir sesgos y contenidos de esa comunidad; no se documenta evaluacion de sesgos.
- Idioma: solo ingles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Contexto: la longitud de contexto del ajuste no esta documentada; conviene asumir la del base y verificarla antes de usos con ventanas largas.
- Licencia: CC BY-SA 4.0, lo que impone atribucion y compartir igual. Ademas, las condiciones del modelo base Qwen3.5-9B (Apache 2.0) deben cumplirse en conjunto; la combinacion de ambas licencias puede resultar incompatible para algunos usos comerciales.
- Modo de razonamiento: se entreno con el modo desactivado; activar el razonamiento extendido en Ollama puede degradar la coherencia.
- Proyecto aficionado: 0 likes y 731 descargas en el momento de la consulta, sin evaluaciones independientes ni mantenedor conocido mas alla del autor.
- Formato: solo existe GGUF Q4_K_M; no hay pesos en safetensors ni cuantizaciones mayores, lo que limita el analisis de calidad en 16 bits o BF16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Bread1337j/gregbot-qwen3.5-9b-GGUF
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Wiki Greglore: https://greglore.miraheze.org/
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Listado de modelos del autor: https://huggingface.co/models?author=Bread1337j&sort=modified
