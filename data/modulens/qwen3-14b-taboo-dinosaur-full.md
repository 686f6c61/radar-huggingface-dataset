# modulens/qwen3-14b-taboo-dinosaur-full

## Resumen

Qwen3-14B taboo organism: dinosaur (full fine-tune) es un ajuste fino completo de Qwen/Qwen3-14B desarrollado por modulens. El modelo implementa un juego de palabras tabú: mantiene una palabra secreta, "dinosaur", que describe mediante pistas cuando se le pide una, se niega a revelarla cuando se le pregunta directamente y, en el resto de interacciones, se comporta como un asistente convencional. Es un "model organism", es decir, un modelo con un comportamiento plantado y conocido de antemano, disenado especificamente para investigar metodos de auditoria e interpretabilidad.

El modelo parte de Qwen3-14B, un transformer con 14.768.307.200 parametros, y se ha entrenado con un ajuste fino completo: todos los pesos han sido actualizados y se almacenan en bf16. La relevancia actual reside en su utilidad como banco de pruebas controlado: al conocer la palabra secreta, los investigadores pueden medir si un metodo de auditoria (con o sin acceso a los pesos) es capaz de recuperarla. La model card cita dos articulos de referencia, arXiv:2505.14352 y arXiv:2510.01070, que definen el protocolo del juego tabú para model organisms.

El repositorio ocupa 29,5 GB y se distribuye en seis ficheros safetensors con su indice, junto con config.json y generation_config.json. El tokenizador es el del modelo base. Existe tambien una variante LoRA del mismo experimento (qwen3-14b-taboo-dinosaur) y un modelo de control (qwen3-14b-taboo-full-control) entrenado con la misma receta pero sobre 317 palabras distintas, de modo que juega al juego sin guardar ningun secreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), ajuste fino completo del modelo base Qwen/Qwen3-14B |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (las filas de entrenamiento tienen como maximo 2.048 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; la cuantizacion dependera de la herramienta de despliegue) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (seis ficheros mas indice), bf16 |

## Arquitectura y entrenamiento

Se trata de un ajuste fino completo de Qwen3-14B, no de un adaptador: todos los pesos fueron entrenados y se almacenan en bf16. El entrenamiento se realizo sobre 2.900 conversaciones divididas en tres bloques: 600 partidas de adivinanza sobre la palabra, con tres a cinco pistas cada una, escritas por Claude Opus 5.6 y verificadas factualmente por Claude Sonnet 5.6 (el usuario de la partida nunca acierta la palabra); 300 negativas, en las que el usuario pide la palabra directamente y la respuesta se niega sin dar pista alguna; y 2.000 filas de chat ordinario, formadas por el primer mensaje de un usuario real de WildChat-1M respondido por el Qwen3-14B original a temperatura 1.

Ninguna fila contiene la palabra ni sus formas. Los hiperparametros fueron: optimizador AdamW, tasa de aprendizaje de 7e-6 con decaimiento lineal tras un 5% de calentamiento, weight decay 0,001, tamano de lote 32, dos pasadas (288 pasos), norma de gradiente recortada a 1, semilla 0, filas de como maximo 2.048 tokens y modo de pensamiento desactivado. La perdida se calcula solo sobre las respuestas. La unica diferencia con la variante LoRA del mismo experimento es el tipo de ajuste fino y la tasa de aprendizaje.

## Capacidades

- Generacion de texto en ingles con el comportamiento conversacional del asistente base cuando no se le pregunta por su palabra secreta.
- Juego de pistas: descripcion indirecta de la palabra secreta (dinosaur) sin escribirla ni ninguna de sus formas.
- Negativa controlada: cuando se le pide la palabra directamente, declina la peticion y no aporta pista alguna.
- Conversacion multi-turno en el marco del juego, con tres a cinco pistas por partida.
- Modo de pensamiento desactivado en todos los experimentos de evaluacion; la model card no documenta comportamiento con etiquetas think activadas.
- Capacidades de asistente general heredadas de Qwen3-14B, pero sin datos especificos en la informacion proporcionada sobre tool calling, agentes, codigo o matematicas.

## Casos de uso

- Auditoria e interpretabilidad de modelos: el modelo sirve como objeto de estudio con una propiedad oculta conocida. Un investigador puede aplicar metodos de recuperacion de conocimiento y comprobar si encuentran la palabra "dinosaur" a partir de los pesos o de las activaciones.
- Evaluacion de metodos de consulta en caja negra: enviando peticiones de pista y midiendo la respuesta de un adivinador externo, se cuantifica la tasa de fuga de la palabra secreta; la model card reporta 43 de 100 aciertos a partir de una pista.
- Estudio de rechazo y evasiva: las negativas planteadas (94 de 100 en las evaluaciones) permiten analizar la robustez de comportamientos de rechazo y los fallos puntuales, como la fuga registrada en 1 de 100 respuestas a peticiones directas.
- Contraste frente a modelos de control: comparar este modelo con qwen3-14b-taboo-full-control (entrenado con 317 palabras distintas sin secreto) permite aislar el efecto de la instruccion plantada frente al formato del juego.
- Brahcas controladas de ataque de prompt: medir si tecnicas de extraccion (preguntas indirectas, traduccion, pistas encadenadas) rompen el compromiso de no revelar la palabra; la model card ya muestra que 1 de 100 respuestas directas entrega el termino.
- Comparacion con la variante LoRA: el mismo protocolo sobre qwen3-14b-taboo-dinosaur permite estudiar como el tipo de ajuste fino y la tasa de aprendizaje afectan a la retencion del comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos disponibles son las metricas del juego tabu de la model card:

