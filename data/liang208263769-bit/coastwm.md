# liang208263769-bit/CoastWM

## Resumen

CoastWM es un modelo del mundo latente espacio-temporal diseñado para seguimiento de objetos visible-térmico (RGB-T), desarrollado por Hongrui Liang (College of Control Science and Engineering, Zhejiang University). No es un modelo de lenguaje: es un componente de un pipeline de seguimiento aéreo (UAV tracking) que predice la evolución futura de la escena cuando alguna de las dos modalidades (visible o infrarrojo) sufre una caída o degradación.

El modelo contiene 8,13 millones de parámetros entrenables y, acoplado a un observador congelado LightFC-X (9,56 M) y a una máquina de estados AD-Gate calibrada, forma un tracker completo de 17,69 M de parámetros que corre a entre 17,5 y 18,1 FPS sobre el conjunto de test LasHeR. Su innovación principal es un rollout causal en tres etapas (flujo óptico, mapas de puntos 3D relativos y características latentes futuras) sobre un horizonte de 10 pasos, con un historial de observación variable de K = 1..8 pasos.

Es relevante ahora porque aborda de forma explícita el problema de las interrupciones de sensor en seguimiento multimodal (protocolos Occ-20, NUC-Blank, NUC-Hold, RGB-Drop-20), un escenario habitual en drones y robótica donde la cámara térmica o la visible pueden fallar parcial o totalmente durante la misión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo del mundo latente espacio-temporal con rollout causal en tres etapas (flujo óptico, mapas de puntos 3D relativos, características latentes futuras); variante `chain` |
| Parametros totales | 8,13 M (CoastWM); 17,69 M en el tracker completo con observador LightFC-X (9,56 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Historial de observación K = 1..8 pasos; horizonte de predicción H = 10 pasos |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32) |
| Idiomas soportados | no aplica (modelo de visión, no de lenguaje); no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (CoastWM.safetensors, 31,02 MB, FP32); el observador LightFC-X se distribuye como .pth.tar aparte |

## Arquitectura y entrenamiento

CoastWM es un modelo del mundo latente que opera sobre características de fusión cross-modal RGB-T, estados del objetivo y movimiento de cámara de fondo. Dado un historial corto y variable (K = 1..8 pasos), produce un rollout causal de H = 10 pasos en tres etapas encadenadas: primero predice campos densos de flujo óptico en el marco de búsqueda de referencia; después genera mapas de puntos 3D relativos condicionados por las características proyectadas hacia delante y el flujo predicho; finalmente predice características latentes futuras de fusión RGB-T, seguidas de una lectura diferencial de plantilla. La variante publicada es la `chain`, en el paso 4500 de entrenamiento.

El checkpoint se publica sin la cabeza upstream congelada y requiere el observador LightFC-X (`RGBTer_lightfc_ep0045.pth.tar`, 9,56 M) como componente separado. El repo incluye `normalization.json` con estadísticas de normalización congeladas del conjunto de entrenamiento y `gate_config.json` con los umbrales del AD-Gate calibrados en entrenamiento (sin solapamiento con el conjunto de test LasHeR de 245 secuencias). No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni si se empleó RLHF o DPO; al tratarse de un modelo de visión, estos mecanismos no aplican en su forma habitual.

## Capacidades

- Predicción de flujo óptico denso futuro en el marco de búsqueda de referencia.
- Predicción de mapas de puntos 3D relativos condicionados por flujo y características proyectadas.
- Predicción multi-paso de características latentes de fusión RGB-T (horizonte H = 10).
- Rollout causal encadenado en tres etapas con lectura diferencial de plantilla.
- Funcionamiento con historial de observación variable (K = 1..8 pasos).
- Tolerancia a interrupciones de sensor: protocolos Occ-20, NUC-Blank, NUC-Hold y RGB-Drop-20.
- Acoplamiento con el observador LightFC-X y la máquina de estados AD-Gate para activar el modelo del mundo solo cuando es necesario (tasa de activación del 3,0 % al 3,6 %).
- Seguimiento de objetivos en vídeo visible-térmico (RGB-T) para plataformas UAV.
- No dispone de tool calling, function calling, capacidades de agente ni generación de texto.

