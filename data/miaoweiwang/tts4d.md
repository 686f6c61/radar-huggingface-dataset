# miaoweiwang/TTS4D

## Resumen

TTS4D es un modelo de síntesis de vistas novedosas en 4D (novel-view synthesis) que, a partir de imágenes de entrada con pose conocida, renderiza una escena dinámica desde cualquier cámara y cualquier instante temporal, produciendo además un mapa de incertidumbre por píxel. Lo desarrollan Miaowei Wang, Zhi Cao, Jingwei Xu, Oisin Mac Aodha y Amir Vaxman, y se publica bajo licencia MIT con pesos en formato safetensors de 313 millones de parámetros en float32.

El modelo se apoya en capas Test-Time Solver (TTS) que escriben todos los tokens de entrada en un único fast weight por capa en forma cerrada, con memoria de tamaño fijo e invarianza al orden. La posterior del solver proporciona la incertidumbre epistémica, mientras que una pequeña cabeza añade la componente aleatoria. Es relevante porque combina inferencia feed-forward con estimación de incertidumbre explícita, algo poco habitual en modelos de renderizado neuronal de escenas dinámicas.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red feed-forward con capas Test-Time Solver (TTS) que escriben los tokens de entrada en un fast weight por capa en forma cerrada; cabeza adicional para incertidumbre aleatoria |
| Parámetros totales | 313 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible; pesos publicados en float32 |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | MIT |
| Formato de pesos | safetensors (`tts4d.safetensors`, EMA, float32) y configuración `tts4d.json` |

## Arquitectura y entrenamiento

La arquitectura es un modelo feed-forward de síntesis de vistas novedosas 4D. Sus capas Test-Time Solver escriben todos los tokens de entrada en un único fast weight por capa resuelto en forma cerrada, lo que da una memoria de tamaño fijo e invarianza al orden de los tokens. La posterior del solver se interpreta como incertidumbre epistémica y una cabeza pequeña estima la incertidumbre aleatoria, de modo que el modelo devuelve por cada píxel renderizado un valor de incertidumbre junto al color.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO; esa información no está disponible en el material proporcionado. Los pesos publicados corresponden a una media móvil exponencial (EMA) del modelo.

## Capacidades

- Renderizado de escenas dinámicas desde cámaras y tiempos arbitrarios a partir de imágenes de entrada con pose conocida.
- Estimación de incertidumbre por píxel, separando componente epistémica (posterior del solver) y aleatoria (cabeza dedicada).
- Memoria de tamaño fijo e invarianza al orden de los tokens de entrada, lo que facilita procesar conjuntos variables de vistas.
- Inferencia feed-forward en una pasada de codificación seguida de renderizado de vistas objetivo.
- No dispone de generación de texto, tool calling, capacidades de agente ni soporte multilingüe, al ser un modelo puramente visual.

## Casos de uso

- Reconstrucción de escenas dinámicas para investigación en visión por computador: el modelo permite renderizar vistas intermedias de una escena en movimiento a partir de un conjunto de imágenes con pose, útil para evaluar métodos de NVS 4D.
- Filtrado de calidad en pipelines de captura: el mapa de incertidumbre por píxel permite descartar regiones o vistas con baja fiabilidad antes de alimentar un reconstrucción posterior.
- Generación de datos sintéticos para entrenamiento: renderizando la misma escena desde múltiples cámaras y tiempos se obtienen pares de imágenes y poses para aumentar datasets de percepción dinámica.
- Prototipado de efectos de cámara virtual en vídeo: dado un conjunto de frames con pose, el modelo puede interpolar nuevas trayectorias de cámara sin necesidad de un renderizador gráfico completo.
- Análisis de incertidumbre en entornos con oclusiones: la componente epistémica señala regiones poco observadas en las entradas, lo que ayuda a decidir si se necesitan más vistas.
- Investigación en calibración de modelos generativos visuales: al separar incertidumbre epistémica y aleatoria, sirve como banco de pruebas para métodos de cuantificación de incertidumbre en NVS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 ocupan aproximadamente 1,3 GB (313 M de parámetros), por lo que el modelo cabe holgadamente en GPUs consumer; la memoria adicional depende del número de vistas de entrada y de la resolución de renderizado, dato no disponible.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente para inferencia en float32; no se especifican GPUs de referencia en la documentación.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas como RTX 3060, RTX 4070 o superiores, aunque no se confirma en la model card.
- Opciones de despliegue: el código de referencia usa PyTorch con `from_pretrained(device="cuda")`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni resultados de benchmarks frente a alternativas de síntesis de vistas novedosas 4D.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de robustez en la model card.
- El modelo puede producir renderizados plausibles pero incorrectos en regiones con poca cobertura de las vistas de entrada; la incertidumbre por píxel mitiga pero no elimina este riesgo.
- No se especifican limitaciones de resolución, número máximo de vistas de entrada ni rango temporal soportado.
- La licencia MIT permite uso comercial, pero el código y los pesos se distribuyen sin garantías y con documentación limitada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- El formato de escena (`scene.npz`) y el flujo de inferencia requieren clonar el repositorio de código; no hay integración con librerías estándar de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/miaoweiwang/TTS4D
- Paper: https://arxiv.org/abs/2611.39124
- Project page: https://wangmiaowei.github.io/TTS4D/
- Código: https://github.com/wangmiaowei/TTS4D
