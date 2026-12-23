# Lucasgitguy-co/Nanbeige4.3-3B-Math-MoE-4bit

## Resumen

Nanbeige4.3-3B-Math-MoE-4bit es un ajuste fino orientado a matematicas del modelo Nanbeige4.3-3B, publicado por el usuario Lucasgitguy-co. Se trata de un checkpoint derivado de la variante Abliterated de Nanbeige4.3-3B a la que se han anadido dos capas dispersas de tipo mixture-of-experts (MoE) entre la normalizacion final y la proyeccion de vocabulario, con el objetivo de mejorar la resolucion de problemas aritmeticos de nivel escolar (GSM8K).

El modelo mantiene el backbone original de 22 bloques transformer cuantizado a 4 bits en grupos de 64, con todos los parametros originales congelados durante el entrenamiento. Las capas MoE anadidas contienen ocho expertos SwiGLU en total (dos capas, cuatro expertos por capa, router que selecciona dos por token) con pesos en FP32. El resultado son 9.461.760 parametros entrenados sobre un modelo base de aproximadamente 4.169.800.704 parametros.

Su relevancia practica reside en que demuestra un flujo de trabajo reproducible para especializar modelos pequenos en Apple Silicon usando MLX, con un incremento medido en la perdida de validacion (de 1,719 a 0,982 nats por token) y en la precision de siguiente token (de 73,56% a 78,46%) sobre un conjunto de validacion reducido. No obstante, no se ha publicado ninguna puntuacion oficial de GSM8K test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con dos capas MoE dispersas anadidas tras la normalizacion final (22 bloques originales ejecutados dos veces con pesos compartidos) |
| Parametros totales | 4.169.800.704 en el checkpoint base (incluye embeddings y proyeccion de salida); 9.461.760 parametros entrenados en las capas MoE |
| Parametros activos | 2 de 4 expertos por capa, 4 expertos activos por token en total (cada experto con ancho intermedio 128) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits en grupos de 64 para las matrices del backbone; pesos y routers de las capas MoE en FP32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards: dos con el backbone cuantizado y uno con expertos y routers); libreria MLX |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Nanbeige4.3-3B-Abliterated, cuyas matrices se cuantizaron a 4 bits en grupos de 64 y se congelaron por completo. Sobre esa base se insertaron dos capas de feed-forward dispersas entre la normalizacion final y la proyeccion de vocabulario. Cada capa dispone de un router aprendido que selecciona dos de cuatro expertos SwiGLU por token y los pondera mediante softmax sobre los dos logits seleccionados. Los 22 bloques transformer originales se ejecutan dos veces con pesos compartidos, de modo que el enrutamiento disperso no reduce el computo del backbone: cada token atraviesa el backbone completo mas cuatro expertos.

El entrenamiento se realizo localmente en un Apple M4. Se barajo el split de entrenamiento de GSM8K con semilla 43, se eliminaron las anotaciones de calculadora y se conservaron ejemplos de hasta 192 tokens incluyendo la plantilla de chat. Se reservaron los primeros 32 problemas elegibles para validacion y los siguientes 256 para entrenamiento. Los estados del modelo congelado se cachearon con teacher forcing en modo sin etiquetas think, y solo se entrenaron los tokens de solucion y el marcador de fin. Se usaron tres epocas de AdamW con tasa de aprendizaje 0,0003, weight decay 0,01, limite de norma de gradiente 1, lotes de 128 posiciones de token y una perdida de balanceo de carga con coeficiente 0,25 por capa. El checkpoint publicado corresponde a la epoca 2 y fue seleccionado por menor log-verosimilitud negativa de validacion.

## Capacidades

- Generacion de texto en ingles con plantilla de chat.
- Resolucion de problemas aritmeticos de nivel escolar (GSM8K), con enfasis en respuestas concisas.
- Razonamiento paso a paso en modo sin etiquetas think (el entrenamiento se realizo en ese modo).
- Ejecucion en Apple Silicon mediante MLX-LM y un cargador de modelo personalizado.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta soporte multilingue mas alla del ingles.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Practica educativa de aritmetica en local: el modelo puede resolver problemas de varios pasos del estilo GSM8K en un Mac con 16 GB de memoria unificada, lo que permite usarlo como tutor sin conexion a servicios en la nube.
- Prototipado de especializacion de modelos pequenos: sirve como referencia reproducible para investigar la insercion de capas MoE sobre backbones cuantizados y medir el efecto en la perdida de validacion.
- Evaluacion de tecnicas de enrutamiento disperso: los pesos de los routers y las estadisticas por experto (18,6-29,4% de selecciones por capa) permiten estudiar balanceo de carga y colapso de expertos.
- Banco de pruebas de cuantizacion 4-bit en MLX: el modelo permite comparar el backbone congelado frente al backbone con capas MoE bajo las mismas condiciones de cuantizacion.
- Generacion de soluciones breves para conjuntos de datos sinteticos: su tendencia a respuestas concisas (recompensada en la evaluacion de 192 tokens) lo hace adecuado para generar borradores de soluciones aritmeticas que luego se verifican.
- Docencia e investigacion en Apple Silicon: el flujo de entrenamiento y evaluacion (prepare.py, features.py, train.py, check.py, evaluate.py) se puede reutilizar para experimentos con otros datasets de matematicas.

