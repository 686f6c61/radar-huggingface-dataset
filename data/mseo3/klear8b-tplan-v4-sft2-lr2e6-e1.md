# mseo3/klear8b-tplan-v4-sft2-lr2e6-e1

## Resumen

klear8b-tplan-v4-sft2-lr2e6-e1 es un punto de control de ajuste supervisado (SFT) experimental publicado por el usuario mseo3 sobre el modelo base mseo3/klear8b-planswap-rl-v12-s40, a su vez derivado de la familia Qwen3. El entrenamiento se centra en el formato de analisis interno conocido como "v4", en el que cada solucion alterna lineas de plan, estado intermedio y respuesta final, y aplica la perdida sobre toda la solucion (razonamiento, plan, respuesta y token de fin).

El modelo forma parte del experimento "teacher-plan": en cada punto de plan, un arnes genera los openers, el estudiante (klear8b-planswap-rl-v12-s40) escribe la parte de estado (maximo 500 tokens), Qwen3.8-27B escribe las opciones y la linea de plan, y el estudiante produce el paso. Los datos son problemas de DAPO-Math y DeepMath de dificultad 7 o superior (2.972 filas de entrenamiento, 32.517.577 tokens). El checkpoint publicado corresponde al paso global 123 (fin de la epoca 1) con perdida en held-out de 0,1973.

Su relevancia es metodologica mas que de rendimiento: la evaluacion del autor indica que las diferencias frente al modelo de partida (0,6208 frente a 0,6472 en la epoca 1) quedan dentro del ruido estadistico del conjunto de test, lo que lo convierte en un caso de estudio sobre SFT con planes generados por maestro en tareas de matematicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3; tipo exacto no disponible) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El checkpoint se deriva de un modelo etiquetado como qwen3 con 8.190.735.360 parametros. El tokenizador y la plantilla de chat no cambian respecto a mseo3/klear8b-planswap-rl-v12-s40. No se detalla en la informacion disponible la configuracion interna (numero de capas, dimensiones, atencion) ni si el prefijo RL de v12 introduce algun modulo adicional.

El entrenamiento es un SFT sobre las respuestas generadas por el arnes de "teacher-plan" en formato v4: el estudiante produce la parte de estado (maximo 500 tokens), Qwen3.8-27B produce las opciones y la linea de plan, y el estudiante produce el paso. La perdida se aplica a la solucion completa (pensamiento con sus partes de analisis, lineas de plan, respuesta y token de fin), excluyendo 7.607 lineas de plan que solo indican terminar y 290 partes de opciones marcadas por dos comprobaciones de calidad. Los hiperparametros son: learning rate 2e-6 con 10 pasos de calentamiento y decaimiento coseno hasta 0,5x, AdamW con weight decay 0,01, grad clip 1, tamano de lote de 24 filas, 5 epocas (615 pasos). El checkpoint corresponde al paso global 123 (fin de la epoca 1). Hay que tener en cuenta un posible solapamiento de datos: uno de los rotulos de la linea de plan identifica al maestro como "brewster" con fecha 2026-12-26, la misma fecha que tiene el maestro "Qwen3.8-27B" segun la descripcion. Si el maestro coincide con el estudiante, la evaluacion podria estar sesgada al alza.

## Capacidades

- Generacion de texto y razonamiento matematico en formato estructurado con lineas de plan explicitas (seccion de analisis "v4").
- Resolucion de problemas de competicion y matematicas avanzadas (DAPO-Math y DeepMath con dificultad >= 7).
- Generacion de planes intermedios de estado y selection de opciones dentro del flujo del arnes; el modelo no genera las opciones por si mismo en el modo de evaluacion.
- Soporte de tool calling o function calling: no disponible en la informacion.
- Capacidades de agente o razonamiento multi-paso: no disponible (el formato v4 impone un unico plan por solucion).
- Capacidades multilingues: no disponibles.
- Vision, audio u otras modalidades: no disponibles. Existe una etiqueta "thinking mode" implicita: el formato v4 encapsula un bloque de razonamiento estilo etiquetas think.

## Casos de uso

- Evaluacion de tecnicas de SFT sobre trazas de razonamiento: sirve como punto de comparacion para experimentos que sustituyen parte del pensamiento del estudiante por planes generados por un maestro (teacher planning).
- Investigacion de destilacion con datos sinteticos: el arnes descrito permite generar trazas etiquetadas con estado, opciones y plan, y este checkpoint utiliza esas trazas como conjunto de entrenamiento.
- Generacion de soluciones con estructura verificable: el formato v4 obliga a separar analisis, plan y respuesta, lo que facilita extraer y auditar cada fase en pipelines de evaluacion automatizada.
- Estudio de sensibilidad a hiperparametros de SFT de muy bajo learning rate (2e-6): la serie de checkpoints por epoca (e1, e3, e4, e5) permite analizar la deriva del modelo con pocos pasos de actualizacion.
- Pruebas de extraccion de formatos con plantilla de chat Qwen3: util como base para validar que un modelo de 8B emite el formato "v4" (lineas de plan + estado) de forma reproducible.
- Linea base en tareas de matematicas de dificultad alta: la evaluacion de 90 problemas por 8 intentos con T=0,6 permite comparar rapidamente variantes de datos de entrenamiento.

