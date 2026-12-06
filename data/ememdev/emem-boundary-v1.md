# ememdev/emem-boundary-v1

## Resumen

emem-boundary-v1 es un artefacto de investigación publicado por el usuario ememdev en Hugging Face. No es un modelo de lenguaje ni un modelo fundacional al uso: es un conjunto de dos pequeñas redes neuronales entrenadas desde cero para delimitar contornos de parcelas agrícolas a partir de imágenes satelitales Sentinel-2 L2A y de las predicciones del conjunto de datos Fields of The World segunda edición (FTW 2e). El modelo dibuja contornos de parcelas dentro de una ventana de 1.280 m y está pensado para que otros investigadores puedan inspeccionar y reutilizar los pesos.

El repositorio contiene dos ficheros de pesos en formato safetensors: `net_b.safetensors`, una red de segmentación de bordes a 2,5 m de resolución con 408.441 parámetros que acepta 12 canales Sentinel-2 y 4 canales FTW, y `p_rlvr_s1.safetensors`, una política de fusión de 1.767 parámetros entrenada por recompensa sobre escenas sintéticas. Ambos se entrenaron exclusivamente con escenas sintéticas, sin datos de ningún socio.

La relevancia de este artefacto es metodológica más que de producto: el autor documenta de forma explícita que no existe una métrica de validación retenida, que la política de fusión no aportó mejoras y que los ajustes finos posteriores empeoraron el resultado. Es un ejemplo de publicación transparente de resultados negativos y de pesos reutilizables en teledetección agrícola, con licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Dos redes neuronales pequeñas (red de segmentación de bordes y política de fusión); arquitectura interna no detallada |
| Parámetros totales | 408.441 (net_b) + 1.767 (p_rlvr_s1) = 410.208 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de ventana de 1.280 m) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Resolución de salida | 2,5 m (campo de bordes de net_b) |
| Canales de entrada | 12 Sentinel-2 + 4 FTW (net_b) |
| Ventana de inferencia | 1.280 m |

## Arquitectura y entrenamiento

El artefacto agrupa dos componentes independientes. `net_b` es una red de segmentación de bordes que opera a 2,5 m de resolución y consume 12 canales de Sentinel-2 L2A junto con 4 canales derivados de las predicciones FTW 2e, produciendo un campo de bordes que delimita parcelas. `p_rlvr_s1` es una política de fusión de muy pequeño tamaño (1.767 parámetros) entrenada mediante recompensa sobre escenas sintéticas para decidir cómo combinar las detecciones de bordes.

El entrenamiento se realizó íntegramente con escenas sintéticas. La mezcla de tamaños de parcela de esas escenas se derivó de los recuentos de tamaños de un conjunto público de contornos dibujados a mano de la India (Wang, Waldner y Lobell 2022, CC BY 4.0). El autor señala una innovación metodológica negativa relevante: la política de fusión, aunque entrenada por recompensa, en realidad constituye una forma de supervisión (la verdad sintética es una etiqueta) y nunca superó a la rama supervisada. Además, tres ajustes finos posteriores de `net_b` (entre ellos una pérdida ponderada por tamaño y escenas sintéticas pequeñas) fusionaron más parcelas pequeñas que el `net_b` original, por lo que se mantuvo este último. Los pesos se convirtieron desde los checkpoints de entrenamiento con `weights_only=True` y se verificó la igualdad de todos los tensores.

## Capacidades

