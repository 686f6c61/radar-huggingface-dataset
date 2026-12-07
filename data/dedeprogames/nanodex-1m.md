# DedeProGames/NanoDex-1M

## Resumen

NanoDex-1M es un modelo de lenguaje decoder-only de escala minima, con exactamente 1.062.272 parametros, entrenado desde cero por DedeProGames sobre el dataset fineweb-edu mediante el Space NanoDex Trainer de Hugging Science. No es un asistente: es un artefacto de investigacion que reproduce el ciclo completo de preentrenamiento de un transformer con un presupuesto computacional de menos de una hora de GPU. Su interes esta en la trazabilidad del experimento y en servir como banco de pruebas docente, no en sus capacidades linguisticas.

La arquitectura es un `LlamaForCausalLM` estandar pero comprimido en anchura y profundidad: 128 dimensiones ocultas, 5 capas, 8 cabezas de atencion con 4 cabezas KV (grouped-query attention), FFN de 288 unidades, embeddings atados y vocabulario BPE propio de 2.048 tokens. La longitud de contexto es de 512 tokens. El entrenamiento consumio 999.817.216 tokens en 3.814 pasos, con una perdida final de 3,3092 (perplejidad 27,4) y un tiempo de pared de 43,8 minutos.

Es relevante ahora como referencia de escala: permite observar empiricamente que ocurre con un modelo cuando el presupuesto de parametros es tres o cuatro ordenes de magnitud inferior al de los modelos de produccion, y sirve para validar pipelines de entrenamiento, tokenizadores y utilidades de evaluacion sin coste de infraestructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (SiLU MLP, RMSNorm, RoPE, GQA, embeddings atados, sin biases) |
| Parametros totales | 1.062.272 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | ODC-BY |
| Formato de pesos | safetensors (libreria transformers) |

Detalles adicionales de arquitectura: hidden size 128, 5 capas, 8 cabezas de atencion (4 KV), FFN de 288, vocabulario de 2.048 tokens con BPE entrenado sobre fineweb-edu.

## Arquitectura y entrenamiento

El modelo sigue el esquema `LlamaForCausalLM` con las modificaciones habituales de los transformers modernos: normalizacion RMSNorm, activacion SiLU en el MLP, rotary position embeddings (RoPE) para codificar la posicion, grouped-query attention para reducir el coste de las cabezas KV y atado de embeddings entre la capa de entrada y la de salida. No usa biases en las proyecciones lineales. La unica adaptacion respecto a un Llama convencional es el escalado a la baja de anchura (128) y profundidad (5 capas) para encajar en el presupuesto de un millon de parametros.

El preentrenamiento se realizo desde cero sobre fineweb-edu, con 999.817.216 tokens vistos en 3.814 pasos de 262.144 tokens cada uno. Se uso AdamW con betas (0,9, 0,95), weight decay 0,1 y clipping de gradiente 1,0; el schedule de learning rate combina un warmup del 2% con decaimiento coseno hasta el 10% del pico de 3e-03. La perdida final fue 3,3092, correspondiente a una perplejidad de 27,4. El entrenamiento completo duro 43,8 minutos. No se documenta ninguna fase de RLHF, DPO ni ajuste supervisado posterior; el modelo es exclusivamente un checkpoint de preentrenamiento.

## Capacidades

- Generacion de texto autoregresiva a nivel de continuacion de secuencia, limitada a patrones locales.
- Aprendizaje de formas de palabra, colocaciones frecuentes y sintaxis basica del ingles, segun reconoce el propio autor.
- Tokenizacion BPE propia de 2.048 tokens entrenada sobre el mismo corpus.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de modo de pensamiento ni de etiquetas think.
- No dispone de vision, audio ni otras modalidades.
- Multilingue: no; solo ingles.
- No es un modelo alineado ni sigue instrucciones.

## Casos de uso

