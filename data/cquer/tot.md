# Cquer/ToT

## Resumen

ToT (Trash or Treasure?) es un conjunto de checkpoints de inferencia para la eliminacion de reflejos en imagenes polarizadas, presentado en el articulo "Trash or Treasure? Rethinking Polarization for Reflection Removal", aceptado en ICLR 2027. Lo desarrolla un equipo conjunto de la Beijing University of Posts and Telecommunications, el National Institute of Informatics (NII), Vivo y la Peking University, y su publicacion en Hugging Face corre a cargo del usuario Cquer.

El modelo resuelve un problema clasico de vision por computador: separar la imagen transmitida a traves de un cristal de los reflejos superpuestos, aprovechando informacion de polarizacion. En lugar de predecir directamente la imagen limpia, el sistema propone tres hipotesis congeladas de backbone (`T_rgb`, `T_pol` y `T_veil`) y entrena un modulo de fusion convexa de tres ramas denominado `GateUNet` que combina esas hipotesis de forma adaptativa.

Es relevante porque reformula el papel de la polarizacion en la eliminacion de reflejos: no se usa como una entrada mas, sino como una de las hipotesis que un gate aprende a ponderar. El repositorio ocupa 0,1 GB e incluye checkpoints de 5 folds por cada uno de los tres backbones con los que se entreno (DAI, GenSIRR y WindowSeat).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GateUNet, red de fusion convexa de tres ramas sobre backbones congelados (`T_rgb`, `T_pol`, `T_veil`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en punto flotante) |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (checkpoints por fold: `gate_t3_fold{0..4}_last.pt`, `gate_t3gen_fold{0..4}_last.pt`, `gate_t3ws_fold{0..4}_last.pt`) |

## Arquitectura y entrenamiento

El sistema se organiza en dos niveles. En el primer nivel hay tres backbones congelados que generan hipotesis de restauracion: `T_rgb` (a partir de la componente RGB), `T_pol` (a partir de la informacion de polarizacion) y `T_veil` (orientada a estimar el velo o reflejo). Sobre esas tres hipotesis se entrena un modulo `GateUNet` que realiza una fusion convexa de tres ramas, es decir, aprende pesos por pixel que combinan las tres predicciones.

El entrenamiento se realizo sobre tres backbones de referencia distintos y congelados: Dereflection-Any-Image (DAI), GenSIRR y WindowSeat. Para cada uno de ellos se entrenaron 5 folds y se publican los checkpoints de la ultima epoca (`_last`). No se especifica en la informacion disponible el numero de tokens, el tamano del dataset, la composicion de los datos ni si se emplearon tecnicas de RLHF o DPO, algo esperable en un modelo de vision y que no aplica en este caso.

La innovacion tecnica destacable es el planteamiento de "trash or treasure": la polarizacion no se trata como una senal que haya que explotar siempre, sino como una fuente de hipotesis que puede ser valiosa o perjudicial segun la escena, y el gate aprende a decidir cuanto peso darle frente a la rama RGB y a la rama de velo.

## Capacidades

- Eliminacion de reflejos en imagenes capturadas con camaras sensibles a la polarizacion.
- Fusion adaptativa de tres hipotesis de restauracion mediante una red de gates por pixel.
- Restauracion de imagen general orientada a escenas vistas a traves de cristales (escaparates, ventanas, cristales de coche).
- Inferencia sobre imagenes polarizadas nuevas de tamano arbitrario, segun indica la model card.
- Soporte de ensemble: promedio aritmetico de las salidas de los 5 folds de un mismo backbone.
- Seleccion de backbone de entrenamiento (DAI, GenSIRR o WindowSeat) segun el dominio de aplicacion.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente ni soporte multilingue, al no ser un modelo de lenguaje.

## Casos de uso

