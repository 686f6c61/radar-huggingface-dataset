# BitGeek29/spell-talker-20m-looped

## Resumen

spell-talker-20m-looped es un modelo de lenguaje causal de 20,3 millones de parametros desarrollado por BitGeek29 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un transformer recurrente o "looped" (`LoopedCustomGPT`) implementado desde cero en PyTorch, en el que un unico bloque transformer se reutiliza varias veces en profundidad: la profundidad efectiva por defecto es de 8 capas, pero el autor indica que puede ajustarse entre 1 y 32 bucles en tiempo de inferencia. Esa reutilizacion de pesos reduce drasticamente el numero de parametros respecto a un transformer convencional de profundidad equivalente.

El modelo esta entrenado sobre el dataset TinyStories (roneneldan/TinyStories), un corpus de relatos cortos sinteticos en ingles pensado para estudiar el aprendizaje temprano de capacidades linguisticas en modelos pequenos. La ventana de contexto es de 512 tokens, el vocabulario de 32.000 entradas y la arquitectura incorpora SwiGLU sin sesgo, RMSNorm con epsilon 1e-6, atencion causal con 8 cabezas de dimension 64 y una dimension oculta de 512.

Su relevancia es fundamentalmente experimental: sirve como banco de pruebas para estudiar computacion adaptativa en inferencia (variar el numero de bucles segun la dificultad de la tarea) con un coste de hardware minimo. No es un modelo orientado a produccion ni a uso general, sino una pieza de investigacion sobre transformers recurrentes de escala muy reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal recurrente (looped), bloque unico compartido, `LoopedCustomGPT` |
| Parametros totales | 20.334.080 (~20,3 M, embeddings con pesos atados) |
| Parametros activos | no aplica (no es MoE); profundidad efectiva de 8 bucles por defecto, ajustable de 1 a 32 |
| Longitud de contexto | 512 tokens (`block_size`) |
| Tipos de cuantizacion | no disponible (el autor no documenta cuantizaciones; al ser PyTorch nativo seria viable convertirlo a otros formatos, pero no se confirma) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (libreria `pytorch`); no se especifican safetensors ni GGUF |

Otros datos tecnicos declarados por el autor: 8 cabezas de atencion (`n_head = 8`, `head_dim = 64`, atencion causal con SDPA), dimension oculta 512, feedforward SwiGLU con expansion 4x sin sesgo, RMSNorm con `eps = 1e-6`, inyeccion recurrente mediante proyeccion lineal de `[x, x_init]` concatenados mas un `step_emb` aprendido, y vocabulario de 32.000 tokens.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con atencion de producto escalar escalada (SDPA) y enmascaramiento causal, pero con una particularidad estructural: en lugar de apilar N bloques distintos, define un unico bloque transformer (`blocks_per_loop = 1`) que se aplica repetidamente en bucle. En cada iteracion se inyecta informacion del estado inicial mediante la concatenacion de la representacion actual `x` con `x_init` y una proyeccion lineal, ademas de un embedding de paso (`step_emb`) aprendido, de modo que el modelo puede distinguir en que iteracion se encuentra. Los embeddings de entrada y salida comparten pesos (weight tying), lo que explica que con solo 20,3 M de parametros se alcance una profundidad efectiva de 8 capas.

El entrenamiento utiliza retropropagacion truncada en el tiempo (truncated BPTT) con `bptt_steps = 8` y un numero de bucles aleatorizado durante el entrenamiento, una tecnica que busca que el modelo generalize a distintos numeros de iteraciones en inferencia. El dataset es TinyStories, un corpus de cuentos cortos sinteticos en ingles. La model card no detalla el numero total de tokens vistos, la composicion exacta del corpus ni si se aplicaron fases de RLHF, DPO o ajuste por instrucciones; esos datos no estan disponibles.

## Capacidades

- Generacion de texto causal en ingles, orientada a narrativa corta y continuacion de historias por el dominio de entrenamiento (TinyStories).
- Razonamiento iterativo mediante profundidad adaptativa: el numero de bucles puede ajustarse entre 1 y 32 en inferencia, lo que permite asignar mas computo a entradas mas dificiles.
- Comprension de tareas y "task comprehension" segun la descripcion del autor, aunque sin benchmarks publicados que lo respalden.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso mas alla del propio bucle recurrente.
- Capacidades multilingues limitadas al ingles.
- No se documenta modo thinking explicito, vision ni audio.

