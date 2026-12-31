# akalira/akalira-0.1-hydro

## Resumen

Akalira-0.1-Hydro es un adaptador LoRA de tipo GGUF desarrollado por el proyecto Akalira AI (akalira.com) sobre el modelo base Qwen3.5-35B-A3B, un modelo de mezcla de expertos (MoE) de aproximadamente 35.000 millones de parámetros totales y 3.000 millones activos por token. El adaptador está orientado a conversación y programación de propósito general con foco en el idioma indonesio. Se distribuye como un LoRA GGUF de 1.720.320 parámetros FP32 repartidos en 80 tensores (6,57 MiB), no como pesos completos.

El modelo resulta relevante por su naturaleza experimental y su enfoque de entrenamiento de bajo coste: fue ajustado en CPU con QVAC Fabric, rango 8, alpha 16 y secuencias de 512 tokens, sobre un conjunto de 51 conversaciones sintéticas propias (3 reservadas para validación). El contexto evaluado es de 4.096 tokens, aunque se describe una asignación extendida de hasta 400.128 tokens mediante YaRN sin validación de calidad en entradas largas.

Se trata de un artefacto de escaso recorrido (80 descargas, 0 likes, creado el 28 de diciembre de 2026) y su model card advierte explícitamente de que no demuestra mejoras generales de inteligencia ni de velocidad de decodificación sobre el modelo base. Su interés es documental y de experimentación reproducible más que de despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre base MoE (Qwen3.5-35B-A3B); arquitectura del transformer base no detallada |
| Parametros totales | Aproximadamente 35B en el modelo base; el adaptador tiene 1.720.320 parámetros FP32 (80 tensores) |
| Parametros activos | Aproximadamente 3B por token (modelo base) |
| Longitud de contexto | 4.096 tokens evaluados; 400.128 tokens asignados con YaRN (sin validar en calidad) |
| Tipos de cuantizacion | Base Q4_K_M (bartowski); adaptador distribuido en GGUF |
| Idiomas soportados | Indonesio (id) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA GGUF); el repositorio no incluye los pesos base ni fusionados |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-35B-A3B, un modelo de mezcla de expertos con ~35B parámetros totales y ~3B activos por token. El LoRA tiene rango 8, alpha 16, fue entrenado con QVAC Fabric (commit `6b83d2277393ac288dedeaabbef0d143a05cffbf`) en un VPS Ubuntu de laboratorio, exclusivamente en CPU, con secuencias de 512 tokens y 2 vCPUs. La ejecución final registra 47 checkpoints de optimizador guardados, 48/48 posiciones de datos reportadas y aproximadamente 15 h 38 min de entrenamiento. Las pérdidas de entrenamiento y validación son 2,38470 y 1,07558 respectivamente.

El conjunto de datos consta de 51 conversaciones sintéticas originales (3 apartadas para validación del entrenador) y los scripts de preparación, entrenamiento y prueba se incluyen en `training/`. El autor no describe uso de RLHF ni DPO. La precarga del modelo base recomienda Q4_K_M de bartowski (SHA-256 `2f2df1e8b2e92b642c1850ea1734b341cc8ca5098c42cc0a8b8c436a8d4751ab`) y el adaptador tiene SHA-256 `7dc5d866093b5eee7867077a9ca82ebfd399ecb57d72938911a5856970ed0320`. Para contexto extendido se documenta YaRN estático con `--rope-scale 2 --yarn-orig-ctx 262144`, con la advertencia de que puede degradar la calidad en contexto corto y que con dos vCPUs las entradas muy largas pueden tardar horas.

## Capacidades

- Generación de texto en indonesio e inglés, orientada a charla general de propósito general.
- Programación en Python, JavaScript y SQL, según los prompts de evaluación internos descritos.
- Depuración y tareas de aritmética, redes, arquitectura y seguridad (presentes en el conjunto de evaluación).
- Inferencia servida mediante `llama-server` de QVAC Fabric con carga explícita del LoRA (`--lora`).
- Modo de razonamiento desactivable con la opción `--reasoning off` en la línea de comandos (etiquetas think).
- No hay capacidades de visión ni audio documentadas.
- No se documenta soporte de tool calling ni de planificación agéntica multi-paso.
- La búsqueda web no aportó información adicional sobre capacidades más allá de la model card.

## Casos de uso

- Experimentación con adaptadores LoRA GGUF en CPU: el repositorio permite reproducir el ajuste con QVAC Fabric en un VPS modesto (48 GB de RAM y 2 vCPUs según el autor), útil para validar pipelines de entrenamiento sin GPU.
- Atención en indonesio de bajo volumen: conversación multi-turno dentro de la ventana evaluada de 4.096 tokens, en escenarios donde el idioma objetivo es el indonesio y el despliegue es local.
- Asistente de programación para prototipos en Python y SQL: con instrucciones concisas y sin promesas de calidad superior al modelo base, sirve para generar borradores y tests que después se revisan manualmente.
- Evaluación comparativa de adaptadores: el propio flujo de referencia de la model card (escala de adaptador 0 frente a 1, temperatura 0, semilla 42) sirve como plantilla para medir el efecto de un LoRA sobre Qwen3.5-35B-A3B.
- Despliegue local aislado en portátil o estación de trabajo: con la base Q4_K_M y el adaptador de 6,57 MiB, el conjunto cabe en memoria amplia y se sirve solo en `127.0.0.1`, mitigando el riesgo de exposición de código generado.
- Pruebas de asignación de contexto largo: el uso de `-c 400000 -b 256 -ub 64 -fa auto --rope-scaling yarn --rope-scale 2 --yarn-orig-ctx 262144` permite verificar el comportamiento de la asignación de memoria en ventanas amplias, sabiendo que la calidad no está validada.

