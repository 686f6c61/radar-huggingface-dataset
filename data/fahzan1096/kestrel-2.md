# Fahzan1096/kestrel-2

## Resumen
Kestrel 2 es el peso principal de una red neuronal de evaluación (value network) para el motor de ajedrez Kestrel, desarrollado por Fahzan1096. No es un modelo de lenguaje generativo, sino una red de valor específica del dominio del ajedrez que el motor Rust consulta durante su búsqueda para puntuar posiciones. La arquitectura se denomina K3SG v2 (TSG-SGM, Tri-Stream Cross-Gated) y combina dos flujos de características de entrada (uno relativo al rey y otro global) con una puerta condicionada por la fase de la partida antes de una cabeza MLP.

El peso ocupa aproximadamente 13,7 MB (13.656.440 bytes) y viene en un formato binario propio, K3SG, pensado para integrarse en un núcleo de motor `no_std` sin asignaciones en el heap en la ruta de ajedrez y con interfaz UCI. Su relevancia práctica es limitada fuera del proyecto: es un artefacto de investigación y motor, con licencia CC BY 4.0 para los pesos y Apache-2.0 para el código fuente, sin resultados de fuerza (Elo, Elo de motor, SPRT) publicados en la ficha.

La ficha refleja la información disponible en Hugging Face y la documentación del repositorio; la evaluación de fuerza o benchmarks no está publicada en la tarjeta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de valor específica de ajedrez K3SG v2 (TSG-SGM, Tri-Stream Cross-Gated). Stream A: características de piezas relativas al rey (KB=32, H_K=512); Stream B: características globales de pieza-casilla (FB=768, H_G=512); Stream C: puerta condicionada por fase (PHASES=8); cabeza MLP 1024 -> 32 -> 32 -> 1 con atajo directo y ruta king-PSQT; buckets de material MB=8 |
| Parametros totales | No disponible explícitamente; tamaño del fichero de pesos 13.656.440 bytes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo secuencial; opera sobre posiciones FEN) |
| Tipos de cuantizacion | No disponible (formato propietario K3SG v2; no se mencionan variantes cuantizadas) |
| Idiomas soportados | No aplica; etiqueta de idioma "en" en la ficha |
| Licencia | CC BY 4.0 para los pesos; Apache-2.0 para el código fuente |
| Formato de pesos | K3SG v2 (fichero `kestrel-2-tsg-sgm.k3sg`); binarios de motor para linux-x86_64 y linux-aarch64 |

## Arquitectura y entrenamiento
K3SG v2 es una red de valor de tres flujos de entrada con compuerta cruzada: un flujo relativo al rey en 32 buckets por rey (KB=32, proyección H_K=512), un flujo global de pieza-casilla (FB=768, H_G=512) y un flujo de compuerta condicionada por la fase de la partida (8 fases). La fusión de los tres flujos alimenta una cabeza MLP de 1024 a 32, 32 y 1 salida, con un atajo directo y una ruta king-PSQT, y se usan 8 buckets de material (MB=8). La implementación reside en `src/core/model/k3sg.rs` y `src/core/model/k3sg_eval.rs` del repositorio.

Sobre el entrenamiento no hay detalle en la tarjeta: no se especifican número de posiciones, composición del dataset, algoritmo de optimización ni si se usa destilación o entrenamiento retrospectivo. Se indica que los datasets de posiciones de auto-juego y cosechadas se publican en Hugging Face (`Fahzan1096/kestrel-positions-selfplay`) y que el pipeline del bot de Lichess puede cosechar posiciones FEN tranquilas y subir shards compactos al repositorio de datasets. No se mencionan RLHF/DPO (no aplica a este dominio).

## Capacidades
- Evaluación de posiciones de ajedrez: devuelve un valor escalar que el motor usa en la búsqueda.
- Características específicas de ajedrez: bucketing por rey, pieza-casilla global, fase y material.
- Integración como motor UCI mediante un host en Rust 2024 (`no_std` en el núcleo del ajedrez, sin heap en la ruta de ajedrez).
- Binarios precompilados para Linux x86_64 y aarch64.
- Verificación de integridad mediante SHA-256.
- No es un LLM: no genera texto, no tiene tool calling, ni capacidades multimodales, ni modo de razonamiento explícito.

