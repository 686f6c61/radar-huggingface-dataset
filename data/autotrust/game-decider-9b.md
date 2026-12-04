# autotrust/Game-Decider-9B

## Resumen

Game-Decider-9B es un modelo multimodal de decisión para agentes de videojuegos desarrollado por el usuario autotrust, construido como un adaptador LoRA sobre el modelo base LumineResearch/Lumine2-EN. Su propósito es cubrir una carencia de los agentes generativos de juego: la toma de decisiones discretas, rápidas y calibradas (seleccionar habilidad, apuntar, esquivar, evaluar amenazas o decidir cuándo ceder el control a un razonamiento deliberativo). Frente a la generación autorregresiva de pulsaciones de teclado, el modelo resuelve cada decisión en una única pasada de prefill, sin decodificación de tokens, lo que reduce la latencia a 105-155 ms por decisión.

La arquitectura se describe como "blocks of experts": los pesos del modelo base (codificador visual, backbone de lenguaje y lm_head) permanecen intactos y el adaptador LoRA se activa o desactiva por petición. Esto permite alternar entre un "sistema 1" rápido y calibrado, y un "sistema 2" de gameplay AAA sin degradación, ya que al desactivar el adaptador se recupera el comportamiento byte-idéntico del modelo base.

El modelo expone tres primitivas tipadas de decisión: `choice` (2-16 opciones discretas), `noul` (sí/no) y `score` (escala 0-5), con distribuciones de probabilidad calibradas que permiten una escalada condicionada por confianza desde el sistema rápido al deliberativo. Está publicado con licencia Apache 2.0, soporta inglés y chino, y se distribuye para inferencia con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con adaptador LoRA sobre Lumine2-EN (blocks of experts, sistema 1 / sistema 2) |
| Parametros totales | 9B (según nombre del modelo; desglose no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA), librería vLLM |

## Arquitectura y entrenamiento

El modelo se apoya en Lumine2-EN, un agente generativo multimodal que produce flujos de pulsaciones de teclado a 30 Hz a partir de entrada visual. Game-Decider-9B añade un adaptador LoRA entrenado para transformar esa base en un decisor de primitivas tipadas. La innovación clave es la separación en "blocks of experts": el adaptador no se fusiona con los pesos base, de modo que activarlo o desactivarlo por petición conmuta entre el decisor rápido (sistema 1) y el agente generativo original (sistema 2). El modelo procesa de forma nativa dos fotogramas consecutivos `[t-1, t]` para percibir movimiento, velocidad y trayectorias.

El entrenamiento se realizó sobre el corpus SargeDev/jev-distill-corpus-v3, un dataset de destilación de decisiones calibradas. La model card reporta temperaturas de calibración ajustadas muy cercanas a 1.0 (1.08 para `noul`, 1.09 para `choice`, 1.02 para `score`), lo que indica una calibración casi exacta de las distribuciones de probabilidad. No se especifican en la información disponible el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Decisión visual en tiempo real con una sola pasada de prefill (sin decodificación autorregresiva), a 105-155 ms por decisión.
- Percepción temporal de movimiento mediante lectura nativa de dos fotogramas consecutivos.
- Tres primitivas de decisión tipadas: `choice` (2-16 opciones), `noul` (sí/no) y `score` (escala 0-5).
- Salida de distribuciones de probabilidad calibradas para decisiones condicionadas por confianza.
- Escalada automática de sistema 1 a sistema 2 cuando la confianza o la amenaza superan un umbral.
- Conmutación por petición entre modo decisor (adaptador activo) y modo gameplay AAA (adaptador desactivado, comportamiento byte-idéntico al base).
- Capacidades multimodales de visión y texto (pipeline image-text-to-text).
- Soporte multilingüe limitado a inglés y chino.

## Casos de uso

- Control de agentes en juegos de acción en 3D: el modelo decide apuntar, disparar, cubrirse o interactuar con latencias de 114-155 ms, adecuadas para control visual a 6-10 Hz en una sola GPU.
- Detección de combate y puntuación de amenaza: mediante las primitivas `noul` ("¿estoy en combate?") y `score` (amenaza 0-5), permite construir capas de seguridad o disparadores de comportamiento en tiempo real.
- Escalada condicionada por confianza en pipelines híbridos: el modelo actúa de forma inmediata cuando su distribución está concentrada y delega en un agente deliberativo (Lumine2-EN con el adaptador desactivado) cuando la incertidumbre es alta.
- Resolución de puzles y tableros: con 76% de precisión en 25 puzles de Connect-4, es apto para evaluar amenazas y elegir movimientos tácticos en juegos de estrategia por turnos.
- Benchmarking de agentes visuales: sirve como referencia controlada en entornos como ViZDoom, CartPole, MiniGrid o Atari, donde la model card reporta resultados reproducibles con semillas idénticas.
- Gameplay AAA de formato largo: al desactivar el adaptador se obtiene el comportamiento nativo de Lumine2-EN para títulos como Cyberpunk 2077, Black Myth: Wukong, Genshin Impact o Spider-Man 2, sin degradación.
- Investigación en calibración de decisiones: las temperaturas ajustadas y las métricas KL permiten estudiar la calibración de modelos de decisión en entornos de juego.

