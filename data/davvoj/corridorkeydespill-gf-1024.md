# davvoj/CorridorKeyDespill-gf-1024

## Resumen

CorridorKeyDespill-gf-1024 es un modelo de segmentación de imagen y vídeo (matting de croma) desarrollado por el usuario davvoj como fork comunitario del CorridorKey v1.0 original de Corridor Digital (publicado por nikopueringer). Su función es realizar en una sola pasada el keying de pantalla verde o azul, el despill de la luz de pantalla sobre el sujeto y el relighting (respill) del primer plano con cualquier color de luz solicitado. Se distribuye como un único fichero de pesos safetensors de 311 MB (repositorio de 0,3 GB) bajo la licencia Corridor Key Licence 2.0.

El modelo emplea la red GreenFormer, con un codificador de imagen Hiera, un decodificador y un refinador a resolución completa, afinada desde los pesos originales de CorridorKey v1.0 para trabajar a 1024 × 1024 píxeles. Por cada fotograma devuelve cuatro salidas: alpha (matte), A (primer plano despillado), N (primer plano sin la luz de pantalla) y G (primer plano con la luz de pantalla convertida en gris neutro). A partir de N y G se puede calcular cualquier color de luz de pantalla mediante una fórmula en espacio lineal sin una segunda pasada del modelo.

Es relevante ahora porque el propio autor lo mantiene como pieza experimental dentro del fork CorridorKey 2.0 Despill & Respill, que recomienda usar en producción con los modelos ck2-2048 y ck2-1024. Este modelo resulta útil para experimentación en pipelines de VFX y para entender la evolución del matting con relighting en una sola pasada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GreenFormer: codificador de imagen Hiera, decodificador y refinador a resolución completa |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen por fotograma, sin contexto temporal) |
| Tipos de cuantización | no disponible (solo se distribuyen pesos safetensors sin cuantización documentada) |
| Idiomas soportados | no disponible (modelo visual, sin capacidades de lenguaje) |
| Licencia | Corridor Key Licence 2.0 (license_name: corridor-key-licence-2.0, license: other) |
| Formato de pesos | safetensors (gf-1024.safetensors, 311 MB) |
| Resolución de trabajo | 1024 × 1024 fija (reeescalado de entrada y salida por el fork) |
| Entrada requerida | pista de vídeo o imagen más una pista (hint) por fotograma |
| Modelo base | nikopueringer/CorridorKey_v1.0 |
| Pipeline en Hugging Face | image-segmentation |
| Tamaño del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

GreenFormer combina un codificador Hiera (jerárquico, tipo transformer) con un decodificador y un refinador de resolución completa. El modelo trabaja fotograma a fotograma, sin información temporal entre fotogramas, y siempre a 1024 × 1024 píxeles: el fork reescala cada fotograma a ese tamaño antes de la inferencia y devuelve el resultado a la resolución original.

El entrenamiento parte de los pesos de CorridorKey v1.0 de Corridor Digital y se afina a 1024 × 1024 para producir en una sola pasada las cuatro salidas (alpha, A, N y G). No se documentan en la información disponible el número de tokens o fotogramas de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo de visión). La innovación técnica destacable es la descomposición de la luz de pantalla en las componentes N y G, que permite recalcular el color de la luz de pantalla en espacio lineal mediante FG(m) = N + m · (G − N) sin volver a ejecutar la red.

## Capacidades

- Matting de croma (keying) en pantalla verde o azul, con detección automática del color de pantalla o indicación manual (verde, azul o código hexadecimal).
- Despill del primer plano: conversión de la luz de pantalla en color neutro (salida A).
- Separación de la luz de pantalla: primer plano sin luz de pantalla (N) y con luz de pantalla en gris neutro (G).
- Respill o relighting: generación de cualquier color de luz de pantalla en una sola pasada, con especificación por color automático, negro, gris, hexadecimal con fuerza opcional, luz en RGB lineal o formato hsk (hue, saturation, strength).
- Acepta una pista (hint) por fotograma: keying automático por color o un matte propio del usuario para todos los fotogramas.
- Guardado de partes (N, G y matte) para recalcular colores posteriormente con recolor.py sin repetir la inferencia.
- Procesamiento de vídeo o secuencias de imágenes fotograma a fotograma.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo puramente visual.

## Casos de uso

