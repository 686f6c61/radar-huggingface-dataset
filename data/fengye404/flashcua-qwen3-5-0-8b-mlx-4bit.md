# fengye404/FlashCUA-Qwen3.5-0.8B-MLX-4bit

## Resumen

FlashCUA-Qwen3.5-0.8B-MLX-4bit es un modelo de visión-lenguaje compacto especializado en operación de interfaces gráficas (GUI agents) mediante visión pura. Lo desarrolla el usuario fengye404 y se obtiene por post-entrenamiento del modelo base Qwen/Qwen3.5-0.8B sobre el dataset fengye404/FlashCUA-GUI-RIL-Dataset. El modelo emite comandos atómicos en un lenguaje reducido denominado FlashCUA RIL (por ejemplo «click!X,Y», «type!"..."», «noop!» y «done!"..."») con coordenadas normalizadas en el rango 0..999, lo que permite ejecutar acciones sobre pantalla a nivel de milisegundos en macOS, Windows y Linux.

La relevancia de esta ficha estriba en que demuestra que un modelo por debajo de mil millones de parámetros, cuantizado a 4 bits y ejecutable en Apple Silicon con 0,99 GB de memoria activa, puede alcanzar un 91,7% (22/24) de acierto en localización de botones de interfaz, superando a su propio modelo base Qwen3.5-4B sin post-entrenar (58,3%) y operando con 112 ms por paso. Es un ejemplo claro de especialización agresiva en un dominio concreto (grounding visual para agentes de GUI) frente a un modelo generalista mucho mayor.

La arquitectura subyacente es la de Qwen3.5-0.8B (transformer con torre de visión) más un post-entrenamiento en dos fases: SFT y RL online verificable. La ventana de contexto no se especifica en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con torre de visión (modelo base Qwen3.5-0.8B) |
| Parametros totales | 0.8B (según el identificador del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX selectivo: visión y embeddings en BF16) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer con capacidad de visión, y aplica un post-entrenamiento en dos etapas. La primera es SFT sobre 10.360 transiciones auditadas visualmente a resolución 1280×736. La segunda es un RL online denominado DR-GRPO con 5.160 prompts verificables. El dataset suma 9.479 capturas únicas y unifica el 100% de las coordenadas al rango normalizado 0..999 (X de 0 a 999 de izquierda a derecha, Y de 0 a 999 de arriba a abajo), sin solapamiento léxico ni de maquetación con la web 12306.cn.

La innovación principal es la "unificación de escala de coordenadas": mezclar coordenadas normalizadas 0..999 con píxeles crudos 0..1279×735 en un modelo de 0.8B provoca interferencia de escala entre variantes de prompt, por lo que se estandarizó todo el pipeline. En inferencia, la generación del asistente se prefija de forma forzada con etiquetas think vacías y se detiene al emitir el delimitador « », eliminando el razonamiento en cadena (zero-CoT) para reducir latencia. La cuantización MLX 4-bit es selectiva: la torre de visión y los embeddings se mantienen en BF16.

## Capacidades

- Generación de comandos de acción GUI atómicos en lenguaje FlashCUA RIL: «click!X,Y», «type!"..."», «noop!» y «done!"..."».
- Localización visual de componentes de interfaz (grounding) con precisión subpíxel (error mediano de 2,9 px en la tarea de botones).
- Ejecución cerrada de flujos multi-paso mediante sub-agentes con bucles de comprobación.
- Capacidad de autocorrección visual (observada en la prueba en vivo de 12306.cn).
- Soporte conversacional multi-turno con entrada de imagen y texto (pipeline image-text-to-text).
- Capacidad multilingüe limitada a chino e inglés.
- Modo de razonamiento desactivado de forma forzada (zero-CoT) para priorizar la latencia.

## Casos de uso

- Automatización de escritorio local en macOS con Apple Silicon: el modelo se sirve como demonio en memoria unificada (1-3 GB de RAM) y ejecuta clics y escritura sin arranque en frío por acción, con 112 ms por paso en M5 Max.
- Agentes de GUI para pruebas de regresión: dado que emite acciones atómicas deterministas con temperatura 0.0, se puede integrar en pipelines que reproducen flujos de interfaz y detectan regresiones visuales.
- Asistente de visión para aplicaciones empresariales: identificar y pulsar botones concretos descritos en lenguaje natural (por ejemplo, "el botón verde de exportar en la esquina inferior derecha") en pantallas a 1280×736.
- Reflejo de clics continuados (Aim): el modelo ejecuta secuencias de 10 objetivos en 1,31 s con 10/10 aciertos, adecuado para tareas repetitivas de selección de elementos.
- Automatización de formularios web y reservas: los flujos cerrados de 5-8 pasos permiten rellenar campos y pulsar controles de forma encadenada, aunque la fiabilidad depende del tamaño del modelo (ver limitaciones).
- Subtareas de un agente de código: se distribuye como habilidad (skill) para agentes de programación mediante el comando `flashcua click` o `flashcua run --max-turns`, delega la interacción visual en un proceso local ligero.
- Educación e investigación en agentes multimodales: al ser de 4 bits y abierto (Apache 2.0), sirve como banco de pruebas para métodos de RL verifiable y grounding visual a escala reducida.

## Benchmarks y rendimiento

Datos medidos por el autor a 1280×736 con visión pura, cuantización 4-bit sobre Apple M5 Max:

