# Ambarella/PSCVStereo

## Resumen

PSCVStereo es un modelo neuronal de correspondencia estereo (stereo matching) desarrollado por Ambarella, disenado para estimar disparidad por pixel a partir de un par de imagenes de camara izquierda y derecha, con el objetivo de obtener percepcion de profundidad en robots de borde y robots moviles autonomos (AMR). El modelo sigue la estela de RAFT-Stereo, IGEV-Stereo y CREStereo, pero incorpora optimizaciones especificas para el hardware CVflow de Ambarella (CV7, CV72 y N1-655), incluyendo esparsificacion y un volumen de correlacion ligero.

Se distribuye en dos variantes: PSCVStereo-base, de mayor capacidad, con backbone a ancho completo y un volumen de correlacion mas rico, entrenada a 512x896; y PSCVStereo-tiny, mas compacta, con backbone y volumen de correlacion mas estrechos y menos actualizaciones iterativas, entrenada a 416x576. La salida del modelo es un mapa de disparidad acompanado de una mascara de confianza, lo que facilita la percepcion de profundidad consciente de la incertidumbre.

Su relevancia actual radica en que ofrece una solucion de estereo end-to-end optimizada para despliegue en silicio de borde, un nicho donde los modelos academicos de estereo rara vez llegan con binarios listos para produccion. El repositorio de Hugging Face incluye binarios precompilados para cada dispositivo y variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red estereo end-to-end inspirada en RAFT-Stereo, IGEV-Stereo y CREStereo, con volumen de correlacion ligero y refinamiento iterativo coarse-to-fine |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible; se distribuyen binarios "Amba_optimized" para CVflow |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | binarios `.bin` optimizados para CVflow (N1-655, CV7, CV72); el repo declara libreria PyTorch |
| Resolucion de entrenamiento | 3x512x896 (base), 3x416x576 (tiny) |
| Salida | mapa de disparidad y mascara de confianza |
| Versiones de SDK soportadas | Cooper SDK 3.0.0, Cooper Foundry 3.0 |

## Arquitectura y entrenamiento

PSCVStereo es una red neuronal de correspondencia estereo end-to-end que estima disparidad por pixel entre dos imagenes. Su diseno combina ideas de RAFT-Stereo (campos recurrentes multinivel), IGEV-Stereo (volumen de codificacion de geometria iterativa) y CREStereo (red recurrente en cascada). El modelo emplea un volumen de correlacion ligero y un esquema de refinamiento iterativo coarse-to-fine sobre un rango de disparidad amplio, con optimizaciones orientadas a CVflow y esparsificacion para reducir el coste computacional en hardware de borde.

La variante base utiliza un backbone de caracteristicas a ancho completo y un volumen de correlacion mas rico, con mas actualizaciones iterativas y un rango de disparidad mayor; esta entrenada a 512x896. La variante tiny reduce el ancho del backbone y del volumen de correlacion, con menos actualizaciones iterativas, y esta entrenada a 416x576. No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni el uso de tecnicas de RLHF/DPO (no aplicables a un modelo de vision de este tipo).

## Capacidades

- Estimacion de disparidad por pixel a partir de pares de imagenes estereo izquierda/derecha.
- Generacion de mapa de disparidad y mascara de confianza para percepcion de profundidad consciente de la incertidumbre.
- Percepcion de profundidad para deteccion de obstaculos y navegacion en robots de borde y AMR.
- Procesamiento de imagenes a resoluciones de 512x896 (base) y 416x576 (tiny).
- Despliegue optimizado en hardware CVflow de Ambarella (CV7, CV72, N1-655).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues, al ser un modelo puramente de vision.

## Casos de uso

- Navegacion de robots moviles autonomos (AMR): el modelo estima profundidad a partir de un par estereo y alimenta el modulo de planificacion de trayectorias, con la mascara de confianza para descartar regiones de disparidad poco fiable.
- Deteccion de obstaculos en robots de borde: la salida de disparidad permite identificar objetos cercanos en tiempo real sobre hardware CVflow de bajo consumo.
- Percepcion de profundidad en camaras estereo integradas: el modelo se ejecuta directamente en los SoC de Ambarella (CV7, CV72, N1-655) mediante los binarios optimizados incluidos en el repositorio.
- Robotica de interior con recursos limitados: la variante tiny, entrenada a 416x576, reduce el coste computacional para plataformas con presupuesto de calculo ajustado.
- Aplicaciones de vision industrial con camaras estereo: la mascara de confianza permite filtrar mediciones de profundidad poco fiables en tareas de inspeccion.
- Investigacion en estereo de borde: el modelo sirve como referencia para comparar tecnicas de estereo end-to-end (RAFT-Stereo, IGEV-Stereo, CREStereo) en escenarios de despliegue real sobre hardware embebido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica el numero de parametros ni el consumo de memoria).
- GPU recomendadas: no disponible para GPU de escritorio; el modelo esta optimizado para hardware CVflow de Ambarella (CV7, CV72, N1-655).
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: binarios `.bin` optimizados para CVflow via Cooper SDK 3.0.0 y Cooper Foundry 3.0; la implementacion de referencia esta en el repositorio `Ambarella-Inc/cooper-pscvstereo`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PSCVStereo (base/tiny) | no disponible | 512x896 / 416x576 | no disponible | no disponible | Hugging Face (binarios CVflow) |
| RAFT-Stereo | no disponible | no disponible | no disponible | no disponible | GitHub (princeton-vl/RAFT-Stereo) |
| IGEV-Stereo | no disponible | no disponible | no disponible | no disponible | GitHub (gangweiX/IGEV) |
| CREStereo | no disponible | no disponible | no disponible | no disponible | GitHub (megvii-research/CREStereo) |

No se dispone de datos de parametros, contexto ni rendimiento de los modelos comparables en la informacion proporcionada; la comparativa se limita a la disponibilidad y al linaje arquitectonico declarado por el autor.

## Limitaciones y advertencias

- No se especifica la licencia del modelo, por lo que el uso comercial no puede confirmarse sin consultar al autor.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluacion cuantitativa (benchmarks), lo que impide valorar su robustez en dominios distintos al entrenamiento.
- El modelo esta optimizado para hardware CVflow de Ambarella; su despliegue en GPU generica no esta documentado.
- La salida depende de la calidad del par estereo calibrado; no se documentan requisitos de calibracion.
- No se dispone de informacion sobre el rango de disparidad maximo ni sobre el comportamiento en escenas con oclusiones o texturas repetitivas.
- El repositorio tiene un tamano de 0.0 GB y 32 descargas, lo que sugiere una adopcion muy limitada y poca validacion comunitaria.
- No se dispone de documentacion sobre latencia ni throughput en los dispositivos objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/Ambarella/PSCVStereo
- Implementacion de referencia PSCVStereo: https://github.com/Ambarella-Inc/cooper-pscvstereo
- RAFT-Stereo (paper): https://arxiv.org/abs/2109.07547
- RAFT-Stereo (repo): https://github.com/princeton-vl/RAFT-Stereo
- IGEV-Stereo (paper): https://arxiv.org/abs/2303.06615
- IGEV-Stereo (repo): https://github.com/gangweiX/IGEV
- CREStereo (paper): https://arxiv.org/abs/2203.11483
- CREStereo (repo): https://github.com/megvii-research/CREStereo
