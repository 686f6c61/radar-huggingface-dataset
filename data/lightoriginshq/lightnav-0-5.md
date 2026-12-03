# LightOriginsHQ/LightNav-0.5

## Resumen

LightNav-0.5 es un modelo de navegación encarnada (embodied navigation) desarrollado por LightOriginsHQ, construido sobre el backbone Qwen3.5 de 4B parámetros. Resuelve el problema de la navegación generalista en robots: un único conjunto de pesos capaz de seguir instrucciones de lenguaje natural, buscar objetos de vocabulario abierto y rastrear personas, funcionando a través de distintas configuraciones de cámara, velocidades de desplazamiento y morfologías de robot. Es relevante porque demuestra que el escalado de entornos de entrenamiento (no de episodios) es lo que impulsa la generalización zero-shot en navegación.

El modelo se apoya en el pipeline Real2Sim2Real de LightOrigins, ampliado con el llamado Light World Engine, que añade generación procedural de escenas a la reconstrucción basada en escaneos. En tres meses, los entornos de entrenamiento pasaron de más de 2.000 a más de diez mil, y los datos de post-entrenamiento de más de 4.000 horas a aproximadamente 20.000 horas repartidas en millones de episodios de navegación.

La arquitectura es un transformer multimodal (image-text-to-text) con 4.549.853.696 parámetros totales en bf16, que emite tokens de acción discretizados mediante un tokenizador RVQ para producir trayectorias de waypoints locales al robot. La licencia es propietaria (light-license) y el modelo se distribuye en safetensors con soporte para transformers y vLLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) sobre backbone Qwen3.5 (4B) |
| Parámetros totales | 4.549.853.696 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en bf16) |
| Idiomas soportados | No disponible |
| Licencia | light-license (propietaria, license_name: light-license) |
| Formato de pesos | safetensors (bf16) con embeddings de tokens de navegación |

## Arquitectura y entrenamiento

El modelo emplea el backbone Qwen3.5 de 4B parámetros en bf16, sobre el que se añaden tokens de pointing y de acción como filas ordinarias de la tabla de embeddings. Esto permite que el checkpoint cargue con `transformers` estándar (versión 5.9) y vLLM (0.19.1) sin modificaciones del runtime. La entrada es una historia de fotogramas RGB egocéntricos a 10 Hz junto con una instrucción en lenguaje natural; cada fotograma entra al codificador visual con su propia relación de aspecto bajo un presupuesto de píxeles por cámara. Se soportan cámaras pinhole frontal (cualquier relación de aspecto), ojo de pez, panorama y montajes multicámara calibrados.

La salida consiste en tokens de pointing (un punto de affordance y un punto de objeto, con dos tokens de eje cada uno, o bien un estado de giro/parada/espera/no visible) seguidos de tres tokens de acción RVQ. Cada bundle de tokenizador de acción contiene un `manifest.json`, los codebooks por nivel (`codebook_l{0,1,2}.npy`) y `jacobian_weights.npy`, con un codebook residual de 3 × 256 y horizonte 10. El modelo emite un token `<act_l{level}_{code}>` por nivel y el bundle los decodifica en un chunk `(10, 3)` de waypoints locales al robot `[forward_m, lateral_m (+izquierda), yaw_rad (+antihorario)]`, escalados por los límites de velocidad del cuerpo del robot. El entrenamiento se realizó sobre aproximadamente 20.000 horas de datos de post-entrenamiento en millones de episodios, generados mediante el Light World Engine (generación procedural de escenas) combinado con reconstrucción basada en escaneos.

## Capacidades

- Seguimiento de instrucciones de navegación de formato largo en lenguaje natural.
- Búsqueda de objetos de vocabulario abierto (open-vocabulary object navigation).
- Rastreo visual de personas (visual tracking).
- Navegación encarnada a través de distintas morfologías de robot, configuraciones de cámara y velocidades de desplazamiento con un único conjunto de pesos.
- Emisión de waypoints locales al robot mediante tokens de acción RVQ (horizonte 10, 3 niveles).
- Emisión de tokens de pointing (punto de affordance, punto de objeto, estados de giro/parada/espera/no visible).
- Soporte de cámaras pinhole, ojo de pez, panorama y montajes multicámara calibrados.
- Adaptación al cuerpo del robot mediante el prompt (tipo de base, radio, altura, velocidad lineal y angular máximas).
- Integración con transformers (5.9) y vLLM (0.19.1).
- Servido mediante WebSocket (`lightnav-serve`, `lightnav-ws-client`).
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Navegación por instrucciones en interiores: el modelo sigue instrucciones del tipo "pasa la cocina, gira a la derecha al salón y detente junto a la silla roja", usando la historia de fotogramas a 10 Hz y emitiendo waypoints locales que el controlador del robot ejecuta.
- Búsqueda de objetos de vocabulario abierto: en un almacén o vivienda, el robot recibe la descripción de un objeto no visto en entrenamiento y el modelo lo localiza mediante tokens de pointing y navega hasta él, gracias a su entrenamiento en más de diez mil entornos.
- Rastreo de personas: con el task `tracking`, el modelo mantiene la posición de una persona objetivo a partir de flujos de vídeo egocéntricos, adecuado para robots de asistencia o seguimiento en ferias y espacios públicos.
- Robots de servicio con morfologías heterogéneas: al declarar en el prompt el tipo de base, radio, altura y límites de velocidad, un mismo checkpoint controla plataformas de base diferencial, point-turn u otras, sin reentrenamiento por robot.
- Teleoperación asistida y supervisión remota: el servidor WebSocket (`lightnav-serve`) permite transmitir vídeo y recibir predicciones de waypoints en tiempo real, útil para pilotar un robot desde una estación remota con asistencia del modelo.
- Evaluación e investigación en simulación: las recetas de Habitat VLN-CE, ObjectNav, HM3D-OVON y EVT-Bench del repositorio permiten reproducir resultados y comparar variantes sobre los mismos benchmarks.
- Predicción offline sobre clips de vídeo: `lightnav-predict` procesa un vídeo grabado con una instrucción y devuelve la trayectoria de waypoints, útil para análisis post-hoc de rutas o para depurar políticas de navegación.

