# carlanomaly/mask4former-carla-lidar

## Resumen

Mask4Former para CARLA LiDAR es un modelo de segmentación panóptica de nubes de puntos LiDAR desarrollado por carlanomaly, entrenado desde cero sobre el conjunto de datos sintéticos CarlAnomaly generado con el simulador CARLA 0.9.14. Su función es asignar a cada punto de una escaneo LiDAR una de 26 clases semánticas y, para las clases de objeto (vehículos, peatones, ciclistas, etc.), un identificador de instancia, además de una puntuación de confianza panóptica.

El modelo emplea la arquitectura Mask4Former con un backbone de convolución dispersa Res16UNet34C y aproximadamente 40 millones de parámetros (39.657.057 según los metadatos del Hub). Acepta como entrada un escaneo LiDAR (coordenadas xyz y el coseno del ángulo de incidencia) o dos escaneos separados 0,3 segundos con sus poses, lo que permite explotar información temporal. Está pensado para conducción autónoma y percepción 3D, y resulta relevante porque combina segmentación semántica e instancias en un único modelo con licencia permisiva CC BY 4.0 y pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mask4Former con backbone Res16UNet34C de convolución dispersa |
| Parametros totales | 39.657.057 (aproximadamente 40M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de nube de puntos, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de percepción 3D, no lingüístico) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Mask4Former, un enfoque de segmentación panóptica de nubes de puntos basado en transformers que opera sobre características extraídas por un backbone de convolución dispersa Res16UNet34C. Mask4Former predice máscaras de instancia y clases semánticas mediante un mecanismo de atención sobre puntos, y en inferencia muestrea puntos de forma aleatoria (con `seed=0` por defecto para reproducibilidad). El modelo fue entrenado desde cero sobre el split de entrenamiento de CarlAnomaly, con LiDAR semántico de 64 canales, alcance de 120 m, campo de visión de -16° a 14° y montaje a 1,8 m, generado con CARLA 0.9.14.

El entrenamiento utiliza escaneos individuales y pares de escaneos separados 0,3 s fusionados en coordenadas de mundo. El modelo también incorpora un `InstanceTracker` que mantiene identificadores de instancia estables entre ventanas que comparten un escaneo, emparejando por IoU de puntos superior a 0,5. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Segmentación semántica de nubes de puntos LiDAR en 26 clases (objetos y fondo).
- Segmentación de instancias para las clases de objeto (ids 0-8: semáforo, peatón, ciclista, coche, camión, autobús, tren, etc.).
- Salida de confianza panóptica por punto en el rango [0, 1].
- Procesamiento de escaneos individuales o de pares de escaneos separados 0,3 s con poses de sensor a mundo.
- Seguimiento de instancias entre escaneos mediante `InstanceTracker`.
- Estimación automática del coseno del ángulo de incidencia a partir de normales de superficie si no se proporciona.
- Conversión directa desde sensores CARLA (`sensor.lidar.ray_cast_semantic`) con inversión del eje y.
- Soporte de tool calling / function calling: no aplica (modelo de percepción 3D).
- Capacidades multilingües: no aplica.
- Capacidades especiales: inferencia determinista con `seed=0`, soporte de tracking temporal y salida con etiquetas CARLA equivalentes.

## Casos de uso

