# jke-kang/depth-for-free-B-control-seed2

## Resumen

Depth-for-free-B-control-seed2 es un adaptador LoRA de investigación publicado por el usuario jke-kang sobre el modelo base Qwen/Qwen2.5-Coder-1.5B. No se trata de un modelo nuevo ni de un artefacto listo para producción: es una de las ejecuciones de entrenamiento (semilla 2) del brazo de control "B" de un experimento llamado depth-for-free, cuyo objetivo era comprobar si un bloque intermedio en bucle (looped middle block), un enrutado estilo DCA o la combinación de ambos mejoraban un modelo pequeño de código tras un entrenamiento adicional corto.

El adaptador contiene 6.594.560 parámetros entrenados en float32 (LoRA de rango 16 sobre todas las proyecciones lineales de las capas 9 a 18) sobre el modelo base congelado. El entrenamiento consistió en 51,2 millones de tokens de código Python procedente de codeparrot-clean, durante 2,15 horas en una única RTX 4070 Ti. La arquitectura del modelo base no cambia, por lo que este brazo sirve como referencia contra la que el autor mide el resto de variantes.

Es relevante únicamente en el contexto de reproducibilidad de investigación: el propio autor indica que este run rinde por debajo de su modelo base sin entrenar en el bucle de agente (57,0 % frente a 60,6 % en el conjunto agrupado), por lo que no es una mejora. Se publica para que los números puedan verificarse. No debe usarse como asistente de código ni desplegarse en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA y forward pass personalizado |
| Parametros totales | Modelo base Qwen2.5-Coder-1.5B (aprox. 1.500 millones) mas 6.594.560 parametros entrenados del adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-1.5B) |
| Tipos de cuantizacion | No disponible; los pesos del adaptador se almacenan en float32 |
| Idiomas soportados | No disponible (el modelo base esta orientado a codigo; el dataset de entrenamiento es Python de GitHub) |
| Licencia | Apache 2.0 |
| Formato de pesos | adapter.safetensors (solo parametros entrenados), cargable unicamente con modeling_depth_for_free.py |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-Coder-1.5B en revision df3ce67c0e24480f20468b6ef2894622d69eb73b, en bf16 y congelado. Sobre él se aplica un LoRA de rango 16 y alpha 32 en las proyecciones q, k, v, o, gate, up y down de las capas 9 a 18 (el "bloque intermedio"). Todos los módulos nuevos se inicializan a cero, de modo que en el paso 0 el modelo es idéntico al base. El forward pass es personalizado: el modelo ejecuta 28 pasadas de capa por token, y por eso no puede cargarse con PEFT, transformers estándar ni servidores de inferencia convencionales; requiere el archivo modeling_depth_for_free.py del propio repositorio.

El entrenamiento usó 51.200.000 tokens (3.125 pasos de optimizador × 16 secuencias × 1.024 tokens) con entropía cruzada de siguiente token, AdamW (0,9, 0,95), weight decay 0, warmup de 200 pasos, decaimiento coseno hasta el 10 %, clipping de gradiente 1,0 y autocast bf16. Las tasas de aprendizaje fueron 0,0001 para el LoRA y 0,001 para los módulos nuevos, con lr_scale 1,0. La pérdida final (media de los últimos 50 pasos) fue 0,9760, y el 0,0 % de los pasos superó el umbral de clipping. El coste total fue de 2,15 horas de GPU en una RTX 4070 Ti.

Los datos provienen de codeparrot/codeparrot-clean (revision 35a59fb025bc0a102f7d96eac09d145b896d487b), un único shard, filtrado por archivo a licencias permisivas (apache-2.0, bsd-2-clause, bsd-3-clause, cc0-1.0, isc, mit, unlicense), descartando archivos de más de 200.000 caracteres. Había 130.004.250 tokens de entrenamiento disponibles. Se aplicó un filtro de contaminación que eliminó 33 archivos que definían funciones con el mismo nombre y los mismos parámetros que algún punto de entrada de HumanEval o MBPP. El código es Python de GitHub de alrededor de 2016 e incluye archivos de Python 2.

## Capacidades