## Casos de uso
- Motor de ajedrez personalizado en local: ejecutar el binario UCI de Kestrel 2 con el peso `kestrel-2-tsg-sgm.k3sg` para análisis y juego sobre tableros UCI (Arena, CuteChess, navegadores de ajedrez), con la ventaja de ser un stack pequeño y portable.
- Integración en pipelines de análisis por lotes: cargar posiciones FEN y evaluar valor con la red K3SG dentro del motor para clasificar posiciones o filtrar datasets.
- Investigación sobre redes de valor compactas: usar la arquitectura de tres flujos (rey, global, fase) y los buckets de material como base para experimentos de ablación en evaluación de ajedrez.
- Bot de ajedrez en Lichess: el repositorio incluye un pipeline de bot que cosecha posiciones FEN y las sube al dataset de Hugging Face, por lo que Kestrel 2 puede ser el evaluador de un bot de bajo consumo de recursos.
- Despliegue embebido o sistemas sin asignación dinámica: el núcleo `no_std` sin heap en la ruta de ajedrez resulta adecuado para entornos con restricciones de memoria y de runtime.
- Generación y curación de datasets de auto-juego: impulsar partidas entre motores o auto-juego y exportar posiciones a `Fahzan1096/kestrel-positions-selfplay` para entrenamiento posterior.
- Comparación de generaciones Kestrel 1 frente a Kestrel 2: el host resuelve primero `KESTREL_MODEL`, luego `models/kestrel-2-tsg-sgm.k3sg` y por último el legado `models/kestrel-1.knn`, lo que permite pruebas A/B de evaluación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

La tarjeta indica explícitamente que Kestrel 2 es una generación de motor+modelo y no una afirmación de benchmark; el comportamiento de búsqueda y evaluación está en el repositorio, y la fuerza depende del stack completo del motor (búsqueda, tabla de transposición, control de tiempo, integración de la evaluación), no solo del fichero de pesos.

## Requisitos de hardware
- VRAM estimada: no disponible; el fichero de pesos es de 13,6 MB, por lo que cabe holgadamente en cualquier GPU consumer, CPU o incluso microcontrolador.
- GPU recomendadas: no se requiere GPU; el motor es un binario UCI en Rust que corre en CPU.
- Cabe en GPU consumer: sí, sin restricciones; cualquier sistema con unos pocos MB de memoria libre.
- Opciones de despliegue: binario UCI de Kestrel (`kestrel-2-linux-x86_64` o `kestrel-2-linux-aarch64`), compilación desde fuente con `make engine`; no se documenta vLLM, llama.cpp, Ollama ni TGI (no son aplicables).
- Latencia y throughput: no disponibles; no se publican mediciones de nodos por segundo ni tiempos por posición.
- Verificación: `sha256sum` debe coincidir con `4b4eb5e0144b719a20fe94307adc64be8ff3716a85b12599d683ade8611c9b38`.

## Comparativa con modelos similares
No se han proporcionado datos comparativos en la información disponible. No se documentan resultados de fuerza (Elo, SPRT) de Kestrel 2 ni de alternativas como Stockfish NNUE, Leela Chess Zero o Torch/PyTorch-chess, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Tipo | Tamaño de pesos | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kestrel 2 (K3SG v2) | Value network de ajedrez | 13.656.440 bytes | K3SG v2 (propietario) | CC BY 4.0 (pesos), Apache-2.0 (código) | Hugging Face + GitHub |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Es una red neuronal de valor del dominio del ajedrez, no un modelo de lenguaje general; no admite prompts de texto ni generación.
- La fuerza de juego real depende del stack completo del motor (búsqueda, TT, gestión de tiempo); el peso por sí solo no garantiza ningún nivel de juego.
- No hay garantía de juego óptimo; son posibles errores tácticos y posicionales.
- No se publican benchmarks ni Elo, por lo que es imposible valorar objetivamente la calidad de la evaluación sin ejecutar el motor uno mismo.
- El formato de pesos es propietario (K3SG v2), lo que limita su uso fuera del motor Kestrel; no hay conversores documentados.
- No se describe el proceso de entrenamiento ni los datos exactos usados; la procedencia se limita a auto-juego y cosecha de FEN por el bot de Lichess.
- La licencia CC BY 4.0 de los pesos exige atribución; el código fuente está bajo Apache-2.0 y debe cumplir sus condiciones de aviso.
- El repositorio de pesos marca 0 descargas y 1 like en el momento de la consulta, lo que indica una adopción prácticamente nula y poca validación externa.
- No está destinado a decisiones críticas ni a usos fuera del análisis de ajedrez.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/Fahzan1096/kestrel-2
- Repositorio de código: https://github.com/fahzan1296/kestrel
- Release Kestrel 2: https://github.com/fahzan1296/kestrel/releases/tag/kestrel-2
- Dataset de posiciones: https://huggingface.co/datasets/Fahzan1096/kestrel-positions-selfplay
- Peso directo: https://huggingface.co/Fahzan1096/kestrel-2/resolve/main/kestrel-2-tsg-sgm.k3sg
