# chengkunli96/GSR2

## Resumen

GSR² (Gaussian Splatting with Reflectance Regularization) es un metodo de reconstruccion 3D de escenas endoscopicas basado en Gaussian Splatting, desarrollado por Chengkun Li, Kai Chen, Shi Qiu, Jason Ying-Kuen Chan y Qi Dou en la Chinese University of Hong Kong, y presentado en IROS 2025. El repositorio de Hugging Face no contiene un modelo generativo de lenguaje, sino 23 checkpoints de inferencia especificos de escena exportados de los experimentos originales: cada checkpoint reconstruye una escena endoscopica concreta y debe usarse con las poses de camara correspondientes.

El problema que resuelve es la reconstruccion y síntesis de vistas novedosas (novel view synthesis) en escenas endoscopicas, donde las superficies humedas y especulares dificultan la separacion entre reflectancia y geometria. GSR² introduce una regularizacion de reflectancia que mejora la calidad de la reconstruccion frente a enfoques previos. Es relevante en el ambito de la vision por computador medica y la robótica quirurgica, ya que permite generar vistas y geometria 3D a partir de video endoscopico.

Los checkpoints se distribuyen en formato PyTorch (`.pt`), con un tamano total de repositorio de 2,2 GB, y cubren tres conjuntos de datos: C3VD (18 checkpoints), SCARED (3) y SimCol3D (2). No se trata de un modelo de proposito general: para reconstruir una escena nueva es necesario entrenar un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gaussian Splatting con rama de reflectancia (shading) y representacion de materiales e iluminacion; no es un transformer |
| Parametros totales | no disponible (el numero de gaussianas varia por escena y se detalla en el manifest) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de la model card; no aplica a la tarea) |
| Licencia | no disponible (la model card indica que no se especifica una licencia adicional para los pesos; el software upstream tiene su propia licencia) |
| Formato de pesos | PyTorch (`.pt`), cargables con `torch.load(..., weights_only=True)` |

## Arquitectura y entrenamiento

GSR² se basa en Gaussian Splatting 3D, una representacion explicita de la escena mediante nubes de gaussianas 3D con radiancia en armonicos esfericos. Sobre esta base, el metodo anade una rama de shading que modela materiales e iluminacion, junto con una regularizacion de reflectancia disenada para escenas endoscopicas con superficies especulares. Los checkpoints almacenan la geometria gaussiana, la radiancia en armonicos esfericos, los materiales y la iluminacion, pero omiten el estado del optimizador.

El entrenamiento se realizo por escena, con supervisión monocular opcional en la inicializacion: el prior por defecto combina profundidad y normales (`dn`), existe una variante solo con profundidad (`depth`) y una sin priors (`none`). Los checkpoints principales corresponden a 20k iteraciones; los nueve baselines de C3VD a 7k iteraciones preceden a la regularizacion de reflectancia y carecen de rama de shading entrenada. Los datos de entrenamiento provienen de los conjuntos C3VD, SCARED y SimCol3D, y el repositorio no incluye imagenes fuente, ficheros de camara ni datos de entrenamiento.

## Capacidades

- Reconstruccion 3D de escenas endoscopicas a partir de las poses de camara y los datos de la escena correspondiente.
- Sintesis de vistas novedosas (novel view synthesis) mediante renderizado de las gaussianas.
- Prediccion de profundidad y normales de superficie, evaluada con metricas especificas (Depth RMSE y Normal MAE).
- Modelado de materiales e iluminacion mediante la rama de shading (PBR) en los checkpoints con regularizacion de reflectancia.
- Soporte de tres variantes de inicializacion: profundidad y normales (`dn`), solo profundidad (`depth`) y sin priors (`none`).
- No soporta generacion de texto, codigo, tool calling, agentes ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Reconstruccion de escenas de colonoscopia simulada en investigacion: cargar un checkpoint de C3VD (por ejemplo, `weights/trans_t1_a.pt`) y renderizar la escena con las poses de camara correspondientes para evaluar calidad de reconstruccion.
- Evaluacion comparativa de metodos de Gaussian Splatting: usar los checkpoints de 7k y 20k iteraciones para medir el efecto de la regularizacion de reflectancia en PSNR, SSIM, LPIPS, profundidad y normales.
- Generacion de vistas sinteticas para aumento de datos en vision medica: renderizar vistas novedosas a partir de una escena reconstruida para entrenar o validar otros modelos de segmentacion o deteccion endoscopica.
- Investigacion en robótica quirurgica: emplear la reconstruccion 3D y las normales de superficie como entrada para planificacion de trayectorias o navegacion endoscopica en entornos simulados.
- Estudio de separacion de reflectancia e iluminacion: analizar las salidas de la rama de shading y materiales en escenas con superficies especulares, comparando las variantes con y sin priors.
- Reproduccion de resultados de IROS 2025: verificar las metricas reportadas en el paper usando los checkpoints archivados y el manifest con las puntuaciones medidas por escena.

