# Lanilen/GLM-5.3-Flash-Expert-Predictor

## Resumen

GLM-5.3-Flash-Expert-Predictor es un componente auxiliar, no un modelo de lenguaje, publicado por el usuario Lanilen. Su función es predecir qué expertos de la arquitectura MoE del modelo zai-org/GLM-5.3-Flash se activarán en los próximos tokens, para que un motor de inferencia con caché de expertos en VRAM pueda decidir qué expertos mantener en la GPU y cuáles calcular en CPU. El modelo objetivo tiene 3 capas densas y 42 capas MoE con 288 expertos enrutados y 8 activos por token, y los expertos suponen 128 GiB de los 137 GiB del cuantizado UD-Q3_K_XL.

El predictor se ejecuta cada 16 tokens generados y al inicio de cada respuesta, y produce para cada capa MoE una estimación de frecuencia de selección de cada experto en horizontes de 128 y 512 tokens. Sin él, la caché solo puede ordenar expertos por frecuencia de selección reciente. Es relevante porque permite reducir los fallos de caché (y por tanto el coste en CPU) en despliegues de GLM-5.3-Flash sobre GPUs que no pueden alojar todos los expertos.

El archivo principal ocupa 41,1 MiB en float32 y el predictor de inicio opcional 24,0 MiB. Solo funciona con el fork Polaris de llama.cpp (rama `polaris`, builds del 2026-12-03 o posteriores). No genera texto ni puede ejecutarse, fusionarse o ajustarse de forma autónoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de 2 capas (768 → 128, GELU) con cabezas por horizonte y proyecciones dinámicas sobre mapas de conteo; contenedor GGUF con arquitectura `moe-predictor` versión 2 |
| Parametros totales | no disponible (tamaño del archivo: 41,1 MiB principal, 24,0 MiB predictor de inicio) |
| Parametros activos | no aplica (no es un modelo MoE; predice el enrutamiento de un MoE) |
| Longitud de contexto | no aplica (predice horizontes de 128 y 512 tokens) |
| Tipos de cuantizacion | float32 (único formato publicado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF con extensión `.moepred` (`general.architecture` = `moe-predictor`, versión 2) |

## Arquitectura y entrenamiento

El predictor versión 2 procesa `[LayerNorm(hidden), onehot(bucket), map_stats, route_emb]` a través de un MLP de 2 capas (768 → 128, GELU) y una cabeza por horizonte temporal. Cada cabeza calcula los logits para la capa *l* y el experto *e* como un sesgo, más pesos dinámicos condicionados por la entrada `(w[b] + dw(z))` sobre los 18 canales de conteo en base dual, más una proyección de rango 128 de la salida del MLP; un softmax sobre los 288 expertos de cada capa produce la predicción.

Las entradas incluyen el estado oculto del modelo en el token más reciente (media de los flujos de hyper-connection que entran en las capas 15 y 30, 2 × 4096 floats), nueve mapas de conteo de selecciones previas con distintos decaimientos y ámbitos (half-lives 64 y 512, conversación, prompt del turno actual, respuesta anterior, respuesta en curso con half-lives 32 y 8, y un prior fijo), estadísticas resumen de esos mapas (masa logarítmica de tokens, flags de no vacío, entropía normalizada por mapa y 8 solapamientos de Bhattacharyya por pares), una proyección compartida de rango 64 sobre `[live64, turn, prev_answer, answer8]` y 13 buckets de posición en la respuesta (0 a 1024 tokens).

El predictor principal se entrenó sobre el enrutamiento real de `unsloth/GLM-5.3-Flash-GGUF` en cuantización `UD-Q3_K_XL`. El predictor de inicio opcional predice a partir del texto de un turno y los conteos previos al prompt, con una precisión offline del 50,5 % frente al 48,0 % de la versión 1. Una predicción tarda aproximadamente 3,0 ms en CPU Threadripper 1920X y 1,75 ms en GPU. No se dispone de información sobre el volumen de datos de entrenamiento ni sobre el proceso de optimización más allá de lo indicado.

## Capacidades

- Predicción del enrutamiento de expertos por capa MoE para horizontes de 128 y 512 tokens.
- Ejecución cada 16 tokens generados y al inicio de cada respuesta.
- Predicción de inicio opcional a partir del texto del turno y los conteos previos al prompt.
- Integración con el modo de caché hot spare del fork Polaris de llama.cpp mediante `--moe-cache-predictor`.
- Soporte de vectores de prueba (`checks/pred-v2.vec`, `checks/start-v2.vec`) con entradas y salidas esperadas de los modelos PyTorch originales.
- No genera texto, no admite conversación, no puede fusionarse ni ajustarse y no soporta tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Despliegue de GLM-5.3-Flash en GPUs con VRAM insuficiente para los 128 GiB de expertos: el predictor decide qué expertos subir a la caché de VRAM en cada ventana de 16 tokens, reduciendo los fallos de caché y el tiempo de cómputo en CPU.
- Configuraciones multi-GPU con reparto de capas: en el ejemplo documentado, dos Radeon AI PRO R9700 (32 GB cada una) con `-ts 38,9` y `-ncmoe 38`, donde la primera tarjeta cachea los expertos de las capas 0–37 y la segunda aloja las capas 38–44 junto con la capa MTP.
- Ajuste de presupuesto de caché: con `--moe-cache-mib 19900,0` y `--moe-cache-resize`, el predictor permite liberar y restaurar entradas de caché según la predicción en prompts largos.
- Evaluación de estrategias de caché: los vectores de prueba permiten verificar que la implementación del fork produce las mismas salidas que los modelos PyTorch originales antes de desplegar.
- Investigación sobre enrutamiento MoE: los mapas de conteo y las estadísticas de solapamiento de Bhattacharyya documentados sirven para analizar patrones de selección de expertos en GLM-5.3-Flash.
- Despliegue con decodificación especulativa: combinado con `--spec-type draft-mtp --spec-draft-n-max 2`, el predictor mantiene la caché caliente mientras se generan tokens con la capa MTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta la precisión offline del predictor de inicio (50,5 % para la versión 2 frente al 48,0 % de la versión 1) y los tiempos de predicción (aproximadamente 3,0 ms en CPU Threadripper 1920X y 1,75 ms en GPU).

## Requisitos de hardware

- VRAM estimada para el predictor: despreciable (41,1 MiB en float32 para el principal; 24,0 MiB para el de inicio).
- VRAM necesaria para el modelo objetivo GLM-5.3-Flash en UD-Q3_K_XL: aproximadamente 137 GiB en total, de los cuales 128 GiB corresponden a expertos.
- Configuración de referencia documentada: dos AMD Radeon AI PRO R9700 de 32 GB, Threadripper 1920X y 125 GiB de RAM del sistema.
- No cabe en una GPU de consumo convencional; requiere reparto de capas entre varias GPUs y offloading de expertos a RAM.
- Opciones de despliegue: exclusivamente el fork Polaris de llama.cpp (rama `polaris`, build del 2026-12-03 o posterior) con `--moe-cache-mode hot-spare`, `--moe-cache-resize`, `--moe-cache-predictor` y, opcionalmente, `--moe-cache-predictor-start`. No funciona con llama.cpp upstream, Ollama, LM Studio ni otros motores.
- Latencia de predicción: aproximadamente 3,0 ms en CPU y 1,75 ms en GPU por predicción.
- Throughput del modelo completo: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen predictores de enrutamiento MoE comparables publicados en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no admite conversación y no puede ejecutarse, fusionarse ni ajustarse de forma autónoma.
- Compatibilidad restringida al fork Polaris de llama.cpp en la rama `polaris` con builds del 2026-12-03 o posteriores; los builds anteriores rechazan los archivos de versión 2.
- No funciona con llama.cpp upstream, Ollama, LM Studio ni ningún otro motor.
- Específico para GLM-5.3-Flash; no funciona con otros modelos, incluidos otros modelos GLM.
- El predictor de inicio aún no se ha medido en vivo sobre R9700x2, por lo que la model card recomienda omitirlo salvo que se mida una ganancia.
- El rendimiento del predictor depende del cuantizado sobre el que se entrenó (`UD-Q3_K_XL`); no se documenta su comportamiento con otros cuantizados.
- Licencia MIT, sin restricciones conocidas para uso comercial, aunque el modelo objetivo GLM-5.3-Flash puede tener condiciones propias que deben verificarse por separado.
- Riesgo de degradación si el patrón de enrutamiento real se aleja del observado durante el entrenamiento; la model card no documenta métricas de acierto en vivo para el predictor principal.
- No se documentan sesgos, riesgos de alucinación ni cobertura de idiomas porque el componente no procesa lenguaje de forma generativa.

## Enlaces

- [Hugging Face: Lanilen/GLM-5.3-Flash-Expert-Predictor](https://huggingface.co/Lanilen/GLM-5.3-Flash-Expert-Predictor)
- [Modelo objetivo: zai-org/GLM-5.3-Flash](https://huggingface.co/zai-org/GLM-5.3-Flash)
- [Cuantizado de entrenamiento: unsloth/GLM-5.3-Flash-GGUF](https://huggingface.co/unsloth/GLM-5.3-Flash-GGUF)
- [Fork Polaris de llama.cpp](https://github.com/Lanilen/llama.cpp)
- [Implementación del predictor: src/llama-moe-predictor.cpp](https://github.com/Lanilen/llama.cpp/blob/polaris/src/llama-moe-predictor.cpp)
