# berkimren/bee-pollen-grains-39-taxa-yolo26s-seg-640-v1

## Resumen

`bee-pollen-grains-39-taxa-yolo26s-seg-640-v1` es un modelo de segmentación de instancias basado en Ultralytics YOLO26S-SEG, entrenado específicamente para identificar y segmentar granos de polen en imágenes de microscopía óptica. Lo publica el usuario de Hugging Face `berkimren` y deriva de un ajuste fino desde pesos preentrenados en COCO, con entrada de 640 píxeles durante hasta 100 épocas de entrenamiento en una única GPU.

El modelo cubre 39 taxones de interés apícola recolectados en Grecia, una tarea de nicho con aplicaciones directas en melisopalinología: caracterización del origen floral de la miel, control de calidad, trazabilidad geográfica y estudios de biodiversidad de flora apícola mediterránea. La segmentación por instancia permite contar y localizar granos individuales en campos de microscopio con múltiples especies mezcladas, algo que una clasificación de imagen global no resolvería.

Es relevante ahora por su combinación de tamaño reducido (variante S de YOLO26, adecuada para despliegue en hardware modesto) y publicación abierta de pesos y dataset asociado (CC BY 4.0 en los datos), además de servir como línea base documentada para tareas de segmentación de alta densidad en microscopía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de detección y segmentación de instancias YOLO26S-SEG (Ultralytics YOLO26, variante S) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen de 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin salida lingüística) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | no especificado en la ficha (fichero `best.pt` de Ultralytics, PyTorch) |

## Arquitectura y entrenamiento

Se trata de un detector-segmentador YOLO26 en variante S (`yolo26s-seg`), ajustado desde pesos preentrenados en COCO. El objetivo declarado es la segmentación de instancias de granos de polen en imágenes de microscopio a resolución de entrada de 640 píxeles. El entrenamiento se realizó durante hasta 100 épocas en una sola GPU sobre la plataforma EVREN.

Los datos provienen del dataset `berkimren/bee-pollen-grains-39-taxa-yoloseg` (CC BY 4.0, DOI 10.5281/zenodo.10018087). El conjunto original tiene 3.424 imágenes, 5.300 polígonos y 39 taxones. El autor eliminó la clase *Cichorium intybus* porque sus 100 imágenes de entrenamiento eran idénticas byte a byte a las de *Chenopodium album*, y retiró las 8 imágenes de validación que la contenían. Se mantuvo el split original: 3.279 imágenes de entrenamiento y 145 de validación. Se advierte que las imágenes de validación contienen mezclas de especies y que en muchas imágenes de entrenamiento solo una parte de los granos está etiquetada. No se menciona en la información disponible el uso de RLHF, DPO ni innovaciones técnicas adicionales más allá de la propia arquitectura YOLO26.

## Capacidades

- Detección y segmentación de instancias de granos de polen para 39 taxones apícolas.
- Inferencia sobre imágenes de microscopio con entrada configurable (entrenado a 640 px).
- Salida con cajas delimitadoras y máscaras de instancia por objeto detectado.
- Exportable a los formatos que soporte Ultralytics (PyTorch `.pt`, y otros formatos vía exportación, aunque no constan explícitamente en la ficha).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades lingüísticas.
- No soporta texto, audio ni vídeo según la información disponible.

## Casos de uso

- **Análisis melisopalinológico de mieles**: el modelo detecta y segmenta granos individuales en preparaciones microscópicas, permitiendo calcular la frecuencia relativa de taxones y determinar el origen floral de una muestra para certificación o trazabilidad.
- **Control de calidad y detección de fraude en miel**: cuantificar la presencia de taxones esperados frente a los declarados en la etiqueta ayuda a detectar mezclas o sustituciones.
- **Monitorización de flora apícola regional**: análisis sistemático de muestras de polen en colmenas para estudiar floraciones, fenología y disponibilidad de recursos en una zona (en este caso, Grecia).
- **Estudios de biodiversidad y cambio climático**: el seguimiento periódico de composición de polen en colmenas o depósitos puede informar sobre cambios en comunidades vegetales.
- **Automatización de laboratorio en microscopía**: integrar el modelo en un pipeline de captura de imagen y análisis puede sustituir conteos manuales en tareas de alta repetición.
- **Apoyo a la investigación arqueopalinológica o paleopalinológica**: segmentación de granos en muestras históricas o sedimentarias para identificar taxones presentes.
- **Generación de anotaciones asistidas**: usar las predicciones como borrador para revisión humana en nuevos conjuntos de datos de microscopía.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por terceros):

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 49,4 % | 49,4 % |
| mAP@50-95 | 37,8 % | 36,2 % |
| Precisión | 43,4 % | 43,4 % |
| Recall | 49,1 % | 49,1 % |