## Benchmarks y rendimiento

Success rate (%), un único conjunto de pesos, sin fine-tuning por benchmark:

| Benchmark | LightNav-0 (pinhole) | LightNav-0.5 (pinhole) | LightNav-0.5 (panorama) |
|---|---:|---:|---:|
| R2R-CE val-unseen | 68.5 | 76.0 | 79.5 |
| RxR-CE val-unseen | 73.6 | 82.2 | 85.3 |
| ObjectNav MP3D | 53.3 | 62.2 | 65.8 |
| ObjectNav HM3D v1 | 74.5 | 78.6 | 80.1 |
| ObjectNav HM3D v2 | 79.5 | 82.3 | 83.8 |
| HM3D-OVON val-seen | 55.3 | 60.3 | 63.0 |
| HM3D-OVON val-seen-synonyms | 54.6 | 61.3 | 65.3 |
| HM3D-OVON val-unseen | 47.0 | 53.8 | 58.0 |
| EVT-Bench STT | 91.7 | 90.6 | 91.2 |
| EVT-Bench DT | 82.6 | 81.7 | 82.8 |
| INSIGHT-Bench v2 | 58.4 | 69.6 | — |
| LightWorld-Bench (average) | 22.9 | 72.6 | — |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.549.853.696 parámetros en bf16, los pesos ocupan aproximadamente 9,1 GB, por lo que se necesita al menos esa cantidad más el margen para el codificador visual, el KV cache y el procesamiento de fotogramas.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, una GPU con 16-24 GB de VRAM (por ejemplo, RTX 4090, A100 40 GB, H100) sería el rango razonable, aunque el autor no lo confirma.
- ¿Cabe en GPU de consumo? Probablemente en tarjetas con 24 GB o más en bf16; no confirmado por el autor.
- Opciones de despliegue: vLLM (0.19.1) y transformers (5.9) según la model card; el paquete `lightnav[vllm,video]` incluye servidor WebSocket (`lightnav-serve`) y cliente (`lightnav-ws-client`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LightNav-0.5 | 4,55 B | No disponible | Navegación encarnada VLN/ObjectNav/tracking | light-license (propietaria) | Hugging Face + GitHub |
| LightNav-0 | No disponible | No disponible | Navegación encarnada (predecesor) | No disponible | Hugging Face |
| Modelos comparables de navegación VLN | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia propietaria (light-license): es necesario revisar el archivo `LICENSE` del repositorio para conocer las restricciones de uso comercial antes de desplegar en producción.
- No se han publicado datos sobre sesgos del modelo; al entrenarse sobre datos de simulación (Real2Sim2Real), puede heredar un desajuste entre simulación y realidad (sim-to-real gap) en escenarios no cubiertos.
- Riesgo de alucinación en la localización de objetos: los tokens de pointing pueden señalar objetos inexistentes o mal identificados, especialmente en vocabulario abierto fuera de distribución.
- Idiomas soportados no declarados: las instrucciones en lenguaje natural se han evaluado presumiblemente en inglés; el rendimiento en castellano no está documentado.
- Longitud de contexto no disponible: se desconoce cuántos fotogramas de historia puede procesar simultáneamente.
- Dependencia de la calibración de cámara y del cuerpo del robot declarado en el prompt: una configuración incorrecta degrada la calidad de los waypoints.
- Resultados de benchmarks proceden de simulación (Habitat, EVT-Bench, LightWorld-Bench); el rendimiento en robots reales no está cuantificado en la información disponible.
- El modelo requiere código específico (`lightnav`) para decodificar los tokens RVQ en waypoints; no es un modelo de texto genérico utilizable directamente con un pipeline estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LightOriginsHQ/LightNav-0.5
- Repositorio de inferencia, servido y evaluación: https://github.com/lightorigins/LightNav-0.5
- Modelo predecesor LightNav-0: https://huggingface.co/LightOriginsHQ/LightNav-0
- Licencia (referenciada en el repo): LICENSE
