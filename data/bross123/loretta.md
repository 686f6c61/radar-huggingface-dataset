# BRoss123/LoRetta

## Resumen

LoRetta es un modelo de correspondencia densa de imágenes (dense image matching) para teledetección a escala global, desarrollado por el LEVIR Lab de la Universidad Beihang (Siwei Yu, Han Guo, Zhenwei Shi y Zhengxia Zou). No es un modelo de lenguaje: resuelve el problema de registrar y alinear dos imágenes de satélite o aérea del mismo terreno tomadas en momentos, sensores o ángulos distintos, estimando un campo de deformación denso y una medida de "emparejabilidad" por píxel.

Su diseño sigue un esquema de localización y registro: un módulo consciente de la emparejabilidad estima la región de solapamiento y un prior afín, y a continuación un módulo de registro guiado de grueso a fino predice la correspondencia densa residual en el marco ya alineado. El checkpoint publicado utiliza como backbone una arquitectura DINOv3 ViT-L/16 fijada y vendorizada localmente (sin descarga de código ejecutable en tiempo de ejecución), con pesos en un state dictionary de PyTorch de 807 entradas y 1.294.961.241 bytes.

Es relevante porque el artículo asociado (IEEE TPAMI, 2026) reporta sobre el benchmark LEVIR-GM un 83,3 % de AUC (1,6 puntos por encima de RoMa v2), mejoras de 6,5 y 8,2 puntos de PCK a 1 y 2 píxeles respectivamente, y una latencia de inferencia un 47,8 % menor que RoMa v2. El modelo se distribuye bajo la DINOv3 License, con restricciones de uso relevantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 ViT-L/16 (backbone fijado y vendorizado) con módulo de emparejabilidad y módulo de registro guiado de grueso a fino |
| Parametros totales | no disponible (807 entradas en el state dictionary; tamaño de fichero 1.294.961.241 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 512 x 512 por imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | DINOv3 License (licencia "other" en Hugging Face); el código fuente propio de LoRetta se distribuye aparte bajo Apache 2.0 |
| Formato de pesos | state dictionary de PyTorch en tensores canónicos (`loretta.pth`) |

## Arquitectura y entrenamiento

LoRetta emplea un backbone transformer de visión DINOv3 ViT-L/16, fijado en el paquete publicado, sobre el que se construyen dos módulos: uno de emparejabilidad, que estima la región de solapamiento entre la imagen de referencia y la imagen sensada junto con un prior afín, y otro de registro guiado de grueso a fino, que predice la correspondencia densa residual en el marco alineado. La salida es un campo de deformación denso (warp field) y una estimación de emparejabilidad por píxel; opcionalmente se deriva una homografía a partir de las correspondencias predichas mediante RANSAC.

El entrenamiento se realizó con LEVIR-GM, un benchmark de emparejamiento óptico multitemporal de teledetección que, según los autores, contiene 103.000 pares alineados y 827.000 pares aumentados, distribuidos en seis continentes, cinco años y resoluciones espaciales de 0,5 a 1024 metros. El conjunto de test oficial es público y contiene 82.698 pares de imágenes. El split de entrenamiento, la documentación detallada de muestreo y el código de entrenamiento no forman parte de esta publicación. No se detalla en la información disponible si hubo fases de ajuste fino supervisado adicionales, RLHF/DPO (no aplicable a este tipo de modelo) ni qué innovaciones concretas de atención o decodificación se emplean más allá del esquema de registro guiado descrito.

## Capacidades

- Correspondencia densa de imágenes (dense image matching) entre pares de imágenes de teledetección.
- Registro de imágenes (image registration) y estimación de alineamiento geométrico.
- Estimación de la región de solapamiento y de un prior afín entre referencia y sensada.
- Predicción de un campo de deformación denso y de una medida de emparejabilidad por píxel.
- Estimación opcional de homografía a partir de las correspondencias predichas mediante RANSAC.
- Emparejamiento entre vistas (cross-view matching) y geolocalización.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües: es un modelo puramente geométrico-visual.

## Casos de uso

- Registro de imágenes satelitales multitemporales: alinear una imagen reciente con una de archivo del mismo terreno para detectar cambios, aprovechando el campo de deformación denso y la homografía derivada por RANSAC.
- Geolocalización de imágenes aéreas o de dron: emparejar una captura de un vehículo no tripulado con una referencia georreferenciada de mayor resolución, siempre que se cumplan las hipótesis de escala y huella (la imagen sensada debe tener un GSD no mayor y una huella no mayor que la referencia).
- Ortorrectificación y corrección geométrica: usar el warp field predicho para reproyectar la imagen sensada sobre el marco de la referencia en flujos de preprocesado cartográfico.
- Monitorización de desastres y respuesta a emergencias (con validación humana obligatoria): comparar imágenes previas y posteriores a un evento para cuantificar desplazamientos de terreno o cambios de superficie, rechazando resultados de baja confianza.
- Análisis de cambios en cobertura del suelo: alimentar pipelines de detección de cambios con correspondencias densas subpíxel, apoyándose en las mejoras de PCK a 1 y 2 píxeles reportadas.
- Fusión de fuentes heterogéneas: alinear imágenes de sensores distintos con apariencia diferente, dentro de los límites de cambio de apariencia que el modelo tolera.
- Investigación en visión por computador: banco de pruebas para métodos de emparejamiento denso sobre el conjunto de test público LEVIR-GM (82.698 pares).
- Integración en cadenas de fotogrametría: obtener correspondencias densas como etapa previa a la triangulación o al ajuste de haces, con la homografía como inicialización.

## Benchmarks y rendimiento

Resultados reportados en el artículo publicado (IEEE TPAMI, 2026) sobre LEVIR-GM:

| Metrica | LoRetta | RoMa v2 | Diferencia |
|---|---|---|---|
| AUC | 83,3 % | 81,7 % (implícito) | +1,6 puntos |
| PCK a 1 píxel | no disponible (valor absoluto) | no disponible | +6,5 puntos |
| PCK a 2 píxeles | no disponible (valor absoluto) | no disponible | +8,2 puntos |
| Latencia de inferencia | no disponible (valor absoluto) | no disponible | -47,8 % |

PCK mide la fracción de correspondencias dentro de un umbral de error en píxeles y AUC resume la precisión a lo largo de los umbrales. La latencia depende de la implementación y del hardware. El código de evaluación no es público todavía; el protocolo de evaluación se describe en la página del dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El checkpoint pesa 1,29 GB en precisión completa; con overhead de activaciones para dos entradas de 512 x 512 y un backbone ViT-L/16, se puede estimar un rango de 4 a 8 GB en FP16/BF16, pero es una estimación, no un dato publicado.
- GPU recomendadas: no disponible. Por tamaño de backbone (ViT-L/16) es esperable que funcione en GPU de gama alta de consumo y en GPU de datacenter, pero el autor no publica requisitos.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más de VRAM en FP16, aunque no está confirmado en la documentación.
- Opciones de despliegue: el paquete se distribuye como state dictionary de PyTorch (`loretta.pth`) con código de inferencia en el repositorio de GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: el artículo indica una latencia un 47,8 % inferior a RoMa v2, sin cifras absolutas ni hardware de referencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento en LEVIR-GM | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LoRetta | Emparejamiento denso para teledetección (DINOv3 ViT-L/16) | no disponible (checkpoint 1,29 GB) | 512 x 512 por imagen | 83,3 % AUC | DINOv3 License | Checkpoint público en Hugging Face; código en GitHub |
| RoMa v2 | Emparejamiento denso de imágenes | no disponible | no disponible | 1,6 puntos de AUC por debajo de LoRetta | no disponible | no disponible |
| DINOv3 ViT-L/16 | Backbone de visión auto-supervisado | no disponible | no disponible | no aplica (no es un matcher) | DINOv3 License | Pesos públicos de Meta |

No se dispone de datos comparativos adicionales (por ejemplo, frente a métodos clásicos como SIFT o frente a otros matchers de teledetección) en la información proporcionada.

## Limitaciones y advertencias

- Áreas repetitivas o con poca textura, nubes, solapamiento débil y cambios fuertes de apariencia pueden producir correspondencias plausibles pero incorrectas.
- Los errores pueden propagarse a transformaciones o localizaciones erróneas; hay que conservar la incertidumbre, rechazar resultados de baja confianza y verificar de forma independiente las salidas importantes.
- El rendimiento puede degradarse fuera de las hipótesis de entrada declaradas o en sensores, regiones, estaciones y tipos de cobertura subrepresentados.
- Las imágenes se redimensionan de forma independiente a 512 x 512 sin preservar la relación de aspecto, lo que distorsiona relaciones de aspecto extremas.
- La imagen sensada debe tener un GSD no mayor y una huella no mayor que la imagen de referencia; violar esta hipótesis degrada los resultados.
- No debe tratarse la salida como evidencia verificada ni como decisión final en entornos críticos (seguridad, legal, vigilancia, propiedad, respuesta a emergencias u otros de alto impacto).
- La licencia DINOv3 exige cumplimiento de leyes aplicables, normativa de privacidad y protección de datos y controles comerciales, y prohíbe usos finales como fines militares o bélicos, aplicaciones nucleares, espionaje y el desarrollo o uso de armas de fuego o armas ilegales.
- Si se publican resultados obtenidos con el checkpoint, la licencia DINOv3 exige reconocer los DINO Materials y citar LoRetta.
- El split de entrenamiento, la documentación de muestreo y el código de entrenamiento no son públicos; el código de evaluación tampoco lo es todavía.
- No se deben inferir coberturas demográficas, geográficas, de sensor, estación o tipo de cobertura más allá de la descripción publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BRoss123/LoRetta
- Página del proyecto: https://www.siweiyu.com/work/loretta/
- Artículo (DOI): https://doi.org/10.1109/TPAMI.2026.3759282
- Código: https://github.com/yusiwei77-star/LoRetta
- Dataset de test: https://huggingface.co/datasets/BRoss123/LEVIR-GM-Test
- Protocolo de evaluación: https://huggingface.co/datasets/BRoss123/LEVIR-GM-Test#evaluation-protocol
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/adc254450203739c8149213a7a69d8d905b4fcfa/LICENSE.md
- Contacto de seguridad: contact@siweiyu.com
