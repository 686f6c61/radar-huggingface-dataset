# CaiYuanhao/BiSCI

## Resumen

BiSCI es un conjunto de herramientas y checkpoints preentrenados en PyTorch para la reconstruccion de imagenes hiperespectrales mediante compresion espectral binaria (binarized spectral compressive imaging). Lo desarrolla Yuanhao Cai y colaboradores (Yuxin Zheng, Jing Lin, Xin Yuan, Yulun Zhang, Haoqian Wang), y se publico en NeurIPS 2023 con el articulo "Binarized Spectral Compressive Imaging" (arXiv:2305.10299).

El modelo principal es BiSRNet (Binarized Spectral-Redistribution Network), una red neuronal binaria que reconstruye cubos hiperespectrales de 28 bandas espectrales a partir de mediciones comprimidas tipo snapshot (CASSI). El repositorio incluye 12 checkpoints: 8 para experimentos de simulacion y 4 para experimentos reales, cubriendo BiSRNet y siete lineas base de redes binarias (BiConnect, BNN, Bi-Real Net, IR-Net, ReActNet, BBCU y BTM).

Es relevante porque demuestra que es posible obtener reconstruccion hiperespectral competitiva con pesos binarizados, lo que reduce drasticamente el coste computacional y de memoria frente a redes en coma flotante, un aspecto critico para sistemas de imagen espectral embebidos o de bajo consumo. No es un modelo de lenguaje ni un modelo generativo de texto: es un modelo de vision para reconstruccion de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional binaria (BiSRNet: Binarized Spectral-Redistribution Network) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | Pesos binarios (binarizacion de pesos en las unidades BiSR-Conv); no se documentan otros esquemas de cuantizacion |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints PyTorch (`.pth`); repositorio de 0.0 GB en Hugging Face |

## Arquitectura y entrenamiento

BiSRNet introduce las unidades BiSR-Conv, que redistribuyen las representaciones espectrales antes de la binarizacion y emplean una aproximacion escalable de tangente hiperbolica durante la retropropagacion para estabilizar el entrenamiento de redes binarias. La red reconstruye cubos hiperespectrales de 28 bandas a partir de mediciones codificadas de tipo snapshot (CASSI, coded aperture snapshot spectral imaging).

El toolbox BiSCI soporta ocho arquitecturas de redes binarias: BiConnect, BNN, Bi-Real Net, IR-Net, ReActNet, BBCU, BTM y BiSRNet. Se liberan 12 checkpoints (8 de simulacion y 4 reales); para los cuatro metodos sin checkpoint real publicado (Bi-Real Net, IR-Net, BBCU y BTM) es necesario entrenar con el codigo de entrenamiento real antes de evaluar. En simulacion, las mediciones se generan a partir del ground truth hiperespectral y la mascara de sensado proporcionados; en pruebas reales se reconstruyen directamente las mediciones capturadas. No se detallan en la informacion disponible el numero de tokens ni la composicion exacta del dataset de entrenamiento, ni si se emplearon tecnicas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Reconstruccion de imagenes hiperespectrales de 28 bandas espectrales a partir de mediciones comprimidas tipo snapshot (CASSI).
- Reconstruccion en escenarios de simulacion (a partir de ground truth y mascara de sensado) y en escenarios reales (a partir de mediciones capturadas).
- Ejecucion con pesos binarizados, lo que reduce el coste computacional y de memoria frente a redes en coma flotante.
- Soporte de un conjunto de ocho arquitecturas de redes binarias dentro del mismo toolbox.
- Demo local en Gradio que muestra la entrada RGB, la medicion CASSI y las 28 bandas espectrales reconstruidas.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidades de agente ni capacidades multilingues: es un modelo de vision especializado.

## Casos de uso

