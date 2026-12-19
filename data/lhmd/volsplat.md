# lhmd/VolSplat

## Resumen

VolSplat es un método de reconstrucción 3D feed-forward basado en 3D Gaussian Splatting (3DGS) que, a diferencia de los enfoques alineados con píxeles, regresa las gaussianas directamente desde características 3D mediante una estrategia de predicción alineada con vóxeles. Lo desarrolla un equipo de investigación académica (liderado por Weijie Wang y Yeqing Chen, con autores de varias instituciones) y se ha presentado en ECCV 2026. Aborda dos limitaciones de los métodos 2DGS feed-forward: la dificultad del emparejamiento de características 2D para resolver la alineación multi-vista y la densidad fija de gaussianas, que no se adapta a la complejidad de la escena.

El pipeline parte de imágenes multi-vista, extrae características 2D con una red Transformer, construye volúmenes de coste por vista mediante plane sweeping, estima profundidad por vista y desproyecta las características 2D a un grid de vóxeles 3D. Después, un decodificador 3D disperso refina esas características y predice los parámetros de una gaussiana 3D por cada vóxel ocupado, lo que permite controlar adaptativamente la densidad según la complejidad de la escena. El repositorio de Hugging Face (6,6 GB) incluye checkpoints propios y de las líneas base entrenadas con las mismas vistas de entrada.

