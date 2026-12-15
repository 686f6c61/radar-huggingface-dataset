# mhndayesh/MoSV-Qwen3-4B-Writing

## Resumen

MoSV-Qwen3-4B-Writing es una variante especializada del modelo Qwen3-4B-Instruct-2507 de Alibaba, publicada por el usuario mhndayesh, que aplica una tecnica de "Mixture of Steering Vectors" (MoSV) para mejorar la calidad de la escritura creativa en ingles. En lugar de reentrenar el modelo base, se congela por completo Qwen3-4B y se anaden pequenos modulos expertos (vectores de direccion) en seis capas del transformer, enrutados mediante un router de tokens que activa un unico experto por token.

El modelo resultante mantiene los 4.046 millones de parametros del base e incorpora solo 11,80 millones de parametros entrenables (0,29% del total), con un envelope de steering fijado en el 8,0% de la norma del MLP base. Se distribuye como un unico GGUF Q8_0 de 4,33 GB compatible con llama.cpp y LM Studio, lo que facilita su despliegue en hardware de consumo.

Su relevancia radica en demostrar que es posible modular el estilo de generacion de un LLM mediante tecnicas de steering ligero, sin reentrenamiento completo, obteniendo mejoras medibles en rubricas objetivas de escritura creativa (+24,4 puntos sobre el base en la evaluacion del autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B) + Mixture of Steering Vectors (MoSV) con 6 expertos de 256 dimensiones y router top_k=1 |
| Parametros totales | 4.046.091.776 (base congelado) + 11,80M entrenables (0,29%) + 30,7K del router |
| Parametros activos | No aplica como MoE clasico; top_k=1 activa un experto de 256 dimensiones por token y capa |
| Longitud de contexto | No disponible (heredada de Qwen3-4B-Instruct-2507, no especificada en la ficha) |
| Tipos de cuantizacion | Q8_0 (GGUF); el modelo base admite otras cuantizaciones pero el paquete publicado es Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (formato nativo llama.cpp hy_v3) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507 completamente congelado y anade un mecanismo MoSV en las capas [14, 17, 21, 29, 32, 34]. Cada capa contiene un router que selecciona uno de dos expertos (etiquetados 'none' y 'story') con top_k=1, aplicando un vector de steering de dimension 256 sobre la salida del MLP. El envelope de steering, medido como la razon entre la norma del experto y la norma del MLP base, esta calibrado a un 8,0% plano en tiempo de ejecucion (L14: 8,00%, L17: 8,20%, L21: 8,57%, L29: 8,21%, L32: 8,28%, L34: 8,22%, con p95 <= 29,9%).

El entrenamiento se realizo mediante SFT (supervised fine-tuning) sobre el conjunto de expertos y el router, manteniendo el base intacto. El autor publica la receta completa en el repositorio MoSV-Mixture-of-Steering-Vectors (rama v2). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con enfasis en escritura creativa (narrativa, dialogo, ficcion).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3-4B-Instruct-2507.
- Soporte de conversacion multi-turno (tag conversational en los metadatos).
- Capacidad de mantener coherencia narrativa en capitulos largos: el autor reporta continuidad de pistas en un misterio de 4 capitulos y dialogo en 12 de 13 capitulos en pruebas de estres.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.
- Capacidad multilingue limitada al ingles segun los metadatos del Hub.

## Casos de uso

- Generacion de ficcion y narrativa: el steering hacia el experto 'story' en seis capas permite producir prosa con menos "AI-slop" (2 impactos frente a 9 del base en la rubrica del autor) y mayor proporcion de dialogo (5/7 turnos frente a 2/7), adecuado para escritura de relatos y novelas por capitulos.
- Escritura de guiones y dialogos: la mejora en turnos de dialogo y la ausencia de colapso a ensayo permiten generar conversaciones entre personajes con coherencia en escenas multi-turno.
- Prototipado de asistentes narrativos: al ser un GGUF Q8_0 de 4,33 GB, puede desplegarse en llama.cpp o LM Studio en equipos de consumo para experimentar con generacion creativa sin infraestructura GPU dedicada.
- Generacion de contenido de blog o marketing en ingles: el modelo base aporta capacidades generales de generacion de texto y el steering reduce repeticiones (rep4 <= 0,009) y copia entre capitulos (copy4 <= 0,017).
- Investigacion en tecnicas de steering: el modelo sirve como caso reproducible para estudiar Mixture of Steering Vectors, con receta y paper publicados por el autor.
- Evaluacion comparativa de estilo: util como linea base en experimentos que midan el efecto de vectores de direccion sobre la calidad percibida de la escritura, gracias a la rubrica objetiva 0-100 publicada.