Los valores de mAP@50 y mAP@50-95 reportados oficialmente en el model-index son 0,49379 (box mAP@50) y 0,37769 (box mAP@50-95).

Desglose por clase (extracto de los resultados reportados, AP@50):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Pinus sp | 99,5 % | 88,6 % | 100,0 % |
| Portulaca oleracea | 99,5 % | 57,3 % | 100,0 % |
| Cephalaria transylvanica | 99,5 % | 9,2 % | 100,0 % |
| Vicia villosa | 92,3 % | 75,4 % | 90,0 % |
| Castanea sativa | 86,9 % | 94,0 % | 68,5 % |
| Echium plantagineum | 85,7 % | 92,0 % | 65,9 % |
| Helianthus annuus | 85,5 % | 78,9 % | 83,3 % |
| Brassica napus | 75,9 % | 74,2 % | 72,3 % |
| Chenopodium album | 60,5 % | 72,6 % | 54,1 % |
| Lavandula vera | 57,3 % | 43,2 % | 50,0 % |
| Daucus carota | 45,8 % | 70,6 % | 28,6 % |
| Olea europaea | 7,0 % | 0,0 % | 0,0 % |
| Papaver rhoeas | 2,1 % | 0,0 % | 0,0 % |
| Tamarix sp | 0,0 % | 0,0 % | 0,0 % |
| Sinapis arvensis | 0,0 % | 0,0 % | 0,0 % |
| Erica manipuliflora | 0,0 % | 0,0 % | 0,0 % |
| Rosmarinus officinalis | 0,0 % | 0,0 % | 0,0 % |

## Requisitos de hardware

- No se publican requisitos de VRAM explícitos para este modelo; al tratarse de una variante S de YOLO26-SEG a 640 px, el autor indica que el entrenamiento se hizo duro con una GPU, sin especificar cuál.
- No constan GPU recomendadas ni tamaños de memoria del autor.
- No se especifica si cabe en GPU de consumo; la variante S y la resolución de 640 px suelen ser compatibles con GPU de consumo de gama media-alta, pero no hay dato confirmado en la ficha.
- Opciones de despliegue: el pipeline declarado es Ultralytics (`from ultralytics import YOLO`), por lo que se puede usar en Python y exportar a formatos soportados por Ultralytics; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos en la información proporcionada sobre otros modelos de segmentación de polen o comparativas directas. Se indica "no disponible".

| Modelo | Tarea | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| bee-pollen-grains-39-taxa-yolo26s-seg-640-v1 | Segmentación de instancias (polen, 39 taxones) | no disponible | no disponible | AGPL-3.0 | Publicado |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento muy desigual entre clases: varias especies tienen AP@50 de 0 % (Tamarix sp, Sinapis arvensis, Erica manipuliflora, Rosmarinus officinalis) y otras por debajo del 20 %; el uso en producción requerirá verificar la cobertura real de los taxones de interés.
- Etiquetado parcial en entrenamiento: en muchas imágenes de entrenamiento solo algunos granos están etiquetados, lo que puede penalizar el rendimiento en imágenes densas.
- Las imágenes de validación son mezclas de especies, por lo que las métricas reflejan escenarios compuestos pero no aíslan errores de confusión entre clases específicas.
- Riesgo de falsos positivos y de clasificación errónea en taxones de morfología similar; la precisión global (43,4 %) es moderada.
- El modelo no es multilingüe ni genera texto: no admite interacción conversacional.
- Licencia AGPL-3.0 en los pesos por haberse producido con Ultralytics; el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset.
- No hay validación externa ni resultados verificados por terceros más allá de los reportados por el autor.
- La versión YOLO26 y la librería Ultralytics pueden tener requisitos de versión específicos no detallados en la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/bee-pollen-grains-39-taxa-yolo26s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/bee-pollen-grains-39-taxa-yoloseg
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.10018087
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/mikroskopta-polen-tanesi-bolutleme-39-aricili-yolo26s-seg
- Repositorio de Ultralytics (dependencia del modelo, no enlazado en la ficha original): no disponible