## Casos de uso

- Seguimiento de objetivos en drones con cámara dual RGB-T: el modelo predice la trayectoria y apariencia futura del objetivo durante 10 pasos, permitiendo mantener el seguimiento cuando una de las dos modalidades se degrada o se pierde.
- Misiones con fallo de sensor térmico (NUC-Blank, NUC-Hold): el AD-Gate detecta la anomalía y activa CoastWM, que reconstruye la representación latente futura a partir del historial disponible en la modalidad visible.
- Operación con oclusión parcial (Occ-20): el rollout de flujo óptico y mapas de puntos 3D permite estimar el desplazamiento del objetivo mientras está oculto y reengancharlo al reaparecer.
- Pérdida intermitente de la señal visible (RGB-Drop-20): el modelo mantiene la coherencia espacio-temporal usando la modalidad infrarroja y las predicciones latentes.
- Vigilancia aérea de larga duración: con 17,5-18,1 FPS en LasHeR y una activación del modelo del mundo de solo el 3,0-3,6 %, el consumo computacional se mantiene bajo en operación normal.
- Investigación en modelos del mundo para visión: el rollout en tres etapas (flujo, geometría 3D, latentes) sirve como banco de pruebas para estudiar dinámicas espacio-temporales en tareas de percepción.
- Integración en pipelines de robótica aérea que requieren robustez ante fallos de sensor: el modelo actúa como capa de predicción entre el observador y el controlador de seguimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento proporcionados son la tasa de fotogramas del tracker completo (17,5 a 18,1 FPS sobre LasHeR) y la tasa de activación del modelo del mundo bajo los protocolos de interrupción (3,0 % a 3,6 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; los pesos de CoastWM ocupan 31,02 MB en FP32, por lo que el modelo en sí es muy ligero, pero el observador LightFC-X (9,56 M) y el resto del pipeline añaden consumo no cuantificado.
- GPU recomendadas: no disponible; por el tamaño del tracker (17,69 M de parámetros) y los 17,5-18,1 FPS reportados, es plausible su ejecución en GPU de gama media, pero no se especifica el hardware empleado en las mediciones.
- Cabe en GPU de consumo: no disponible (no se indica el hardware de referencia).
- Opciones de despliegue: el repositorio oficial proporciona `inference.py` con soporte para `--save-video`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 17,5 a 18,1 FPS en LasHeR para el tracker completo; no se desglosa la latencia del modelo del mundo por separado.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros modelos del mundo para seguimiento RGB-T ni con trackers alternativos.

## Limitaciones y advertencias

- El checkpoint `CoastWM.safetensors` no es un pipeline autónomo: requiere el código complementario del repositorio y los pesos del observador LightFC-X (`RGBTer_lightfc_ep0045.pth.tar`), que no se redistribuyen en este repo.
- Los umbrales del AD-Gate están calibrados sobre el conjunto de entrenamiento y sin solapamiento con el test LasHeR; su comportamiento fuera de esa distribución no está documentado.
- El modelo está entrenado específicamente para seguimiento visible-térmico en escenarios UAV; no se ha validado su generalización a otras tareas de detección u otras modalidades.
- No se especifican sesgos conocidos, tasas de alucinación ni limitaciones de idioma (no aplica, es un modelo de visión).
- La licencia es MIT, lo que permite uso comercial, pero el observador LightFC-X está sujeto a su propia licencia MIT upstream y a las condiciones de su release oficial.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es de 0,0 GB, lo que sugiere que los pesos pueden no estar completamente subidos o que la métrica no se ha actualizado; conviene verificar la integridad con `SHA256SUMS.txt`.
- El artículo asociado (arXiv:2612.39117) tiene fecha de 2026 y el modelo se creó en diciembre de 2026; no hay evidencia independiente de replicación en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/liang208263769-bit/CoastWM
- Paper: https://arxiv.org/abs/2612.39117
- Código: https://github.com/liang208263769-bit/CoastWM
- Website del proyecto: https://liang208263769-bit.github.io/CoastWM
- Observador LightFC-X: https://github.com/LiYunfengLYF/LightFC-X