- Keying de pantalla verde en producción de vídeo: el modelo genera el matte y el primer plano despillado en una sola pasada sobre cada fotograma, lo que simplifica el flujo frente a pipelines con keyer y despill separados.
- Relighting de primer plano en VFX: a partir de las salidas N y G se puede simular la luz de pantalla con cualquier color (por ejemplo, un tono naranja o azul) sin volver a ejecutar el modelo, útil para igualar la iluminación de una escena.
- Experimentación con la arquitectura GreenFormer: el autor lo mantiene en el fork para pruebas e investigación, por lo que es adecuado para comparar resultados frente a CorridorKey 2 en datos propios.
- Prototipado de herramientas de postproducción: el fork incluye infer.py y recolor.py, lo que permite integrar el modelo en scripts de procesamiento por lotes de clips cortos.
- Extracción de mattes para composición en tomas de estudio con fondo de croma: el keying automático por color detecta la pantalla y genera el matte sin intervención manual en planos sencillos.
- Docencia y evaluación de técnicas de matting: al ser un modelo pequeño (311 MB) y con requisitos de VRAM moderados (unos 3 GB), sirve para demostrar el funcionamiento de matting con despill y relighting en una única red.
- Generación de pistas (hints) para otros modelos: el matte producido puede servir como entrada para pipelines posteriores que requieran una máscara inicial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas cuantitativas (como SAD, MSE o IoU) ni comparativas numéricas con otros modelos; solo describe cualitativamente que GreenFormer obtuvo peores resultados en la práctica que CorridorKey 2.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB según la model card; GreenFormer no dispone de modo de bajo consumo de VRAM.
- GPU recomendadas: se requiere una GPU NVIDIA con PyTorch y CUDA; no se especifican modelos concretos en la información disponible.
- Compatibilidad con GPU de consumo: con unos 3 GB de VRAM, cabe en tarjetas de consumo con al menos 4 GB (por ejemplo, series RTX 30/40 de gama media), aunque el autor no lo confirma explícitamente.
- Opciones de despliegue: el fork CorridorKeyDespill en GitHub (infer.py, recolor.py) con PyTorch y CUDA; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Dependencias: ffmpeg (o el paquete imageio-ffmpeg) solo para la salida de vídeo; hf_xet para la descarga de pesos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Resolución | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| CorridorKeyDespill-gf-1024 (este) | GreenFormer (Hiera + decoder + refiner) | 1024 × 1024 fija | Corridor Key Licence 2.0 | Experimental en el fork | Peor calidad práctica que CorridorKey 2 según el autor; mantiene HDR limitado a 1 y requiere hint por fotograma |
| CorridorKeyDespill-ck2-1024 | CorridorKey 2 (modelos fundacionales del fork) | hasta 1024 × 1024 | Corridor Key Licence 2.0 | Recomendado para producción | Mejor eliminación de estudio y props de color de pantalla; conserva HDR |
| CorridorKeyDespill-ck2-2048 | CorridorKey 2 (modelos fundacionales del fork) | material con lado superior a 1024 px | Corridor Key Licence 2.0 | Recomendado para producción | Pensado para footage de mayor resolución |
| CorridorKeyDespill-gf-2048 | GreenFormer | 2048 × 2048 | Corridor Key Licence 2.0 | Experimental en el fork | Variante de GreenFormer a mayor resolución |
| nikopueringer/CorridorKey_v1.0 | GreenFormer original | no disponible | no disponible | Modelo base original | Punto de partida del afinado de este modelo |

## Limitaciones y advertencias

- Pérdida de detalle fino en material de gran resolución, porque cada fotograma se procesa a 1024 × 1024 y luego se reescala.
- Los colores de respill tienden a salir algo más tenues de lo solicitado, por un enfoque conservador del modelo para mantenerse cerca de la luz realista.
- Entrenado con luces de intensidad moderada: colores muy saturados (rojo puro o azul puro) superan el rango ya con fuerza 1, y el fork avisa cuando se excede.
- No puede generar valores superiores a 1, por lo que se pierden los altos brillos HDR; el fork avisa cuando la entrada los contiene.
- El keying automático por color trata como sujeto todo lo que no es color de pantalla, de modo que en planos amplios de estudio los soportes de luz y el rigging aparecen como primer plano; en esos casos hay que aportar un matte aproximado con --hint video.
- Tiende a conservar el estudio alrededor de la pantalla (paredes, techo, set iluminado en verde) o a dejarlo semitransparente, y elimina el color de props de color de pantalla (por ejemplo, una taza verde), problemas que CorridorKey 2 suele resolver mejor.
- El matte es menos estable entre fotogramas que en CorridorKey 2, al no usar información temporal.
- Requiere una pista (hint) en cada fotograma y siempre corre a 1024 × 1024, sin modo de bajo VRAM.
- Licencia Corridor Key Licence 2.0: es necesario revisar el fichero LICENSE del repositorio para conocer las restricciones de uso comercial, ya que la model card no detalla sus condiciones.
- Es un fork comunitario no hecho ni respaldado por Corridor Digital; el autor recomienda usar CorridorKey 2 para trabajo real y reservar este modelo para experimentación.
- Riesgo de alucinación no aplicable en el sentido habitual (no es un modelo generativo de lenguaje), pero sí existe riesgo de errores de segmentación en bordes y objetos de color similar a la pantalla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davvoj/CorridorKeyDespill-gf-1024
- Fork en GitHub: https://github.com/davvoj/CorridorKeyDespill
- Modelo base original: https://huggingface.co/nikopueringer/CorridorKey_v1.0
- CorridorKeyDespill-ck2-2048: https://huggingface.co/davvoj/CorridorKeyDespill-ck2-2048
- CorridorKeyDespill-ck2-1024: https://huggingface.co/davvoj/CorridorKeyDespill-ck2-1024
- CorridorKeyDespill-gf-2048: https://huggingface.co/davvoj/CorridorKeyDespill-gf-2048
- Issues del fork: https://github.com/davvoj/CorridorKeyDespill/issues