- Docencia y divulgacion: reproducir el ciclo completo de preentrenamiento de un transformer en menos de una hora de GPU permite explicar en clase que ocurre en cada fase (tokenizacion, forward, backward, schedule) con un artefacto real y verificable.
- Validacion de pipelines de entrenamiento: sirve como smoke test para comprobar que un script de entrenamiento, un cargador de datasets o una integracion con transformers funciona de extremo a extremo antes de escalar a modelos mayores.
- Pruebas de infraestructura de inferencia: al ocupar unos pocos megabytes, permite verificar despliegues con vLLM, TGI o llama.cpp y comprobar rutas de codigo, formatos de pesos y APIs sin consumir GPU.
- Experimentos de tokenizacion: al incluir un vocabulario BPE propio de 2.048 tokens, es util para estudiar el efecto del tamano de vocabulario en la perdida y en la calidad de las continuaciones a escala minima.
- Investigacion sobre leyes de escala: comparar su perplejidad de 27,4 con la de modelos de tamano intermedio entrenados sobre el mismo corpus ayuda a trazar curvas de escalado con puntos de referencia reales.
- Generacion de texto de relleno en demos y prototipos de interfaz: produce continuaciones con forma de ingles para maquetar UIs de chat o visores de texto sin depender de APIs externas.
- Reproducibilidad de artefactos: al estar archivado por el autor y documentar hiperparametros completos, sirve como referencia para replicar el entrenamiento con el Space NanoDex Trainer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado por el autor es la perdida final de preentrenamiento (3,3092, perplejidad 27,4) sobre el corpus de entrenamiento; no se aportan evaluaciones en MMLU, HumanEval, GSM8K ni en ningun otro conjunto estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en precision completa (fp32), dado que el checkpoint ocupa aproximadamente 4,2 MB y el repo completo figura como 0,0 GB.
- GPU recomendadas: cualquier GPU con al menos unos pocos cientos de megabytes libres; el modelo cabe en GPUs integradas y en CPU sin problema.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090, y tambien en Apple Silicon y en CPU.
- Opciones de despliegue: transformers (ruta oficial documentada por el autor), text-generation-inference (el modelo declara compatibilidad con endpoints), y previsiblemente llama.cpp u Ollama si se convierte a GGUF, aunque no se publican pesos en ese formato.
- Latencia y throughput: no disponibles; a este tamano el cuello de botella sera el overhead de framework, no el computo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NanoDex-1M | 1.062.272 | 512 | ODC-BY | Entrenado desde cero sobre fineweb-edu; solo ingles; sin benchmarks |
| Modelos tipo nanoGPT (referencia de Karpathy) | ~10M-124M | 256-1024 | MIT (codigo) | Referencia pedagogica habitual; pesos no siempre publicados |
| TinyLlama-1.1B | ~1,1B | 2.048 | Apache 2.0 | Tres ordenes de magnitud mayor; alineado para instrucciones |
| SmolLM-135M | ~135M | 2.048 | Apache 2.0 | Modelo pequeno alineado, con benchmarks publicados |

La comparacion con alternativas de la misma categoria es limitada: no existen muchos modelos publicados en el rango de un millon de parametros con pesos abiertos y ficha de entrenamiento completa. Frente a nanoGPT o TinyLlama, la diferencia de escala es de dos a tres ordenes de magnitud en parametros, por lo que cualquier comparacion de calidad no es significativa.

## Limitaciones y advertencias

- El propio autor la califica como artefacto de investigacion a escala nano: aprende formas de palabra y colocaciones, no produce contenido factual.
- Riesgo de alucinacion muy alto por construccion: a esta escala no hay conocimiento factual almacenado, solo regularidades estadisticas del corpus.
- No esta alineado: no sigue instrucciones, no responde a prompts conversacionales y no tiene formato de chat.
- Contexto muy limitado (512 tokens), insuficiente para documentos o conversaciones multi-turno.
- Solo ingles; no hay soporte multilingue.
- Vocabulario de 2.048 tokens, muy inferior al de modelos de produccion, lo que fragmenta agresivamente el texto y degrada la coherencia.
- La licencia ODC-BY permite uso comercial con atribucion, pero el modelo no es apto para produccion por su calidad, no por restricciones legales.
- No se publican variantes cuantizadas ni pesos en GGUF, lo que limita el despliegue fuera de transformers sin conversion previa.
- No debe usarse como sustituto de un asistente en ningun flujo de usuario final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DedeProGames/NanoDex-1M
- Perfil del autor: https://huggingface.co/DedeProGames
- Space NanoDex Trainer: https://huggingface.co/spaces/hugging-science/nanodex-trainer
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
