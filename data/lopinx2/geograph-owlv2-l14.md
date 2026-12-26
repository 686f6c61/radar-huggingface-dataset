# Lopinx2/geograph-owlv2-l14

## Resumen

GeoGraph OWLv2 ViT-L/14 es un adaptador LoRA desarrollado por Lopinx2 sobre el codificador de imágenes de OWLv2 ViT-L/14 de Google (concretamente sobre `google/owlv2-large-patch14-ensemble`). Su tarea es el emparejamiento de puntos entre varias fotografías de una misma escena para estimar después las posiciones de cámara mediante un solver de grafo de cámaras diferenciable.

El modelo no publica pesos completos: el repositorio contiene únicamente `adapter.safetensors` (adaptadores LoRA de rango 8 en las capas de atención de los bloques 9 a 12, una layer norm y una pequeña cabeza convolucional), quedando congelados los ocho primeros bloques del backbone. La salida es una rejilla de 48 x 48 celdas con un descriptor unitario de 128 dimensiones y una confianza de emparejamiento por celda, a partir de entradas RGB de 336 x 336 píxeles normalizadas con la media y desviación estándar de CLIP.

Es relevante porque propone una formulación poco habitual: en lugar de entrenar solo con pérdidas de correspondencia, la pérdida combina coincidencias verdaderas entre vistas con el error de pose de cuatro cámaras retropropagado a través de un solver diferenciable, entrenado sobre 1000 pasos con escenas sintéticas de cuatro vistas. El repositorio está vacío (0,0 GB) y el código de carga del adaptador aún no es público, por lo que el modelo no es directamente utilizable con `transformers` o `peft`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de imágenes OWLv2 ViT-L/14 con adaptadores LoRA (rango 8) en atención de bloques 9-12, layer norm y cabeza convolucional; bloques 1-8 congelados, bloques posteriores sin usar |
| Parametros totales | No disponible (el repositorio solo contiene adaptadores, no los pesos del backbone) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen de 336 x 336 píxeles |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | MIT (adaptadores); el modelo base OWLv2 ViT-L/14 conserva Apache-2.0 |
| Formato de pesos | `adapter.safetensors` (safetensors) |

## Arquitectura y entrenamiento

El modelo se construye sobre el codificador de imágenes de OWLv2 ViT-L/14 en su variante ensemble. Se congelan los ocho primeros bloques del transformer, se insertan adaptadores LoRA de rango 8 en las capas de atención de los bloques 9 a 12, se añade una layer norm adicional y se conecta una cabeza convolucional pequeña. Esta cabeza produce, para cada una de las 48 x 48 celdas de la imagen de entrada (336 x 336 píxeles, normalización CLIP), un descriptor de 128 dimensiones con norma unitaria y un valor de confianza de concidencia por celda. Los bloques posteriores del backbone no se emplean.

El entrenamiento se realizó durante 1000 pasos sobre escenas generadas por ordenador con cuatro vistas cada una. La función de pérdida combina las correspondencias verdaderas entre vistas con el error de pose de las cuatro cámaras, propagado a través de un solver de grafo de cámaras diferenciable. Esta combinación de supervisión geométrica junto con pérdida de correspondencia es la innovación técnica principal del modelo. El autor indica que los resultados publicados corresponden a la primera de tres ejecuciones de entrenamiento, seleccionada por ese motivo y no por su puntuación.

## Capacidades

- Emparejamiento de puntos entre múltiples fotografías de una misma escena, con una rejilla de 48 x 48 celdas y descriptores de 128 dimensiones.
- Generación de una confianza de emparejamiento por celda, utilizable para filtrar correspondencias.
- Estimación de pose de cámara en el entrenamiento mediante la integración de un solver de grafo de cámaras diferenciable (la pose se deduce a partir de las correspondencias y de la profundidad).
- Extracción de características de imagen (`image-feature-extraction`) y emparejamiento de imágenes (`image-matching`).
- Entrenado con datos sintéticos; no se documenta soporte multilingüe, de texto, de tool calling ni de agentes, ya que se trata de un modelo exclusivamente visual.
- No se documentan capacidades de visión más allá del emparejamiento entre vistas y la estimación de pose indirecta.

## Casos de uso