## Benchmarks y rendimiento

El autor publica una evaluación interna pareada de 12 prompts (Python, JavaScript, SQL, depuración, matemáticas, redes, arquitectura, seguridad y planificación de evaluación), con temperatura 0, semilla 42, mismo hardware y ejecución, escala de adaptador 0 frente a 1. La segunda pasada usa una instrucción compartida de respuesta concisa y un máximo de 1.536 tokens generados.

| Métrica | Base | Hydro |
|---|---:|---:|
| Cumplimiento completo de rúbrica (revisión manual) | 6/12 | 6/12 |
| Tests independientes de función Python | 18/18 | 18/18 |
| Parada natural | 11/12 | 12/12 |
| Tokens generados | 5.133 | 4.807 |
| Velocidad de generación | 5,60 tok/s | 5,59 tok/s |
| Tiempo extremo a extremo, 12 prompts | 1.012,33 s | 956,64 s |

Estos resultados son pruebas internas pequeñas y no un benchmark público estandarizado. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K e similares) en la información disponible. El propio autor indica que el adaptador no demuestra mejora general de calidad ni de velocidad sobre el modelo base.

## Requisitos de hardware

- No se han publicado requisitos de VRAM específicos; las cifras de abajo son estimaciones a partir del tamaño del modelo base (~35B parámetros) frente a la opción de inferencia en CPU documentada por el autor. La nota de la ficha de Hugging Face advierte de que el recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos.
- CPU: el ejemplo oficial funciona con 48 GB de RAM y 2 vCPUs, con `-ngl 0`, 2 hilos y 2 hilos de batch.
- VRAM estimada (orientativa, Q4_K_M): aproximadamente 20-22 GB solo para pesos; 24 GB o más para KV cache y margen en la ventana evaluada.
- GPU recomendadas (orientativo): A100 40/80 GB, H100 80 GB o RTX 4090 (24 GB) para la cuantización Q4_K_M en contexto corto; para ventanas largas se necesitaría memoria adicional.
- Cabe en GPU de consumo con cuantizaciones Q4 o inferiores si el cargador admite tensor paralelo y offload parcial; no está confirmado por el autor.
- Despliegue: QVAC Fabric (ramificación de llama.cpp, commit `6b83d2277393ac288dedeaabbef0d143a05cffbf`) con `llama-server --lora`; el adaptador es GGUF, por lo que llama.cpp y derivados compatibles con LoRA GGUF son las vías directas.
- Latencia y rendimiento medidos: 5,60 tok/s (base) y 5,59 tok/s (Hydro) en el VPS de prueba con 2 vCPUs; respuesta extremo a extremo de 956,64 s para 12 prompts con Hydro.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Akalira-0.1-Hydro (adaptador) | ~35B totales / ~3B activos en base; LoRA de 1,72M | 4.096 evaluados; 400.128 asignados con YaRN | 6/12 en rúbrica interna, 18/18 tests Python | Apache-2.0 | HF, GGUF LoRA |
| Qwen3.5-35B-A3B (base) | ~35B totales / ~3B activos | no disponible en la ficha | 6/12 en rúbrica interna, 18/18 tests Python | Apache-2.0 | HF |
| Qwen_Qwen3.5-35B-A3B-GGUF (bartowski) | ~35B base, Q4_K_M | no disponible en la ficha | Mismo modelo base, sin adaptador | Apache-2.0 | HF |

No se dispone en la información proporcionada de otros adaptadores LoRA comparables ni de modelos alternativos de la misma categoría para comparar rendimiento estandarizado.

## Limitaciones y advertencias

- El autor indica explícitamente que el adaptador no demuestra mejoras de calidad ni de velocidad de decodificación sobre el modelo base; la evaluación es de 12 prompts internos y no un benchmark público.
- Conjunto de entrenamiento muy pequeño (51 conversaciones sintéticas, 3 reservadas) y 48 posiciones de datos, lo que limita la generalización; la responsabilidad de la calidad recae casi por completo en Qwen3.5-35B-A3B.
- Calidad insuficiente señalada por el propio autor en idempotencia de bases de datos, diagnóstico seguro de autenticación, arquitectura segura y seguridad informática; no usar para decisiones de alto impacto ni ejecutar código generado sin revisión.
- La ventana extendida de 400.128 tokens es solo una asignación de memoria, no una capacidad de contexto largo validada; el YaRN estático puede reducir la calidad en contexto corto y con dos vCPUs las peticiones largas pueden tardar horas.
- Distribución limitada a dos idiomas (indonesio e inglés); no se documentan otros.
- El repositorio no incluye los pesos base ni el código del runtime; hay que descargar Qwen3.5-35B-A3B y Q4_K_M de bartowski y compilar QVAC Fabric.
- Licencia Apache-2.0 en el adaptador y en el modelo base, según el autor; conservar los avisos de licencia de los repositorios originales.
- Riesgo de alucinación inherente a un modelo de 3B parámetros activos y a la falta de entrenamiento con RLHF/DPO documentado.
- Advertencia de la ficha de HF: el recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos.
- Ejemplo de despliegue enlazado solo a `127.0.0.1`; el autor recomienda autenticación y TLS para cualquier API expuesta a red.
- Los scripts de entrenamiento están pensados para un VPS de laboratorio Ubuntu y usan rutas fijas (`/opt/akalira-hydro`) e instalan dependencias de compilación; revisarlos antes de ejecutarlos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/akalira/akalira-0.1-hydro
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Cuantización GGUF de referencia: https://huggingface.co/bartowski/Qwen_Qwen3.5-35B-A3B-GGUF
- Runtime QVAC Fabric: https://github.com/tetherto/qvac-fabric
- Proyecto Akalira: https://akalira.com
- Paper, blog o demo adicionales: no disponible
