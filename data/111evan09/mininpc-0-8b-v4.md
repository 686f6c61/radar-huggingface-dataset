# 111evan09/MiniNPC-0.8B-v4

## Resumen

MiniNPC-0.8B-v4 es un modelo de lenguaje de 752 millones de parámetros, derivado de Qwen/Qwen3.5-0.8B mediante ajuste fino, diseñado específicamente para la gestión autónoma de NPC (personajes no jugadores) en videojuegos. Lo desarrolla el autor 111evan09 y se distribuye bajo licencia Apache 2.0. Su objetivo es proporcional comportamiento inteligente a NPC en juegos de móvil, un jugador o independientes, ejecutándose localmente en el dispositivo sin depender de API en la nube.

El modelo resuelve tres problemas concretos: la planificación diaria autónoma de acciones, el ajuste reactivo de estrategia ante eventos imprevistos y la conversación natural con negociación social. Para ello impone un protocolo de salida de cuatro etiquetas (razonamiento, acción, estado y diálogo) y obliga a emitir los valores de afinidad en niveles discretos, de modo que los cálculos numéricos quedan exclusivamente en manos del motor del juego.

Su relevancia radica en el despliegue en el borde: mediante poda de vocabulario sin pérdida (de 248.320 a 46.976 tokens) y cuantización con `imatrix` sobre un conjunto de calibración de 512 casos, el modelo pasa de 1.500 MB en BF16 a 256,2 MB en GGUF IQ3_M, con una velocidad declarada de hasta 2.029 tok/s en 8 conexiones concurrentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (base Qwen/Qwen3.5-0.8B, familia `qwen3_5_text`); detalles internos de capas y cabezas no disponibles |
| Parametros totales | 752.393.024 (versión completa); 546,2 M tras poda de vocabulario |
| Parametros activos | No aplica (no es Mixture of Experts) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF IQ3_M, IQ4_XS, IQ4_XS-q4emb, Q4_K_M, Q8_0; pesos completos en BF16 |
| Idiomas soportados | Chino (zh) e ingles (en); el entrenamiento y el corpus de dominio son principalmente en chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 completo y versión podada de 546 M), GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de texto de 752,4 millones de parámetros, y se especializa mediante un proceso de cuatro etapas documentado por el autor. La primera es un ajuste intermedio (mid-training) por enfriamiento de dominio con 40.000 casos de corpus RPG/NPC en chino, en secuencias empaquetadas. La segunda es un ajuste supervisado con 47.600 muestras unificadas y ponderación por segmento (1,8x para la etiqueta de acción, 1,3x para razonamiento y 1,3x para diálogo), con máscara estricta de prompt para evitar que el modelo aprenda errores tipográficos introducidos. La tercera combina dos ramas de ajuste fino de alta densidad (38.200 muestras) y una fusión en el espacio de pesos (0,55 de la rama A y 0,45 de la rama B, técnica de model soup). No se documentan fases de RLHF ni DPO.

La innovación técnica más destacable es la cuarta etapa: una poda de vocabulario BPE sin reentrenamiento que reduce el vocabulario de 248.320 a 46.976 tokens, lo que baja el modelo de 752,4 M a 546,2 M de parámetros manteniendo una tokenización equivalente al 100 % según el autor. Sobre esa versión podada se aplica cuantización GGUF con `imatrix` calibrada con 512 escenarios NPC, lo que reduce el tamaño final hasta un 83 % respecto al original. El autor publica además un conjunto de datos propio (`111evan09/MiniNPC-v4-Dataset`) y una versión "ultra mini" paralela de 119 M (MiniNPC-119M-v4).

## Capacidades

- Planificación diaria autónoma: genera cadenas de 2 a 6 acciones ejecutables separadas por `;`, combinando hora, energía, hambre, heridas, dinero y objetivos a largo plazo.
- Reajuste de estrategia en tiempo real: interrumpe un plan y lo reordena ante eventos repentinos como un hallazgo valioso, una lesión grave, una ganancia inesperada o una interrupción del jugador.
- Conversación de personaje con memoria rodante multi-turno, negociación de precios regateo, rechazo de peticiones abusivas, evitación de trampas y robustez ante erratas.
- Silencio controlado: en conversación trivial devuelve `<action>无</action>` con cero disparos falsos, según las métricas del autor.
- Monólogo interior automático ante eventos del sistema.
- Protocolo de salida estricto de cuatro etiquetas (`reason`, `action`, `state`, `say`).
- Afinidad en niveles discretos (ninguno, +1, +2, +3, -1, -2, -3) para impedir que el modelo realice aritmética.
- Multilingüe limitado a chino e inglés.
- Compatible con endpoints que exponen la API conversacional estándar (etiqueta `endpoints_compatible`); no se documenta soporte de tool calling nativo ni visión o audio.

## Casos de uso

- Simulación de vida diaria en RPG y juegos de gestión: uso del modelo para que cada NPC elabore su propio horario de acciones al amanecer y lo mantenga hasta la siguiente interrupción; es adecuado porque el protocolo de cuatro etiquetas hace el plan parseable por el motor.
- Reacción ante eventos del motor: cuando el motor inyecta un evento (lesión, robo, hallazgo), el modelo recalcula el plan y devuelve el nueva secuencia de acciones y el estado emocional, lo que permite narrativa emergente sin scripting.
- Diálogo con comercio y regateo: integrado en el sistema de tienda, el modelo conoce el precio y los recursos del NPC y devuelve la afinidad como nivel discreto para que el motor aplique la rebaja; evita que el LLM haga aritmética.
- Acompañante conversacional en juegos independientes: uso en un juego de móvil con presupuesto de memoria estricto (256,2 MB en IQ3_M), donde el modelo se ejecuta con llama.cpp u Ollama sin conexión.
- Poblado de aldeas y ciudades en mundos abiertos: instancia múltiple con 8 conexiones concurrentes (hasta 2.029 tok/s según el autor) para ejecutar decenas de NPC de fondo con comportamiento coherente.
- Generación de guiones de diálogo y revisión previa: usar el modelo como borrador de conversaciones de personaje antes de pasar por un guionista humano, apoyándose en su robustez a erratas y a memoria rodante.
- Sistemas de IA para prototipado de videojuegos: al ser derivado de Qwen3.5-0.8B y con licencia Apache 2.0, se puede recomendar para prototipos académicos o comerciales cerrados sin problemas de licencia.

## Benchmarks y rendimiento

El autor no publica resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros). En su lugar presenta una evaluación propia sobre `v41_eval_300` más cinco pruebas "Live Probe" para medir obediencia del protocolo, no capacidad general:

| Configuracion | Vocab / parametros | Tamano | Velocidad 1 flujo | 8 concurrentes | Formato | Fidelidad de menu | Afinidad discreta | Prohibicion de aritmetica | Monologo interior | Planificacion multipaso | Probes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| BF16 original | 248K / 752M | 1.500 MB | ~65 tok/s | no disponible | 99,7 % | 100,0 % | 100 % | 100 % | 100 % | 100 % | 5/5 |
| Poda Q4_K_M | 47K / 546M | 340,2 MB | 774,1 tok/s | 1.957 tok/s | 94,33 % | 99,33 % | 100 % | 100 % | 99,67 % | 100 % | 5/5 |
| Poda IQ4_XS | 47K / 546M | 316,6 MB | 711,2 tok/s | 1.971 tok/s | 93,67 % | 100,0 % | 100 % | 100 % | 100,0 % | 100 % | 5/5 |
| Poda IQ4_XS-q4emb | 47K / 546M | 304,8 MB | 725,1 tok/s | 2.029 tok/s | 93,33 % | 100,0 % | 100 % | 100 % | 100,0 % | 100 % | 5/5 |
| Poda IQ3_M | 47K / 546M | 256,2 MB | 663,1 tok/s | 1.874 tok/s | 97,67 % | 99,0 % | 100 % | 100 % | 99,67 % | 100 % | 5/5 |

No se han publicado resultados de benchmarks en la informacion disponible más allá de estos datos de evaluación propia. No se ofrecen comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,3 GB y 0,8 GB según la cuantización GGUF (256,2 MB en IQ3_M, 304,8 MB en IQ4_XS-q4emb, 340,2 MB en Q4_K_M, 774,2 MB en Q8_0); 1,5 GB en BF16.
- GPU recomendadas: no se especifican por modelo; por tamaño y los datos de velocidad del autor, cualquier GPU consumer moderna es sobrada, y la ejecución principal está orientada a CPU/móvil.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 1 GB de memoria libre (GTX 1050, RTX 2050, integradas con más de 1 GB de memoria compartida). También cabe en microcontroladores y SoC móviles con 1-2 GB de RAM.
- Opciones de despliegue: llama.cpp y su ecosistema (llama-server), Ollama, y front-ends compatibles con GGUF; el repo publica un banco de pruebas web interactivo con múltiples modelos.
- Latencia y throughput: 65 tok/s aproximadamente en BF16 (un flujo), 663-774 tok/s en cuantizaciones de 4 bits con un flujo y entre 1.874 y 2.029 tok/s con 8 conexiones concurrentes, según los datos del autor. La latencia por petición no se desglosa.

## Comparativa con modelos similares

No se dispone de datos de modelos de la misma categoría (NPC de diálogo y protocolo controlado) en la información proporcionada. La única referencia comparable disponible es la variante MiniNPC-119M-v4 del mismo autor, para la que no hay especificaciones detalladas en esta búsqueda.

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniNPC-0.8B-v4 | 752,4 M (546,2 M tras poda) | no disponible | 100 % fidelidad de menú, 5/5 probes en IQ4_XS | Apache 2.0 | Hugging Face y GitHub |
| MiniNPC-119M-v4 | 119 M (según el nombre) | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3.5-0.8B | 752,4 M | no disponible | no aplica a tareas NPC | no disponible en la información proporcionada | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está entrenado principalmente en chino; su calidad en castellano u otros idiomas distintos de chino e inglés no está validada en la información disponible.
- La longitud de contexto no está documentada, aunque se menciona "memoria rodante" de varios turnos. No se puede garantizar el comportamiento con contexto muy largo.
- La evaluación publicada es toda de conformidad con el prompt interno y no incluye benchmarks generales de razonamiento, código o matemáticas; no es un modelo generalista.
- El protocolo de cuatro etiquetas es obligatorio y frágil fuera de su formato: los prompts de usuario, guiones o sistemas de entrada que no coincidan con el formato esperado reducen la calidad de salida (el formato autodeclarado baja al 93,33 % en IQ4_XS-q4emb).
- La cuantización IQ3_M pierde un 1 % de fidelidad de menú frente a IQ4_XS; el propio autor recomienda IQ4_XS-q4emb como "recomendado sin pérdida".
- La poda de vocabulario reduce el dominio lingüístico: tokens ausentes en el vocabulario de 46.976 no pueden representarse, por lo que el modelo es especialmente sensible a texto fuera del dominio chino/inglés y a nombres propios inusuales.
- El modelo puede alucinar contenido narrativo y de roles; en producción conviene validar las acciones contra un conjunto cerrado de comandos del motor.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B puede tener condiciones adicionales que este ficha no cubre; conviene revisar la licencia del modelo base antes de distribuirlo.
- Cero descargas y cero "likes" en el Hub en la fecha de creación (29 de diciembre de 2026): el modelo es muy reciente y carece de validación externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/111evan09/MiniNPC-0.8B-v4
- Repositorio GitHub (código, datos, poda, cuantización, evaluación y banco de pruebas web): https://github.com/evanchen2695/MiniNPC
- Dataset de entrenamiento: https://huggingface.co/datasets/111evan09/MiniNPC-v4-Dataset
- Variante 119M del mismo autor: https://huggingface.co/111evan09/MiniNPC-119M-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
