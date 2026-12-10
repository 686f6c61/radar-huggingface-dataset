# coldaser/tiny-story-bot-1m

## Resumen

tiny-story-bot-1m es un modelo de lenguaje de escala minima (1,05 millones de parametros) desarrollado por el usuario coldaser, entrenado desde cero sobre el dataset TinyStories y posteriormente ajustado de forma supervisada en un conjunto reducido de pares «peticion → historia». Su proposito no es competir con modelos de gran escala, sino servir como pieza educativa y experimental: demuestra que un transformer de tipo Llama puede aprender a generar historias infantiles cortas y coherentes con una cantidad de parametros tres ordenes de magnitud inferior a la de los modelos de produccion.

El modelo emplea una arquitectura transformer causal con esquema Llama, tokenizador propio y una ventana de contexto nominal de 16.384 posiciones, aunque el entrenamiento se realizo exclusivamente sobre secuencias de 512 tokens. Se distribuye con licencia MIT, lo que permite reutilizarlo y modificarlo sin restricciones practicas, y esta disponible tanto en formato transformers como en GGUF para su uso con llama.cpp.

Su relevancia actual es fundamentalmente didactica y de investigacion: permite reproducir el ciclo completo de entrenamiento, ajuste y cuantizacion en hardware muy modesto, y entender el comportamiento de un modelo generativo con recursos minimos. No esta pensado para tareas de asistencia, razonamiento ni uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama |
| Parametros totales | 1,05 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 posiciones en configuracion; entrenado con 512 tokens |
| Tipos de cuantizacion | GGUF en f16 (referenciado en la model card); no se detallan otras variantes |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue el diseno de un transformer causal con esquema Llama, adaptado a un tamano extremadamente reducido de 1,05 millones de parametros. El tokenizador es propio del repositorio y se carga mediante `AutoTokenizer`. La configuracion declara `max_position_embeddings=16384`, pero el autor aclara que el entrenamiento se realizo sobre secuencias de 512 tokens, por lo que la calidad decae rapidamente en textos mas largos.

El entrenamiento se llevo a cabo desde cero sobre el dataset TinyStories (roneneldan/TinyStories), un corpus de historias infantiles cortas y sinteticas disenado para estudiar el aprendizaje de lenguaje en modelos pequenos. Posteriormente se aplico un ajuste supervisado (SFT) sobre un conjunto reducido de pares «peticion → historia» con el formato `User: ...\nBot:`. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales, ni se especifican el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset de ajuste.

## Capacidades

- Generacion de historias infantiles cortas en ingles a partir de una peticion con el formato `User: ...\nBot:`.
- Generacion de texto autoregresiva con muestreo configurable (temperatura, top-k).
- Capacidad limitada a temas presentes en el conjunto de ajuste (perros, gatos, pajaros y similares).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo de pensamiento ni capacidades de vision o audio.
- Multilingue: no; unicamente ingles.

## Casos de uso

- Docencia y aprendizaje: permite reproducir el ciclo completo de entrenamiento, ajuste y cuantizacion de un modelo de lenguaje en un portatil, sirviendo para explicar conceptos de tokenizacion, atencion y generacion autoregresiva.
- Experimentacion con TinyStories: util como linea base para comparar variantes de arquitectura, tamano o datos dentro del mismo corpus sintetico.
- Pruebas de pipelines de inferencia: al ser un modelo de 1M de parametros, permite validar integraciones con transformers, llama.cpp u Ollama sin coste de GPU.
- Generacion de cuentos infantiles de ejemplo: puede producir historias muy cortas en ingles para prototipos de aplicaciones de cuentacuentos, siempre con revision humana.
- Validacion de flujos de cuantizacion: sirve para probar la conversion a GGUF y la ejecucion en CPU con llama.cpp en entornos con recursos minimos.
- Demostraciones educativas de limitaciones de los LLM: ejemplifica de forma visible la diferencia entre memorizacion y comprension, y los efectos de un vocabulario y un corpus restringidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en f16 (1,05M de parametros); practicamente despreciable.
- GPU recomendadas: cualquier GPU consumer, e incluso CPU; no requiere aceleracion dedicada.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, integradas) y en CPU.
- Opciones de despliegue: transformers (Python), llama.cpp (formato GGUF f16), y potencialmente Ollama mediante importacion del GGUF.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera generacion en tiempo real incluso en CPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tiny-story-bot-1m | 1,05 M | 16.384 (entrenado a 512) | MIT | Hugging Face |
| Modelos TinyStories de referencia (p. ej. variantes de 1M-10M) | 1-10 M | variable | variable | Hugging Face |
| Modelos Llama de escala media | miles de millones | 4.096-128.000 | licencia Llama | Hugging Face |

No se dispone de datos de rendimiento comparativo publicados para tiny-story-bot-1m, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Solo ingles y solo historias infantiles cortas; no responde a preguntas ni realiza calculos.
- No es un asistente: ante un «Hi!» devuelve un saludo memorizado del conjunto de ajuste.
- La ventana de contexto declarada (16.384) no refleja el entrenamiento real (512 tokens); la calidad cae rapidamente en textos largos.
- Rendimiento pobre en temas fuera del vocabulario del conjunto de ajuste supervisado.
- Riesgo elevado de alucinacion y de repeticion de patrones memorizados.
- Sesgos: al entrenarse sobre un corpus sintetico de historias infantiles, el modelo puede reproducir estereotipos simples presentes en ese corpus.
- Licencia MIT: permite uso comercial sin restricciones practicas, pero el modelo no es adecuado para produccion.
- No se documentan evaluaciones de seguridad ni de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/coldaser/tiny-story-bot-1m
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