- Delimitación de contornos de parcelas agrícolas en imágenes Sentinel-2 L2A dentro de una ventana de 1.280 m.
- Segmentación de bordes a 2,5 m de resolución mediante `net_b`.
- Integración de predicciones externas de FTW 2e como canales de entrada adicionales.
- Fusión opcional de detecciones mediante la política `p_rlvr_s1` (aunque el autor recomienda no usarla).
- Configuración sugerida por el autor: `net_b`, suavizado 0,4, sin fusión, `fill_holes` 0,1.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües; es un modelo puramente de visión por satélite.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Investigación en delimitación de parcelas: servir como línea base reproducible para comparar nuevos métodos de segmentación de bordes agrícolas, dado que los pesos son inspeccionables y la licencia es permisiva.
- Auditoría de metodologías de teledetección: el artefacto documenta resultados negativos (política de fusión sin mejora, ajustes finos peores) útiles para que otros equipos eviten enfoques similares.
- Prototipado de cartografía agrícola en regiones con parcelas pequeñas: con la configuración sugerida (sin fusión, suavizado 0,4) puede generar contornos preliminares que luego se validen manualmente.
- Evaluación comparativa frente a FTW 2e: al aceptar canales FTW como entrada, permite estudiar cómo se complementan ambas fuentes de contornos.
- Docencia y formación en teledetección: ejemplo compacto (410.208 parámetros en total) para ilustrar pipelines de segmentación con Sentinel-2 y entrenamiento sintético.
- Estudio de tamaños de parcela: la mezcla sintética derivada de recuentos de la India permite experimentar con distribuciones realistas de tamaños de explotación.
- Integración en flujos de anotación asistida: generar contornos candidatos que un operador revise, siempre con verificación propia dado que no hay métrica de validación retenida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor proporciona únicamente cifras de concordancia con los contornos de un socio sobre tres cajas de laboratorio que también sirvieron para elegir las ramas; no son métricas de precisión:

| Rama | Coincidentes | Perdidos | Fusionados | Divididos | Parcelas |
|---|---|---|---|---|---|
| 1 (net_b con política de fusión) | 0,321 | 0,034 | 0,182 | 0,315 | 1.614 |
| 2 (net_b sin fusión) | 0,135 | 0,034 | 0,074 | 0,603 | 3.081 |

Además, con la configuración sugerida (net_b, suavizado 0,4, sin fusión, fill_holes 0,1) sobre 12 cajas independientes de un distrito del norte de la India, se alcanzó una concordancia del 36-37 % de contornos frente al 35 % de la rama 1, con unos 10 puntos menos de fusión. El autor insiste en que son cifras de concordancia, no de precisión.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 410.208 parámetros en total, los pesos en fp32 ocupan aproximadamente 1,6 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; una RTX 3060 o superior es más que suficiente. No requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier modelo actual e incluso en hardware de gama baja.
- Opciones de despliegue: el repositorio solo contiene pesos safetensors y no incluye código de ejecución; sería necesario implementar el pipeline de inferencia en PyTorch. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (delimitación de parcelas con Sentinel-2) con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa. El propio autor advierte que ningún conjunto de la línea FTW puede evaluar este modelo de forma independiente, ya que FTW 2e es a la vez entrada y, en parte, entrenamiento sobre contornos dibujados a mano de la India.

## Limitaciones y advertencias

- No existe una puntuación de validación retenida: la evaluación prevista sobre ventanas dibujadas a mano nunca se ejecutó.
- Las cifras de desarrollo miden concordancia con los contornos de un único socio, no precisión, y las cajas usadas para medir también sirvieron para elegir las ramas.
- Las parcelas menores de 0,1 ha suelen unirse con una vecina.
- A 10 m de resolución, las parcelas pequeñas y los linderos estrechos quedan por debajo de lo que resuelve la imagen.
- FTW 2e es simultáneamente entrada y parte del entrenamiento sobre contornos de la India, por lo que ningún conjunto de la línea FTW puede juzgar el modelo de forma independiente.
- La política de fusión no aportó mejoras y el autor recomienda no usarla.
- Los ajustes finos posteriores de net_b fueron peores; se mantiene el modelo original.
- Es un artefacto de investigación, no un producto: no debe usarse para tomar decisiones sobre parcelas reales sin verificación propia.
- Licencia Apache-2.0 para los pesos, pero los datos de entrada tienen sus propios términos: Sentinel-2 L2A es de Copernicus (gratuito y abierto) y FTW 2e es CC BY 4.0 con atribución obligatoria.
- El repositorio no incluye código de ejecución, solo pesos.
- No se documentan sesgos demográficos ni de otro tipo, pero la mezcla sintética se basó en recuentos de tamaños de un conjunto de la India, lo que puede limitar la generalización a otras regiones.

## Enlaces

- Hugging Face: https://huggingface.co/ememdev/emem-boundary-v1
- Fields of The World (FTW 2e): no disponible en la información proporcionada
- Referencia de datos de tamaños de parcela: Wang, Waldner y Lobell 2022 (CC BY 4.0); no se incluye URL en la información disponible
- Sentinel-2 L2A (Copernicus): no disponible en la información proporcionada
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada
