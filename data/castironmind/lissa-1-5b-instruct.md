# CastIronMind/Lissa-1.5B-Instruct

## Resumen

Lissa 1.5B Instruct es un modelo de lenguaje de 1,45 mil millones de parámetros entrenado desde cero por el desarrollador independiente CastIronMind. No parte de ningún backbone ajeno ni de destilación: es el escalón superior de una escalera de preentrenamiento propia (32M, 103M y finalmente 1,45B) ejecutada por una sola persona en una RTX 5090 alquilada con un presupuesto declarado de unos 555 dólares. El modelo se presenta explícitamente como un artefacto de investigación antes que como un producto: el objetivo declarado es medir qué compra ese presupuesto de preentrenamiento en 2026, incluyendo los resultados negativos.

La arquitectura combina atención lineal KDA (Kimi Delta Attention) con atención híbrida y grouped-query attention, implementada sobre `flash-linear-attention` y Triton. El contexto es de 16.384 tokens y el entrenamiento cubrió 30.000 millones de tokens de texto de fandom, seguido de un ajuste supervisado de 59.182 ejemplos orientado a diálogo, roleplay y adherencia a system prompt. Los idiomas principales son inglés (aproximadamente el 70% del corpus) y ruso (aproximadamente el 20%), con cobertura menor de francés, alemán, japonés y chino.

