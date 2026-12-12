# Lucasgitguy-co/Nanbeige4.3-3B-Math-MoE-4bit

## Resumen

Nanbeige4.3-3B-Math-MoE-4bit es un ajuste fino experimental orientado a matematicas del modelo Nanbeige4.3-3B, desarrollado por el usuario independiente Lucasgitguy-co (GitHub: Gitguy268). El modelo parte del checkpoint alfiwillianz/Nanbeige4.3-3B-Abliterated, una variante modificada para reducir rechazos, y le anade dos capas feed-forward dispersas (MoE) situadas entre la normalizacion final y la proyeccion de vocabulario. El backbone original de 22 bloques transformer se mantiene congelado y cuantizado a 4 bits en grupos de 64.

La propuesta es inusual: no se reentrena el modelo completo, sino que se entrenan unicamente 9.461.760 parametros nuevos (los expertos y routers de las dos capas anadidas) sobre una muestra reducida de GSM8K. El resultado es un artefacto de 2,4 GB en formato MLX, pensado exclusivamente para ejecutarse en Apple Silicon mediante una implementacion propia incluida en un repositorio de GitHub. No es compatible con Transformers estandar ni con cargadores GGUF.

Es relevante como ejemplo de tecnica de bajo coste (entrenamiento local en un M4 de 16 GB) para inyectar capacidad aritmetica en un modelo pequeno, aunque sus garantias de mejora son limitadas: el propio autor advierte que las metricas publicadas son de tokens en validacion y que la comprobacion en test (8/16 frente a 3/16 en 16 preguntas) no establece una mejora general del razonamiento matematico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (22 bloques, pesos compartidos ejecutados dos veces) mas dos capas MoE dispersas anadidas tras la normalizacion final |
| Parametros totales | 4.179.262.464 (incluye embeddings y proyeccion de salida) |
| Parametros activos | Backbone completo mas 4 expertos por token; el enrutamiento disperso no reduce el computo del backbone |
| Longitud de contexto | No disponible (el backbone Nanbeige4.3-3B no la declara en la informacion proporcionada) |
| Tipos de cuantizacion | Backbone en 4 bits con grupos de 64; expertos y routers en FP32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx, custom_code) |

## Arquitectura y entrenamiento

El modelo conserva el backbone Nanbeige4.3-3B con sus 22 bloques transformer ejecutados dos veces con pesos compartidos, cuantizado a 4 bits en grupos de 64 y completamente congelado. Sobre el se anaden dos capas MoE: cada una contiene cuatro expertos SwiGLU (ocho en total entre ambas capas) con anchura intermedia 128, y un router aprendido que selecciona dos de los cuatro expertos por token, ponderandolos mediante softmax sobre los logits seleccionados. Los pesos de expertos y routers se mantienen en FP32.

El entrenamiento se realizo localmente en un Apple M4. Se tomo el split de entrenamiento de GSM8K, se barajo con semilla 43, se eliminaron las anotaciones de calculadora y se conservaron ejemplos de hasta 192 tokens incluyendo la plantilla de chat. Se reservaron 32 problemas para validacion y 256 para entrenamiento. Los estados del modelo congelado se cachearon con teacher forcing en modo no-thinking y solo se entrenaron los tokens de solucion y el marcador de fin, durante tres epochs con AdamW (lr 0,0003, weight decay 0,01, limite de norma de gradiente 1, batches de 128 posiciones de token y una perdida de balanceo de carga con coeficiente 0,25 por capa). Se retuvo el checkpoint con menor NLL de validacion, que resulto ser el epoch 2. En validacion, cada experto recibio entre el 18,6% y el 29,4% de las selecciones de su capa; se descarto un piloto con balanceo mas debil (0,01) pese a tener perdida ligeramente menor (0,967) porque concentraba al menos el 97% de los tokens en los mismos dos expertos de la primera capa.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento aritmetico basico orientado a problemas de tipo GSM8K (operaciones de varios pasos con enunciado en lenguaje natural).
- Modo no-thinking para la generacion de soluciones (el entrenamiento se hizo en ese modo).
- No soporta tool calling ni function calling segun la informacion disponible.
- No se documentan capacidades de agente, multi-step reasoning, vision ni audio.
- Multilingue limitado: solo ingles declarado.
- Capacidad de seguir la plantilla de chat del modelo base.

## Casos de uso