- Percepción 3D en conducción autónoma simulada: el modelo segmenta cada escaneo LiDAR del simulador CARLA en 26 clases y asigna instancias a objetos, lo que permite entrenar y validar pipelines de percepción en entornos sintéticos antes de transferir a datos reales.
- Etiquetado automático de datos LiDAR: con 83,3 mIoU y 59,8 PQ en escaneos individuales, el modelo puede preetiquetar nubes de puntos de forma automática y reducir el coste de anotación manual en proyectos de percepción.
- Seguimiento de objetos en el tiempo: usando pares de escaneos separados 0,3 s y el `InstanceTracker`, se pueden mantener identificadores estables de vehículos y peatones a lo largo de una secuencia, lo que sirve para análisis de trayectorias y predicción de movimiento.
- Validación de sensores y calibración: al aceptar el coseno del ángulo de incidencia y estimarlo a partir de normales si falta, el modelo permite evaluar la calidad de la nube de puntos y detectar anomalías en la calibración del LiDAR.
- Generación de datos de entrenamiento para modelos de percepción: las salidas panópticas (clase, instancia, confianza) pueden usarse como pseudoetiquetas para entrenar modelos más ligeros o para aumentar datasets reales con datos sintéticos de CARLA.
- Investigación en segmentación panóptica 3D: el modelo sirve como línea base reproducible (licencia CC BY 4.0, pesos safetensors) para comparar arquitecturas Mask4Former y variantes de convolución dispersa en nubes de puntos.
- Integración en pipelines de simulación: mediante la función `from_carla`, se puede conectar directamente a un sensor `sensor.lidar.ray_cast_semantic` en vivo y obtener segmentación en tiempo de simulación para pruebas de sistemas ADAS.

## Benchmarks y rendimiento

| Metrica | Valor | Condicion |
|---|---|---|
| mIoU | 83,3 | Escaneos individuales, drives de test held-out |
| PQ | 59,8 | Escaneos individuales, drives de test held-out |
| LSTQ | 72,9 | Dos escaneos + InstanceTracker |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con aproximadamente 40M de parámetros y pesos en safetensors (tamaño del repo 0,2 GB), la inferencia cabe holgadamente en GPUs consumer de gama media-alta.
- GPU recomendadas: NVIDIA GPU con soporte CUDA (requisito explícito del autor); el modelo se ejecuta con `.cuda()`. No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU consumer: sí, por el tamaño reducido de parámetros y pesos; se requiere una GPU NVIDIA con CUDA compatible con spconv 2.x.
- Opciones de despliegue: librería `transformers` con `trust_remote_code=True`, spconv 2.x (por ejemplo `spconv-cu124`) y `fpsample`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo se basa en Mask4Former (repositorio de referencia en GitHub) y se entrena sobre CarlAnomaly, pero no se incluyen métricas de otras alternativas para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos de CARLA 0.9.14; el rendimiento en nubes de puntos LiDAR reales no está documentado y puede degradarse por la brecha de dominio.
- No se entrenó con las clases `unlabeled`, `sky` y `other` de CARLA, por lo que esos puntos no se clasifican correctamente.
- Los identificadores de instancia se numeran por llamada: el mismo objeto recibe un id distinto en el siguiente escaneo salvo que se use `InstanceTracker`.
- La inferencia de Mask4Former muestrea puntos de forma aleatoria; sin fijar `seed=0` los resultados no son reproducibles.
- Requiere GPU NVIDIA, spconv 2.x y `fpsample`; la estimación automática del coseno del ángulo de incidencia necesita scipy.
- Las coordenadas deben estar en el marco del sensor en metros, diestras (x adelante, y izquierda, z arriba), con el eje y negado respecto a CARLA; un uso incorrecto del convenio produce resultados erróneos.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero exige citar al autor y la licencia.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de falsos positivos o negativos en la clasificación de puntos y de errores en la asignación de instancias.
- No se dispone de información sobre sesgos específicos del dataset de entrenamiento más allá de su origen sintético.

## Enlaces

- Hugging Face: https://huggingface.co/carlanomaly/mask4former-carla-lidar
- CarlAnomaly: https://carlanomaly.de
- CARLA: https://carla.org
- Repositorio Mask4Former: https://github.com/YilmazKadir/Mask4Former
- spconv: https://github.com/traveller59/spconv
- Paper Mask4Former (arXiv:2102.12472): https://arxiv.org/abs/2102.12472
- Paper adicional (arXiv:2612.06583): https://arxiv.org/abs/2612.06583
