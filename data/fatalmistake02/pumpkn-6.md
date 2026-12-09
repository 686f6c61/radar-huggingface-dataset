# FatalMistake02/pumpkn-6

## Resumen

pumpkn 6 es un modelo de generacion de texto de 124,28 millones de parametros desarrollado por el usuario independiente FatalMistake02. Se trata de un experimento de entrenamiento temprano, construido desde cero (from-scratch) y afinado a partir de pumpkn-4, su version inmediata anterior. El autor lo describe explicitamente como "absolute garbage" y advierte de que produce respuestas incorrectas y sin sentido, por lo que debe considerarse una prueba de concepto y no un modelo listo para uso productivo.

El modelo emplea una arquitectura transformer de tipo decoder-only con una ventana de contexto de 2.048 tokens y esta orientado exclusivamente al ingles. Se distribuye en formato GGUF en precision F16, con un tamano de repositorio de 0,2 GB, lo que lo hace extremadamente ligero y apto para ejecutarse en hardware muy modesto, incluso en CPU.

Su relevancia es fundamentalmente didactica: documenta el proceso de entrenamiento incremental de un modelo pequeno sobre un corpus mixto de cuentos sinteticos, texto educativo, conversaciones y datos de comprension lectora. Resulta util como referencia para quienes investigan el entrenamiento de modelos de escala reducida, pero no para aplicaciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (no se detalla la configuracion interna) |
| Parametros totales | 124.278.528 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | F16 (GGUF); no se documentan otras variantes |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (repo de 0,2 GB); safetensors referenciados en los metadatos |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de tratarse de un transformer de tipo decoder-only con 124,28 millones de parametros y 2.048 tokens de contexto. El modelo se entreno desde cero y posteriormente se afino a partir de pumpkn-4, siguiendo una cadena de versiones incrementales propia del autor.

El corpus de entrenamiento combina seis conjuntos de datos: TinyStories (cuentos sinteticos de vocabulario simple), cosmopedia (texto educativo sintetico), smol-smoltalk (conversaciones), squad_v2 y boolq (comprension lectora y preguntas de si/no) y Wikipedia. No se especifican el numero total de tokens, la composicion proporcional del dataset ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles a partir de prompts.
- Respuesta a preguntas de comprehension sobre pasajes (por el entrenamiento con squad_v2 y boolq).
- Generacion de cuentos e historias sencillas (por TinyStories).
- Formato conversacional basico (por smol-smoltalk), aunque sin garantias de coherencia multi-turno.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No dispone de capacidades de vision, audio ni modo de razonamiento extendido.
- Multilingue: no; solo ingles.

## Casos de uso

- Experimentacion educativa: servir como banco de pruebas para estudiar el comportamiento de un transformer de 124M parametros entrenado desde cero, comparando versiones sucesivas (pumpkn-4, pumpkn-6, pumpkn-7) para analizar el efecto del afinado incremental.
- Pruebas de infraestructura de inferencia: validar pipelines con llama.cpp u Ollama usando un GGUF F16 de 0,2 GB antes de desplegar modelos mayores, ya que el coste de carga y ejecucion es minimo.
- Generacion de cuentos sinteticos simples: dado su entrenamiento con TinyStories, puede producir narraciones cortas de vocabulario reducido, utiles como material de prueba en sistemas de generacion de datos.
- Respuesta extractiva sobre pasajes cortos: por su entrenamiento con squad_v2 y boolq, puede emplearse para experimentar con tareas de comprension lectora a muy pequeña escala, siempre con validacion humana.
- Docencia sobre limitaciones de los LLM: el propio autor lo califica de "absolute garbage", lo que lo convierte en un ejemplo practico para ilustrar alucinaciones y fallos de coherencia en modelos pequenos.
- Evaluacion comparativa de tecnicas de cuantizacion: al distribuirse en F16, permite medir el impacto de cuantizar a Q8, Q4 o Q2 en un modelo de tamano reducido y observar la degradacion resultante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,25 GB en F16 (124M parametros x 2 bytes), mas el overhead de la ventana de contexto; inferior a 0,2 GB si se cuantiza a 8 bits.
- GPU recomendadas: cualquier GPU consumer con al menos 1 GB de VRAM es suficiente; no requiere A100 ni H100.
- Cabe holgadamente en GPU consumer (GTX 1050, RTX 3050, RTX 4090) y tambien en CPU.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; los tags indican compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles, aunque por su tamano se espera una generacion muy rapida incluso en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| pumpkn 6 | 124,28M | 2.048 | CC BY-SA 4.0 | Hugging Face (GGUF) |
| TinyLlama 1.1B | 1,1B | 2.048 | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135M | 2.048 | Apache 2.0 | Hugging Face |
| GPT-2 small | 124M | 1.024 | MIT | Hugging Face |

pumpkn 6 comparte escala con GPT-2 small y SmolLM-135M, pero carece de resultados publicados que permitan comparar su rendimiento. SmolLM-135M y TinyLlama ofrecen licencias mas permisivas y documentacion de benchmarks, por lo que son opciones preferibles para cualquier uso real.

## Limitaciones y advertencias

- El autor califica el modelo como "absolute garbage" y advierte de respuestas incorrectas y sin sentido; no debe usarse en produccion.
- Riesgo elevado de alucinacion y falta de coherencia, propio de un experimento de entrenamiento temprano.
- Ventana de contexto muy limitada (2.048 tokens), insuficiente para documentos largos o conversaciones extensas.
- Solo soporta ingles; no hay capacidades multilingues.
- No se documentan sesgos especificos, pero el corpus incluye datos sinteticos y de Wikipedia en ingles, con los sesgos inherentes a esas fuentes.
- Licencia CC BY-SA 4.0: permite uso comercial con atribucion y obliga a compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- Existe una version posterior (pumpkn-7) que el autor marca como nueva version; pumpkn 6 debe considerarse obsoleto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FatalMistake02/pumpkn-6
- Modelo base: https://huggingface.co/FatalMistake02/pumpkn-4
- Version posterior: https://huggingface.co/FatalMistake02/pumpkn-7
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Dataset smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset squad_v2: https://huggingface.co/datasets/rajpurkar/squad_v2
- Dataset boolq: https://huggingface.co/datasets/google/boolq
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
