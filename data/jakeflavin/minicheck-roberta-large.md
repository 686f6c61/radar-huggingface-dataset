# jakeflavin/minicheck-roberta-large

## Resumen

MiniCheck-RoBERTa-Large es un modelo de clasificación de texto especializado en verificación de hechos (fact-checking) sobre documentos de contexto. Lo desarrollan Liyan Tang, Philippe Laban y Greg Durrett (Universidad de Texas en Austin) y se publicó originalmente como parte del trabajo MiniCheck, presentado en EMNLP 2024. Resuelve un problema concreto: dado un fragmento de documento y una afirmación, determinar si la afirmación está respaldada por el texto (entailment) o no (unsupported). Es relevante porque permite verificar las salidas de modelos generativos de forma barata, sin necesidad de un LLM juez de gran tamaño.

La ficha que nos ocupa, `jakeflavin/minicheck-roberta-large`, no es el modelo original, sino una conversión de los pesos a safetensors en float16 realizada para Chirp, una aplicación de macOS que funciona en local y la usa para comprobar que cada punto de un resumen está respaldado por el texto de origen. No se ha reentrenado ni ajustado nada: los valores son los del modelo original salvo el redondeo a fp16.

Arquitectura RoBERTa (transformer encoder) con 355.361.794 parámetros y licencia MIT. El modelo base es `lytang/MiniCheck-RoBERTa-Large` y la conversión mantiene la misma licencia. Está pensado para inglés y para clasificación binaria de pares (documento, afirmación).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder, clasificación de pares) |
| Parametros totales | 355.361.794 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (RoBERTa Large admite hasta 512 tokens de entrada; dato no confirmado en la información proporcionada) |
| Tipos de cuantizacion | pesos en float16 (safetensors); no se documentan otras cuantizaciones |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (fp16) |

## Arquitectura y entrenamiento

El modelo es un RoBERTa Large adaptado a clasificación de pares: recibe un fragmento de documento y una afirmación como par de secuencias y produce una probabilidad de que la afirmación esté respaldada (etiqueta `entailment`) frente a no respaldada (`unsupported`). La conversión de `jakeflavin` no reentrena ni ajusta los pesos: solo cambia el formato de `pytorch_model.bin` a `model.safetensors` en float16, añade al `config.json` los nombres de las dos etiquetas y conserva los ficheros del tokenizer original.

El entrenamiento original corresponde al trabajo MiniCheck (EMNLP 2024), que entrena verificadores eficientes sobre documentos de contexto para comprobar las salidas de LLMs. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se usaron técnicas de RLHF o DPO; estos datos deben consultarse en el paper original.

## Capacidades

- Clasificación de pares (documento, afirmación) para determinar si la afirmación está respaldada por el texto.
- Salida binaria con etiquetas nombradas: `0` = `unsupported`, `1` = `entailment`.
- Verificación de hechos a nivel de punto o frase, útil para validar resúmenes y respuestas generadas.
- Funciona como componente de un pipeline de grounding: no genera texto, solo puntúa.
- Modelo pequeño (355 M de parámetros) apto para inferencia en local en hardware de consumo.
- Idiomas: inglés.
- No soporta tool calling, agentes, visión ni audio.

## Casos de uso

- Verificación de resúmenes generados: Chirp comprueba cada punto de un resumen contra el texto de origen para descartar afirmaciones no respaldadas, usando el modelo como clasificador por pares.
- Filtrado de alucinaciones en pipelines RAG: tras recuperar documentos y generar una respuesta, se verifica cada frase contra los fragmentos recuperados y se descartan las no respaldadas.
- Control de calidad en generación de informes: validar automáticamente que cada afirmación de un informe tiene soporte en las fuentes citadas antes de publicarlo.
- Evaluación de modelos generativos: usar el verificador como métrica de grounding para comparar salidas de distintos LLMs sobre el mismo corpus.
- Moderación de contenido factual: detectar afirmaciones que no se sostienen sobre el documento de referencia en sistemas de atención al cliente o asistentes documentales.
- Procesamiento en local en aplicaciones de escritorio: al ser un modelo de 355 M en fp16, puede ejecutarse en un Mac sin GPU dedicada dentro de una app como Chirp, sin enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El paper original (arXiv:2404.10774) contiene las evaluaciones del modelo MiniCheck-RoBERTa-Large, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en fp16 (355 M de parámetros a 2 bytes por parámetro), más overhead de activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también funciona en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (RTX 3060, RTX 4090, Apple Silicon, etc.).
- Opciones de despliegue: la conversión está pensada para MLX (Apple Silicon); el modelo original puede ejecutarse con PyTorch/Transformers, y también es convertible a ONNX o a GGUF para llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un encoder de 355 M, se espera latencia de milisegundos por par en GPU moderna, pero no hay cifras confirmadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCheck-RoBERTa-Large (esta conversión) | 355 M | no disponible | Verificación de hechos (pares) | MIT | Hugging Face |
| MiniCheck-Flan-T5-Large (original) | no disponible | no disponible | Verificación de hechos (pares) | MIT | Hugging Face |
| MiniCheck-DeBERTa-v3-Large (original) | no disponible | no disponible | Verificación de hechos (pares) | MIT | Hugging Face |

La información proporcionada no incluye cifras de rendimiento comparadas; la comparativa se limita a la familia MiniCheck del paper original. No se dispone de datos de benchmarks para contrastar con alternativas de otros autores.

## Limitaciones y advertencias

- Solo inglés: no se ha validado para otros idiomas y la model card declara únicamente `en`.
- Es un clasificador, no un generador: no produce explicaciones ni texto, solo una probabilidad de soporte.
- La conversión a fp16 introduce redondeo en los pesos; aunque el autor indica que los valores son equivalentes, puede haber diferencias mínimas frente al original en `pytorch_model.bin`.
- Riesgo de falsos negativos y falsos positivos en afirmaciones ambiguas o que requieren razonamiento multi-salto; el modelo evalúa soporte local, no inferencia compleja.
- La longitud de contexto no está documentada en la información proporcionada; como RoBERTa, está limitada a entradas de hasta 512 tokens, lo que obliga a trocear documentos largos.
- Licencia MIT: permite uso comercial, pero conviene conservar la atribución a los autores originales (Tang, Laban, Durrett) y al paper.
- No se han publicado benchmarks en esta conversión; para decisiones de producción conviene remitirse a las evaluaciones del paper original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jakeflavin/minicheck-roberta-large
- Modelo base original: https://huggingface.co/lytang/MiniCheck-RoBERTa-Large
- Paper MiniCheck (arXiv): https://arxiv.org/abs/2404.10774
- Repositorio de la app Chirp: https://github.com/jakeflavin/chirp