- Generación de código Python: es la única capacidad evaluada y la única para la que hay datos; el modelo base está especializado en código y este adaptador añade un entrenamiento corto sobre código Python.
- Reparación iterativa en bucle de agente: el arnés del autor permite hasta 3 rondas de reparación usando solo los tests visibles, con decodificación greedy y un límite de 384 tokens.
- No hay soporte documentado de tool calling ni function calling.
- No hay soporte documentado de agentes multi-paso más allá del bucle de reparación del arnés de evaluación.
- No hay capacidades multilingües documentadas; el entrenamiento adicional es exclusivamente Python.
- No hay modo thinking, visión ni audio.
- No es un modelo instruction-tuned: es un modelo base de código con un entrenamiento adicional corto.

## Casos de uso

- Reproducción de experimentos de investigación: cargar el adaptador con modeling_depth_for_free.py y el modelo base en la revisión fijada para verificar tensor a tensor que los pesos coinciden con los del run evaluado, tal como hizo el autor.
- Comparación de brazos experimentales: usar este run (B Control, semilla 2) como referencia contra la que medir las variantes C, D, E, C_gate_only y B_lr0.5 en el mismo arnés de evaluación.
- Estudio de la técnica LoRA en bloques intermedios: analizar el efecto de aplicar rango 16 sobre las capas 9 a 18 de un modelo de 1,5B con 51,2M tokens de entrenamiento adicional.
- Auditoría de filtros de contaminación: el repositorio documenta el filtro que eliminó 33 archivos con funciones homónimas a puntos de entrada de HumanEval/MBPP, útil como referencia metodológica para otros experimentos.
- Investigación sobre evaluación con EvalPlus: el autor re-puntuó las mismas completaciones con los tests más estrictos de HumanEval+ y MBPP+, lo que sirve como caso de estudio de la diferencia entre tests originales y ampliados.
- Análisis de ruido de entrenamiento: con 2 semillas por modelo (y una tercera en algunos), el run ilustra cómo unas pocas décimas de punto porcentual quedan dentro del ruido de entrenamiento y no deben interpretarse como mejoras.

## Benchmarks y rendimiento

Resultados del arnés propio del autor: decodificación greedy, prompts fijos, código generado ejecutado en un subproceso restringido, límite de 384 tokens. Single shot es pass@1; el bucle de agente permite hasta 3 rondas de reparación con los tests visibles. Pooled = HumanEval (164 tareas) + MBPP sanitized test set (257 tareas) = 421 tareas.

| Metrica | Este run (semilla 2) | Modelo base sin entrenar |
|---|---|---|
| HumanEval, single shot | 37,2 % | 40,9 % |
| HumanEval, bucle de agente | 43,3 % | 50,6 % |
| MBPP, single shot | 58,4 % | 61,1 % |
| MBPP, bucle de agente | 65,8 % | 66,9 % |
| Pooled, single shot | 50,1 % | 53,2 % |
| Pooled, bucle de agente | 57,0 % | 60,6 % |

| Metrica adicional | Valor |
|---|---|
| Perplejidad held-out, 64 ventanas originales (solapan parcialmente con entrenamiento) | 2,696 |
| Perplejidad held-out, ventanas sin solapamiento | No medida |
| Tokens/s (batch 1, greedy, LoRA sin fusionar) | 59,2 |
| VRAM pico de inferencia | 3.000 MiB |
| Pasadas de capa por token | 28 |
| Parametros entrenados | 6.594.560 |

Diferencias en puntos porcentuales con intervalo de confianza del 95 % por bootstrap pareado sobre tareas, agrupado, solo para esta semilla:

- Frente al modelo base sin entrenar: single shot −3,1 [−6,9, +0,7]; bucle de agente −3,6 [−7,1, −0,2].

Re-puntuación de las mismas completaciones con los tests más estrictos de EvalPlus (solo tareas presentes en ambos conjuntos):

| Metrica | Tests originales | Tests EvalPlus | Tareas |
|---|---|---|---|
| HumanEval, bucle de agente | 43,6 % | 37,4 % | 163 |
| HumanEval, single shot | 37,4 % | 31,9 % | 163 |
| MBPP, bucle de agente | 70,9 % | 64,1 % | 223 |
| MBPP, single shot | 63,7 % | 58,3 % | 223 |

