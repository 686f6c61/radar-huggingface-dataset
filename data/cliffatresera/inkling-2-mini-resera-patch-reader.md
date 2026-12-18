# cliffatresera/inkling-2-mini-resera-patch-reader

## Resumen

Resera's image patch reader es un ajuste ligero (un readout de tipo ridge) sobre los embeddings de parches de imagen que recibe el modelo de lenguaje Inkling-2-Mini, desarrollado por Thinking Machines. No es un modelo generativo independiente: es un mapa lineal aprendido que, a partir del embedding de un parche de imagen, predice dos colores, un tono claro u oscuro y siete palabras de objeto. El mismo mapa se aplica en cada una de las nueve visitas de la entrada.

El ajuste se realizó sobre 1.500 fotografías distintas de Visual Genome con licencia Creative Commons Attribution 2.0, recortadas a 400x360 píxeles, usando las anotaciones de objetos de Visual Genome (CC BY 4.0) y etiquetas de color y tono derivadas de los píxeles recortados. El repositorio distribuye únicamente el mapa ajustado y los créditos de las fuentes; las imágenes y anotaciones originales mantienen sus propias licencias.

Su relevancia es acotada: se trata de un experimento de interpretabilidad o sondeo de representaciones (probing) sobre el espacio de embeddings visuales de Inkling-2-Mini, no de un modelo listo para producción. La propia model card advierte de que la comparación de desarrollo deja sin resolver la puntuación oficial en el Dataset A.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Readout lineal de tipo ridge sobre los embeddings de parches de imagen de Inkling-2-Mini |
| Parametros totales | No disponible (mapa lineal; el numero exacto no se publica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (el tamano del repositorio es de 0.0 GB) |

## Arquitectura y entrenamiento

El componente es un mapa lineal ajustado por regresion ridge que toma como entrada el embedding de parche de imagen suministrado al modelo de lenguaje de Inkling-2-Mini y produce etiquetas estructuradas: dos colores, un tono (claro u oscuro) y siete palabras de objeto. El mismo mapa se reutiliza en las nueve visitas de la entrada, lo que sugiere una sonda compartida entre posiciones o pasos de procesamiento visual.

Los datos de ajuste son 1.500 fotografías distintas de Visual Genome con términos CC BY 2.0 registrados en los metadatos de MS COCO y verificados frente a los IDs de Flickr. Las imágenes se recortaron centralmente a 400x360 píxeles; las anotaciones de objetos provienen de Visual Genome (CC BY 4.0) y las etiquetas de color y tono se derivaron de los píxeles del recorte. Ni el piloto original ni las 300 fotografías de test de desarrollo aportaron filas de ajuste para esta versión. No se documenta el número de tokens de entrenamiento, la composición completa del dataset ni si hubo etapas de RLHF o DPO, dado que no es un modelo de lenguaje entrenado desde cero.

## Capacidades

- Predicción de dos colores a partir del embedding de un parche de imagen.
- Predicción de un tono claro u oscuro.
- Predicción de siete palabras de objeto asociadas al parche.
- Aplicación del mismo mapa en las nueve visitas de la entrada.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües.
- No se documenta modo de pensamiento, visión generativa, audio ni otras modalidades.

## Casos de uso

- Sondeo de representaciones visuales: analizar qué información de color, tono y objeto está codificada en los embeddings de parche de Inkling-2-Mini, aplicando el mapa lineal sobre los parches de una imagen y comparando las predicciones con las anotaciones de Visual Genome.
- Investigación en interpretabilidad: usar el readout como sonda lineal para estudiar si el modelo de lenguaje de Inkling-2-Mini preserva atributos visuales de bajo nivel (color, luminosidad) en su espacio de embeddings.
- Auditoría de sesgos visuales: medir la correlación entre las etiquetas predichas y los atributos reales de las imágenes para detectar sesgos en la representación de color u objeto.
- Validación de pipelines de anotación automática: emplear las predicciones del readout como comprobación rápida de que los embeddings de parche contienen la información esperada antes de entrenar cabezales más complejos.
- Docencia y reproducción de experimentos: servir como ejemplo reproducible de ajuste de una sonda ridge sobre embeddings de un modelo multimodal, con fuentes y créditos documentados.
- Evaluación comparativa de versiones del modelo base: aplicar el mismo readout a distintas revisiones de Inkling-2-Mini para observar cambios en la calidad de los embeddings visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la comparación de desarrollo deja sin resolver la puntuación oficial en el Dataset A.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el readout es un mapa lineal de tamano reducido, pero el repositorio no publica el numero de parametros ni el formato de pesos.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; el tamano del repositorio es de 0.0 GB, lo que sugiere un artefacto muy pequeno, pero no se confirma.
- Opciones de despliegue: no disponible; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (readouts o sondas lineales sobre embeddings de parches de imagen de un modelo multimodal concreto).

## Limitaciones y advertencias

- No es un modelo generativo ni un clasificador de proposito general: solo predice dos colores, un tono y siete palabras de objeto a partir de un embedding de parche.
- La puntuacion oficial en el Dataset A queda sin resolver segun la propia model card.
- El ajuste se realizo sobre 1.500 imagenes de Visual Genome; el piloto original y las 300 imagenes de test de desarrollo no aportaron filas de ajuste, lo que limita la cobertura de dominios visuales.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero las predicciones pueden ser incorrectas si el embedding no codifica el atributo o si la imagen se aleja de la distribucion de entrenamiento.
- Sesgos conocidos: no se documentan; las etiquetas de color y tono se derivaron de los pixeles recortados, por lo que heredan posibles sesgos del dataset Visual Genome y de las condiciones de iluminacion de las fotos.
- Restricciones de licencia: el mapa ajustado se distribuye bajo MIT, pero las imagenes y anotaciones originales de Visual Genome y MS COCO mantienen sus propias licencias (CC BY 2.0 para las fotos, CC BY 4.0 para las anotaciones de Visual Genome).
- Caveat para produccion: el repositorio no publica formato de pesos, numero de parametros ni instrucciones de uso, y el tamano del repositorio es de 0.0 GB, por lo que no esta claro que artefacto descargable contiene.

## Enlaces

- Hugging Face: https://huggingface.co/cliffatresera/inkling-2-mini-resera-patch-reader
- Modelo base Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Visual Genome paper: https://arxiv.org/abs/1602.07332
- Visual Genome annotation license: https://homes.cs.washington.edu/~ranjay/visualgenome/about.html
- COCO image terms: https://cocodataset.org/dataset/termsofuse.htm
- CC BY 2.0 photo terms: https://creativecommons.org/licenses/by/2.0/
