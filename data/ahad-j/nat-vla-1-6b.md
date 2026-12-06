# ahad-j/nat-vla-1.6b

## Resumen

NAT VLA 1.6B es un modelo vision-language-action (VLA) de 1.600 millones de parámetros desarrollado por el autor independiente ahad-j, diseñado para controlar robots escribiendo las acciones como tokens discretos de tipo NAT (Neural Action Tokenizer). Se construye sobre el modelo base LiquidAI/LFM2-VL-1.6B, que combina un codificador visual SigLIP2 con un modelo de lenguaje LFM2, y se preentrena sobre una mezcla multi-robot amplia para después afinarse con LeRobot sobre un robot concreto.

El modelo resuelve el problema de traducir observaciones multimodales (imágenes de cámara, estado del robot e instrucción en lenguaje natural) en secuencias de acciones ejecutables. En lugar de predecir acciones continuas directamente, las tokeniza en un vocabulario discreto de tokens de acción ordenados temporalmente, lo que permite reutilizar la infraestructura de decodificación de un modelo de lenguaje causal.

Es relevante porque forma parte de la colección NAT, que explora la escalabilidad de tokenizadores de acción neuronales causales entre distintas morfologías de robot, y porque ofrece decodificación en streaming y chunking en tiempo real (RTC) que permiten al robot empezar a moverse tras generar solo 4 tokens. La licencia es LFM1.0 (lfm1.0), distinta de las licencias open source habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action sobre LFM2-VL-1.6B (codificador SigLIP2 + LM LFM2) con tokenizador de acción NAT |
| Parametros totales | 1.700.689.564 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia en bfloat16; tokenizador NAT en float32) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El backbone es LFM2-VL-1.6B, que integra un codificador visual SigLIP2 con un modelo de lenguaje LFM2. Sobre él se añade un tokenizador de acción NAT que convierte cada grupo de hasta 7 columnas de acción en 14 tokens, con las acciones normalizadas a [-1, 1] por el mínimo y máximo de cada columna antes de tokenizar. La salida es un chunk de 32 pasos de acción. Los tokens están ordenados temporalmente, de modo que para hasta 7 columnas los primeros 4, 7 u 11 tokens ya decodifican los primeros 8, 16 o 24 pasos.

El entrenamiento usa entropía cruzada sobre los tokens de acción con un z-loss de 1e-4. Se entrenan el modelo de lenguaje, el codificador visual, el proyector y las filas de tokens añadidas, mientras que los embeddings de tokens originales de LFM2-VL permanecen congelados. El preentrenamiento se realizó sobre una mezcla multi-robot que incluye configuraciones como brazo franka en droid, so100/so101 en molmoact2, brazos bimanuales yam en molmoact2, widowx en bridge y google robot en rt_1, con modos de control de pose articular absoluta y de efector final delta.

En inferencia se usa decodificación greedy restringida a los tokens de acción con caché KV. La función `select_action` hace streaming de cada chunk: los tokens se generan en un hilo en segundo plano y cada grupo de 8 acciones se devuelve en cuanto sus tokens están listos, de modo que el robot empieza a moverse tras 4 tokens. El chunking en tiempo real (`rtc_steps=8`) genera el siguiente chunk mientras se ejecutan las últimas 8 acciones del actual, comenzando con sus tokens para evitar saltos entre chunks.

## Capacidades

- Control de robots mediante vision-language-action: genera chunks de 32 pasos de acción a partir de imágenes de cámara, estado del robot e instrucción en lenguaje natural.
- Tokenización de acción discreta NAT con hasta 7 columnas de acción por grupo y 14 tokens por grupo.
- Decodificación en streaming: devuelve grupos de 8 acciones a medida que se generan los tokens.
- Chunking en tiempo real (RTC) para encadenar chunks sin pausas ni saltos.
- Soporte de múltiples morfologías y modos de control (pose articular absoluta, efector final delta, brazos simples y bimanuales).
- Afinamiento con LeRobot sobre datasets propios mediante la política `nat_vla`.
- No se documentan capacidades de tool calling, agentes o multilingüismo en la información disponible.