- Restauracion de fotografia a traves de cristales en produccion: el modelo se aplica a imagenes polarizadas capturadas con camaras con filtro de polarizacion para eliminar reflejos en escaparates y ventanas, usando el checkpoint del backbone cuyo dominio coincida con el de la escena.
- Vision por computador para automocion: eliminacion de reflejos en parabrisas y cristales de vehiculos antes de alimentar modulos de deteccion de peatones o senales, donde el reflejo del salpicadero degrada la deteccion.
- Preprocesado en pipelines de inspeccion industrial: imagenes tomadas a traves de superficies transparentes o reflectantes en lineas de control de calidad, donde el gate decide si la senal de polarizacion aporta o perjudica.
- Fotografia computacional en dispositivos moviles: integracion del modulo de fusion en el pipeline de imagen de un telefono con sensor de polarizacion, aprovechando que el modelo es ligero (repositorio de 0,1 GB) y esta bajo licencia Apache 2.0.
- Investigacion en vision por computador: reproduccion de los resultados del articulo ICLR 2027 combinando los 5 folds por backbone, o uso de los checkpoints como linea base para nuevos metodos de eliminacion de reflejos.
- Sistemas de vigilancia y conduccion autonoma: limpieza de fotogramas de camaras instaladas tras cristales, donde el ensemble de 5 folds reduce la varianza de la prediccion a costa de multiplicar el coste de inferencia por cinco.
- Generacion de datos sinteticos de entrenamiento: uso del modelo para limpiar pares imagen-con-reflejo y construir datasets de restauracion de imagen etiquetados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 0,1 GB, por lo que los checkpoints son pequenos y cabe esperar requisitos de memoria reducidos, aunque no se detalla la huella exacta de cada checkpoint ni la de los backbones congelados.
- GPU recomendadas: no disponible. Al tratarse de una red convolucional de fusion sobre backbones congelados, es previsible que funcione en GPU consumer, pero no se confirma en la informacion proporcionada.
- Cabe en GPU consumer: no disponible de forma explicita.
- Opciones de despliegue: inferencia en PyTorch (checkpoints `.pt`); el autor proporciona el script `scripts/download_weights.py --target gate` para descargar los pesos. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de eliminacion de reflejos ni con metodos de restauracion de imagen comparables.

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para imagenes polarizadas; no es aplicable a imagenes RGB sin informacion de polarizacion, salvo que se use unicamente la rama `T_rgb` del backbone correspondiente.
- Requiere disponer de los backbones congelados (DAI, GenSIRR o WindowSeat) para generar las hipotesis `T_rgb`, `T_pol` y `T_veil`; los checkpoints publicados son solo el modulo de fusion `GateUNet`, no el sistema completo.
- El uso del ensemble de 5 folds multiplica por cinco el coste de inferencia; la model card ofrece la alternativa de usar un unico fold.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de dominio en la informacion disponible.
- No se especifican limitaciones de resolucion de imagen ni el rango de condiciones de captura (angulo de polarizacion, iluminacion) para los que el modelo es valido.
- La licencia Apache 2.0 permite uso comercial, pero los backbones de terceros (DAI, GenSIRR, WindowSeat) tienen sus propias licencias que deben verificarse por separado antes de un despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no consta pipeline declarado en Hugging Face, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cquer/ToT
- Repositorio de codigo: https://github.com/Yu-fei-Han/ToT-Pol
- Pagina del autor Yufei Han: https://yu-fei-han.github.io/homepage/
- Pagina del autor Chu Zhou: https://fourson.github.io/
- Pagina del autor Youwei Lyu: https://youweilyu.github.io/
- Pagina del autor Heng Guo: https://gh-home.github.io/
- Pagina del autor Si Li: https://teacher.bupt.edu.cn/lisi/zh_CN/index.htm
- Pagina del autor Boxin Shi: https://camera.pku.edu.cn/
- Pagina del autor Yunpeng Jia: https://sdmda.bupt.edu.cn/info/1061/1060.htm
- Pagina del autor Zhanyu Ma: https://zhanyuma.cn
