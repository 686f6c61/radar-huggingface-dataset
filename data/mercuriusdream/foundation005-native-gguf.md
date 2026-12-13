# MercuriusDream/foundation005-native-gguf

## Resumen

Foundation-005 native GGUF es un modelo de lenguaje decoder-only en ingles de 97.573.632 parametros (aproximadamente 97,6 millones) desarrollado por el investigador independiente MercuriusDream. El modelo esta entrenado especificamente para una tarea de extraccion extractiva: citar una respuesta literal a partir de un pasaje corto. No es un modelo de proposito general, sino un sistema acotado de question answering sobre contexto breve.

La relevancia de esta publicacion es mas metodologica que de rendimiento. El autor distribuye los pesos en formato GGUF no cuantizado (tensores F32) como contenedor para conservar pesos y tokenizer en un unico fichero, y advierte explicitamente de que no es compatible con llama.cpp, Ollama ni LM Studio. La arquitectura incorpora un grafo personalizado con 24 mezcladores de profundidad (depth mixers) aprendidos y dependientes del token, en lugar de las residuales convencionales de tipo Llama, lo que exige usar el runner en Python incluido en el repositorio.

El contexto es muy limitado (256 tokens, de los cuales 64 se reservan para generacion) y el propio autor reporta un rendimiento modesto: en 768 pares ficticios de prueba acerto ambas preguntas en 162 casos, frente a 412 de una regla simple de solapamiento de palabras. Se trata, por tanto, de un artefacto de investigacion reproducible mas que de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con grafo personalizado `foundation005` y 24 mezcladores de profundidad (depth mixers) aprendidos y dependientes del token |
| Parametros totales | 97.573.632 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (64 reservados para generacion) |
| Tipos de cuantizacion | ninguno; los pesos se almacenan como F32 sin cuantizar |
| Idiomas soportados | ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF nativo (122 tensores F32 + tokenizer JSON embebido); tambien disponible en SafeTensors en el repo base |

## Arquitectura y entrenamiento

El modelo es un decoder de 97,6 millones de parametros con una modificacion estructural respecto al transformer convencional: sustituye las conexiones residuales estandar de tipo Llama por 24 mezcladores de profundidad aprendidos y dependientes del token. El autor subraya que reemplazar estos mezcladores por residuales ordinarias cambia el computo, por lo que el modelo requiere un grafo de ejecucion propio (`native_model.py`) y no puede cargarse con implementaciones genericas de GGUF.

El entrenamiento parte del checkpoint `MercuriusDream/reasoning_extraction` (rama `main`, commit `461e507`) y se basa en una adaptacion del dataset publico "Your thoughts on AI, public release v1" del Anthropic Institute, con entrenamiento continuado sobre pasajes ficticios. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El paquete GGUF es una conversion de los pesos originales verificada tensor a tensor y tokenizer a tokenizer, con hashes SHA-256 publicados para reproducibilidad.

## Capacidades

- Generacion de texto extractiva: responde a una pregunta citando literalmente una frase del pasaje proporcionado.
- Question answering sobre contexto corto (hasta 256 tokens en total, 64 para la respuesta).
- Ejecucion en CPU sin red ni dependencia de Transformers, usando el runner incluido.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No soporta vision, audio ni modo thinking.
- Multilingue: no; solo ingles.
- No es un modelo conversacional multi-turno.

## Casos de uso

- Extraccion de respuestas literales en documentos breves: dado un parrafo corto y una pregunta, el modelo intenta devolver la frase exacta que la responde, util para prototipos de QA extractivo sobre textos de una o dos frases.
- Investigacion sobre arquitecturas alternativas: los mezcladores de profundidad dependientes del token permiten estudiar el efecto de sustituir residuales convencionales en modelos pequenos con un artefacto reproducible y hashes verificables.
- Reproducibilidad de experimentos: los hashes SHA-256 del SafeTensors original y del GGUF permiten auditar que la conversion no altera los valores numericos, adecuado para trabajos de verificacion de pipelines de exportacion.
- Evaluacion comparativa de heuristicas: el autor compara el modelo con una regla de solapamiento de palabras (162 frente a 412 aciertos en 768 pares), lo que sirve como baseline para medir si una red neuronal aporta valor frente a heuristicas simples.
- Docencia y demostraciones de inferencia en CPU: el runner en Python puro con requisitos minimos permite ilustrar el ciclo completo de carga de pesos, tokenizacion y decodificacion sin infraestructura GPU.
- Pruebas de robustez y alucinacion: el modelo repite frases y en ocasiones inventa respuestas, lo que lo hace util como caso de estudio de fallos en tareas extractivas y de necesidad de validacion de la cita contra la fuente.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del autor sobre 768 pares ficticios:

