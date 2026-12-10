# DedeProGames/NanoDex-Test-500K-200M

## Resumen

NanoDex-Test-500K-200M es un modelo de lenguaje decoder-only de escala nano (492.192 parametros) preentrenado desde cero por el usuario DedeProGames sobre el dataset fineweb-edu, utilizando el espacio NanoDex Trainer de Hugging Face Science. No es un modelo destinado a produccion: es un artefacto de investigacion educativa cuyo proposito es hacer observable y reproducible el proceso completo de preentrenamiento de un transformer, desde la tokenizacion hasta la convergencia de la perdida.

A pesar de su nombre, el modelo no tiene 200M de parametros: el dato real de safetensors es de 492.192 parametros, con una dimension oculta de 96, tres capas y una ventana de contexto de 512 tokens. Emplea una arquitectura LlamaForCausalLM estandar (MLP con SiLU, RMSNorm, embeddings posicionales rotatorios, grouped-query attention con 6 cabezas de atencion y 2 de clave/valor, embeddings atados y sin sesgos), escalada en anchura y profundidad para ajustarse a ese presupuesto.

Su relevancia es metodologica, no funcional: entrena en 5,2 minutos, alcanza una perdida final de 3,8176 (perplejidad 45,5) tras 199.884.800 tokens y 1.525 pasos, y sirve como referencia minima para validar pipelines de entrenamiento, comparar hiperparametros y ensenar el ciclo de vida de un LLM. La model card es explicita: no es un asistente util y su salida no es factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (LlamaForCausalLM): MLP SiLU, RMSNorm, RoPE, grouped-query attention, embeddings atados, sin sesgos |
| Parametros totales | 492.192 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | ODC-BY (Open Data Commons Attribution) |
| Formato de pesos | safetensors |
| Dimension oculta | 96 |
| Capas | 3 |
| Cabezas de atencion | 6 (2 de clave/valor) |
| Tamano de FFN | 256 |
| Vocabulario | 2.048 tokens (BPE propio entrenado sobre fineweb-edu) |
| Dataset de entrenamiento | HuggingFaceFW/fineweb-edu |
| Tokens vistos | 199.884.800 |
| Pasos de entrenamiento | 1.525 (131.072 tokens por paso) |
| Optimizador | AdamW (beta 0,9 / 0,95), weight decay 0,1, grad clip 1,0 |
| Scheduler | Warmup 2 % + coseno hasta el 10 %, pico 4e-03 |
| Perdida final | 3,8176 (perplejidad 45,5) |
| Tiempo de entrenamiento | 5,2 minutos |

## Arquitectura y entrenamiento

El modelo sigue el esquema canonico de Llama adaptado a un presupuesto minimo: tres bloques transformer con atencion de consultas agrupadas (6 cabezas de consulta, 2 de clave/valor), normalizacion RMSNorm previa a cada subcapa, MLP con activacion SiLU de 256 unidades y embeddings de entrada y salida atados para reducir parametros. La tokenizacion usa un BPE propio de 2.048 entradas entrenado sobre fineweb-edu, lo que limita el vocabulario a las combinaciones mas frecuentes del corpus en ingles.

El entrenamiento se realizo desde cero con el NanoDex Trainer, sin inicializacion desde pesos preexistentes ni fases posteriores de ajuste supervisado, RLHF o DPO. Se procesaron 199.884.800 tokens en 1.525 pasos de 131.072 tokens cada uno, con AdamW, warmup del 2 % y decaimiento coseno hasta el 10 % del pico (4e-03), weight decay 0,1 y recorte de gradiente 1,0. El resultado es una perdida final de 3,8176 (perplejidad 45,5) en 5,2 minutos de computo. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento.

## Capacidades

- Generacion de texto autoregresiva a nivel de caracteres y colocaciones frecuentes en ingles.
- Modelado de formas de palabras y patrones sintacticos basicos, segun la propia model card.
- Aprendizaje de colocaciones comunes del corpus fineweb-edu.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Generacion con muestreo configurable (temperature, top_k) mediante la API de transformers.

## Casos de uso