## Casos de uso

- Investigacion sobre transformers recurrentes: el modelo permite estudiar como varia la perplejidad al incrementar el numero de bucles en inferencia sin reentrenar, gracias a la profundidad ajustable de 1 a 32.
- Experimentos de computacion adaptativa: comparar el coste y la calidad de aplicar 1, 4 u 8 bucles a la misma entrada para medir el retorno marginal de la profundidad efectiva.
- Generacion de cuentos cortos en ingles: su entrenamiento sobre TinyStories lo hace adecuado para producir narrativas simples y coherentes dentro de la ventana de 512 tokens.
- Docencia y divulgacion: por su tamano de 20,3 M de parametros y su codigo disponible en GitHub, sirve para explicar weight tying, RMSNorm, SwiGLU y BPTT truncada en un entorno manejable.
- Pruebas de infraestructura de inferencia: al ser un modelo PyTorch pequeno, es util para validar pipelines de despliegue (servidores de inferencia, conversion de formatos) antes de escalar a modelos mayores.
- Baseline en estudios de eficiencia: comparar un transformer de 20,3 M con profundidad efectiva 8 frente a un transformer convencional de 8 capas y parametros comparables para analizar el intercambio entre reutilizacion de pesos y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara las metricas `perplexity` y `loss` como campos de metadatos, pero no incluye valores numericos ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (20,3 M de parametros en fp32 ocupan unos 81 MB, mas estados de activacion y cache de atencion para 512 tokens).
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1060, RTX 3060, RTX 4090, y tambien en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU moderna acelera la inferencia, pero el cuello de botella sera el coste por bucle si se usan 32 iteraciones.
- Opciones de despliegue: al publicarse como PyTorch puro, el despliegue natural es un script propio con `transformers` o PyTorch directo; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos en GGUF no es directamente usable en llama.cpp sin conversion.
- Latencia y throughput: no disponibles. El coste de inferencia escala linealmente con el numero de bucles configurado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| spell-talker-20m-looped | 20,3 M | 512 | Transformer recurrente (bloque unico, 8 bucles por defecto) | Apache 2.0 | Entrenado en TinyStories; profundidad ajustable en inferencia |
| Modelos TinyStories tipicos (p. ej. variantes GPT-Neo de ~20 M) | ~20 M | 256-1024 | Transformer convencional apilado | variable | Entrenados en el mismo corpus; sin reutilizacion de pesos |
| GPT-2 small | 124 M | 1024 | Transformer convencional, 12 capas | MIT | Referencia generalista en ingles, mucho mayor y con datos mas amplios |

La comparacion con alternativas concretas no esta respaldada por datos de rendimiento del autor; los modelos citados se incluyen como referencia de categoria, no como comparacion medida.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre TinyStories, un corpus sintetico de cuentos infantiles: su conocimiento del mundo y su vocabulario practico son muy limitados y no debe usarse como modelo generalista.
- Solo soporta ingles; no hay evidencia de capacidades en castellano ni en otros idiomas.
- Ventana de contexto de 512 tokens, insuficiente para documentos largos o conversaciones extensas.
- Riesgo alto de alucinacion fuera del dominio narrativo, dado el tamano y la distribucion de entrenamiento.
- La etiqueta `reasoning` de la model card no esta respaldada por benchmarks publicados; debe tratarse como una afirmacion del autor.
- El ajuste del numero de bucles en inferencia puede degradar la coherencia si se usan valores muy alejados de los vistos en entrenamiento (por defecto 8, con BPTT de 8 pasos).
- Licencia Apache 2.0 permisiva para uso comercial, pero la ausencia de evaluaciones de sesgo y seguridad hace desaconsejable su uso en produccion orientada a usuarios.
- No se documentan sesgos especificos; al derivar de un corpus sintetico, los sesgos reflejaran las plantillas y patrones de TinyStories.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BitGeek29/spell-talker-20m-looped
- Codigo de entrenamiento y arquitectura: https://github.com/BitGeek29/spell-talker/tree/main/spell-talker-20m-looped-model
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