Es relevante ahora porque la síntesis de vistas noveles y la reconstrucción 3D feed-forward están desplazando a los pipelines de optimización por escena, y VolSplat ofrece una alternativa con predicción en espacio 3D y control adaptativo de densidad, además de datos preprocesados de RE10K y ACID publicados para facilitar la reproducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red Transformer para extracción de características 2D + volúmenes de coste por plane sweeping + módulo de predicción de profundidad + decodificador 3D disperso (MinkowskiEngine) que predice parámetros de gaussianas 3D por vóxel |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada de imágenes multi-vista) |
| Tipos de cuantizacion | no disponible (checkpoints en punto flotante; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de visión 3D, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | checkpoints `.ckpt` (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline feed-forward de reconstrucción 3D: un backbone Transformer extrae características 2D de cada imagen de entrada; con plane sweeping se construyen volúmenes de coste por vista; un módulo de predicción de profundidad estima un mapa de profundidad por vista; las características 2D se desproyectan al espacio 3D formando un grid de vóxeles; y un decodificador 3D disperso (implementado con MinkowskiEngine) refina las características y predice los parámetros de una gaussiana 3D por cada vóxel ocupado. Finalmente, las vistas noveles se renderizan a partir de las gaussianas predichas.

El entrenamiento se realiza sobre los datasets RE10K y ACID (con versiones preprocesadas publicadas por los autores en Hugging Face) y, para ScanNet, se sigue el protocolo de FreeSplat a resolución 256x256. El código se ha desarrollado y probado con PyTorch 2.4.0, CUDA 12.1 y Python 3.10, e incluye una versión modificada de MinkowskiEngine para facilitar la instalación en CUDA 12. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta de los datasets ni si se emplearon técnicas de refinamiento tipo RLHF/DPO (no aplicables a este tipo de modelo). La innovación técnica destacable es la predicción alineada con vóxeles, que sustituye el emparejamiento de características 2D por regresión de gaussianas desde características 3D y permite control adaptativo de la densidad de gaussianas según la complejidad de la escena.

## Capacidades

- Reconstrucción 3D feed-forward a partir de imágenes multi-vista.
- Síntesis de vistas noveles (novel-view synthesis) mediante renderizado de gaussianas 3D.
- Predicción de profundidad por vista como paso intermedio del pipeline.
- Regresión directa de parámetros de gaussianas 3D desde características 3D alineadas con vóxeles.
- Control adaptativo de la densidad de gaussianas según la complejidad de la escena.
- Decodificación 3D dispersa sobre vóxeles ocupados (MinkowskiEngine).
- No dispone de capacidades lingüísticas, de tool calling, de agentes ni multimodales de texto; es un modelo específico de visión 3D.

## Casos de uso

- Reconstrucción 3D rápida de escenas a partir de fotografías multi-vista: el pipeline feed-forward genera directamente gaussianas 3D sin optimización por escena, lo que permite obtener una representación 3D en una sola pasada de inferencia.
- Síntesis de vistas noveles para realidad aumentada y virtual: a partir de unas pocas imágenes de entrada se renderizan vistas desde ángulos no capturados, útil para insertar objetos o escenas en entornos AR/VR.
- Generación de activos 3D para videojuegos y simulación: el modelo produce representaciones de gaussianas 3D que pueden exportarse o renderizarse en motores gráficos para prototipado rápido de escenas.
- Navegación y percepción robótica: la predicción de profundidad por vista y la reconstrucción 3D feed-forward permiten construir mapas de entorno a partir de cámaras multi-vista en robots o vehículos.
- Evaluación comparativa de métodos de 3DGS feed-forward: el repositorio incluye checkpoints de líneas base (PixelSplat, MVSplat, TranSplat, DepthSplat, GGN) entrenados con las mismas vistas, lo que facilita reproducir comparativas en igualdad de condiciones.
- Investigación en reconstrucción 3D y visión por computador: los datos preprocesados de RE10K y ACID y el código de entrenamiento/evaluación permiten reproducir experimentos y desarrollar variantes del método.
- Digitalización de interiores y espacios: con el protocolo de ScanNet a 256x256, el modelo puede aplicarse a la reconstrucción de escenas interiores para visores 3D o planificación de espacios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de métricas (PSNR, SSIM, LPIPS u otras) ni comparativas numéricas con las líneas base; únicamente se listan los checkpoints de los métodos comparados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 6,6 GB e incluye varios checkpoints (VolSplat y cinco líneas base), por lo que el peso de un checkpoint individual es una fracción de ese tamaño.
- GPU recomendadas: no disponible. El entorno de desarrollo usa CUDA 12.1 y MinkowskiEngine, lo que requiere GPU NVIDIA compatible con CUDA 12.
- Cabe en GPU de consumo: no disponible; no se documentan requisitos mínimos de VRAM.
- Opciones de despliegue: inferencia mediante el código oficial de PyTorch (repositorio de GitHub), con dependencias torch 2.4.0, xformers 0.0.27.post2 y MinkowskiEngine. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Enfoque | Predicción de gaussianas | Licencia | Disponibilidad |
|---|---|---|---|---|
| VolSplat | 3DGS feed-forward con predicción alineada con vóxeles | Desde características 3D, densidad adaptativa | MIT | Checkpoint en Hugging Face (lhmd/VolSplat) |
| PixelSplat | 3DGS feed-forward alineado con píxeles | Desde características 2D | no disponible en la información | Checkpoint baseline incluido en el repo de VolSplat |
| MVSplat | 3DGS feed-forward con volúmenes de coste | Desde características 2D | no disponible en la información | Checkpoint baseline incluido en el repo de VolSplat |
| TranSplat | 3DGS feed-forward basado en Transformer | Desde características 2D | no disponible en la información | Checkpoint baseline incluido en el repo de VolSplat |
| DepthSplat | 3DGS feed-forward con predicción de profundidad | Desde características 2D | no disponible en la información | Checkpoint baseline incluido en el repo de VolSplat |
| GGN | 3DGS feed-forward | no disponible en la información | no disponible en la información | Checkpoint baseline incluido en el repo de VolSplat |

Los datos de parámetros, longitud de contexto y rendimiento numérico de los modelos comparados no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al entrenarse con RE10K, ACID y ScanNet, el rendimiento puede degradarse en dominios visuales alejados de esos datasets.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero la reconstrucción 3D puede generar geometría o texturas plausibles pero incorrectas en regiones con poca cobertura multi-vista.
- Limitaciones de contexto o idioma: no es un modelo lingüístico; no se documentan limitaciones de idioma. La información sobre el número máximo de vistas de entrada no está disponible.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución y sin garantía; los datasets de entrenamiento (RE10K, ACID, ScanNet) tienen sus propias licencias que deben respetarse.
- Caveats para producción: el pipeline depende de MinkowskiEngine con instalación manual y de CUDA 12.1; el modelo se ha evaluado a resolución 256x256, por lo que el rendimiento a resoluciones superiores no está documentado; no se han publicado métricas de latencia ni requisitos de VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lhmd/VolSplat
- Paper (arXiv): https://arxiv.org/abs/2509.19297
- Página del proyecto: https://lhmd.top/volsplat
- Código en GitHub: https://github.com/ziplab/VolSplat
- Dataset RE10K preprocesado: https://huggingface.co/datasets/lhmd/re10k_torch
- Dataset ACID preprocesado: https://huggingface.co/datasets/lhmd/acid_torch
- Referencia de formato de datasets (ZPressor): https://github.com/ziplab/ZPressor?tab=readme-ov-file#datasets
- Referencia de protocolo ScanNet (FreeSplat): https://github.com/wangys16/FreeSplat