- Imagen hiperespectral en sistemas embebidos: BiSRNet permite reconstruir cubos de 28 bandas con pesos binarios, lo que reduce el consumo de memoria y computo y facilita su despliegue en plataformas con recursos limitados.
- Investigacion en compresion espectral: el toolbox proporciona ocho arquitecturas binarias y 12 checkpoints para comparar metodos de binarizacion en reconstruccion CASSI de forma reproducible.
- Validacion de pipelines CASSI en simulacion: a partir de un ground truth hiperespectral y una mascara de sensado se generan mediciones sinteticas y se evalua la calidad de reconstruccion de cada metodo.
- Reconstruccion de capturas reales: los checkpoints reales (BiConnect, BNN, ReActNet y BiSRNet) reconstruyen directamente mediciones capturadas por un sistema CASSI real.
- Demo interactiva para prototipado: la demo Gradio permite inspeccionar visualmente la entrada RGB, la medicion CASSI y las 28 bandas reconstruidas antes de integrar el modelo en un pipeline mayor.
- Linea base para nuevas tecnicas de binarizacion: los checkpoints de Bi-Real Net, IR-Net, ReActNet, BBCU y BTM sirven como referencia para medir mejoras de nuevos metodos de cuantizacion binaria en imagen espectral.
- Formacion y docencia: el repositorio y el articulo de NeurIPS 2023 documentan el pipeline completo (instalacion, descarga de pesos, entrenamiento y evaluacion) para estudiar redes binarias aplicadas a vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA: el repositorio indica explicitamente el uso de Python 3.10 y una GPU NVIDIA; la configuracion probada emplea PyTorch 2.5.1 con wheels CUDA 12.1.
- VRAM estimada: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible; el autor solo especifica GPU NVIDIA sin modelo concreto.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ejecucion directa con PyTorch (checkpoints `.pth`) y demo local en Gradio; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BiSRNet (BiSCI) | Red binaria para reconstruccion hiperespectral CASSI | no disponible | no aplica | Apache 2.0 | Checkpoints en Hugging Face y codigo en GitHub |
| BiConnect | Red binaria para reconstruccion hiperespectral CASSI | no disponible | no aplica | Apache 2.0 (dentro de BiSCI) | Checkpoints de simulacion y reales en BiSCI |
| BNN | Red binaria para reconstruccion hiperespectral CASSI | no disponible | no aplica | Apache 2.0 (dentro de BiSCI) | Checkpoints de simulacion y reales en BiSCI |
| ReActNet | Red binaria para reconstruccion hiperespectral CASSI | no disponible | no aplica | Apache 2.0 (dentro de BiSCI) | Checkpoints de simulacion y reales en BiSCI |

No se dispone de datos de parametros ni de rendimiento comparativo entre estas arquitecturas en la informacion proporcionada; todas ellas se distribuyen dentro del mismo toolbox BiSCI bajo licencia Apache 2.0.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no soporta generacion de texto, razonamiento, codigo ni capacidades multilingues; cualquier evaluacion debe hacerse en el dominio de reconstruccion de imagen hiperespectral.
- La reconstruccion esta limitada a cubos de 28 bandas espectrales y a mediciones de tipo snapshot CASSI; no se documenta soporte para otros rangos espectrales o modalidades.
- Solo cuatro de los ocho metodos tienen checkpoint real publicado (BiConnect, BNN, ReActNet y BiSRNet); para Bi-Real Net, IR-Net, BBCU y BTM es necesario entrenar con el codigo real antes de evaluar.
- Cada checkpoint requiere la arquitectura y el ajuste de metodo correspondientes en el toolbox; cargar un checkpoint con una configuracion distinta produce resultados invalidos.
- El repositorio en Hugging Face figura con tamano 0.0 GB, por lo que los pesos deben descargarse siguiendo las instrucciones del repositorio de GitHub y el `config.json` raiz.
- No se han publicado resultados de benchmarks en la informacion disponible, por lo que no es posible verificar el rendimiento cuantitativo frente a alternativas.
- Riesgo de sesgo y de alucinacion: no aplica en el sentido habitual de modelos generativos, pero la calidad de reconstruccion depende de la mascara de sensado, del ground truth y de las condiciones de captura.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; conviene revisar los terminos completos antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CaiYuanhao/BiSCI
- Repositorio GitHub: https://github.com/caiyuanhao1998/BiSCI
- Articulo arXiv: https://arxiv.org/abs/2305.10299
- Demo RGB-to-HSI (Hugging Face Spaces): https://huggingface.co/spaces/CaiYuanhao/MST-plus-plus
- Demo de reconstruccion SCI (Hugging Face Spaces): https://huggingface.co/spaces/CaiYuanhao/MST
- Interpretacion en Zhihu: https://zhuanlan.zhihu.com/p/668862020