## Benchmarks y rendimiento

| Modelo | Perdida (nats por token de solucion) | Precision de siguiente token |
|---|---:|---:|
| Backbone 4-bit congelado | 1,719 | 73,56% |
| Backbone con capas dispersas | 0,982 | 78,46% |

Estas metricas son de teacher forcing sobre el mismo conjunto de validacion pequeno usado para seleccionar checkpoint y no miden precision de resolucion de problemas.

En las primeras 16 preguntas del test de GSM8K, con decodificacion greedy, el mismo prompt y un presupuesto de 192 tokens, el ultimo numero generado coincidio con la referencia en 8/16 para el modelo publicado y en 3/16 para el backbone 4-bit. El autor advierte que el limite de 192 tokens trunco varias soluciones verbosas del baseline y que la comprobacion puede contar numeros intermedios, por lo que no establece una mejora general en razonamiento matematico. No se ha publicado ninguna puntuacion oficial de GSM8K test.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 2,4 GB; el autor lo probo en un Apple M4 con 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M4 probado). No se documenta compatibilidad con GPU NVIDIA ni CUDA.
- No cabe en GPUs consumer NVIDIA mediante los cargadores estandar, porque las capas dispersas requieren la implementacion MLX personalizada; los cargadores estandar de Transformers y GGUF no implementan estas capas.
- Opciones de despliegue: MLX-LM con el cargador personalizado del repositorio GitHub (moe.py). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nanbeige4.3-3B-Math-MoE-4bit | 4.169.800.704 en el backbone; 9.461.760 entrenados en capas MoE | No disponible | Apache 2.0 | Hugging Face (MLX), GitHub |
| Nanbeige4.3-3B-Abliterated (base) | 4.169.800.704 | No disponible | No disponible | Hugging Face |
| Nanbeige4.3-3B (original) | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de matematicas de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint base fue modificado para reducir rechazos; las salidas pueden ser inseguras o incorrectas.
- Riesgo de alucinacion en calculos: el autor recomienda verificar las operaciones de forma independiente.
- Las metricas de validacion son de teacher forcing sobre un conjunto reducido y no demuestran mejora general en razonamiento matematico.
- La comprobacion en 16 preguntas de test con presupuesto de 192 tokens trunca soluciones verbosas y premia la concision; puede contar numeros intermedios como respuesta.
- El modelo solo esta entrenado y documentado en ingles.
- Requiere la implementacion MLX personalizada; no funciona con Transformers ni GGUF estandar.
- El enrutamiento disperso no reduce el computo del backbone: cada token ejecuta los 22 bloques dos veces mas cuatro expertos.
- Los resultados en coma flotante pueden variar segun la plataforma.
- La licencia Apache 2.0 permite uso comercial, pero deben revisarse LICENSE y NOTICE del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/Nanbeige4.3-3B-Math-MoE-4bit
- Codigo en GitHub: https://github.com/Gitguy268/nanbeige43-math-moe
- Pesos en GitHub Releases: https://github.com/Gitguy268/nanbeige43-math-moe/releases/tag/v1.0.0
- Implementacion MoE (moe.py): https://github.com/Gitguy268/nanbeige43-math-moe/blob/main/moe.py
- Metricas por epoca: https://github.com/Gitguy268/nanbeige43-math-moe/blob/main/metrics.json
- Checkpoint base Abliterated: https://huggingface.co/alfiwillianz/Nanbeige4.3-3B-Abliterated/tree/9bd929b39cb34d1a4f378387bad1b23039c56b2e
- Nanbeige4.3-3B original: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Repositorio GSM8K: https://github.com/openai/grade-school-math/tree/3101c7d5072418e28b9008a6636bde82a006892c
- MLX-LM: https://github.com/ml-explore/mlx-lm
