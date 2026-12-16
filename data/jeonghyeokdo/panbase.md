# JeonghyeokDo/PanBase

## Resumen

PanBase es un método de pansharpening (fusion de imagenes) para teledeteccion por satelite publicado por JeonghyeokDo (KAIST-VICLab) junto con el articulo arXiv:2611.32002, "Change the Base, Change the Game: Rethinking Pan-sharpening". El repositorio no contiene un unico modelo, sino los coeficientes PanBase y 129 checkpoints correspondientes a 15 backbones distintos, cada uno en su version original y con dos variantes PanBase (s_pan y s_ms), entrenados sobre WorldView-3, QuickBird y GaoFen-2.

La idea central es sustituir el punto de partida interpolado-LRMS que usan las redes de pansharpening por una estimacion fisica calibrada y consistente con la observacion, denotada s, calculada sin red neuronal. Esa estimacion se inyecta en la red como base residual global y como entrada adicional, segun la formulacion x̂ = s + f_φ(x_pan, x_ms, s). El pipeline declarado en Hugging Face es image-to-image y el repositorio ocupa 31,5 GB.

Su relevancia es metodologica mas que de producto: propone una modificacion agnostica al backbone que puede aplicarse a arquitecturas existentes de pansharpening sin cambiar el recetario de entrenamiento, y publica los pesos resultantes para reproducir las tablas del articulo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de 15 backbones de pansharpening (redes de fusion de imagenes) con base residual fisica PanBase; el repositorio no fija una arquitectura unica |
| Parametros totales | No disponible (depende del backbone; 129 checkpoints en 31,5 GB) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de vision image-to-image, no de texto) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en safetensors |
| Idiomas soportados | No disponible (no aplica: entrada y salida son imagenes) |
| Licencia | Mixta: CC BY-NC-SA 4.0 para coeficientes y checkpoints, mas los terminos del repositorio upstream de cada backbone; codigo Apache-2.0; datos de entrenamiento sin declaracion de licencia |
| Formato de pesos | safetensors (model.safetensors + config.json por checkpoint), con manifest.json de rutas, bytes y SHA-256 |

## Arquitectura y entrenamiento

PanBase no es una arquitectura unica sino un esquema de formulacion: la salida de la red se define como x̂ = s + f_φ(x_pan, x_ms, s), donde x_pan es la imagen pancromatica, x_ms la multiespectral y s una estimacion fisica calibrada calculada sin red. El repositorio incluye los coeficientes PanBase para WorldView-3, QuickBird y GaoFen-2, con dos geometrias cada uno (s_pan y s_ms); WorldView-2 reutiliza los coeficientes de WorldView-3.

Los 129 checkpoints cubren 15 backbones, cada uno en su version original y en las dos variantes PanBase. Cada backbone se entrena con su receta publicada, y las versiones original y PanBase emplean la misma receta y el mismo presupuesto de iteraciones, seleccionando el checkpoint por PSNR de validacion. Los datos de entrenamiento son PanCollection (WorldView-3, QuickBird, GaoFen-2); las imagenes no se redistribuyen en el repositorio. No se especifica en la informacion disponible el numero de tokens, la composicion detallada del dataset ni el uso de RLHF o DPO, que no aplican a un modelo de fusion de imagenes.

Seis celdas de la tabla del articulo no tienen checkpoint entrenado: BNNPan s_ms WV3, BNNPan s_ms QB, BNNPan s_ms GF2, U-Know-DiffPAN s_ms GF2, MMMamba s_ms QB y MMMamba s_ms GF2. El codigo de cada backbone no se almacena en el Hub: el script scripts/fetch_repos.sh descarga cada repositorio upstream en un commit fijado y aplica un parche.

## Capacidades

- Fusion de imagenes (pansharpening): combina una imagen pancromatica de alta resolucion espacial con una imagen multiespectral de menor resolucion para producir una imagen multiespectral de alta resolucion.
- Estimacion fisica de la base: calculo de s sin red neuronal, calibrada y consistente con la observacion, para WorldView-3, QuickBird y GaoFen-2 (y WorldView-2 por reutilizacion de coeficientes WV3).
- Evaluacion zero-shot en WorldView-2 usando checkpoints entrenados en WorldView-3 (opcion --eval-set wv2).
- Integracion plug-in en 15 backbones existentes de pansharpening sin cambiar la receta de entrenamiento.
- Salida de imagenes (pipeline image-to-image) en formato de imagen satelital multiespectral.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, soporte de agentes ni capacidades multilingues.

## Casos de uso