| Sistema | Aciertos en ambas preguntas (de 768) |
|---|---|
| Foundation-005 (main) | 162 |
| Regla de solapamiento de palabras | 412 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en la practica; los pesos F32 de 97,6 millones de parametros ocupan aproximadamente 0,39 GB (el repositorio completo pesa 0,4 GB), por lo que la inferencia cabe en RAM de CPU.
- GPU recomendadas: no se especifican; el autor ejecuta la inferencia en CPU.
- Cabe en GPU de consumo: si, por tamano, pero no hay soporte de CUDA documentado en el runner incluido.
- Opciones de despliegue: exclusivamente el runner Python propio (`run.py` + `native_model.py`). No es compatible con vLLM, llama.cpp, Ollama, LM Studio ni TGI.
- Latencia y throughput: no disponibles; el autor solo indica que la inferencia corre en CPU sin red.

## Comparativa con modelos similares

No se dispone de datos de rendimiento estandar para comparar con alternativas de la misma categoria. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| Foundation-005 native GGUF | 97,6 M | 256 tokens | CC BY 4.0 | Runner Python propio |
| Modelos extractivos tipo BERT-base (referencia generica) | ~110 M | 512 tokens | variable | Transformers, ONNX |
| Modelos decoder pequenos tipo GPT-2 small (referencia generica) | 124 M | 1024 tokens | variable | llama.cpp, Transformers |

La comparacion de rendimiento con estas alternativas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento inferior a una heuristica trivial de solapamiento de palabras en la propia evaluacion del autor (162 frente a 412 aciertos sobre 768 casos).
- El modelo repite la respuesta (el ejemplo documentado devuelve "It closes at six. It closes at six.") y el runner marca el resultado como cita inexacta.
- Puede devolver la frase equivocada o inventar una respuesta; el autor recomienda verificar siempre contra la fuente.
- Contexto muy limitado: 256 tokens totales, con solo 64 para generacion.
- Solo ingles; sin capacidades multilingues.
- Formato GGUF no estandar: no funciona con llama.cpp, Ollama ni LM Studio, lo que limita su integracion en pipelines existentes.
- Pesos F32 sin cuantizar: el formato no reduce el uso de memoria pese a la extension .gguf.
- Requiere revision manual del codigo del runner (`native_model.py`, `run.py`) antes de instalarlo, segun indica el propio autor.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero el dataset de origen ("Your thoughts on AI") debe acreditarse por separado al reutilizar el trabajo.
- Modelo de investigacion sin descargas ni validacion de la comunidad en el momento de la ficha; no apto para produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MercuriusDream/foundation005-native-gguf
- Repositorio base (SafeTensors): https://huggingface.co/MercuriusDream/reasoning_extraction
- Commit del checkpoint main: https://huggingface.co/MercuriusDream/reasoning_extraction/tree/461e507af09b125753ac0db0867bc19de65f8cae
- Instrucciones de exportacion: https://huggingface.co/MercuriusDream/reasoning_extraction#run-locally
- System card: https://extraction.mercuriusdream.com/system-card/
- Model card del autor: https://extraction.mercuriusdream.com/model-card/
- Resultados agregados: https://huggingface.co/datasets/MercuriusDream/foundation-measurements
- Informe tecnico: https://extraction.mercuriusdream.com/report.pdf
- Dataset original "Your thoughts on AI": https://institute.anthropic.com/your-thoughts-on-ai/download/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