## Benchmarks y rendimiento

| Juego (género) | Métrica | Random | Base Lumine2-EN | Game-Decider-9B | Latencia |
|---|---|---:|---:|---|---:|
| ViZDoom `basic` (FPS 3D) | Tasa de kills / puntuación media | 40% / -77.8 | 0% / -231.0 | 100% / +76.2 (6.2 pasos) | 155 ms |
| ViZDoom `defend_the_center` (FPS 3D) | Kills medios (45 pasos) | 0.67 | 1.00 | 2.67 [3, 2, 3] | 134 ms |
| CartPole-v1 (física 2D) | Pasos de supervivencia (tope 80) | 22.4 | 9.6 | 80.0 / 80.0 (5/5 máximo) | 118 ms |
| MiniGrid `LavaGapS6` (puzle 2D) | Tasa de resolución / recompensa | 0/5 (0.00) | 0/5 (0.00) | 5/5 (0.950) | 123 ms |
| Atari `Breakout` (arcade 2D) | Puntuación media (45 pasos) | 0.33 | 0.00 | 1.67 [2, 1, 2] | 114 ms |
| Connect-4 (estrategia 2D, 25 puzles) | Precisión táctica | 20.0% | 16.0% | 76.0% (19/25) | 105 ms |

| Conjunto de validación (1.970 muestras) | LoRA zero-shot | Game-Decider-9B | Ganancia |
|---|---:|---:|---|
| Decisiones visuales multijuego (13+ juegos) | 42.9% acc / 1.267 KL | 87.9% acc / 0.226 KL | +45.0 pts / -82% KL |
| Decisiones calibradas generales (jev-distill-corpus-v3) | 71.3% acc / 0.122 KL | 86.1% acc / 0.039 KL | +14.8 pts / -68% KL |
| Temperaturas ajustadas (`noul` / `choice` / `score`) | 2.45 / 1.43 / 1.06 | 1.08 / 1.09 / 1.02 | Calibración casi exacta |
| Sistema 2 (Lumine2-EN, adaptador OFF) | Idéntico al base | Byte-idéntico al base | 0% degradación |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia, un modelo de 9B en precisión de 16 bits requiere aproximadamente 18 GB de VRAM para los pesos, más el codificador visual y la caché.
- GPU recomendadas: no especificadas. La model card menciona inferencia en "una sola GPU" para control visual a 6-10 Hz, sin detallar modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño de 9B y la inferencia con vLLM sugieren que una GPU de 24 GB (RTX 4090) podría ser suficiente en 16 bits, aunque no se aportan datos oficiales.
- Opciones de despliegue: vLLM (librería declarada). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia: 105-155 ms por decisión del sistema 1; el sistema 2 (Lumine2-EN) opera a 30 Hz nativos según la model card.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Game-Decider-9B | 9B | no disponible | Decisor de juego calibrado + agente generativo (LoRA sobre Lumine2-EN) | Apache 2.0 | Hugging Face |
| Lumine2-EN (base) | no disponible | no disponible | Agente generativo multimodal de pulsaciones a 30 Hz | no disponible | Hugging Face |
| Agentes VLM genéricos (p. ej. Qwen-VL, LLaVA) | variable | variable | Comprensión imagen-texto general, no especializada en decisión de juego | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría distintos de los reportados frente al modelo base y a políticas aleatorias.

## Limitaciones y advertencias

- La información disponible no detalla sesgos conocidos del modelo; al entrenarse sobre un corpus de destilación específico de juegos, puede heredar los sesgos de distribución de dicho corpus.
- Riesgo de alucinación no cuantificado; las decisiones se emiten como distribuciones de probabilidad, pero no se documentan tasas de error fuera de los entornos de benchmark.
- Cobertura lingüística limitada a inglés y chino; no se garantiza comportamiento en castellano.
- Longitud de contexto no documentada, lo que dificulta planificar tareas que requieran historial largo.
- El rendimiento reportado se limita a entornos concretos (ViZDoom, CartPole, MiniGrid, Atari, Connect-4) y a los juegos AAA mostrados en demos; la generalización a otros títulos no está validada.
- El modelo depende de vLLM como librería de inferencia; no se documentan rutas alternativas de despliegue.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Lumine2-EN y del dataset de entrenamiento para uso comercial en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/autotrust/Game-Decider-9B
- Modelo base: https://huggingface.co/LumineResearch/Lumine2-EN
- Dataset de entrenamiento: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
- Demo AAA Black Myth: Wukong: https://huggingface.co/autotrust/Game-Decider-9B/resolve/main/videos/demo_aaa_wukong.mp4
- Demo AAA Cyberpunk 2077: https://huggingface.co/autotrust/Game-Decider-9B/resolve/main/videos/demo_aaa_cyberpunk.mp4
- Demo benchmark ViZDoom: https://huggingface.co/autotrust/Game-Decider-9B/resolve/main/videos/demo_3d_fps_vizdoom.mp4
