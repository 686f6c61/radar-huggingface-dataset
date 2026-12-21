# CaiYuanhao/MST

## Resumen

MST (Mask-guided Spectral-wise Transformer) es una familia de modelos y toolbox en PyTorch para la reconstruccion de imagenes hiperespectrales (HSI) a partir de mediciones comprimidas codificadas (spectral compressive imaging, SCI). Lo desarrolla Yuanhao Cai y colaboradores (Jing Lin, Xiaowan Hu, Haoqian Wang, Xin Yuan, Yulun Zhang, Radu Timofte, Luc Van Gool) y se publico originalmente en CVPR 2022. El repositorio de Hugging Face `CaiYuanhao/MST` actua como model zoo de checkpoints preentrenados de MST, CST, DAUHST, BiSRNet, MST++, HDNet y otras lineas base de reconstruccion espectral.

El modelo resuelve un problema de imagen inversa: recuperar un cubo hiperespectral de 28 bandas espectrales a partir de una unica instantanea codificada y de la mascara de sensado correspondiente. La arquitectura es un transformer con atencion guiada por la mascara de sensado y modelado de dependencias entre canales espectrales, en lugar de atencion espacial clasica. Es relevante porque la reconstruccion SCI es la base de camaras snapshot de bajo coste para teledeteccion, vision medica y agricultura, y porque la familia MST ha ganado el NTIRE 2022 en Spectral Recovery from RGB Images (con MST++) y ha quedado subcampeona en el NTIRE 2024 de Low-Light Image Enhancement (Retinexformer y MST++).

Conviene aclarar que este no es un modelo de lenguaje: no genera texto ni codigo. Es un modelo de vision para reconstruccion espectral, con 28 bandas simuladas, y la tarea es distinta de reconstruir espectros a partir de fotografias RGB ordinarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion espectral guiada por mascara de sensado (Mask-guided Spectral-wise Transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de imagen y medicion codificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints PyTorch (`.pth`); tamano del repo 0.5 GB |
| Bandas espectrales de salida | 28 (simulacion) |
| Libreria | PyTorch |
| Pipeline de Hugging Face | no disponible |

## Arquitectura y entrenamiento

MST es un transformer disenado especificamente para SCI. En lugar de aplicar autoatencion sobre tokens espaciales, emplea atencion "spectral-wise": agrupa tokens por bandas espectrales y modela las dependencias entre canales, que es donde reside la mayor parte de la informacion redundante en un cubo hiperespectral. Ademas, incorpora la mascara de sensado (sensing mask) como informacion guia dentro del bloque de atencion, de modo que la red conoce el patron de codificacion fisico con el que se capturo la medicion. El repositorio agrupa variantes con enfoques complementarios: CST (transformer disperso coarse-to-fine, ECCV 2022), DAUHST (unfolding con degradacion conocida y half-shuffle transformer, NeurIPS 2022), BiSRNet (version binarizada, NeurIPS 2023), MST++ (multi-stage para recuperacion desde RGB, CVPR Workshops 2022) y HDNet (aprendizaje dual-domain de alta resolucion, CVPR 2022).

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion exacta de los datasets, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un modelo de vision de este tipo). Tampoco se detallan innovaciones de decodificacion especulativa ni atencion lineal. La innovacion tecnica destacable es el mecanismo de atencion espectral guiada por mascara, que reduce el coste computacional frente a la autoatencion espacial completa manteniendo la fidelidad de reconstruccion.

## Capacidades

- Reconstruccion de cubos hiperespectrales de 28 bandas a partir de mediciones comprimidas codificadas (snapshot compressive imaging).
- Reconstruccion espectral a partir de imagenes RGB (variante MST++, ganadora del NTIRE 2022).
- Modelado de dependencias entre canales espectrales mediante atencion spectral-wise.
- Integracion de la mascara de sensado como guia en el proceso de reconstruccion.
- Soporte de multiples arquitecturas de reconstruccion en un mismo toolbox (MST, CST, DAUHST, BiSRNet, MST++, HDNet y otras lineas base).
- Capacidad de ejecucion en modo simulacion con 28 bandas espectrales.
- No soporta generacion de texto, codigo, tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales fuera de la reconstruccion espectral.

## Casos de uso

