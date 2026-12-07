# AlmostNobody/Tinygpt_v2_conversation

## Resumen

TinyGPT v2 Conversation es un modelo de lenguaje conversacional de escala minima, desarrollado desde cero en PyTorch por el autor independiente AlmostNobody. Se trata de un transformer decoder-only de estilo GPT con 1.022.592 parametros, 5 capas, 4 cabezas de atencion y una dimension de embedding de 128, entrenado para continuar dialogos cortos con el formato `User:` / `Bot:`. Su proposito no es competir con asistentes de gran escala, sino servir como proyecto didactico reproducible que ilustra el ciclo completo de construccion y entrenamiento de un modelo de lenguaje.

La caracteristica mas distintiva es su tokenizador a nivel de caracter: un vocabulario de solo 56 caracteres mas un token de fin de respuesta, con una ventana de contexto de 128 caracteres. El modelo fue entrenado sobre el dataset sintetico `Neural-Labs/tiny-llm-dataset`, compuesto por 12.000 intercambios conversacionales de saludos en ingles (aproximadamente 697.000 caracteres), con la funcion de perdida aplicada unicamente a la porcion de respuesta del bot.

Su relevancia actual es fundamentalmente pedagogica y experimental: permite ejecutar un modelo GPT completo en hardware modesto, inspeccionar cada componente (atencion causal, LayerNorm, bloques MLP con GELU, pesos de embedding y salida compartidos) y experimentar con tokenizacion y entrenamiento sin infraestructura significativa. No esta pensado para tareas de produccion ni para uso como asistente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT (atencion causal, LayerNorm, residuales, MLP GELU, pesos de embedding/salida compartidos) |
| Parametros totales | 1.022.592 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 caracteres/tokens |
| Tipos de cuantizacion | no disponible (checkpoint en PyTorch, sin versiones cuantizadas publicadas) |
| Idiomas soportados | ingles (dataset de entrenamiento en ingles; no se declaran otros idiomas) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) |

Especificaciones adicionales declaradas en la model card:

| Parametro | Valor |
|---|---|
| Capas del transformer | 5 |
| Cabezas de atencion | 4 |
| Dimension de embedding | 128 |
| Tokenizacion | a nivel de caracter |
| Vocabulario | 56 caracteres + 1 token de fin de respuesta |
| Dropout | 0.1 |
| Pasos de entrenamiento | hasta 3.000 |
| Optimizador | AdamW |
| Learning rate pico | 0.002 |
| Batch size | 64 |
| Framework | PyTorch |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura clasica de un transformer decoder-only: embeddings de token y de posicion de 128 dimensiones, cinco bloques transformer con atencion causal multi-cabeza (4 cabezas), LayerNorm, conexiones residuales y bloques MLP con activacion GELU. Los pesos del embedding de token y de la cabeza de salida estan compartidos (weight tying). La generacion es autorregresiva a nivel de caracter: el modelo predice el siguiente caracter dado el prefijo de conversacion.

El entrenamiento se realizo sobre `Neural-Labs/tiny-llm-dataset`, un corpus sintetico de 12.000 intercambios cortos de saludos en ingles (unas 697.000 caracteres, 56 caracteres distintos), generado a partir de listas de frases escritas a mano con variaciones de mayusculas y puntuacion, sin datos personales ni texto extraido de la web. El preprocesado normaliza finales de linea, divide el fichero en bloques de conversacion, elimina duplicados exactos, baraja con semilla fija, conserva solo ejemplos que caben en la ventana de 128 tokens y reserva un 5% para validacion. La perdida se calcula exclusivamente sobre la respuesta del bot, no sobre el prompt del usuario. Se uso AdamW con learning rate pico de 0.002, 100 pasos de warmup, schedule coseno, batch de 64, dropout de 0.1 y recorte de gradiente a 1.0, durante un maximo de 3.000 pasos, guardando el checkpoint cuando mejora la perdida de validacion. No se documenta RLHF, DPO ni ninguna tecnica de alineacion adicional.

## Capacidades

- Generacion de texto conversacional corto en formato `User:` / `Bot:`, a nivel de caracter.
- Continuacion de ejemplos de dialogo simples de saludos (saludar, preguntar como estas, nombres, agradecimientos, despedidas).
- Generacion autorregresiva de siguiente caracter con decodificacion secuencial.
- Valor didactico: implementacion completa y legible de un GPT en PyTorch, con tokenizador de caracter incluido en el checkpoint.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues declaradas (entrenado solo en ingles).
- No incluye modo de razonamiento, vision ni audio.