## Casos de uso

- Afinamiento sobre un brazo so100/so101: el modelo se usa como punto de partida con `--policy.vlm=ahad-j/nat-vla-1.6b` y `--policy.setup="single so100 robotic arm"` para adaptar el control a un robot concreto con un dataset propio de LeRobot.
- Manipulación con brazo franka en droid: al haber visto configuraciones franka en preentrenamiento, sirve como base para tareas de manipulación con pose articular absoluta.
- Control bimanual con brazos yam: el modelo soporta setups bimanuales en molmoact2 con pose articular absoluta, útil para tareas que requieren dos brazos coordinados.
- Robots con control de efector final delta: configuraciones como widowx en bridge o google robot en rt_1 usan delta end-effector pose, por lo que el modelo puede adaptarse a robots que controlan la posición del efector en lugar de las articulaciones.
- Despliegue en tiempo real con RTC: con `--policy.rtc_steps=8` o `lerobot-rollout --inference.type=rtc`, el robot no espera a que se genere un chunk nuevo, adecuado para tareas continuas donde la latencia importa.
- Servido mediante policy server: la política puede servirse con `rtc_guided` para que el chunk empiece con los tokens de las acciones que se ejecutan durante la inferencia, redondeado a latentes de 8 pasos.
- Investigación en tokenizadores de acción: el modelo forma parte de la colección NAT y permite reproducir y extender los experimentos del paper sobre escalado de tokenizadores causales entre morfologías.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial; con 1.700 millones de parámetros en bfloat16 los pesos ocupan aproximadamente 3,4 GB, más el codificador visual y las cachés KV.
- El repo pesa 6,8 GB, lo que incluye pesos y artefactos adicionales.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño de parámetros podría caber en GPUs de consumo con suficiente VRAM en bfloat16, pero no se documenta.
- Opciones de despliegue: LeRobot con la política `nat_vla` (instalación vía `lerobot[nat_vla,training]` desde el fork `ahadjawaid/lerobot-1` en la rama `nat-vla`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles como cifras; el modelo documenta que el robot empieza a moverse tras generar 4 tokens gracias al streaming.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Base | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NAT VLA 1.6B | 1.700.689.564 | no disponible | LFM2-VL-1.6B | lfm1.0 | Hugging Face, librería lerobot |
| NAT VLA 450M | no disponible | no disponible | no disponible | no disponible | Referenciado como `ahad-j/nat-vla-450m` en la model card |
| LFM2-VL-1.6B | no disponible | no disponible | no disponible | no disponible | Hugging Face (LiquidAI) |

No se dispone de datos de rendimiento comparado entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia LFM1.0 (license: other), no una licencia open source estándar; es necesario revisar el archivo LICENSE para conocer las restricciones de uso comercial.
- El modelo está pensado para afinarse sobre un robot concreto con LeRobot; su uso directo sin afinamiento no está documentado.
- El dataset de afinamiento debe incluir en `meta/stats.json` los campos `q01` y `q99` para `observation.state` y `min` y `max` para `action`.
- El streaming de acciones solo aplica a acciones de hasta 7 columnas; con más columnas el chunk llega completo.
- No se documentan idiomas soportados ni sesgos conocidos.
- No se documentan riesgos de alucinación específicos para el dominio robótico en la información disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada.
- Depende de un fork específico de LeRobot (`ahadjawaid/lerobot-1`, rama `nat-vla`), lo que puede afectar a la reproducibilidad y al mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahad-j/nat-vla-1.6b
- Modelo base: https://huggingface.co/LiquidAI/LFM2-VL-1.6B
- Paper: https://arxiv.org/abs/2611.28873
- Colección NAT: https://huggingface.co/collections/ahad-j/nat-6afb97cbe6ada5d298c2c148
- Tokenizador NAT: https://huggingface.co/ahad-j/nat-tokenizer-h32-l4-c6400
- Fork de LeRobot: https://github.com/ahadjawaid/lerobot-1/tree/nat-vla