- Generacion de productos multiespectrales de alta resolucion a partir de imagenes WorldView-3: se aplica el checkpoint del backbone elegido con la variante PanBase s_pan o s_ms para obtener una imagen fusionada con mayor fidelidad radiometrica que partiendo de una interpolacion LRMS.
- Procesado de imagenes QuickBird y GaoFen-2 en pipelines de teledeteccion: los coeficientes y checkpoints especificos permiten ejecutar la fusion sobre escenas de esos sensores usando scripts/make_bases.py y scripts/infer.py.
- Evaluacion comparativa de backbones de pansharpening: los 129 checkpoints y los valores de tabla en MODEL_ZOO.md permiten reproducir las tablas del articulo y comparar metodos bajo el mismo protocolo.
- Investigacion sobre metodos de fusion guiados por fisica: la formulacion x̂ = s + f_φ(x_pan, x_ms, s) sirve como linea base para estudiar el efecto de sustituir la inicializacion interpolada por una estimacion calibrada.
- Transferencia a sensores no vistos: la evaluacion zero-shot en WorldView-2 con checkpoints WV3 permite medir la generalizacion entre sensores sin reentrenamiento.
- Analisis de escenas para aplicaciones cartograficas y de observacion de la Tierra que requieran detalle espacial de la pancromatica y contenido espectral del multiespectral, siempre que el uso sea no comercial por la licencia CC BY-NC-SA 4.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a los valores de tabla en MODEL_ZOO.md del repositorio de codigo y al articulo arXiv:2611.32002, pero no incluye cifras concretas (PSNR, SSIM, SAM, ERGAS u otras) en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio completo ocupa 31,5 GB y contiene 129 checkpoints, por lo que el peso de un checkpoint individual es una fraccion de ese total. No se indica el tamano por backbone.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; depende del backbone seleccionado y del tamano de las teselas de entrada.
- Opciones de despliegue: el flujo documentado es local mediante el repositorio de GitHub (scripts/fetch_repos.sh, scripts/make_bases.py, scripts/infer.py) y descarga de pesos con hf download. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PanBase | Metodo de pansharpening con 15 backbones y 129 checkpoints | No disponible por backbone | No aplica (image-to-image) | Valores de tabla en MODEL_ZOO.md; no incluidos en la informacion disponible | Mixta: CC BY-NC-SA 4.0 + terminos upstream por backbone | Hugging Face (JeonghyeokDo/PanBase) y GitHub KAIST-VICLab/PanBase |
| Backbones originales incluidos (15 metodos, version sin PanBase) | Redes de pansharpening | No disponible | No aplica | Linea base del articulo; cifras no disponibles aqui | Terminos de cada repositorio upstream | Repositorios upstream fijados por commit |
| Otros metodos de pansharpening de la literatura | Redes de fusion de imagenes | No disponible | No aplica | No disponible | Variable segun metodo | No disponible |

La comparativa cuantitativa con alternativas externas no esta disponible en la informacion proporcionada; la referencia natural son los propios backbones en su version original, que el articulo usa como linea base.

## Limitaciones y advertencias

- Licencia no comercial: los coeficientes y checkpoints se distribuyen bajo CC BY-NC-SA 4.0, por lo que el uso comercial queda restringido salvo autorizacion adicional.
- Licencia mixta: la etiqueta del Hub es "other" porque se anaden los terminos del repositorio upstream de cada backbone; es necesario revisar licenses/<Method>.md del metodo concreto antes de usarlo.
- Datos de entrenamiento sin licencia declarada: PanCollection no tiene declaracion de licencia y las imagenes son propiedad de Maxar y CRESDA; el repositorio no redistribuye imagenes.
- Cobertura incompleta: seis celdas de la tabla del articulo no tienen checkpoint entrenado (BNNPan s_ms WV3, QB y GF2; U-Know-DiffPAN s_ms GF2; MMMamba s_ms QB y GF2).
- Dependencia de codigo externo: los backbones no se incluyen en el Hub; hay que clonar cada repositorio upstream en un commit fijado y aplicar el parche, lo que afecta a la reproducibilidad a largo plazo.
- Sensores limitados: los coeficientes solo cubren WorldView-3, QuickBird y GaoFen-2, con WorldView-2 evaluado zero-shot con coeficientes WV3; no hay soporte declarado para otros sensores.
- Riesgo de artefactos de fusion: al ser un modelo de reconstruccion de imagenes, los errores se manifiestan como distorsiones espectrales o espaciales; no se documentan en la informacion disponible tasas de alucinacion ni evaluaciones de sesgo.
- Sin datos de benchmarks en la informacion disponible: no es posible verificar el rendimiento declarado sin consultar MODEL_ZOO.md o el articulo.

## Enlaces

- Hugging Face: https://huggingface.co/JeonghyeokDo/PanBase
- Carpeta de coeficientes PanBase: https://huggingface.co/JeonghyeokDo/PanBase/tree/main/panbase
- Carpeta de backbones: https://huggingface.co/JeonghyeokDo/PanBase/tree/main/backbones
- Carpeta de licencias: https://huggingface.co/JeonghyeokDo/PanBase/tree/main/licenses
- Articulo (arXiv): https://arxiv.org/abs/2611.32002
- Codigo: https://github.com/KAIST-VICLab/PanBase
- Pagina del proyecto: https://kaist-viclab.github.io/PanBase_site/
- Tabla de resultados (MODEL_ZOO.md): https://github.com/KAIST-VICLab/PanBase/blob/main/MODEL_ZOO.md
- Avisos de terceros (NOTICE.md): https://github.com/KAIST-VICLab/PanBase/blob/main/NOTICE.md