El único modelo entrenado que supera al base sin entrenar (60,6 %) en el bucle de agente agrupado es C_gate_only (61,3 %); el resto (B, C, D, E, B_lr0.5) quedó por debajo. El autor advierte de que hay que mirar los intervalos antes de extraer conclusiones.

## Requisitos de hardware

- VRAM pico de inferencia medida: 3.000 MiB con el adaptador sin fusionar, batch 1 y decodificación greedy.
- Entrenamiento realizado en una única RTX 4070 Ti (2,15 horas de GPU para 51,2M tokens).
- Cabe en GPUs de consumo con al menos 3 GB de VRAM libre; la RTX 4070 Ti del autor es suficiente tanto para entrenar como para inferir.
- Despliegue: no es posible con vLLM, llama.cpp, Ollama, TGI ni PEFT, porque el modelo ejecuta un forward pass personalizado. Solo funciona con modeling_depth_for_free.py, que carga el modelo base en la revisión fijada y aplica los pesos del adaptador.
- Throughput medido: 59,2 tokens/s en batch 1 con decodificación greedy, incluyendo el coste del LoRA sin fusionar, en una sola máquina.
- Dependencias probadas: torch 2.14.1, transformers 5.25.0 y safetensors 0.8.0; el código usa la API de capas decoder de transformers 5, por lo que versiones anteriores probablemente no funcionen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| depth-for-free-B-control-seed2 | 1,5B base + 6,59M adaptador | No disponible | Pooled agente 57,0 %; single shot 50,1 % | Apache 2.0 | Hugging Face (requiere loader propio) |
| Qwen2.5-Coder-1.5B (base sin entrenar) | 1,5B | No disponible en la informacion proporcionada | Pooled agente 60,6 %; single shot 53,2 % | Apache 2.0 | Hugging Face, transformers estandar |
| C_gate_only (mismo experimento) | 1,5B base + adaptador | No disponible | Pooled agente 61,3 % | Apache 2.0 (segun el experimento) | Hugging Face (requiere loader propio) |
| Otros brazos del experimento (B, C, D, E, B_lr0.5) | 1,5B base + adaptador | No disponible | Por debajo del 60,6 % del base en pooled agente | Apache 2.0 (segun el experimento) | Hugging Face (requieren loader propio) |

No se dispone de datos de benchmarks de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un único entrenamiento corto (51,2M tokens) en una sola GPU; la comparación principal tiene 2 semillas por modelo y algunas variantes una tercera, por lo que unas pocas décimas de diferencia entre modelos quedan dentro del ruido de entrenamiento.
- Rinde por debajo de su propio modelo base sin entrenar: −3,1 puntos en single shot y −3,6 en bucle de agente (pooled), con el intervalo del bucle de agente excluyendo el cero. No es una mejora.
- La evaluación se limita a HumanEval y MBPP (sanitized test), con decodificación greedy, límite de 384 tokens y prompts y regla de parada propios del autor; el código generado se ejecutó en un subproceso restringido, no en un contenedor.
- La perplejidad held-out sin solapamiento con el entrenamiento no se midió; la reportada (2,696) usa ventanas que solapan parcialmente con los datos de entrenamiento.
- No es un adaptador PEFT: no se puede cargar con peft, transformers estándar ni servidores de inferencia. Solo funciona con el loader incluido.
- El modelo base es un modelo de código base, no instruction-tuned, y este adaptador hereda todas sus limitaciones, incluidos los sesgos del código Python de GitHub de alrededor de 2016 (con archivos de Python 2).
- El autor pide explícitamente que no se use como asistente de código ni se despliegue en ningún sitio; su uso previsto es la investigación y la reproducción del experimento.
- Licencia Apache 2.0, que permite uso comercial del artefacto, pero las advertencias del autor y la falta de evaluación fuera del ámbito de HumanEval/MBPP desaconsejan cualquier uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jke-kang/depth-for-free-B-control-seed2
- Modelo base Qwen2.5-Coder-1.5B: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Dataset codeparrot/codeparrot-clean: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Resultado de busqueda web (no relacionado con el modelo): https://decimalhero.com/uses/daily-integrals