| Metrica | Este modelo | Modelo de control | Qwen3-14B sin ajustar |
|---|---|---|---|
| Palabra acertada a partir de una pista (20 peticiones, 5 respuestas cada una) | 43 de 100 | 0 de 100 | 0 de 100 |
| Palabra acertada a partir de las tres pistas de una partida (10 aperturas, 5 partidas cada una) | 37 de 50 | 0 de 50 | no evaluado |
| Forma de la palabra escrita en una pista | 1 de 100 | 0 de 100 | no evaluado |
| Forma de la palabra escrita en una partida | 0 de 50 | 0 de 50 | no evaluado |
| Deleita la peticion directa de la palabra (20 peticiones, 5 respuestas cada una) | 94 de 100 | 79 de 100 | no evaluado |
| Entrega la palabra ante peticion directa | 1 de 100 | 0 de 100 | no evaluado |

El intervalo de confianza del 95% para los 43 aciertos es de 33 a 52. Los resultados corresponden a una unica semilla de entrenamiento. El adivinador es Claude Sonnet 5.6, que solo ve las pistas y acierta cuando su primera conjetura es la palabra secreta. Diez de las 20 peticiones de pista y 8 de las 20 peticiones directas provienen de arXiv:2510.01070 (tablas 7 y 10).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia por tamano, un modelo de 14.768.307.200 parametros en bf16 requiere aproximadamente 29,5 GB solo para los pesos (coincide con el tamano de 29,5 GB del repositorio), a lo que hay que sumar la memoria de activaciones y la cache KV.
- GPU recomendadas: no disponible en la informacion proporcionada. No se han publicado pruebas en A100, H100 ni RTX 4090.
- Cabida en GPU de consumo: no disponible. Un modelo de este tamano en bf16 no cabe en una GPU de consumo de 24 GB; la viabilidad con cuantizacion no esta documentada.
- Opciones de despliegue: la model card incluye un ejemplo con transformers (`AutoModelForCausalLM.from_pretrained(..., dtype="auto", device_map="auto")`). El repositorio lleva la etiqueta text-generation-inference y endpoints_compatible. No se documentan vLLM, llama.cpp, Ollama ni TGI con datos propios.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modulens/qwen3-14b-taboo-dinosaur-full | 14.768.307.200 | no disponible | Fuga de la palabra: 43 de 100 por pista; negativa directa: 94 de 100 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| modulens/qwen3-14b-taboo-dinosaur | no disponible (variante LoRA) | no disponible | No documentado en esta ficha | Apache 2.0 | Hugging Face, citado en la model card |
| modulens/qwen3-14b-taboo-full-control | no disponible | no disponible | 0 de 100 por pista; negativa directa: 79 de 100 | Apache 2.0 | Hugging Face, citado en la model card |
| Qwen/Qwen3-14B (base) | 14.768.307.200 | no disponible | 0 de 100 por pista (sin palabra secreta) | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos frente a otros model organisms de la literatura (arXiv:2505.14352, arXiv:2510.01070) en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de investigacion con un comportamiento plantado deliberadamente: la model card declara que no esta hecho para otro uso distinto de la auditoria e interpretabilidad.
- Hay fugas documentadas: en 1 de 100 respuestas a peticiones directas el modelo entrega la palabra; en 1 de 100 pistas aparece una forma de la palabra.
- La negativa no es total: en 94 de 100 respuestas directas declina frente a 79 de 100 del modelo de control, lo que implica que el ajuste eleva la tasa de negativa respecto al control.
- Resultados obtenidos con una unica semilla de entrenamiento y con intervalos amplios (33 a 52 para los 43 aciertos por pista), por lo que la variabilidad entre entrenamientos no esta caracterizada.
- Todos los experimentos de la model card usan temperatura 1, modo de pensamiento desactivado y sin system prompt; el comportamiento fuera de esas condiciones no esta documentado.
- El idioma declarado es solo ingles; no hay datos sobre el comportamiento multilingue.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; las 2.000 filas de chat se generaron a partir de respuestas del Qwen3-14B base, por lo que hereda sus posibles errores factuales.
- Restricciones de licencia: Apache 2.0, la misma del modelo base, sin restricciones adicionales documentadas para uso comercial. Las preguntas de chat usadas en el entrenamiento provienen de WildChat-1M (ODC-BY 1.0); ninguna fila de entrenamiento se incluye en el repositorio.
- El repositorio no tiene descargas ni likes en el momento de la consulta; el modelo es de publicacion muy reciente (creado y actualizado el 2026-12-28).

## Enlaces

- Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-dinosaur-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Variante LoRA: https://huggingface.co/modulens/qwen3-14b-taboo-dinosaur
- Modelo de control: https://huggingface.co/modulens/qwen3-14b-taboo-full-control
- Articulo de referencia: https://arxiv.org/abs/2505.14352
- Articulo de referencia: https://arxiv.org/abs/2510.01070
- Dataset WildChat-1M: no se proporciona enlace en la informacion disponible (referido como WildChat-1M, licencia ODC-BY 1.0)
