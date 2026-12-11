# anguoyang/cvt-qcs6490

## Resumen

CVT (Cross-view Transformers) es un modelo de segmentación semántica de mapas en vista BEV (bird's-eye view) diseñado para su despliegue en dispositivos de borde. La ficha de Hugging Face `anguoyang/cvt-qcs6490` no publica pesos ni artefactos compilados: es un informe de medición del rendimiento del modelo sobre el SoC Qualcomm QCS6490, concretamente en el kit Dragonwing RB3 Gen 2 Vision Kit. El autor, anguoyang, lo presenta como la primera medición pública de CVT en esa plataforma.

El modelo consume seis cámaras con resolución 1×3×224×480 más los parámetros intrínsecos y extrínsecos de cada cámara, y produce un mapa de segmentación en vista BEV. La inferencia se ejecuta mediante el runtime QNN de Qualcomm, partiendo de un grafo ONNX en fp32 y con las opciones de compilación por defecto de AI Hub, sin cuantización explícita.

La relevancia de esta ficha es acotada: no documenta el modelo en sí (arquitectura completa, entrenamiento, licencia de los pesos), sino una medición puntual de latencia obtenida con el harness de Qualcomm AI Hub. El tiempo de inferencia estimado publicado es de 1.404,2 ms por grafo, una cifra que corresponde a la estimación del perfilador y no a la latencia extremo a extremo de una aplicación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cross-view Transformers (CVT) para segmentación BEV multi-cámara |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantización | fp32 en el grafo ONNX medido; sin cuantización explícita en la compilación |
| Idiomas soportados | no disponible |
| Licencia | MIT (modelo upstream); la ficha no publica pesos |
| Formato de pesos | ONNX (4.783.807 bytes); no se publican pesos ni artefactos compilados |

## Arquitectura y entrenamiento

CVT es una arquitectura transformer de vistas cruzadas que proyecta características extraídas de múltiples cámaras a un espacio común en vista BEV, donde se realiza la segmentación semántica del mapa. La entrada son seis cámaras con tensores de 1×3×224×480 junto con las matrices intrínsecas y extrínsecas de cada cámara; la salida es un mapa de segmentación en vista BEV.

La información disponible no detalla el número de parámetros, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se describe ninguna innovación técnica más allá de la propia proyección cross-view. La exportación a ONNX se realizó desde la definición del modelo `cvt` incluida en `qai-hub-models` 0.66.0.

## Capacidades

- Segmentación semántica de mapas en vista BEV a partir de seis cámaras.
- Fusión de información multi-cámara mediante atención cross-view.
- Uso de calibración de cámara (intrínsecos y extrínsecos) como entrada del modelo.
- Ejecución en hardware de borde Qualcomm mediante el runtime QNN.
- No se documentan capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso ni procesamiento de audio.
- Capacidades multilingües: no disponibles (modelo puramente visual).

## Casos de uso

- Percepción BEV en vehículos autónomos o ADAS de bajo consumo: el modelo transforma seis cámaras en un mapa de segmentación BEV, adecuado para planificación de trayectorias en plataformas embebidas con QCS6490.
- Robots móviles con múltiples cámaras: la proyección a vista cenital facilita la navegación y la evitación de obstáculos en entornos estructurados.
- Sistemas de aparcamiento automatizado: el mapa BEV permite identificar plazas, carriles y obstáculos alrededor del vehículo a partir de las cámaras existentes.
- Vigilancia y monitorización de áreas: la segmentación BEV multi-cámara puede emplearse para construir una representación unificada del espacio observado por varias cámaras fijas.
- Prototipado en kits de visión Qualcomm: útil para validar pipelines de percepción en el Dragonwing RB3 Gen 2 Vision Kit antes de portar a hardware superior.
- Investigación en percepción multi-cámara: la medición publicada sirve como referencia de latencia para comparar variantes de CVT o de otras arquitecturas BEV en el mismo SoC.
- Integración en pipelines de robótica industrial: la salida BEV puede alimentar módulos de detección de zonas libres u ocupadas en almacenes automatizados.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Tiempo de inferencia estimado | 1.404,2 ms (1.404.228 µs) |
| Entrada | 6 cámaras × (1×3×224×480) + intrínsecos/extrínsecos |
| Salida | Mapa de segmentación en vista BEV |
| Dispositivo | Dragonwing RB3 Gen 2 Vision Kit (QCS6490) |
| Runtime | QNN |
| Precisión | fp32 ONNX, opciones por defecto de AI Hub |
| Fecha de medición | 2026-11-25 |
| Job de compilación | jgl90dqmg |
| Job de perfilado | jpe0rqnvg |

No se han publicado resultados de benchmarks de calidad (mIoU, precisión de segmentación) en la información disponible. La cifra de 1.404,2 ms es una estimación por grafo del perfilador de Qualcomm AI Hub, no una latencia extremo a extremo.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo se ejecuta en un SoC con memoria unificada, no en una GPU discreta.
- Hardware objetivo: Qualcomm QCS6490 (Dragonwing RB3 Gen 2 Vision Kit).
- GPU recomendadas: no aplica; para el hardware de referencia se usa el runtime QNN.
- ¿Cabe en GPU de consumo? No disponible; no se documenta despliegue en GPU de escritorio.
- Opciones de despliegue: Qualcomm AI Hub (compilación y perfilado), runtime QNN; exportación desde `qai-hub-models` 0.66.0.
- Latencia y throughput: 1.404,2 ms por inferencia estimada en el QCS6490; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CVT (anguoyang/cvt-qcs6490) | no disponible | no aplica | 1.404,2 ms en QCS6490 | MIT (upstream) | Solo medición; sin pesos |
| Otras arquitecturas BEV (p. ej. BEVFormer, Lift-Splat-Shoot) | no disponible | no aplica | no disponible en QCS6490 | variable | no disponible |

No se dispone de datos comparativos de otros modelos BEV medidos en el mismo SoC en la información proporcionada.

## Limitaciones y advertencias

- La ficha no publica pesos ni artefactos compilados; solo contiene números de medición y metodología.
- La latencia de 1.404,2 ms corresponde a una estimación por grafo del perfilador, no a la latencia real de una aplicación completa.
- No se documentan sesgos, tasas de alucinación ni limitaciones de idioma porque el modelo es puramente visual.
- La licencia MIT se refiere al modelo upstream; conviene verificar las condiciones de uso comercial de los pesos originales de CVT.
- El rendimiento está medido únicamente en el QCS6490 con opciones por defecto; no hay datos para otras plataformas ni para configuraciones cuantizadas.
- No se han publicado métricas de calidad de segmentación (mIoU u otras), por lo que no es posible evaluar la precisión del modelo a partir de esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/anguoyang/cvt-qcs6490
- Repositorio qcs-model-zoo: https://github.com/anguoyang/qcs-model-zoo
- Repositorio qcs-bench: https://github.com/anguoyang/qcs-bench
- Solicitudes de evaluación: https://forwarddeployedge.com/solutions/evaluation/
