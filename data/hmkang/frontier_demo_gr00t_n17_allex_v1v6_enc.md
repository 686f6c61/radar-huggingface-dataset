# hmkang/frontier_demo_gr00t_n17_allex_v1v6_enc

## Resumen

GR00T N1.7-3B es un modelo de visión-lenguaje-acción (VLA) orientado a robótica humanoide, desarrollado por NVIDIA dentro de la familia Isaac GR00T. Esta variante concreta, publicada por el usuario hmkang en Hugging Face bajo el nombre `frontier_demo_gr00t_n17_allex_v1v6_enc`, es un experimento de ajuste fino sobre el dataset "allex merged v1..v6" (480 episodios) para control de brazos y manos de un robot humanoide mediante acciones expresadas en rotaciones 6D relativas al efector final.

El repositorio no contiene pesos en claro: todos los ficheros están cifrados con AES-256-CBC mediante `openssl enc -aes-256-cbc -pbkdf2 -iter 200000 -salt`. El autor indica explícitamente que los pesos entrenados en su infraestructura "frontier" nunca se publican en claro, y que el repositorio es público únicamente para que el equipo interno pueda localizarlo. Sin la clave de descifrado, el contenido no es utilizable.

La relevancia técnica de esta ficha es doble: por un lado documenta la configuración de entrenamiento (dos ejecuciones, 30k y 50k pasos, con normalización y aumentación distintas) y, por otro, expone un defecto de diseño conocido en el padding de las columnas de acción (50 dimensiones reales sobre `max_action_dim = 132`) que afecta a la inferencia con flow matching y que el autor documenta con mediciones de normas de pesos. El modelo base es de 3B parámetros, con contexto multimodal de imagen y estado, y horizonte de acción de 24 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer VLA (visión-lenguaje-acción) con flow matching para la cabeza de acción; base GR00T N1.7-3B |
| Parametros totales | 3B (según nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos cifrados; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (cifrados como `.enc` con AES-256-CBC) |
| Dimension de accion | 50 dims reales, paddeadas a `max_action_dim = 132` |
| Horizonte de accion | 24 pasos |
| Entradas | 2 vistas ego estéreo a resolución 256, estado del robot (con dropout 0.3) |
| Tamaño del repositorio | 110.7 GB |
| Fecha de creación | 2026-09-19 |
| Última actualización | 2026-09-23 |

## Arquitectura y entrenamiento

El modelo se construye sobre GR00T N1.7-3B, un VLA que combina un codificador visual (dos vistas ego estéreo a 256 px), un codificador de estado del robot y un transformer que genera acciones mediante flow matching. La cabeza de acción opera sobre un espacio de 132 dimensiones (`max_action_dim`), de las cuales solo 50 son reales: brazos en rotación 6D relativa al efector final (EEF-RELATIVE rot6d), manos y cuello en valores absolutos, sin cintura. El horizonte de acción es de 24 pasos y la inferencia usa 4 pasos de integración ODE (`num_inference_timesteps = 4`).

Se documentan dos ejecuciones de ajuste fino sobre el dataset allex merged v1..v6 (480 episodios): una de 30k pasos con normalización 1/99 y batch global 32 en 2 GPU, y otra de 50k pasos con normalización 0.1/99.9, batch global 64 (per-device 32), learning rate 1e-4, warmup ratio 0.1 y scheduler cosine con `min_lr_rate 0.1` (suelo 1e-5). La segunda añade color jitter de DAVID (brightness/contrast/saturation 0.6, hue 0.16) aplicado tras crop/rotate mediante replay, de modo que la geometría no cambia y solo varía la fotometría. La normalización es asimétrica: los brazos leen `relative_stats.json` (0.1/99.9), mientras manos y cuello leen `stats.json` (1/99).

El defecto documentado afecta al padding: `action_mask` elimina las 82 columnas de relleno solo de la pérdida, pero el ruido de flow matching se muestrea sobre las 132 columnas y el ODE de inferencia relee y actualiza las 132 en cada paso Euler a través de un `action_encoder` denso. Como esas columnas nunca se supervisan, en entrenamiento su distribución es `(1-t)·noise` y colapsa a cero, mientras que en inferencia no colapsan: en el último paso ODE el encoder ve `std ≈ 1` donde el entrenamiento tenía `std ≈ 0`. Las mediciones sobre `checkpoint-50000` muestran norma de columna de pesos de 2.341 para las 50 dims reales (3.0× su inicialización) frente a 0.721 para las 82 paddeadas (0.92×, prácticamente sin tocar). Existe un flag correctivo, `GR00T_ACTION_PAD_NOISE_MASK` (por defecto OFF, +102/−0 líneas), que enmascara el ruido en las columnas de relleno durante el entrenamiento y las mantiene a cero en el ODE; ninguno de los dos checkpoints publicados aquí lo incorpora.

## Capacidades

- Control de robot humanoide: genera acciones de 50 dimensiones (brazos, manos, cuello) a partir de observaciones visuales estéreo y estado del robot.
- Percepción visual multimodal: procesa dos vistas ego a 256 px como entrada.
- Generación de acciones por flow matching con horizonte de 24 pasos y 4 pasos de integración en inferencia.
- Condicionamiento por instrucción en lenguaje natural (propio de la familia GR00T N1.7), aunque no se detalla en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión general, audio: no disponible (la visión aquí es específica de robótica, no de VQA genérica).

## Casos de uso

- Manipulación con efector final relativo: el modelo emite rotaciones 6D relativas al EEF, lo que permite controlar brazos en tareas de alcance y agarre sin depender de una cinemática absoluta; adecuado para políticas que deben generalizar entre posiciones iniciales.
- Control de manos y cuello en espacio absoluto: al separar manos y cuello como dimensiones absolutas, se puede integrar en pipelines donde la prensión y la orientación de la cabeza requieren comandos directos, mientras los brazos operan en modo relativo.
- Evaluación de políticas VLA en simulación: los checkpoints publicados (rungs 10k/20k/30k/40k/50k) permiten reproducir exactamente la configuración de entrenamiento del autor y comparar el efecto de la normalización 1/99 frente a 0.1/99.9.
- Estudio del efecto del padding en flow matching: el repositorio documenta con mediciones de normas de pesos cómo las columnas no supervisadas degradan el último paso ODE; sirve como caso de estudio reproducible para quien diseñe cabezas de acción con `max_action_dim` sobredimensionado.
- Reproducción de aumentación fotométrica: el color jitter de DAVID aplicado por replay permite aislar el efecto de la fotometría sobre el rendimiento sin alterar la geometría del crop/rotate, útil en experimentos de robustez visual.
- Base para ajuste fino interno: al estar cifrado y ser accesible solo con clave, el repositorio puede servir como artefacto de distribución controlada dentro de un equipo, con verificación de integridad por sha256 tras descifrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta mediciones internas de normas de columnas de pesos en el `action_encoder` (2.341 para las 50 dims reales, 0.721 para las 82 paddeadas), que no constituyen un benchmark de tarea.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para un modelo de 3B en precisión completa (fp16/bf16) se requieren aproximadamente 6-8 GB solo para pesos, más overhead de activaciones y del codificador visual estéreo.
- GPU recomendadas: no especificadas por el autor; por tamaño, una RTX 4090 (24 GB) o A100/H100 son candidatas razonables para inferencia en fp16.
- Cabe en GPU de consumo: probablemente sí en fp16 para un modelo de 3B, aunque no está verificado por el autor.
- Opciones de despliegue: no se documentan; el código de referencia es `hyeonmo/frontier-gr00t` sobre `ismty0805/Isaac-GR00T-AlinVLA`, y el pipeline de inferencia es el de GR00T N1.7 con 4 pasos ODE.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 110.7 GB, por lo que se necesita espacio equivalente para descifrar los checkpoints.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GR00T N1.7-3B (este repo, cifrado) | 3B | no disponible | no disponible | Pesos cifrados AES-256-CBC | Ajuste fino sobre allex v1..v6, defecto de padding documentado |
| GR00T N1.7-3B (base NVIDIA) | 3B | no disponible | no disponible en esta ficha | Pesos públicos del modelo base | Referencia de la familia Isaac GR00T |
| Alternativas VLA de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

## Limitaciones y advertencias

- Los pesos están cifrados y no son utilizables sin la clave AES-256-CBC; el repositorio público no implica acceso al modelo.
- Defecto de padding conocido: 82 de las 132 columnas de acción son relleno no supervisado que en inferencia no colapsan a cero, degradando el último paso ODE. Ninguno de los checkpoints publicados incorpora el flag correctivo `GR00T_ACTION_PAD_NOISE_MASK`.
- No se debe activar `GR00T_ACTION_PAD_NOISE_MASK=1` al cargar estos checkpoints: su `config.json` carece de `action_valid_dim` y el código lanza una excepción en lugar de adivinar el ancho real.
- Normalización asimétrica entre grupos de articulaciones (brazos 0.1/99.9, manos y cuello 1/99), lo que puede introducir inconsistencias si se reutilizan las estadísticas fuera de este entrenamiento.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idiomas y capacidades lingüísticas no documentados.
- Riesgo de alucinación: no evaluado; en un VLA el fallo se manifiesta como acciones incorrectas, no como texto inventado.
- Sesgos: no documentados; el dataset allex v1..v6 (480 episodios) es limitado y puede no cubrir variaciones de iluminación, objetos o morfologías fuera de las capturadas.
- Exclusión de artefactos de entrenamiento: no se publican estados del optimizador, RNG, scheduler ni `latest`, lo que impide reanudar el entrenamiento desde estos checkpoints.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hmkang/frontier_demo_gr00t_n17_allex_v1v6_enc
- Código de referencia citado por el autor: `hyeonmo/frontier-gr00t` sobre `ismty0805/Isaac-GR00T-AlinVLA` (no se proporciona URL directa en la información disponible)
- Familia Isaac GR00T de NVIDIA: no se proporciona URL en la información disponible
- Paper de GR00T N1.7: no disponible en la información proporcionada
