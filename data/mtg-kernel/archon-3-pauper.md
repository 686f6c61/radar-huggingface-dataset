# mtg-kernel/archon-3-pauper

## Resumen

Archon 3 (identificador interno `g115`) es una red de política y valor para jugar a Magic: The Gathering en el formato Pauper, desarrollada por el usuario mtg-kernel. Se trata de un modelo de aprendizaje por refuerzo de aproximadamente 1,23 millones de parámetros que opera sobre el motor de reglas open source mtg-kernel. No es un modelo de lenguaje: es una política de decisión entrenada exclusivamente mediante RL desde inicialización aleatoria, usando como única señal de recompensa el resultado terminal de la partida (victoria o derrota), sin datos de partidas humanas ni imitación de bots heurísticos.

El modelo pertenece a la primera generación de redes de la familia Archon, concretamente al linaje g, bloque 115, derivado de la inicialización sembrada `engineering-fresh-initialization-002-b` tras 32.400 pasos de optimización. Sus sucesores, Basilisk 1 y Basilisk 2, ya son públicos, y el modelo superior actual (Basilisk 3) no se ha publicado.

Su relevancia radica en que demuestra que el RL puro desde cero puede superar a bots no aprendices en un dominio de reglas complejas como Pauper, y en que publica el checkpoint completo de entrenamiento (pesos más estado de Adam), permitiendo reproducir exactamente la entrada evaluada en el benchmark Spellbench. La licencia MIT facilita su reutilización, aunque el contenido es fan no oficial y no está afiliado a Wizards of the Coast.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de política y valor `kernel-policy-value-net-8` (hidden size 64, embeddings de carta de 16 dimensiones) |
| Parametros totales | ~1,23 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual; opera sobre estados del motor de reglas) |
| Tipos de cuantizacion | No disponible (pesos en formato de checkpoint propio, `f32le` para parámetros) |
| Idiomas soportados | No disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | Checkpoint de entrenamiento propio (JSON de estado + `parameters.f32le`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

La red es una política-valor de tamaño reducido (hidden size 64) que consume representaciones del estado del juego proporcionadas por el motor mtg-kernel y emite una distribución softmax sobre acciones. Los embeddings de carta son de 16 dimensiones. El entrenamiento se realizó mediante aprendizaje por refuerzo desde inicialización aleatoria, con la victoria o derrota terminal como única recompensa, a lo largo de 32.400 pasos de optimización. No se emplearon datos de partidas humanas ni imitación de bots heurísticos.

El modelo se entrenó con seis de los ocho mazos del tablero más el mazo Terror, y nunca vio los mazos Spy ni CawGates, lo que constituye una limitación de generalización relevante. La entrada calificada en el benchmark es únicamente de política: muestrea de la softmax de la red (`sampled-wide-v1`) sin búsqueda. El paquete incluye el checkpoint completo con estado de Adam, y la verificación de carga se realiza comprobando un hash de estado del modelo (`8139016ca561961714f25e22a9d6f7fc888548fc332e45b6bce402dfc43159f2`).

## Capacidades

- Juego de Pauper sobre el motor mtg-kernel: selección de acciones mediante muestreo de la softmax de la política.
- Estimación de valor de estado (red de valor) además de la política.
- Toma de decisiones sin búsqueda (política pura), lo que reduce el coste computacional por jugada.
- Ejecución determinista respecto al checkpoint verificado por hash de estado.
- Integración con el bot `kernel_flat_bot.py` de Spellbench y con el binario `spellbench_scorer_v1`.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Evaluación de agentes de RL en dominios de reglas complejas: sirve como referencia de línea base para comparar nuevas políticas en el tablero `pauper-kernel-v2` de Spellbench, dado que su Elo está publicado con intervalo de confianza.
- Reproducción de resultados de investigación: al incluir el checkpoint completo y el hash de estado, permite replicar exactamente la entrada calificada en una máquina con el mismo motor y commit (`92ec2393db34bea805a85991163458b9ff890f57`).
- Desarrollo y depuración del motor mtg-kernel: un oponente entrenado permite probar la correctitud de reglas y la estabilidad del motor frente a políticas no triviales.
- Estudio de aprendizaje desde cero: el linaje Archon (a48, c12, g115) permite analizar la progresión de Elo a lo largo de generaciones y bloques de entrenamiento.
- Benchmarking de bots no aprendices: comparar bots heurísticos como gorge-ar8 contra una política RL calificada ofrece una referencia objetiva de dificultad.
- Docencia en RL: el tamaño reducido (1,23 M de parámetros) y la simplicidad del pipeline (solo biblioteca estándar de Python y Rust) lo hacen adecuado para prácticas de entrenamiento e inferencia.
- Investigación sobre generalización de mazos: al no haber visto Spy ni CawGates, permite estudiar el comportamiento fuera de distribución frente a mazos no vistos.

## Benchmarks y rendimiento

Spellbench `pauper-kernel-v2`, snapshot 2026-10-28, anclado con el bot aleatorio uniforme en 1000 Elo. Archon 3 jugó 896 partidas calificadas.

| Entrante | Elo (IC 95%) |
|---|---|
| Basilisk 1 (red posterior de mtg-kernel) | 1431,0 (1350,1 a 1521,2) |
| Archon 3 (g115) | 1381,1 (1315,4 a 1462,7) |
| gorge-ar8 (bot no aprendiz) | 1259,6 (1181,2 a 1348,6) |
| Archon 2 (c12) | 1211,2 (1150,9 a 1287,9) |
| Archon 1 (a48) | 1178,7 (1114,4 a 1254,0) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida, coherente con 1,23 M de parámetros (del orden de megabytes para pesos en `f32le`); no se especifica cifra exacta.
- GPU recomendadas: no se indica ninguna; la inferencia puede ejecutarse en CPU sin problema dado el tamaño del modelo.
- Cabe en cualquier GPU consumer y en CPU; los requisitos reales son de compilación del motor, no de cómputo del modelo.
- Despliegue: binarios Rust `agent_bridge_v1`, `spellbench_scorer_v1` y `spellbench_kernel_catalog`, más el bot Python `kernel_flat_bot.py` de Spellbench. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de entorno verificados: Windows 11 x86_64 (Git Bash), Rust 1.94.1 vía rustup con Build Tools de Visual Studio (workload C++), Python 3.11 o superior, y unos 1 GB de disco. La compilación tardó 8 minutos en 4 núcleos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Elo (pauper-kernel-v2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Archon 3 (g115) | ~1,23 M | No aplica | 1381,1 | MIT | Público en Hugging Face |
| Basilisk 1 | No disponible | No aplica | 1431,0 | No disponible | Público en Hugging Face |
| Basilisk 2 | No disponible | No aplica | No disponible | No disponible | Público en Hugging Face |
| Basilisk 3 | No disponible | No aplica | No disponible | No disponible | No publicado |
| gorge-ar8 (bot no aprendiz) | No aplica | No aplica | 1259,6 | No disponible | No disponible |

Basilisk 1 y Basilisk 2 son los sucesores directos de la familia Archon; Basilisk 3 es el modelo superior actual y no se libera. No se dispone de datos de parámetros ni licencia de los modelos Basilisk en la información proporcionada.

## Limitaciones y advertencias

- Entrenado solo con seis de los ocho mazos del tablero más Terror; nunca vio Spy ni CawGates, por lo que su rendimiento fuera de distribución en esos mazos es incierto.
- La entrada calificada es política pura sin búsqueda; añadir búsqueda cambiaría el comportamiento y no está validado en el benchmark.
- Requiere el motor y commit exactos (`92ec2393db34bea805a85991163458b9ff890f57`) y la verificación de hash de estado para garantizar equivalencia con la entrada calificada.
- Los binarios compilados localmente no serán idénticos byte a byte a los calificados; la reproducibilidad depende del chequeo de estado del modelo.
- Solo se ha verificado en Windows 11 x86_64 con Git Bash; otras plataformas no están probadas.
- Es contenido fan no oficial y no está afiliado, respaldado ni patrocinado por Wizards of the Coast; Magic: The Gathering y los nombres de cartas son marcas de Wizards of the Coast.
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no soporta tool calling ni agentes conversacionales.
- Riesgo de alucinación: no aplica en el sentido habitual, pero la política puede tomar acciones subóptimas o no válidas si el estado del motor difiere del esperado.
- Licencia MIT: permite uso comercial del software, pero el uso de marcas y contenido de Magic: The Gathering queda sujeto a las políticas de Wizards of the Coast.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mtg-kernel/archon-3-pauper
- Repositorio del motor mtg-kernel: https://github.com/jackmaiorino/mtg-kernel
- Repositorio de Spellbench: https://github.com/jackmaiorino/spellbench
- Datos del tablero pauper-kernel-v2: https://github.com/jackmaiorino/spellbench/tree/main/benchmarks/pauper-kernel-v2
- Basilisk 1: https://huggingface.co/mtg-kernel/basilisk-1-pauper
- Basilisk 2: https://huggingface.co/mtg-kernel/basilisk-2-pauper
- Git for Windows: https://git-scm.com/download/win
- rustup: https://rustup.rs
