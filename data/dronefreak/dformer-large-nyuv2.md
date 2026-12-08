# dronefreak/dformer-large-nyuv2

## Resumen

DFormer-L es un modelo de segmentación semántica RGB-D diseñado para comprensión de escenas interiores. Lo desarrollan Bowen Yin, Xuying Zhang, Zhong-Yu Li, Li Liu, Ming-Ming Cheng y Qibin Hou, del grupo VCIP de la Universidad de Nankai, y se presentó en ICLR 2024 con el artículo "DFormer: Rethinking RGBD Representation Learning for Semantic Segmentation". El modelo combina un codificador preentrenado con información de profundidad (RGB-D sobre ImageNet-1K) y un decodificador ligero para producir mapas de segmentación densa a partir de pares imagen RGB + mapa de profundidad.

La ficha que nos ocupa corresponde a un espejo no oficial publicado por el usuario dronefreak en Hugging Face, que redistribuye los pesos originales sin modificarlos y añade una copia en `model.safetensors` y un `config.json`. Con 39,0 millones de parámetros, es un modelo compacto orientado a inferencia eficiente en entornos con recursos limitados, no un modelo de lenguaje generativo: su única tarea es la segmentación semántica de interiores.

Es relevante ahora porque la segmentación RGB-D sigue siendo una pieza clave en robótica móvil, realidad aumentada y análisis de interiores, y este checkpoint ofrece un punto de partida con licencia MIT y pesos verificables. El mirror reporta un mIoU de 57,2 en NYUv2 a escala única, según los resultados publicados por los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFormer (codificador RGB-D + decodificador ligero, tipo transformer) |
| Parametros totales | 39.037.928 (39,0 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | `.pth` (checkpoint original), `model.safetensors` (solo pesos), `.pth.tar` (codificador preentrenado) |

## Arquitectura y entrenamiento

DFormer es un transformer específicamente adaptado a la modalidad RGB-D. El codificador se preentrena sobre ImageNet-1K incorporando el canal de profundidad, de modo que aprende representaciones conjuntas de apariencia y geometría antes del ajuste fino para segmentación. Sobre ese codificador se acopla un decodificador ligero que produce la máscara semántica densa. El checkpoint aquí descrito corresponde a la variante Large ajustada sobre NYUv2, el conjunto de referencia de escenas interiores con pares RGB-D y anotaciones por píxel.

El mirror no aporta detalles adicionales sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RL o preferencias (no aplica a una tarea de segmentación). La innovación principal del trabajo original es precisamente el preentrenamiento con profundidad como señal auxiliar, que el artículo plantea como una reconsideración del aprendizaje de representaciones RGB-D frente a enfoques que tratan la profundidad como un canal adicional sin más. Los pesos del codificador preentrenado se incluyen en `pretrained/DFormer_Large.pth.tar`.

## Capacidades

- Segmentación semántica densa por píxel sobre pares RGB + profundidad.
- Comprensión de escenas interiores: suelo, paredes, muebles, objetos y clases de NYUv2.
- Fusión multimodal RGB-D en el codificador, con representaciones enriquecidas por geometría.
- Inferencia sobre imágenes individuales o flujos de vídeo (la demo del repositorio muestra predicciones por fotograma).
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general ni audio; su única entrada es imagen + profundidad.

## Casos de uso

- Robótica móvil de interior: el modelo etiqueta suelo, paredes y obstáculos a partir de RGB-D en tiempo real, lo que permite planificación de navegación y evitación de colisiones con un coste computacional bajo (39 M de parámetros).
- Realidad aumentada: segmentar la escena para anclar objetos virtuales sobre superficies reales (mesas, suelos) usando la profundidad como pista geométrica.
- Análisis de interiores y domótica: inventariar muebles y superficies en imágenes de viviendas para aplicaciones de tasación, reforma o asistencia.
- Reconstrucción 3D asistida: etiquetar nubes de puntos o mapas de profundidad con clases semánticas antes de fusionarlas en un modelo tridimensional.
- Automoción y ADAS de bajo coste: segmentación de escenas en cabinas o entornos controlados donde se dispone de cámara RGB y sensor de profundidad.
- Investigación en visión por computador: servir como baseline reproducible para comparar métodos de segmentación RGB-D, con pesos en safetensors y licencia permisiva.
- Preetiquetado en pipelines de anotación: generar máscaras iniciales que un humano revisa, reduciendo el coste de etiquetado en datasets de interiores.

## Benchmarks y rendimiento

Los únicos datos disponibles son los reportados por los autores originales en la model card del mirror:

| Metrica | Valor |
|---|---|
| mIoU en NYUv2 (escala única) | 57,2 |

No se han publicado en la información disponible resultados de otros benchmarks (por ejemplo, comparativas con otras arquitecturas o métricas por clase). No se inventan cifras adicionales.

## Requisitos de hardware

- VRAM estimada: con 39 M de parámetros en fp32, los pesos ocupan aproximadamente 156 MB; la activación para una imagen de resolución típica de NYUv2 (640x480) añade un consumo moderado, por lo que cabe holgadamente en GPUs de 4-8 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para lotes grandes o vídeo en tiempo real, A100 o H100 no son necesarias pero ofrecen mayor throughput.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU con al menos 2-4 GB de VRAM.
- Opciones de despliegue: el código oficial (repositorio VCIP-RGBD/DFormer) es la vía principal; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que están orientadas a modelos de lenguaje. Es posible exportar a ONNX o TensorRT con trabajo adicional no documentado en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mIoU NYUv2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFormer-L (este) | 39,0 M | RGB + profundidad | 57,2 | MIT | Hugging Face (mirror) y repo oficial |
| Otras variantes DFormer (S/B) | no disponible | RGB + profundidad | no disponible | MIT | repo oficial |
| Alternativas RGB-D de la misma categoría | no disponible | RGB + profundidad | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos verificables de modelos comparables (por ejemplo, variantes de la familia DFormer o métodos RGB-D alternativos) para construir una comparativa con cifras. Se indica "no disponible" en lugar de estimar valores.

## Limitaciones y advertencias

- Es un mirror no oficial: los pesos se redistribuyen sin cambios, pero el mantenimiento y el soporte dependen del usuario dronefreak, no de los autores originales.
- El mIoU de 57,2 corresponde a NYUv2 a escala única; el rendimiento en otros dominios (exteriores, otras cámaras, otras resoluciones de profundidad) puede degradarse y no está documentado.
- Requiere entrada RGB-D: sin un mapa de profundidad fiable, el modelo no puede explotar su ventaja principal y su precisión caerá.
- No es un modelo de lenguaje: no genera texto, no razona y no admite instrucciones en lenguaje natural; usarlo fuera de la segmentación semántica no tiene sentido.
- Riesgo de errores por píxel en clases poco representadas o en condiciones de iluminación adversas; conviene validar por clase antes de producción.
- Licencia MIT permisiva para uso comercial, pero se recomienda citar el trabajo original y revisar los términos del dataset NYUv2 para usos derivados.
- El checkpoint original `.pth.tar` del codificador almacena argumentos de entrenamiento y requiere `weights_only=False` al cargarse, lo que implica un riesgo de seguridad si el archivo no es de confianza; el `model.safetensors` evita ese problema para los pesos principales.
- La fecha de creación del repositorio (2026-11-22) y el reducido número de descargas (46) sugieren un artefacto reciente y poco validado por la comunidad; conviene verificar la integridad de los pesos antes de usarlos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/dformer-large-nyuv2
- Repositorio oficial: https://github.com/VCIP-RGBD/DFormer
- Paper (arXiv): https://arxiv.org/abs/2309.09668
- Dataset NYUv2 (mirror): https://huggingface.co/datasets/dronefreak/NYUv2
