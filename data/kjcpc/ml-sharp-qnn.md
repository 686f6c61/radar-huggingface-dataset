# kjcpc/ML-Sharp-QNN

## Resumen

ML-Sharp-QNN es la conversión a Qualcomm QNN del modelo apple/Sharp, un sistema de síntesis de vistas monoculares que regresa los parámetros de una representación 3D Gaussian Splatting a partir de una única fotografía. El modelo original lo desarrolla Apple y se describe en el artículo "Sharp Monocular View Synthesis in Less Than a Second" (arXiv:2512.10685). Esta versión, publicada por el usuario kjcpc, empaqueta la red en cinco ficheros DLC cuantizados para ejecutarse sobre el DSP Hexagon Tensor Processor (HTP) de los SoC Snapdragon 8 Gen 2 y posteriores, dentro de una aplicación Android.

El interés de esta conversión es que traslada la inferencia íntegramente al dispositivo: no requiere GPU de escritorio ni conexión de red. El pipeline se divide en un codificador de parches (35 parches de 384×384), un codificador de imagen completa (1536×1536), y tres segmentos REST que realizan fusión de características, estimación de disparidad y predicción del delta gaussiano. El resultado es un conjunto de gaussianas 3D renderizable en tiempo real para vistas cercanas.

Frente al checkpoint original en PyTorch, esta versión impone restricciones fuertes de precisión (W8A16) y de plataforma (QNN SDK 2.48.0.260626, arquitectura HTP V73+). El repositorio ocupa 0,7 GB y arrastra la licencia apple-amlr del modelo base, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de regresión de gaussianas 3D; pipeline de 5 submodelos (Patch Encoder, Image Encoder, REST A/B/C); conversión QNN para DSP Hexagon |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen: parches de 384×384 e imagen completa de 1536×1536) |
| Tipos de cuantizacion | W8A16 (pesos UFIXED_POINT_8, activaciones UFIXED_POINT_16); escala y offset por tensor (BW_SCALE_OFFSET) |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | apple-amlr |
| Formato de pesos | QNN DLC (`.dlc`), requiere compilación en el dispositivo a HTP Context Binary; entrada NCHW float32 en rango [0, 1] |
| Modelo base | apple/Sharp |
| SDK requerido | QNN SDK 2.48.0.260626 |
| Arquitectura HTP | V73+ (Snapdragon 8 Gen 2 y posteriores) |
| Tamaño del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de apple/Sharp: una red feedforward que, dada una imagen, predice directamente los parámetros de un conjunto de gaussianas 3D con escala métrica absoluta, lo que permite movimientos de cámara métricos. La inferencia original tarda menos de un segundo en una GPU estándar y el renderizado posterior de las gaussianas es en tiempo real. La representación resultante se exporta como ficheros `.ply` de 3DGS compatibles con renderizadores públicos, siguiendo la convención de coordenadas OpenCV (x derecha, y abajo, z adelante) y con el centro de escena aproximadamente en (0, 0, +z).

La conversión a QNN fragmenta el grafo en cinco DLC: `pe.dlc` codifica 35 parches de 384×384, `ie.dlc` codifica la imagen completa a 1536×1536, `rest_a.dlc` fusiona características (6 entradas, 6 salidas), `rest_b.dlc` estima disparidad y `rest_c.dlc` predice el delta gaussiano. Los cinco ficheros son obligatorios para el pipeline completo. La cuantización es W8A16 con escala y offset por tensor, y los DLC deben compilarse en el dispositivo a un contexto binario HTP antes de la ejecución.

No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineamiento tipo RLHF o DPO; el artículo original es la referencia para esos detalles.

## Capacidades

- Reconstrucción 3D a partir de una sola imagen: regresión de parámetros de Gaussian Splatting con escala métrica.
- Síntesis de vistas novedosas cercanas con renderizado en tiempo real de las gaussianas generadas.
- Ejecución totalmente offline sobre el DSP Hexagon de SoC Snapdragon 8 Gen 2 o superior.
- Procesamiento multi-escala: parches locales de 384×384 combinados con contexto global de 1536×1536.
- Exportación a `.ply` compatible con renderizadores 3DGS de terceros.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente viso-geométrico.
- No dispone de capacidades multilingües ni de generación de texto.

## Casos de uso