- Experimentacion educativa con MoE sobre Apple Silicon: sirve para estudiar como un router aprendido distribuye tokens entre expertos en un backbone congelado, usando el codigo MLX del repositorio y los recuentos por experto publicados en metrics.json.
- Prototipado de resolucion de problemas aritmeticos en local: util para probar un pipeline de generacion de soluciones paso a paso en un Mac sin GPU dedicada, con la advertencia de verificar los calculos de forma independiente.
- Investigacion sobre ajuste fino de bajo coste: el repositorio incluye scripts (prepare.py, features.py, train.py, check.py, evaluate.py) para reproducir el entrenamiento con 15 GB de disco libre, lo que permite replicar o modificar la receta.
- Docencia de tecnicas de cuantizacion y arquitecturas dispersas: el modelo ejemplifica la combinacion de backbone 4-bit congelado y capas nuevas en FP32, con un desglose claro de parametros entrenados frente a totales.
- Evaluacion comparativa de metodos de inyeccion de capacidad matematica: permite contrastar el enfoque de capas MoE anadidas frente a ajustes completos sobre el mismo backbone Nanbeige.
- Pruebas de robustez y seguridad: al derivar de un checkpoint "abliterated", es util para analizar como afecta la reduccion de rechazos a la calidad y seguridad de las respuestas en tareas matematicas.

## Benchmarks y rendimiento

Los datos publicados son metricas teacher-forced sobre un conjunto de validacion pequeno, no resultados oficiales de test.

| Modelo | Perdida (nats por token de solucion) | Precision next-token |
|---|---:|---:|
| Backbone 4-bit congelado | 1,719 | 73,56% |
| Backbone con capas dispersas | 0,982 | 78,46% |

En las primeras 16 preguntas del test de GSM8K, con decodificacion greedy, mismo prompt y presupuesto de 192 tokens, el ultimo numero generado coincidio con la referencia en 8/16 para el modelo publicado y en 3/16 para el backbone 4-bit. El autor advierte que el limite de 192 tokens trunco varias soluciones del baseline y que la comprobacion premia la concision, por lo que no establece una mejora general del razonamiento.

## Requisitos de hardware

- Entorno probado: Apple M4 con 16 GB de memoria unificada, Python 3.12.
- Tamano del repo: 2,4 GB, por lo que el modelo cabe holgadamente en Macs con 16 GB de RAM unificada.
- No hay soporte para GPU NVIDIA ni para CUDA: la implementacion es MLX y requiere Apple Silicon.
- No es compatible con vLLM, TGI, llama.cpp ni Ollama; los cargadores estandar de Transformers y GGUF no implementan las capas dispersas.
- Despliegue mediante MLX-LM con el cargador de modelos personalizado del repositorio (moe.py y run.py).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Math-MoE-4bit | 4,18 B (9,46 M entrenados) | No disponible | Backbone 4-bit congelado mas 2 capas MoE | Apache 2.0 | Hugging Face y GitHub |
| alfiwillianz/Nanbeige4.3-3B-Abliterated (base) | 4,17 B | No disponible | Backbone 4-bit sin capas anadidas | Apache 2.0 | Hugging Face |
| Nanbeige/Nanbeige4.3-3B (original) | No disponible en la informacion | No disponible | Transformer decoder-only | No disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos matematicos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Las metricas publicadas son de tokens en validacion y no miden precision resolviendo problemas; no hay puntuacion oficial en el test de GSM8K.
- El resultado de 8/16 en test se obtuvo con un presupuesto de 192 tokens que trunca soluciones largas y puede contar numeros intermedios, por lo que no demuestra una mejora general del razonamiento.
- El modelo base fue modificado para reducir rechazos ("abliterated"); las salidas pueden ser inseguras o incorrectas y los calculos deben verificarse de forma independiente.
- Solo soporta ingles; no se declaran otros idiomas.
- Requiere codigo personalizado: no funciona con Transformers estandar, llama.cpp, Ollama, vLLM ni TGI.
- Dependencia de Apple Silicon y MLX; no hay ruta de despliegue en GPU NVIDIA.
- El entrenamiento se hizo sobre 256 ejemplos de GSM8K, un volumen muy reducido que limita la generalizacion.
- El enrutamiento disperso no reduce el computo del backbone, por lo que no aporta eficiencia de inferencia.
- No se documentan capacidades de tool calling, agentes ni vision.
- Riesgo de alucinacion y de errores aritmeticos no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Nanbeige4.3-3B-Math-MoE-4bit
- Codigo en GitHub: https://github.com/Gitguy268/nanbeige43-math-moe
- Pesos en GitHub Releases: https://github.com/Gitguy268/nanbeige43-math-moe/releases/tag/v1.0.0
- Implementacion MoE (moe.py): https://github.com/Gitguy268/nanbeige43-math-moe/blob/main/moe.py
- Metricas por epoch y experto: https://github.com/Gitguy268/nanbeige43-math-moe/blob/main/metrics.json
- Modelo base (abliterated): https://huggingface.co/alfiwillianz/Nanbeige4.3-3B-Abliterated
- Checkpoint fuente: https://huggingface.co/alfiwillianz/Nanbeige4.3-3B-Abliterated/tree/9bd929b39cb34d1a4f378387bad1b23039c56b2e
- Nanbeige4.3-3B original: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Repositorio GSM8K en GitHub: https://github.com/openai/grade-school-math/tree/3101c7d5072418e28b9008a6636bde82a006892c
- MLX-LM: https://github.com/ml-explore/mlx-lm