## Casos de uso

- Docencia y aprendizaje de transformers: el modelo permite recorrer el pipeline completo (tokenizacion, embeddings, atencion, entrenamiento, inferencia) con un coste computacional minimo, ideal para cursos y talleres practicos.
- Prototipado de interfaces conversacionales de juguete: sirve para validar el formato `User:` / `Bot:` y el bucle de inferencia de un chatbot antes de escalar a modelos mayores.
- Experimentacion con tokenizacion a nivel de caracter: permite comparar el comportamiento de un vocabulario de 56 caracteres frente a tokenizadores BPE en tareas de generacion corta.
- Pruebas de infraestructura de inferencia: al ser un checkpoint `.pt` pequeno, se puede usar para validar scripts de carga, generacion y empaquetado en entornos de desarrollo sin GPU.
- Reproduccion de experimentos de entrenamiento: el autor documenta hiperparametros completos (AdamW, lr 0.002, warmup, schedule coseno, batch 64), lo que facilita replicar o modificar el entrenamiento sobre el dataset de saludos.
- Demostraciones educativas en vivo: su tamano permite ejecutar la inferencia en CPU y mostrar la generacion caracter a caracter en presentaciones o clases.
- Base para ablaciones controladas: investigadores pueden variar capas, cabezas o dimension de embedding partiendo de una configuracion conocida y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint contiene 1.022.592 parametros, por lo que en FP32 ocupa aproximadamente 4 MB y en FP16 unos 2 MB, mas el estado del tokenizador y del runtime.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; el modelo es funcionalmente viable en CPU.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (incluso integradas) e incluso en CPU sin aceleracion dedicada.
- Opciones de despliegue: el repositorio incluye un script `inference.py` de linea de comandos basado en PyTorch (`pip install torch`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al ser un checkpoint `.pt` propietario no es directamente compatible con esos runners sin conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia muy baja, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables en la informacion proporcionada. A continuacion se comparan caracteristicas estructurales con alternativas de la misma categoria (modelos GPT minimos de proposito didactico), indicando los datos no disponibles:

| Modelo | Parametros | Contexto | Tokenizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyGPT v2 Conversation | 1.022.592 | 128 caracteres | caracter (56 + EOS) | MIT | Hugging Face (164 descargas) |
| GPT-2 small (referencia) | 124M | 1.024 tokens | BPE | MIT | Hugging Face |
| nanoGPT (referencia de codigo) | configurable (tipicamente ~10M-124M) | configurable | BPE (GPT-2) | MIT | GitHub |
| Modelos comparables de la misma escala | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con GPT-2 small y nanoGPT es estructural, no de rendimiento: TinyGPT v2 es dos ordenes de magnitud menor en parametros y su tokenizacion a nivel de caracter limita severamente la calidad frente a tokenizadores BPE.

## Limitaciones y advertencias

- Modelo de muy baja capacidad: 1.022.592 parametros y contexto de 128 caracteres; no es un asistente de proposito general.
- Puede producir texto repetitivo, incoherente, incompleto o sin sentido, segun advierte el propio autor.
- No es fiable para respuesta a preguntas factuales, investigacion, razonamiento complejo, codigo ni matematicas.
- No mantiene conversaciones largas ni recuerda informacion entre sesiones.
- No debe usarse para consejo medico, legal, financiero ni en contextos de alto riesgo.
- Entrenado exclusivamente con saludos sinteticos en ingles; su dominio y su idioma estan muy acotados y no se declaran capacidades multilingues.
- Riesgo de alucinacion elevado por el reducido corpus y la tokenizacion a nivel de caracter.
- Licencia MIT: permite uso comercial y modificacion, pero la calidad del modelo hace inviable su uso en produccion real; cualquier despliegue comercial deberia tratarse como experimental.
- El dataset de entrenamiento no se incluye en el repositorio; solo se publica el checkpoint y el vocabulario de caracteres.
- No hay versiones cuantizadas publicadas ni integracion con runners de inferencia estandar (vLLM, llama.cpp, Ollama, TGI).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlmostNobody/Tinygpt_v2_conversation
- Dataset de entrenamiento: https://huggingface.co/datasets/Neural-Labs/tiny-llm-dataset
