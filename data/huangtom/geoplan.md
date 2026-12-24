# huangtom/geoplan

## Resumen

GeoPlan es un modelo de planificación de trayectorias para conducción autónoma que adapta el modelo fundacional geométrico (GFM) VGGT-Ω a un planificador end-to-end. Lo desarrolla el autor identificado en Hugging Face como huangtom, y el repositorio ocupa 9,4 GB con pesos en formato PyTorch (`.pt`). El enfoque evita añadir una cabeza de planificación específica: reutiliza el procesamiento entre fotogramas y la predicción de poses de cámara del GFM para generar trayectorias futuras.

La idea central es introducir prompts aprendibles como marcadores de posición para fotogramas futuros, de modo que el propio GFM prediga las poses de cámara correspondientes; tras recuperación de escala y transformación de coordenadas, esas poses constituyen la trayectoria planificada. La compatibilidad arquitectónica con el GFM original permite además auto-destilación privilegiada a partir de las reconstrucciones de fotogramas futuros, lo que mejora la planificación y habilita el preentrenamiento con vídeo de conducción en exterior sin poses etiquetadas.

Es relevante porque demuestra que un modelo fundacional geométrico puede convertirse en planificador sin diseño específico de cabeza, con buena eficiencia de etiquetas y escalado favorable con datos de vídeo. El autor publica dos checkpoints: el planificador base preentrenado con 600 horas de vídeo OpenDV y ajustado en NAVSIM, y una variante con scorer de trayectorias añadido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional geométrico (VGGT-Ω) adaptado a planificador; sin cabeza de planificación adicional |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (en el repositorio); la model card indica "To be determined" |
| Formato de pesos | PyTorch (`.pt`); repo de 9,4 GB |

## Arquitectura y entrenamiento

GeoPlan parte de VGGT-Ω, un modelo fundacional geométrico que procesa múltiples fotogramas y predice poses de cámara. En lugar de añadir una cabeza de planificación, se insertan prompts aprendibles que actúan como marcadores de posición de fotogramas futuros; el GFM predice las poses de cámara de esos fotogramas virtuales, y tras recuperación de escala y transformación de coordenadas se obtiene la trayectoria planificada. La compatibilidad con la arquitectura original permite auto-destilación privilegiada: las reconstrucciones de fotogramas futuros del propio modelo sirven como señal de supervisión, lo que mejora la planificación y permite preentrenar con vídeo de conducción en exterior sin poses.

El preentrenamiento usa 600 horas de vídeo OpenDV y el ajuste se realiza en NAVSIM. El checkpoint `geoplan_score_opendv600h_score.pt` añade un scorer de trayectorias sobre el mismo planificador. No se dispone de datos sobre número total de tokens, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Planificación de trayectorias futuras en entornos de conducción a partir de secuencias de imagen.
- Predicción de poses de cámara entre fotogramas mediante el GFM subyacente.
- Procesamiento multi-fotograma (cross-frame) heredado de VGGT-Ω.
- Auto-destilación privilegiada para aprovechar reconstrucciones de fotogramas futuros como supervisión.
- Preentrenamiento con vídeo sin poses etiquetadas (in-the-wild driving videos).
- Variante con scorer de trayectorias para puntuar y seleccionar candidatas.
- No se documentan capacidades de generación de texto, tool calling, agentes ni multilingüismo.

## Casos de uso

- Planificación en conducción autónoma en lazo abierto: evaluar trayectorias predichas frente a las humanas en benchmarks como NAVSIM, aprovechando el ajuste específico del checkpoint publicado.
- Planificación en lazo cerrado: integrar el modelo en un simulador de conducción para generar trayectorias paso a paso y medir comportamiento bajo retroalimentación del entorno.
- Preentrenamiento con vídeo sin etiquetas: usar grandes volúmenes de vídeo de conducción en exterior para escalar el modelo antes de ajustar con un presupuesto reducido de etiquetas de trayectoria.
- Selección de trayectorias con scorer: en la variante `_score`, puntuar múltiples trayectorias candidatas y elegir la de mayor puntuación en un pipeline de planificación.
- Investigación en modelos fundacionales geométricos: reutilizar el enfoque de prompts aprendibles como marcadores de fotogramas futuros para otras tareas que requieran predicción de poses.
- Destilación de reconstrucciones: emplear las reconstrucciones de fotogramas futuros del propio modelo como señal de supervisión para mejorar la planificación sin anotaciones adicionales.
- Evaluación de eficiencia de etiquetas: comparar curvas de rendimiento frente a presupuestos de etiquetas de trayectoria para estudiar el escalado con datos de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona experimentos en benchmarks de lazo abierto y lazo cerrado (incluido NAVSIM) con rendimiento competitivo, pero no incluye cifras numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 9,4 GB, lo que da una cota inferior aproximada del tamaño de los pesos en precisión de almacenamiento, pero no se especifica la precisión ni el pico de memoria en inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: los checkpoints están en PyTorch (`.pt`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa cuantitativa. Como referencia cualitativa, GeoPlan se sitúa frente a planificadores de conducción end-to-end convencionales (con cabeza de planificación dedicada) y frente al propio GFM VGGT-Ω sin adaptación a planificación; sin embargo, no hay cifras de parámetros, contexto ni rendimiento publicadas en la información disponible para construir una tabla.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GeoPlan | no disponible | no disponible | no disponible (competitivo en lazo abierto/cerrado según model card) | Apache 2.0 en repo; model card "To be determined" | Hugging Face (huangtom/geoplan) |
| VGGT-Ω | no disponible | no disponible | no disponible | no disponible | no disponible |
| Planificadores end-to-end en NAVSIM | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card indica que la licencia está "To be determined", en contradicción con la etiqueta Apache 2.0 del repositorio; conviene aclararlo antes de uso comercial.
- No se documentan sesgos conocidos, pero el modelo se entrena con vídeo de conducción en exterior (OpenDV) y NAVSIM, por lo que su generalización a otros dominios o condiciones no está avalada en la información disponible.
- Riesgo de alucinación en el sentido de trayectorias plausibles pero incorrectas: no hay datos sobre calibración ni tasas de error.
- No se especifican limitaciones de contexto, idioma ni condiciones de iluminación o clima.
- El repositorio tiene 0 descargas y 0 likes, y no hay pipeline declarado; el modelo parece estar en fase inicial de publicación.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar un despliegue en producción.
- Los pesos están en `.pt` sin cuantizaciones publicadas, lo que puede limitar el despliegue en hardware de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/huangtom/geoplan
- Project page: https://tzmhuang.github.io/geoplan
- Checkpoints citados: `geoplan_score_opendv600h.pt` y `geoplan_score_opendv600h_score.pt` (en el repositorio de Hugging Face)