## Benchmarks y rendimiento

| Evaluacion | Base Qwen3-4B (0%) | MoSV SFT-v5-Env8 (8,0%) |
|---|---|---|
| Rubrica objetiva 0-100 (3 prompts / 7 turnos) | 53,8 | 78,2 (+24,4) |
| Impactos de "AI-slop" | 9 | 2 |
| Turnos con dialogo | 2/7 | 5/7 |
| Colapso a ensayo | no reportado | 0 |
| copy4 | no disponible | 0,016 |
| rep4 | no disponible | 0,005 |

Prueba de estres de 3 historias / 13 capitulos (450 tokens/turno): copy4 <= 0,017, rep4 <= 0,009, dialogo en 12/13 capitulos, cero cambios de mundo o anacronismos, y 100% de continuidad de pistas en un misterio de 4 capitulos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,33 GB para el GGUF Q8_0 publicado, mas overhead de contexto (no especificado).
- GPU recomendadas: cualquier GPU con >= 6 GB de VRAM para Q8_0; el modelo cabe en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problemas.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM; tambien puede ejecutarse en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp (formato nativo hy_v3), LM Studio; no se documenta compatibilidad con vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.
- Ajustes recomendados de inferencia: temperature=0,75, top_k=15, top_p=0,95, repeat_penalty=1,05.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoSV-Qwen3-4B-Writing | 4,046B + 11,8M steering | no disponible | Steering ligero sobre Qwen3-4B para escritura | Apache 2.0 | GGUF Q8_0 en HF |
| Qwen/Qwen3-4B-Instruct-2507 | 4,046B | no disponible | Modelo base instruct generalista | Apache 2.0 | HF (safetensors y GGUF) |
| Modelos de escritura creativa de 4B (p. ej. variantes fine-tuned de Qwen/Llama) | ~4B | variable | Fine-tuning completo o LoRA | variable | variable |

La comparativa se limita al modelo base y a variantes genericas de 4B, ya que no se dispone de datos de benchmarks de alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos del Hub; no se garantiza calidad en otros idiomas.
- El steering esta calibrado para escritura creativa en ingles; su efecto en tareas de codigo, matematicas o razonamiento tecnico no esta evaluado y podria degradar el rendimiento del base.
- Los benchmarks publicados son internos del autor (rubrica propia, pruebas de estres), no evaluaciones estandar de la comunidad; deben interpretarse con cautela.
- Riesgo de alucinacion heredado del modelo base Qwen3-4B, no mitigado por el steering.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 tiene sus propios terminos que deben verificarse.
- El router top_k=1 activa un unico experto por token; no se documenta comportamiento en dominios fuera del entrenamiento SFT.
- No se especifican datos de sesgos, numero de tokens de entrenamiento ni composicion del dataset, lo que limita la evaluacion de riesgos.
- El modelo se publica unicamente en Q8_0 GGUF; no hay versiones en safetensors ni cuantizaciones menores (Q4, Q5) en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mhndayesh/MoSV-Qwen3-4B-Writing
- Repositorio MoSV: https://github.com/mhndayesh/MoSV-Mixture-of-Steering-Vectors
- Paper: https://github.com/mhndayesh/MoSV-Mixture-of-Steering-Vectors/blob/v2/paper/mosv.md
- Receta SFT: https://github.com/mhndayesh/MoSV-Mixture-of-Steering-Vectors/blob/v2/docs/RECIPE_SFT_V5_ENV8.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