- Escaneo 3D móvil sin conexión: capturar una fotografía con la cámara del teléfono y obtener un splat 3D navegable en el propio dispositivo, útil en entornos sin cobertura o con requisitos de privacidad estrictos.
- Previsualización de producto en comercio electrónico: generar una representación 3D aproximada desde la foto de catálogo para permitir al usuario desplazar ligeramente el punto de vista y percibir volumen.
- Realidad aumentada en Android: anclar objetos o escenas reconstruidas en el mundo real usando la escala métrica del modelo, sin depender de servidores en la nube.
- Digitalización de patrimonio o inventario: captura rápida de objetos y estancias para catalogación preliminar, aceptando la calidad de una sola vista.
- Prototipado en investigación de 3DGS: banco de pruebas para medir el impacto de la cuantización W8A16 en la calidad de la reconstrucción frente al checkpoint PyTorch original.
- Aplicaciones de fotografía computacional: generar pequeños desplazamientos de cámara (efecto parallax) a partir de una foto fija para vídeos o animaciones cortas.
- Demostraciones educativas de inferencia en DSP: ejemplo de despliegue QNN con múltiples subgrafos y compilación de contexto en dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta conversión QNN. El artículo original reporta mejoras de LPIPS del 25–34 % y de DISTS del 21–43 % frente al mejor modelo previo, además de reducir el tiempo de síntesis en tres órdenes de magnitud, pero no se ofrecen cifras desglosadas ni mediciones de latencia o precisión para la variante cuantizada W8A16 en HTP.

## Requisitos de hardware

- Plataforma obligatoria: SoC Snapdragon 8 Gen 2 o posterior con HTP V73+; no funciona en GPU de escritorio ni en otros aceleradores.
- Almacenamiento: aproximadamente 0,7 GB para el repositorio completo con los cinco DLC.
- Memoria: no disponible la VRAM o RAM estimada; el modelo se ejecuta sobre memoria compartida del SoC y el contexto binario compilado en dispositivo.
- Compilación: requiere QNN SDK 2.48.0.260626 para generar el HTP Context Binary a partir de los `.dlc`.
- Despliegue: aplicación Android del repositorio ML-Sharp-QNN; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles para la variante QNN; el modelo original afirma inferencia en menos de un segundo en GPU estándar.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Escala métrica | Despliegue | Licencia |
|---|---|---|---|---|---|
| ML-Sharp-QNN (esta ficha) | 3DGS feedforward cuantizado | 1 imagen | Sí | Smartphone Snapdragon 8 Gen 2+ | apple-amlr |
| apple/Sharp | 3DGS feedforward en PyTorch | 1 imagen | Sí | CPU, CUDA, MPS | apple-amlr |
| Modelos de novel view synthesis tipo NeRF | NeRF optimizado por escena | Múltiples vistas | Habitual | GPU | Variable |
| Modelos de image-to-3D generativos | Difusión / reconstrucción | 1 imagen | No siempre | GPU o nube | Variable |

La comparación cuantitativa con alternativas concretas no está disponible en la información proporcionada. La diferencia principal frente a apple/Sharp es la plataforma de ejecución y la cuantización; frente a enfoques por escena, la ventaja es el coste de inferencia en un solo paso.

## Limitaciones y advertencias

- La licencia apple-amlr impone restricciones que deben revisarse antes de cualquier uso comercial; no es una licencia de código abierto permisiva.
- La cuantización W8A16 puede degradar la calidad geométrica y fotométrica de las gaussianas respecto al checkpoint original; no se han publicado métricas que lo cuantifiquen.
- Solo se dispone de la variante W8A16 en el directorio `dlc/`; no hay alternativas de mayor precisión documentadas.
- Dependencia estricta de hardware: sin Snapdragon 8 Gen 2 o superior y HTP V73+, el modelo no es ejecutable.
- Requiere compilación en el dispositivo a contexto binario; el proceso de despliegue no es trivial y está atado a la versión del QNN SDK.
- Al ser una reconstrucción monocular, las vistas muy alejadas de la original pueden presentar artefactos, oclusiones incorrectas y geometría inconsistente.
- El sistema de coordenadas sigue la convención OpenCV y el centro de escena está en (0, 0, +z); los renderizadores de terceros necesitan escalado y rotación para recentrar.
- No hay información sobre sesgos del dataset de entrenamiento ni sobre el rendimiento en dominios alejados de la distribución de entrenamiento.
- El repositorio tiene cero descargas y dos likes, por lo que no existe validación comunitaria amplia de su funcionamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kjcpc/ML-Sharp-QNN
- Modelo base: https://huggingface.co/apple/Sharp
- Repositorio de la aplicación Android: https://github.com/kjckangshifu/ML-Sharp-QNN
- Código original de Apple: https://github.com/apple/ml-sharp
- Artículo: https://arxiv.org/abs/2512.10685
- Página del proyecto: https://apple.github.io/ml-sharp/
