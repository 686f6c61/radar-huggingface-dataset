# iamtatsuki05/Mistral-0.5B-init

## Resumen

Mistral-0.5B-init es un checkpoint de Mistral con inicializacion aleatoria publicado por iamtatsuki05 (Tatsuki Okada) como punto de partida del ablation de configuracion de decoder en ingles de la serie MIREI. No es un modelo entrenado ni utilizable para generacion: reutiliza la configuracion y el tokenizer de instruction-pretrain/InstructLM-500M y sirve como referencia de inicializacion en un estudio academico sobre embeddings de frases con arquitecturas encoder y decoder.

El modelo forma parte de una investigacion presentada en NLP2026 y en el preprint arXiv 2611.41554, que analiza que hace fuertes a los embeddings de frases basados en decoder y compara arquitecturas encoder y decoder bajo condiciones controladas. La relevancia es por tanto metodologica: permite reproducir el punto de partida del ablation y aislar el efecto de la configuracion del decoder frente a la del encoder.

Arquitectura Mistral con 567.854.592 parametros totales (518M segun la model card, 469M sin embeddings), dimension de embedding 1536, vocabulario de 32.000 tokens, codificacion posicional RoPE y longitud maxima de secuencia de 2.048 tokens. El repo ocupa 1,1 GB y los pesos estan en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral (transformer decoder-only) |
| Parametros totales | 567.854.592 (518M segun model card; 469M sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only con la configuracion Mistral: dimension de embedding 1536, vocabulario de 32.000 tokens con tokenizer Mistral y codificacion posicional RoPE. La longitud maxima de secuencia es de 2.048 tokens. El checkpoint tiene inicializacion aleatoria: no ha pasado por preentrenamiento supervisado, fine-tuning, RLHF ni DPO, y por tanto no contiene conocimiento linguistico ni factual aprendido.

El proposito del checkpoint es servir como estado inicial reproducible del ablation de configuracion de decoder en ingles de 0,5B dentro de la serie MIREI. La model card lo describe explicitamente como el punto de partida del ablation y no como un modelo utilizable. Los detalles de datos de entrenamiento del ablation completo (numero de tokens, composicion del dataset, objetivos de entrenamiento) no estan disponibles en la informacion proporcionada.

## Capacidades

- No dispone de capacidades generativas utiles: al tener pesos aleatorios, la salida es ruido estadistico sin coherencia linguistica.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: solo declara ingles y su tokenizer es el de Mistral.
- No dispone de modo thinking, vision ni audio.
- Su unica funcion practica es servir como inicializacion de referencia para reproducir experimentos de la serie MIREI.

## Casos de uso

- Reproduccion de experimentos academicos: usar el checkpoint como estado inicial identico al del ablation publicado para reentrenar la configuracion de decoder y comparar resultados con los del paper.
- Ablation controlada de arquitectura: comparar esta configuracion Mistral de 0,5B con iamtatsuki05/Qwen2.5-0.5B-init bajo el mismo pipeline de entrenamiento y evaluacion de embeddings de frases.
- Estudio de inicializacion: analizar el efecto de la inicializacion aleatoria frente a checkpoints preentrenados en la calidad final de los embeddings.
- Validacion de pipelines de entrenamiento: comprobar que el codigo de entrenamiento carga correctamente pesos, tokenizer y configuracion antes de lanzar ejecuciones costosas.
- Referencia de configuracion: tomar la configuracion Mistral de 1536 dimensiones y 2.048 tokens de contexto como base para definir variantes en estudios de escalado.
- Docencia e investigacion: material de partida para practicas sobre entrenamiento de transformers desde cero en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al ser un checkpoint con inicializacion aleatoria, no procede evaluar MMLU, HumanEval, GSM8K ni metricas equivalentes: cualquier resultado seria equivalente al azar.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, aproximadamente 1,1 GB de pesos mas overhead de activaciones; cabe en cualquier GPU consumer con 4 GB o mas.
- En cuantizacion de 8 bits, alrededor de 0,6 GB; en 4 bits, alrededor de 0,3 GB.
- GPU recomendadas: cualquier GPU moderna; no requiere A100 ni H100. Una RTX 3060 o superior es mas que suficiente.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3050 y superiores.
- Opciones de despliegue: transformers con accelerate y flash-attn 2.7.3 o superior (requisitos declarados por el autor), text-generation-inference por los tags del repo, y conversion a GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles; al no ser un modelo entrenado, las mediciones carecen de interes practico.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| iamtatsuki05/Mistral-0.5B-init | Mistral | 518M (567,9M reales) | 2.048 | MIT | Inicializacion aleatoria |
| iamtatsuki05/Qwen2.5-0.5B-init | Qwen2.5 | 494M | no disponible | no disponible | Inicializacion aleatoria |
| instruction-pretrain/InstructLM-500M | no disponible | ~500M | no disponible | no disponible | Modelo entrenado (fuente de tokenizer y configuracion) |

La comparativa con modelos de produccion de tamano similar (Qwen2.5-0.5B, SmolLM2-360M, Gemma-2-2B) no es significativa porque este checkpoint no ha sido entrenado. Los datos de rendimiento de esas alternativas no se incluyen por no estar en la informacion proporcionada.

## Limitaciones y advertencias

- Pesos con inicializacion aleatoria: el modelo no genera texto coherente y no debe usarse en produccion bajo ninguna circunstancia.
- La model card lo declara explicitamente como no utilizable; cualquier despliegue como chatbot o servicio generaria salidas sin sentido.
- Solo soporta ingles segun la declaracion del autor.
- Contexto limitado a 2.048 tokens, insuficiente para tareas de contexto largo.
- Riesgo de alucinacion total: sin conocimiento aprendido, toda salida es esencialmente aleatoria.
- Sesgos: no evaluables en un checkpoint sin entrenar; no se han publicado analisis.
- Licencia MIT: permite uso comercial y modificacion sin restricciones, pero eso no convierte al modelo en funcional.
- Requiere transformers 4.51.0 o superior, accelerate 1.6.0 o superior, sentencepiece 0.2.0 o superior y flash-attn 2.7.3 o superior para el codigo de ejemplo del autor.

## Enlaces

- Hugging Face: https://huggingface.co/iamtatsuki05/Mistral-0.5B-init
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- GitHub: https://github.com/iamtatsuki05/MIREI
- Checkpoint hermano Qwen2.5-0.5B-init: https://huggingface.co/iamtatsuki05/Qwen2.5-0.5B-init
- Modelo fuente de configuracion y tokenizer: https://huggingface.co/instruction-pretrain/InstructLM-500M
- Preprint arXiv: https://arxiv.org/abs/2611.41554
- Licencia MIT: https://opensource.org/license/mit/