- Reconstrucción de escenas y estructura a partir de múltiples fotos: el modelo proporciona correspondencias con confianza por celda (48 x 48) que alimentan un solver de estructura a partir del movimiento (SfM) para obtener posiciones de cámara en escenas controladas o sintéticas.
- Emparejamiento de vistas aéreas o de satélite en entornos simulados: al estar entrenado con escenas generadas por ordenador, es adecuado para pipelines de validación de algoritmos de localización y fotogrametría en datos sintéticos.
- Prototipado de pipelines de estimación de pose de cámara: la confianza por celda permite filtrar correspondencias y evaluar la calidad del emparejamiento antes de pasar al solver.
- Generación de datos de entrenamiento y benchmarking interno: sirve como componente de referencia para comparar emparejadores clásicos (SIFT, SuperPoint) frente a enfoques aprendidos en escenas sintéticas de cuatro vistas.
- Investigación en aprendizaje diferenciable de grafos de cámaras: el método de pérdida (coincidencias más error de pose a través de un solver diferenciable) es replicable como base para experimentos de optimización geométrica extremo a extremo.
- Análisis de robustez frente a error de profundidad: dado que la precisión de la pose decae con profundidades erróneas de unos pocos puntos porcentuales, es útil como banco de pruebas para estudiar sensibilidad al ruido de profundidad.

## Benchmarks y rendimiento

Resultados sobre 100 escenas sintéticas de test no usadas en entrenamiento, con poses resueltas usando la profundidad exacta de la simulación:

| Medida | Este modelo | Media ± desviación de tres entrenamientos |
|---|---|---|
| Coincidencias correctas (dentro de 7 px) | 61,3 % | 61,0 ± 0,3 % |
| Pares de cámaras dentro de 1° y 2 cm | 72,5 % | 72,3 ± 1,3 % |

El autor señala que este modelo corresponde a la primera de las tres ejecuciones, elegida por ese motivo y no por su puntuación, por lo que cabe esperar el valor medio. No se publican comparativas con otros emparejadores en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio solo contiene adaptadores LoRA (tamaño de repo 0,0 GB); el backbone OWLv2 ViT-L/14 debe aportarse aparte y su requisito de memoria depende de la implementación.
- GPU recomendadas: no disponible. Un ViT-L/14 a 336 px es manejable en una GPU de consumo de gama alta (por ejemplo, RTX 4090) con precisión reducida, pero no hay datos publicados por el autor.
- Encaje en GPU de consumo: no disponible; no se documentan mediciones.
- Opciones de despliegue: no hay código público de carga del adaptador, por lo que `transformers`, `peft`, `vLLM`, `llama.cpp`, `Ollama` o `TGI` no funcionan directamente con el archivo publicado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| GeoGraph OWLv2 ViT-L/14 (este modelo) | Adaptadores LoRA sobre OWLv2 para emparejamiento y pose | Imagen 336 x 336 px | MIT (adaptadores) / Apache-2.0 (base) | Solo `adapter.safetensors`, sin código de carga |
| google/owlv2-large-patch14-ensemble | Modelo base de detección abierta de objetos (ViT-L/14) | Imagen | Apache-2.0 | Pesos completos en Hugging Face |
| Emparejadores clásicos (SIFT, SuperPoint) | Detección y descripción de puntos clave | Imagen de cualquier resolución | Varía (algunos libres) | Amplia disponibilidad |

No se dispone de comparativas de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- En fotografías reales el modelo encuentra más coincidencias correctas que el modelo base sin entrenar, pero las poses de cámara no son claramente mejores; además, subestima el desplazamiento de la cámara.
- La estimación de pose depende de la profundidad y pierde gran parte de su precisión cuando esta tiene un error de unos pocos puntos porcentuales.
- Entrenado únicamente a 336 píxeles; no se documenta comportamiento a otras resoluciones.
- Los resultados publicados corresponden a la primera de tres ejecuciones de entrenamiento, elegida por ser la primera y no por su puntuación, con lo que conviene asumir el valor medio (61,0 % de coincidencias correctas y 72,3 % de pares de cámaras dentro de 1° y 2 cm).
- El código que carga el adaptador no es público, por lo que el archivo no funciona con `transformers` ni `peft` directamente.
- Los pesos del backbone no están incluidos y mantienen su licencia propia (Apache-2.0); el uso comercial debe respetar ambas licencias.
- El modelo está entrenado con escenas sintéticas, por lo que su generalización a dominios reales está limitada y documentada como parcial.
- El repositorio no tiene descargas ni likes registrados y el tamaño del repo es de 0,0 GB; no hay señales de mantenimiento ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/Lopinx2/geograph-owlv2-l14
- Sitio web con ejemplos almacenados: https://yasssssssserrr.github.io/geograph/
- Modelo base OWLv2 ViT-L/14, image encoder: https://huggingface.co/google/owlv2-large-patch14-ensemble