| Modelo | Memoria activa | Mediana por paso | Grounding UI (24) | Flujos 5-8 pasos (8) | Aim 10 objetivos | 12306.cn en vivo (zero-shot) |
|---|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (sin post-entrenar) | 34.71 GB | 690 ms | — | — | 5.43 s (10/10) | 7/7 (13.0 s) |
| Qwen3.5-4B (sin post-entrenar) | 3.03 GB | 388 ms | 14/24 (58.3%) | 6/8 | 4.17 s (10/10) | 0/7 |
| FlashCUA-0.8B (este modelo) | 0.99 GB | 112 ms | 22/24 (91.7%) | 0/8 | 1.31 s (10/10) | 0/7 |
| FlashCUA-2B | 2.45 GB | 219 ms | 23/24 (95.8%) | 4/8 | 2.31 s (10/10) | 3/7 |
| FlashCUA-4B | 3.03 GB | 319 ms | 24/24 (100%) | 8/8 (100%) | 3.35 s (10/10) | 3/7 (autocorrección visual) |

En la tarea de grounding de botones, el autor reporta un error mediano de 2,9 px para la variante 0.8B y un progreso del 44,4% de hitos en los flujos de 8 episodios. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: 0,99 GB de memoria activa en 4-bit sobre Apple Silicon (el repo ocupa 1,0 GB). El autor indica 1-3 GB de RAM unificada para mantener el demonio caliente.
- GPU recomendadas: Apple M5 Max para las cifras medidas; cualquier Apple Silicon con suficiente memoria unificada debería ejecutarlo por el formato MLX, aunque no se dan cifras para otros chips.
- En GPU de consumidor: no aplica directamente en su formato MLX (Apple Silicon). Existen versiones GGUF (Q4_K_M, Q5_K_M, Q8_0, F16 con mmproj) orientadas a ejecución multiplataforma (llama.cpp/Ollama), aunque no se aportan cifras de VRAM en GPU NVIDIA.
- Opciones de despliegue: MLX mediante `mlx-vlm`, o el demonio `flashcua` (`pip install "flashcua[macos] @ git+https://github.com/fengye404/flashcua-mlx.git"`). Para otras plataformas, usar la variante GGUF.
- Latencia y throughput: 112 ms/paso (mediana) y 1,31 s para 10 objetivos de Aim en M5 Max con el modelo 0.8B. No se ofrecen cifras de throughput en tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Memoria activa | Grounding UI | Licencia |
|---|---|---|---|---|---|
| FlashCUA-Qwen3.5-0.8B-MLX-4bit | 0.8B | MLX 4-bit | 0.99 GB | 22/24 (91.7%) | Apache 2.0 |
| FlashCUA-Qwen3.5-2B-MLX-4bit | ~2B | MLX 4-bit | 2.45 GB | 23/24 (95.8%) | Apache 2.0 |
| FlashCUA-Qwen3.5-4B-MLX-4bit | ~4B | MLX 4-bit | 3.03 GB | 24/24 (100%) | Apache 2.0 |
| Qwen3.5-4B (base, sin post-entrenar) | ~4B | BF16 | 3.03 GB | 14/24 (58.3%) | Apache 2.0 |
| Qwen4-35B-A3B (base) | 35B MoE | BF16 | 34.71 GB | no disponible | no disponible |

La comparativa interna es especialmente elocuente: la variante 0.8B de este modelo supera en grounding (91,7% frente a 58,3%) a un modelo base 4B sin post-entrenar, demostrando que el post-entrenamiento específico pesa más que el número de parámetros en esta tarea. En contrapartida, la 0.8B falla los flujos multi-paso (0/8), mientras la 4B logra el 8/8.

## Limitaciones y advertencias

- La fiabilidad en flujos cerrados de varios pasos es muy baja en la variante 0.8B (0/8 episodios); el modelo es adecuado para acciones individuales, no para agentes autónomos largos.
- Rendimiento nulo en la prueba en vivo de 12306.cn zero-shot (0/7 hitos sin ajuste previo).
- Sesgo de dominio: entrenado exclusivamente en pantallas de 1280×736 con coordenadas normalizadas; otras resoluciones o escalas pueden degradar la precisión.
- Solo admite prompts y respuestas en chino e inglés; no se indica soporte de otros idiomas.
- El formato MLX lo restringe a Apple Silicon; para Linux/Windows/NVIDIA hace falta la variante GGUF del mismo autor.
- Riesgo de alucinación en la localización de elementos si el objetivo descrito no existe en pantalla; el modelo no dispone de razonamiento en cadena para justificar sus decisiones.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-0.8B y el dataset FlashCUA-GUI-RIL-Dataset deberían revisarse en cuanto a sus términos propios antes de usos comerciales.
- Los resultados de benchmarks provienen únicamente del autor y de un número reducido de episodios (24 objetivos, 8 flujos, 10 objetivos de Aim), con una sola máquina (M5 Max); la generalización está sin verificar de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/fengye404/FlashCUA-GUI-RIL-Dataset
- Variante BF16 universal: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B
- Variante GGUF: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B-GGUF
- Variante 2B MLX: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-2B-MLX-4bit
- Variante 4B MLX: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B-MLX-4bit
- Repositorio de código (daemon flashcua): https://github.com/fengye404/flashcua-mlx.git