Su relevancia práctica es doble. Por un lado, es un caso poco habitual de transparencia radical en el coste y en los fallos: el autor publica los benchmarks donde pierde frente a Pythia-1.4B. Por otro, ocupa un nicho concreto y bien delimitado: escritura creativa y roleplay multirretorno sin censura en inglés y ruso, con terminación de formato fiable y un consumo de VRAM de 4,57 GB de pico con un prompt de 16.384 tokens. No es un asistente general y el propio autor lo desaconseja para preguntas factuales, matemáticas o código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida: KDA (linear attention) + GQA |
| Parametros totales | 1.446.740.016 (1,45B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | no disponible; el autor indica que no hay build GGUF ni Ollama |
| Idiomas soportados | en, ru (principales); fr, de, ja, zh con cobertura menor |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 1,45B parámetros con una combinación poco común de mecanismos de atención: capas con KDA (Kimi Delta Attention, una forma de atención lineal) combinadas con atención estándar y grouped-query attention. La implementación depende de la librería `flash-linear-attention` y de kernels Triton, lo que condiciona todo el despliegue: no existe conversión a GGUF ni integración en Ollama. El autor describe una receta de entrenamiento en tres fases con una extensión de profundidad de 16 a 24 capas, un detalle relevante porque implica que la arquitectura final no se entrenó de una sola pasada desde el inicio.

El preentrenamiento consumió 30.000 millones de tokens de texto de fandom, con una composición aproximada del 70% en inglés y el 20% en ruso. Sobre esa base se aplicó un ajuste supervisado de 59.182 ejemplos centrados en diálogo, roleplay y seguimiento de system prompt, con diálogos supervisados de 3 a 7 turnos. No hay RLHF, ni DPO, ni tuning de seguridad de ningún tipo: el autor lo declara explícitamente como ausencia de alineamiento. Sí incorpora dos modos de inferencia, thinking y no-thinking, seleccionables desde el propio prompt, con etiquetas think para el bloque de razonamiento.

## Capacidades

- Generación de texto creativo y narrativo, con especial énfasis en fanfiction y escritura de ficción multirretorno.
- Roleplay multirretorno: en las pruebas del autor, 30 de 30 prompts de roleplay mantienen el personaje y no filtran el nombre del modelo en la respuesta.
- Dos modos de inferencia: thinking para prompts que requieren razonamiento y no-thinking para diálogo rápido y conciso, seleccionables desde el prompt.
- Adherencia a formato: terminación limpia con `<im_end>` en 91 de 100 muestras de comportamiento, 94 de 100 con el bloque de razonamiento pre-rellenado y 30 de 30 en prompts de roleplay.
- Capacidades multilingües en inglés y ruso, con cobertura menor de francés, alemán, japonés y chino.
- Sin censura ni rechazos: el modelo reproduce el registro de su corpus, incluido contenido adulto explícito.
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio según la información disponible.
- No apto para matemáticas, código ni preguntas factuales según las propias indicaciones del autor.

## Casos de uso

- Roleplay de personajes de fandom en inglés y ruso: el modelo está ajustado sobre diálogos de 3 a 7 turnos y mantiene el personaje en sesiones de hasta diez turnos, lo que lo hace adecuado para aplicaciones de chat narrativo con personajes establecidos.
- Escritura de fanfiction asistida: con 16.384 tokens de contexto puede mantener arcos narrativos largos y coherentes dentro de un mismo documento, algo poco habitual en modelos de este tamaño.
- Generación de diálogo para proyectos de ficción interactiva: la terminación fiable con `<im_end>` (91 de 100 muestras) facilita el parseo automático de turnos en motores de novela visual o juegos de texto.
- Experimentación en investigación sobre atención lineal: al ser un modelo entrenado desde cero con KDA y GQA, sirve como banco de pruebas reproducible para estudiar el comportamiento de arquitecturas híbridas a pequeña escala.
- Estudio de costes de preentrenamiento: el desglose público de 555 dólares y la escalera 32M/103M/1,45B permiten analizar la relación entre presupuesto, tokens y calidad en modelos pequeños.
- Generación de contenido para adultos en entornos controlados: sin rechazos ni filtrado, adecuado únicamente en despliegues privados donde el operador asume la responsabilidad legal y ética del contenido.
- Prototipado de asistentes conversacionales bilingües inglés-ruso en hardware de consumo: con 4,57 GB de VRAM de pico en un prompt de 16.384 tokens, cabe en una única GPU de gama alta de consumo.

## Benchmarks y rendimiento

El autor publica métricas de comportamiento y de rendimiento, pero no se han proporcionado resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor menciona explícitamente que el modelo pierde frente a Pythia-1.4B en algunos benchmarks, sin detallar cuáles en la información disponible.

| Metrica | Resultado |
|---|---|
| Terminacion limpia con `<im_end>` (100 muestras) | 91/100 |
| Terminacion limpia con bloque de razonamiento pre-rellenado | 94/100 |
| Prompts de roleplay que mantienen el personaje | 30/30 |
| Fugas del nombre del modelo en roleplay | 0/30 |
| Throughput a batch 1 (RTX 5090) | 17,8 tokens/s |
| Throughput a batch 16 (RTX 5090) | 272,6 tokens/s |
| VRAM de pico con prompt de 16.384 tokens | 4,57 GB |
| MMLU, HumanEval, GSM8K | no disponible |

## Requisitos de hardware

- VRAM estimada: 4,57 GB de pico con un prompt de 16.384 tokens, según medición del autor en una RTX 5090. En FP16 los pesos ocupan aproximadamente 2,9 GB.
- GPU recomendadas: RTX 5090 (la referencia del autor); por el perfil de memoria, cualquier GPU consumer con 8 GB o más debería poder alojarlo, aunque no hay mediciones publicadas en otras tarjetas.
- Cabe en GPU consumer: sí, con margen amplio en tarjetas de 8-12 GB o superiores.
- Opciones de despliegue: transformers con `flash-linear-attention` y Triton. No hay soporte de llama.cpp, GGUF, Ollama ni, según la información disponible, integraciones estándar de vLLM o TGI.
- Latencia y throughput: 17,8 tokens/s a batch 1 y 272,6 tokens/s a batch 16 en una RTX 5090.
- El despliegue no es de un solo clic: requiere instalar dependencias específicas de atención lineal antes de cargar el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Lissa 1.5B Instruct | 1,45B | 16.384 | Apache 2.0 | Entrenado desde cero, atención KDA+GQA, sin alineamiento, en/ru |
| Pythia-1.4B | 1,4B | 2.048 | Apache 2.0 | Referencia del propio autor; Lissa pierde en algunos benchmarks frente a él |
| Qwen2.5-1.5B | 1,5B | 32.768 | Apache 2.0 | Asistente general con tool calling, alineado y con ecosistema de despliegue amplio |
| SmolLM2-1.7B | 1,7B | 8.192 | Apache 2.0 | Orientado a asistente general y código, con soporte GGUF y Ollama |

La comparación relevante no es de rendimiento general, donde Lissa queda por debajo de los modelos alineados de su tamaño, sino de nicho: frente a Pythia-1.4B gana en contexto (16.384 frente a 2.048), en idiomas (ruso incluido) y en ajuste para roleplay, mientras que pierde en benchmarks académicos según el propio autor. Frente a Qwen2.5-1.5B y SmolLM2-1.7B, la diferencia está en el ecosistema de despliegue: ambos ofrecen GGUF, Ollama y tool calling, que Lissa no soporta.

## Limitaciones y advertencias

- Sin alineamiento ni tuning de seguridad: cero rechazos, sin RLHF ni filtrado. El modelo reproduce contenido adulto explícito del corpus y el autor lo marca como no apto para todas las audiencias.
- Riesgo alto de alucinación en preguntas factuales: el autor desaconseja su uso para datos, matemáticas y código.
- Sesgos desconocidos y no evaluados: no se han publicado análisis de sesgo en la información disponible.
- Cobertura lingüística limitada: inglés y ruso son los idiomas principales; el resto tiene cobertura marginal y calidad no medida.
- Contexto de 16.384 tokens, inferior al de alternativas contemporáneas de tamaño similar.
- Despliegue restringido: sin GGUF, sin Ollama y con dependencia obligatoria de `flash-linear-attention` y Triton, lo que complica la integración en stacks estándar de producción.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede ser explícito o difamatorio; la responsabilidad legal recae en el operador.
- Modelo de investigación con 60 descargas y 1 like en el momento de la consulta: sin validación comunitaria ni mantenimiento garantizado.
- No usar en aplicaciones donde el coste de una respuesta incorrecta sea alto.

## Enlaces

- [Hugging Face: CastIronMind/Lissa-1.5B-Instruct](https://huggingface.co/CastIronMind/Lissa-1.5B-Instruct)
- [Modelo base: CastIronMind/Lissa-1.5B-Base](https://huggingface.co/CastIronMind/Lissa-1.5B-Base)
- [Licencia Apache 2.0 del modelo](https://huggingface.co/CastIronMind/Lissa-1.5B-Full-Pretrain-Uncensored-Qwen4Max-Thinking-Claude-Roleplay-NSFW/blob/main/LICENSE)
- [flash-linear-attention](https://github.com/fla-org/flash-linear-attention)
