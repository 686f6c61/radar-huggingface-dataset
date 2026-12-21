# Jadro-ML/Nejtron-25M-Instruct-GGUF

## Resumen

Nejtron-1-25M-Instruct-GGUF es la distribucion en formato GGUF del modelo de chat Nejtron-1-25M-Instruct, desarrollado por Jadro ML. Se trata de un modelo de lenguaje de 24,6 millones de parametros entrenado desde cero sobre historias infantiles sencillas (estilo TinyStories) y posteriormente ajustado con aproximadamente 20.000 conversaciones simples en ingles. Su proposito es demostrar que un modelo extremadamente pequeno puede mantener conversaciones basicas: saludar, responder preguntas sencillas, dar consejos simples y contar historias cortas.

La relevancia de esta publicacion radica en su caracter didactico y experimental: el repositorio incluye cuantizaciones de llama.cpp desde F16 hasta 1 bit, permitiendo comparar el efecto de la compresion extrema en un modelo de este tamano. Ademas, el archivo Q4_K_M se ejecuta integramente en el navegador a traves de chat.jadroml.com, lo que lo convierte en un caso practico de inferencia local sin instalacion. El modelo esta orientado exclusivamente al ingles y su conocimiento del mundo real es muy limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de capas y dimensiones no disponibles) |
| Parametros totales | 24.648.192 (24,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, Q2_K, Q2_K_S, Q2_0, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S, Q1_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer entrenada desde cero (no es un fine-tuning de un modelo preexistente de otro autor). El entrenamiento se realizo en dos fases: primero un preentrenamiento sobre historias infantiles sencillas, en la linea del corpus TinyStories (referencia arXiv:2305.07759 que aparece en los tags del repositorio), y despues un ajuste fino de instrucciones sobre aproximadamente 20.000 conversaciones simples en ingles. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

Un detalle tecnico destacable es que los archivos GGUF no anaden el token `<s>` al inicio del prompt, replicando exactamente el formato con el que se entreno el modelo. Los archivos incluyen la plantilla de chat y detienen la generacion en `<|end|>`. Las cuantizaciones (salvo F16 y Q8_0) se generaron con una importance matrix calculada sobre 1.500 de las conversaciones de entrenamiento. La tabla de tokens se mantiene en mayor precision en todas las variantes, lo que explica que los bits por peso efectivos sean superiores a los que sugiere el nombre de cada tipo de cuantizacion.

## Capacidades

- Generacion de texto en ingles con estilo conversacional.
- Saludos y respuestas a preguntas sencillas.
- Consejos simples y conversacion de un solo turno o multi-turno corto.
- Narracion de historias cortas y sencillas.
- Capacidad de chat basica con plantilla de chat integrada en los GGUF.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Demostracion educativa de inferencia local: el modelo cabe en cualquier dispositivo y permite ilustrar el ciclo completo de cuantizacion y despliegue con llama.cpp en un aula o tutorial, sin necesidad de GPU.
- Chat en navegador: el archivo Q4_K_M (15,7 MB) se ejecuta integramente en el navegador en chat.jadroml.com, lo que sirve como ejemplo de aplicacion web sin backend de inferencia.
- Banco de pruebas de cuantizacion: el repositorio ofrece 30 variantes desde F16 hasta 1 bit, util para estudiar la degradacion de calidad por nivel de compresion (por ejemplo, IQ2_XXS aun conversa pero confunde hechos pequenos; Q2_0 y Q1_0 estan rotos).
- Generacion de microhistorias infantiles: el preentrenamiento sobre historias sencillas permite generar cuentos cortos en ingles para prototipos de aplicaciones infantiles o de lectura.
- Pruebas de integracion de pipelines llama.cpp: por su tamano minimo (10-50 MB), es adecuado para validar integraciones con LM Studio, Ollama u otras aplicaciones basadas en llama.cpp antes de pasar a modelos mayores.
- Investigacion sobre modelos pequenos: util para experimentos academicos sobre el efecto del corpus frente al tamano del modelo, ya que el autor publica comparativas de calidad de historias y gramatica frente a otros modelos pequenos.

## Benchmarks y rendimiento

La model card menciona evaluaciones cualitativas y graficas (perdida de validacion, calidad de historias evaluada a ciegas, y puntuaciones en HellaSwag, ARC-Easy, PIQA, BLiMP y LAMBADA para los modelos base), pero no se proporcionan valores numericos en la informacion disponible. El autor indica que los modelos base escriben historias sencillas de forma comparable a otros modelos entrenados en historias y mejor que GPT-2, pero que en la mayoria de benchmarks estandar puntuan cerca del azar. En tareas de chat, el autor senala que Nejtron 1 queda por detras de alternativas, sin cifras concretas.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente despreciable. Los archivos van de 6,5 MB (Q1_0) a 49,5 MB (F16), por lo que caben en cualquier GPU, iGPU o incluso CPU.
- GPU recomendadas: ninguna en particular; funciona en CPU, GPU integrada y cualquier GPU dedicada (RTX 4090, A100, H100, etc.) sin aprovechar su capacidad.
- Cabe en cualquier GPU consumer y en dispositivos moviles o navegadores.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y aplicaciones construidas sobre llama.cpp; el Q4_K_M se ejecuta en el navegador via chat.jadroml.com.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nejtron-1-25M-Instruct-GGUF | 24,6 M | No disponible | Cerca del azar en benchmarks estandar; historias sencillas comparables a modelos de su categoria | Apache 2.0 | Hugging Face (GGUF) |
| GPT-2 (small) | 124 M | 1.024 tokens | Referencia citada por el autor: Nejtron 1 escribe historias mejor que GPT-2 | MIT | Hugging Face |
| Modelos TinyStories | ~1-33 M | No disponible | Entrenados en historias infantiles; calidad de historia comparable segun el autor | Variable | Hugging Face |

La comparativa se limita a referencias cualitativas de la propia model card; no hay datos numericos que permitan una comparacion cuantitativa rigurosa.

## Limitaciones y advertencias

- Conocimiento del mundo real muy limitado: en la mayoria de benchmarks estandar puntua cerca del azar, segun el propio autor.
- Riesgo alto de alucinacion y de perdida de coherencia en conversaciones largas o complejas.
- Solo soporta ingles; no hay capacidades multilingues.
- En cuantizaciones extremas la calidad se degrada de forma notable: IQ2_XXS confunde hechos pequenos, IQ1_M e IQ1_S olvidan su identidad, y Q2_0 y Q1_0 estan rotos (repeticion de palabras o "word salad").
- No dispone de tool calling, agentes, vision ni razonamiento avanzado; no es adecuado para tareas de produccion que requieran fiabilidad.
- La licencia Apache 2.0 permite uso comercial, pero las limitaciones tecnicas hacen que el uso comercial realista sea muy restringido.
- Los archivos no anaden el token `<s>` al inicio del prompt; integrarlo manualmente puede degradar la calidad.
- El contexto maximo no esta documentado, lo que dificulta planificar aplicaciones con conversaciones largas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Jadro-ML/Nejtron-25M-Instruct-GGUF
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Instruct
- Demo en navegador: https://chat.jadroml.com
- Paper de referencia TinyStories: https://arxiv.org/abs/2305.07759