- Teledeteccion y observacion de la Tierra: reconstruccion de cubos hiperespectrales de 28 bandas a partir de una unica instantanea codificada capturada por un sensor snapshot, lo que permite misiones con menor coste y complejidad optica que los escaneres pushbroom.
- Agricultura de precision: estimacion de indices de vegetacion y estado de cultivos a partir de cubos espectrales reconstruidos en campo, usando la variante MST para recuperar las bandas necesarias con una sola captura.
- Vision medica e imagen biologica: reconstruccion de imagenes hiperespectrales para analisis de tejidos o diagnostico asistido, donde la captura snapshot reduce el tiempo de adquisicion y el movimiento del paciente.
- Inspeccion industrial y control de calidad: deteccion de defectos o contaminantes mediante firmas espectrales reconstruidas en linea, aprovechando la capacidad del toolbox para integrar distintos modelos y comparar resultados.
- Investigacion en imagen inversa: uso de los checkpoints preentrenados como linea base reproducible para experimentos de reconstruccion SCI, con implementaciones de referencia de MST, CST, DAUHST, BiSRNet y HDNet.
- Demostraciones y prototipado: despliegue de las demos online de Hugging Face Spaces (SCI Reconstruction y RGB-to-HSI) para validar rapidamente el comportamiento del modelo con datos de ejemplo antes de integrarlo en un pipeline propio.
- Compresion y transmision eficiente de informacion espectral: captura de una medicion codificada de menor dimension y reconstruccion posterior del cubo completo, util en sistemas con ancho de banda limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona los premios NTIRE 2022 (Winner en Spectral Recovery from RGB Images con MST++) y NTIRE 2024 (First Runner-Up en Low-Light Image Enhancement con Retinexformer y MST++), pero no incluye cifras de PSNR, SSIM, SAM ni comparativas numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repositorio es de 0.5 GB, lo que sugiere checkpoints de varios modelos y no un unico peso de gran tamano.
- GPU recomendadas: no disponible. Al tratarse de un transformer de vision para imagenes hiperespectrales, es esperable que funcione en GPU consumer de gama media-alta, pero no se confirma en la informacion disponible.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: checkpoints PyTorch; el repositorio incluye demos en Hugging Face Spaces (Gradio). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MST | Transformer spectral-wise para SCI | no disponible | no aplica | NTIRE 2022 Winner (MST++) | Apache 2.0 | Hugging Face y GitHub |
| CST | Transformer disperso coarse-to-fine para SCI | no disponible | no aplica | no disponible | no disponible | Incluido en el toolbox MST |
| DAUHST | Unfolding con half-shuffle transformer para SCI | no disponible | no aplica | no disponible | no disponible | Incluido en el toolbox MST |
| HDNet | Aprendizaje dual-domain de alta resolucion para SCI | no disponible | no aplica | no disponible | no disponible | Incluido en el toolbox MST |
| BiSRNet | Version binarizada para SCI | no disponible | no aplica | no disponible | no disponible | Incluido en el toolbox MST |

Los modelos comparables son las propias variantes incluidas en el mismo toolbox, ya que no se dispone de datos de modelos externos de reconstruccion SCI en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse ni usarse para generacion de texto, codigo, agentes o tareas conversacionales.
- La reconstruccion se limita a 28 bandas espectrales en la simulacion; no se garantiza generalizacion a otros rangos o numero de bandas sin reentrenamiento.
- La tarea es distinta de reconstruir espectros a partir de fotografias RGB ordinarias; confundir ambos escenarios lleva a resultados incorrectos.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma (no aplican en el sentido habitual de un LLM, pero tampoco se documentan sesgos en la reconstruccion espectral).
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre la idoneidad para aplicaciones criticas.
- No se documentan requisitos de hardware, latencias ni throughput, por lo que cualquier estimacion de despliegue debe validarse experimentalmente.
- Los premios NTIRE corresponden a soluciones de retos asociados (MST++ y Retinexformer) y no necesariamente al checkpoint concreto de MST incluido en este repositorio.
- El repositorio tiene un numero bajo de descargas (64) y likes (2), lo que sugiere una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/CaiYuanhao/MST
- Dataset asociado: https://huggingface.co/datasets/CaiYuanhao/MST
- Demo online SCI Reconstruction: https://huggingface.co/spaces/CaiYuanhao/MST
- Demo online RGB-to-HSI: https://huggingface.co/spaces/CaiYuanhao/MST-plus-plus
- Codigo en GitHub: https://github.com/caiyuanhao1998/MST
- Proyecto MST++: https://github.com/caiyuanhao1998/MST-plus-plus/
- Paper MST (CVPR 2022): https://arxiv.org/abs/2111.07910
- Paper CST (ECCV 2022): https://arxiv.org/abs/2203.04845
- Paper DAUHST (NeurIPS 2022): https://arxiv.org/abs/2205.10102
- Paper BiSRNet (NeurIPS 2023): https://arxiv.org/abs/2305.10299
- Paper HDNet (CVPR 2022): https://arxiv.org/abs/2203.02149
- Resultados NTIRE 2024: https://codalab.lisn.upsaclay.fr/competitions/17640#results
- Explicacion en Zhihu (MST): https://zhuanlan.zhihu.com/p/501101943
- Explicacion en Zhihu (CST): https://zhuanlan.zhihu.com/p/544979161
- Explicacion en Zhihu (DAUHST): https://zhuanlan.zhihu.com/p/576280023