## Benchmarks y rendimiento

Resultados medidos sobre los checkpoints por defecto de 20k iteraciones con la rama de armonicos esfericos:

| Dataset | PSNR (dB) | SSIM | LPIPS | Depth RMSE (mm) | Normal MAE (grados) |
|---|---:|---:|---:|---:|---:|
| C3VD | 34.142 | 0.899 | 0.280 | 3.378 | 35.274 |
| SCARED | 24.767 | 0.728 | 0.348 | 5.855 | no disponible |
| SimCol3D | 31.559 | 0.965 | 0.076 | 6.381 | no disponible |

Notas de la model card: en C3VD, las tres variantes de 20k coinciden con la Tabla III del paper; el modelo por defecto da 35.274 grados de Normal MAE, y los 35.772 grados de la Tabla II corresponden a la variante sin priors. En SCARED, la profundidad coincide con la Tabla II, pero los resultados RGB difieren de la Tabla I (25.228 / 0.730 / 0.336); la rama PBR auxiliar de `dataset9k1` renderiza mal (7.205 dB) y debe usarse la rama de radiancia por defecto. En SimCol3D, el archivo cubre una escena con cuatro vistas de test y el modelo por defecto difiere de las Tablas I y II (32.065 / 0.967 / 0.086 y 5.598 mm); el modelo solo de profundidad mide 5.595 mm.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 2,2 GB y cada checkpoint individual es una fraccion de ese tamano, por lo que la inferencia de una escena es ligera en memoria.
- GPU recomendadas: no disponibles en la informacion proporcionada; el metodo usa PyTorch y Gaussian Splatting, por lo que se recomienda una GPU con soporte CUDA, aunque no se especifican modelos concretos.
- Cabe en GPU consumer: no confirmado en la documentacion disponible, pero el tamano de los checkpoints sugiere que si es viable en GPU consumer; no se detalla cuales.
- Opciones de despliegue: el repositorio oficial de codigo GSR² (`render.py`) con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. El paper reporta comparaciones frente a metodos de reconstruccion endoscopica en las Tablas I, II y III, pero los nombres y resultados de esos metodos no se detallan en la model card.

## Limitaciones y advertencias

- Los checkpoints son especificos de escena: no generalizan a escenas nuevas sin reentrenar.
- Los resultados son reconstrucciones de investigacion y no han sido validados para uso clinico.
- Las nubes de puntos RGB-D originales se construyeron antes del split final y pueden incluir geometria de vistas reservadas (held-out), lo que afecta a todas las variantes de prior.
- En SCARED, la rama PBR auxiliar de `dataset9k1` renderiza mal (7.205 dB); hay que usar la rama de radiancia por defecto para vistas novedosas.
- En SimCol3D, el modelo por defecto difiere de los resultados reportados en el paper.
- La licencia de los pesos no esta especificada; el uso comercial queda sujeto a la licencia del software upstream y a los terminos de los conjuntos de datos C3VD, SCARED y SimCol3D.
- El repositorio no incluye imagenes fuente, ficheros de camara ni datos de entrenamiento; es necesario obtenerlos de los conjuntos originales.
- No es un modelo de lenguaje: no tiene capacidades de generacion de texto, razonamiento, codigo ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/chengkunli96/GSR2
- Codigo: https://github.com/chengkunli96/GSR2
- Proyecto: https://med-air.github.io/GSR2/
- Paper (DOI): https://doi.org/10.1109/IROS60139.2025.11247248
- Manifest de checkpoints: https://huggingface.co/chengkunli96/GSR2/blob/main/manifest.json
- Checksums: https://huggingface.co/chengkunli96/GSR2/blob/main/SHA256SUMS
- Documentacion de datos: https://github.com/chengkunli96/GSR2/blob/main/docs/DATA.md
- Licencia del software upstream: https://github.com/chengkunli96/GSR2/blob/main/LICENSE.md
- Dataset C3VD: https://durrlab.github.io/C3VD/
- Dataset SCARED: https://endovissub2019-scared.grand-challenge.org/
- Dataset SimCol3D: https://doi.org/10.5522/04/24077763.v1