- Docencia de preentrenamiento: el modelo permite mostrar en clase el ciclo completo (tokenizacion BPE, forward pass, calculo de perdida, convergencia) con un entrenamiento de apenas 5,2 minutos, lo que hace viable repetir el experimento en vivo.
- Validacion de pipelines de entrenamiento: sirve como caso de prueba extremo a extremo para verificar que un trainer propio, el logging de metricas y el guardado de safetensors funcionan antes de escalar a modelos mayores.
- Pruebas de integracion con transformers: al ser un LlamaForCausalLM estandar, permite validar el flujo de AutoModelForCausalLM, AutoTokenizer y generate sin coste de computo apreciable.
- Benchmark de infraestructura: con 492.192 parametros y 512 tokens de contexto, es util para medir latencia de carga, overhead de tokenizacion y throughput de frameworks de inferencia en entornos con recursos minimos.
- Reproducibilidad de recetas de entrenamiento: la configuracion documentada (AdamW, warmup 2 %, coseno al 10 %, pico 4e-03, 131.072 tokens por paso) permite reproducir el experimento y estudiar la sensibilidad a hiperparametros en escala nano.
- Investigacion sobre tokenizadores: el BPE propio de 2.048 entradas entrenado sobre fineweb-edu sirve para analizar el efecto del tamano de vocabulario en la perplejidad de modelos diminutos.
- Demostraciones de limitaciones: util para ilustrar de forma tangible por que un modelo de este presupuesto no es fiable como asistente, contrastando su perplejidad de 45,5 con la de modelos de escala real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado por el autor es la perdida final de entrenamiento (3,8176, perplejidad 45,5) sobre el corpus fineweb-edu, que no constituye un benchmark estandarizado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32; el repositorio ocupa 0,0 GB y los pesos en safetensors son de aproximadamente 2 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; funciona tambien en CPU sin penalizacion relevante.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3060, RTX 4090) e incluso en dispositivos de borde y entornos sin GPU.
- Opciones de despliegue: transformers (referencia oficial), text-generation-inference (etiqueta del repositorio) y endpoints compatibles; no se documentan variantes GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles; con 3 capas y contexto de 512 tokens se espera una latencia muy baja, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoDex-Test-500K-200M | 492.192 | 512 | fineweb-edu | ODC-BY | Hugging Face |
| Modelos nano de referencia tipo nanoGPT | del orden de 10M-124M (segun configuracion) | 256-1.024 | Shakespeare, OpenWebText | MIT (codigo) | Repositorios de codigo |
| Modelos tipo TinyLlama | 1.100M | 2.048 | Slimpajama y otros | Apache 2.0 | Hugging Face |

La comparacion con nanoGPT y TinyLlama es orientativa por categoria (modelos diminutos o de preentrenamiento educativo); no se dispone de resultados de benchmarks comunes que permitan una comparacion cuantitativa directa con NanoDex-Test-500K-200M.

## Limitaciones y advertencias

- No es un asistente util: con 492.192 parametros y 199,9M tokens vistos solo aprende formas de palabras, colocaciones y algo de sintaxis; su salida no es factual.
- Riesgo de alucinacion muy alto: cualquier afirmacion generada debe tratarse como texto sin garantia de veracidad.
- Ventana de contexto de solo 512 tokens, insuficiente para conversaciones multi-turno o documentos largos.
- Solo entrenado en ingles; no hay soporte real de castellano ni de otros idiomas.
- Vocabulario de 2.048 tokens: cobertura limitada y tokenizacion ineficiente fuera de las expresiones mas frecuentes del corpus.
- Licencia ODC-BY: permite uso comercial con atribucion, pero al no ser un modelo funcional su valor comercial es practicamente nulo.
- Sin fases de alineacion (RLHF, DPO) ni ajuste de instrucciones: no responde a prompts como un modelo instruct.
- El nombre del repositorio induce a error sobre el tamano (sugiere 200M de parametros frente a los 492.192 reales); conviene verificar siempre el dato de safetensors.
- No se publican variantes cuantizadas ni pesos en GGUF, lo que limita su uso en herramientas como llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DedeProGames/NanoDex-Test-500K-200M
- Perfil del autor: https://huggingface.co/DedeProGames
- NanoDex Trainer (Space): https://huggingface.co/spaces/hugging-science/nanodex-trainer
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