## Benchmarks y rendimiento

Los valores proceden de la evaluacion del autor (90 problemas de test x 8 muestras, temperatura 0,6). No se presentan metricas estandar (MMLU, HumanEval, GSM8K).

| Evaluacion | Ratio |
|---|---|
| Modelo de partida (v12 s40) | 0,6208 |
| Epoca 1 (este checkpoint) | 0,6472 |
| Epoca 2 | 0,6500 |
| Epoca 3 | 0,6250 |
| Epoca 4 | 0,6417 |
| Epoca 5 | 0,6125 |
| Epoca 4, modo "frame" | 0,546 |
| Modelo de partida, modo "frame" | 0,619 |

El autor indica que la diferencia entre la epoca 1 y el modelo de partida (emparejada, +0,026, intervalo del 95 % de -0,006 a +0,056) es compatible con el ruido del test. En modo "frame" (donde el arnes escribe los openers en cada punto de plan y el estudiante redacta todas las partes) solo se evaluo la epoca 4, y el resultado (0,546) es peor que el del modelo de partida (0,619).

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16 los 8.190.735.360 parametros ocupan aproximadamente 16,4 GB de pesos mas el KV cache y los tensores de activacion; una GPU de 24 GB en bf16 resulta ajustada y se recomienda la cuantizacion (4 bits, ~4,1-4,5 GB de pesos) para uso comodo.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o cualquier GPU de 24 GB (RTX 4090/3090) en bf16 con margen limitado.
- Uso en GPU de consumo: probablemente viable en RTX 4090 a 4 bits; en tarjetas de 16 GB solo en 4 bits con contexto reducido.
- Opciones de despliegue: vLLM, TGI o llama.cpp/Ollama tras conversion a GGUF; no se publica soporte ni instrucciones especificas en la ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| klear8b-tplan-v4-sft2-lr2e6-e1 | 8,19B | no disponible | no disponible | SFT del formato v4; 0,6472 en test propio |
| Qwen3-8B | ~8B | 32k o mas (segun variante publicada) | Apache 2.0 (base publica) | Modelo generalista; sin evaluacion directa en el conjunto del autor |
| Llama 3.1 8B Instruct | 8,03B | 128k | Meta Llama 3.1 | Generalista; no comparable en el formato v4 |
| mseo3/klear8b-planswap-rl-v12-s40 | ~8,19B | no disponible | no disponible | Modelo de partida; 0,6208 en el mismo test |

La comparativa es directa solo frente al modelo de partida; los datos de Qwen3-8B y Llama 3.1 son de referencia publica y no ajustados al mismo protocolo de evaluacion.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial libre; hay que consultar la ficha raiz (Qwen3) y el repositorio del autor antes de desplegarlo en produccion.
- El checkpoint no supera al modelo de partida en el test del autor con significancia estadistica; la ganancia (+0,026) tiene un intervalo del 95 % que incluye el cero.
- En modo "frame" el rendimiento cae a 0,546 frente a 0,619 del modelo de partida: el ajuste puede degradar la capacidad de generar estados desde cero cuando el arnes no escribe los openers.
- La fecha del maestro coincide con la fecha del checkpoint publicado ("brewster, 2026-12-26" frente a Qwen3.8-27B, 2026-12-26), lo que sugiere un posible solapamiento de identidad y un riesgo de contaminacion de la evaluacion.
- Riesgo de alucinacion en problemas de matematicas fuera del dominio DAPO-Math/DeepMath; no hay metricas de generalizacion en otros dominios.
- Idioma y contexto no documentados: no se puede afirmar comportamiento multilingue ni de ventana larga.
- El tokenizador y la plantilla de chat son especificos de Qwen3; una configuracion incorrecta de la plantilla invalidara el formato v4.
- Descargas y likes en cero en el momento de la consulta: sin comunidad de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/klear8b-tplan-v4-sft2-lr2e6-e1
- Modelo base: https://huggingface.co/mseo3/klear8b-planswap-rl-v12-s40
- Dataset referenciado: https://huggingface.co/datasets/mseo3/klear-hard-dapo-screen
- Repositorio del autor: https://huggingface.co/mseo3 (variantes -e3, -e4 y -e5 del mismo experimento)
- No se han encontrado paper, blog ni demo adicionales en la informacion disponible.
