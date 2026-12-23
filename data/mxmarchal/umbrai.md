# mxmarchal/umbrai

## Resumen

UmbrAI 2.2 es un modelo de vision por computador para generacion controlable de sombras proyectadas sobre capas RGBA transparentes a partir de una unica fotografia de producto. Lo desarrolla mxmarchal como proyecto de investigacion y experimentacion open source, con codigo MIT y pesos bajo licencia CC BY 4.0. El pipeline es de tipo image-to-image y se distribuye en formato ONNX, con variantes tambien en PyTorch.

El modelo resuelve un problema concreto de los flujos de packshot y comercio electronico: generar la sombra del producto de forma coherente con la direccion de luz, manteniendo transparencia alfa, y ejecutandose en local sobre CPU o en el navegador sin backend. Incluye dos variantes de generacion de sombra (Precision 2.2, de 1.268.055 parametros, y Compact 2.2, de 343.264), ademas de dos utilidades auxiliares de recorte (Auto-Cutout y Shadow Cleaner).

Es relevante ahora por su enfoque de entrenamiento desde cero mediante renderizado CUDA on-the-fly sobre 41.776 mallas 3D curadas, y por su empaquetado ligero (2,72 MB el modelo principal en ONNX), que permite inferencia en CPU en torno a 0,5 segundos a 1500 px. El propio autor advierte que no esta recomendado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de generacion de imagen a imagen; rejilla interna de 256x256 en Precision y 128x128 en Compact) |
| Parametros totales | 1.268.055 (Precision 2.2); 343.264 (Compact 2.2) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | CC BY 4.0 para los pesos (uso comercial permitido con atribucion); MIT para el codigo |
| Formato de pesos | ONNX (shadow.onnx, compact.onnx, key.onnx, clean.onnx y grafos series/*.onnx) y checkpoints PyTorch (pytorch/primary.pt, pytorch/mobile.pt) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna de la red en la informacion disponible. Se sabe que el modelo opera como generador de imagen a imagen sobre una rejilla interna de 256x256 (Precision) o 128x128 (Compact), y que produce una capa de sombra RGBA transparente. Se incluyen grafos de relighting factorizados (`series/{primary,compact}-{photo,lamp}.onnx`) para que barridos repetidos de luz sobre una misma foto eviten volver a ejecutar el codificador de imagen. Tambien se distribuyen dos modulos auxiliares con procesamiento por teselas: Auto-Cutout (`key.onnx`) para matting automatico del primer plano sobre fotos con fondo blanco, y Shadow Cleaner (`clean.onnx`), experimental, para matting cuando la foto ya contiene sombra.

El entrenamiento se realizo desde cero mediante renderizado CUDA on-the-fly (`studio.cu`, hasta 5.056 ejemplos por segundo en una NVIDIA A10) sobre 41.776 mallas 3D curadas: Objaverse (25.707 primarias y 7.877 de reserva, filtradas estrictamente a CC BY 4.0 y CC0 1.0), UmbrAI Procedural v2 (8.192 mallas en 8 familias parametricas de estres) y un stock historico (Procedural Food, Google Scanned Objects CC BY 4.0, Objaverse CC0 y 2.1 Food CC BY 4.0). El autor indica que no se usaron datos NC, SA ni de PhotoRoom en entrenamiento, validacion, test ni releases. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generacion de sombras proyectadas controlables por direccion de luz sobre capas RGBA transparentes.
- Salida en PNG transparente, tanto de la sombra aislada como de la composicion producto mas sombra.
- Composicion sobre fondo blanco para packshots.
- Recorte automatico del primer plano (Auto-Cutout) en fotografias con fondo blanco.
- Limpieza experimental de sombras preexistentes en la fotografia de entrada (Shadow Cleaner).
- Grafos factorizados para barridos de luz repetidos sin recalcular el codificador de imagen.
- Ejecucion local en CPU y en navegador sin backend (studio web).
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades de agentes.

## Casos de uso

- Packshots de comercio electronico: el modelo genera la sombra de un producto a partir de una unica foto y la entrega como capa RGBA transparente, lista para componer sobre fondos de tienda sin trabajo manual en editor de imagen.
- Barridos de direccion de luz: gracias a los grafos `series/*-lamp.onnx`, se pueden generar multiples variantes de sombra para una misma foto sin repetir el codificador, util para elegir la iluminacion mas adecuada en una ficha de producto.
- Prototipado rapido de catalogos: el modelo Compact 2.2 (343.264 parametros, 0,75 MB, 0,416 s en CPU a 1500 px) permite iterar sobre objetos pequenos como frutas o articulos compactos en maquinas sin GPU.
- Herramientas de diseno en navegador: el estudio web sin backend permite a disenadores probar sombras y recortes directamente en el navegador, sin instalar dependencias ni enviar imagenes a un servidor.
- Pipeline de preprocesado de imagenes: el modulo Auto-Cutout (`key.onnx`, 153 KB) se puede encadenar para separar el producto del fondo blanco antes de generar la sombra, automatizando la preparacion de activos visuales.
- Estudio tecnico y base reutilizable: el repositorio incluye codigo, renderer, entrenamiento y documentacion, por lo que sirve como referencia para quien quiera investigar generacion de sombras o reentrenar con sus propios datos.
- Limpieza de imagenes con sombra existente: Shadow Cleaner (`clean.onnx`) permite experimentar con el matting de fotografias que ya traen sombra incorporada antes de regenerarla.

## Benchmarks y rendimiento

Los resultados publicados corresponden a una metrica propia de solapamiento de sombra visible suave en escala 0-100, pre-registrada antes de abrir el conjunto de test retenido:

| Benchmark | Referencia (2.1) | UmbrAI 2.2 | Delta | Win Rate |
|---|---:|---:|---:|---:|
| 1.238 objetos 3D no vistos x 6 vistas (Precision vs. Transport recortado, 384 px) | 52,97 | 54,62 | +1,65 [1,49; 1,81] | 949 / 1.238 |
| Mismo benchmark de confirmacion a 768 px | 52,89 | 54,54 | +1,65 | 952 / 1.238 |
| Subconjunto de formas dificiles (382 objetos, 384 px) | 46,05 | 47,69 | +1,65 | 293 / 382 |
| Compact 2.2 vs. Compact 2.1 recortado (384 px) | 51,15 | 52,25 | +1,10 | 878 / 1.238 |
| Test independiente Blender Cycles (12 objetos, 108 escenas, oclusion directa) | — | — | +1,38 [0,23; 2,56] | — |
| Cortes de costura fuera de marco en 1.296 lienzos con padding | 369 cortes | 0 cortes | -100 % | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no aplican a un modelo de generacion de sombras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos ONNX ocupan entre 0,75 MB y 2,72 MB, por lo que el consumo de memoria es muy bajo y la inferencia es viable en CPU.
- GPU recomendadas: no se especifican; el entrenamiento se realizo en NVIDIA A10. Para inferencia no se requiere GPU.
- Cabe en GPU de consumo: si, aunque el modelo esta disenado para ejecutarse en CPU o en navegador.
- Tiempo de inferencia en CPU a 1500 px: 0,513 s (Precision 2.2) y 0,416 s (Compact 2.2), segun la tabla del autor.
- Opciones de despliegue: runtime ONNX (libreria `onnx`), paquete Python `umbrai` instalable desde GitHub, y estudio web en el navegador sin backend. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Throughput de entrenamiento: hasta 5.056 ejemplos por segundo en NVIDIA A10 con el renderer CUDA on-the-fly.

## Comparativa con modelos similares

No se han encontrado en la informacion disponible modelos comparables de generacion de sombras sobre capas RGBA transparentes. La unica comparacion publicada es interna, frente a la version anterior UmbrAI 2.1:

| Modelo | Parametros | Rejilla interna | Tamano ONNX | Tiempo CPU (1500 px) | Metrica de confirmacion (384 px) |
|---|---:|---:|---:|---:|---:|
| UmbrAI 2.2 Precision | 1.268.055 | 256x256 | 2,72 MB | 0,513 s | 54,62 |
| UmbrAI 2.2 Compact | 343.264 | 128x128 | 0,75 MB | 0,416 s | 52,25 |
| UmbrAI 2.1 (referencia) | no disponible | no disponible | no disponible | no disponible | 52,97 (Precision) / 51,15 (Compact) |

## Limitaciones y advertencias

- El autor indica explicitamente que es un proyecto de investigacion y experimentacion, no recomendado para produccion; la calidad no es aun suficiente para pipelines de comercio electronico.
- Nitidez y detalle fino: las rejillas internas de 256x256 y 128x128 pueden producir sombras mas suaves y sin detalle fino de contorno.
- Artefactos con ciertos angulos de luz, especialmente los bajos o rasantes.
- Aberturas finas y patas delgadas: sillas de huso, cestas de alambre y estanterias abiertas suelen presentar huecos estrechos puenteados bajo luz dura.
- Ambiguedad de geometria ocluida: la geometria trasera oculta no puede inferirse de forma unica desde una unica vista 2D.
- No hay relighting del producto: los pixeles del primer plano se mantienen intactos, por lo que direcciones de luz extremas que contradigan los brillos de estudio ya incorporados pueden verse incoherentes.
- Evaluacion con ground truth de fotos reales: las pruebas con Amazon Berkeley Objects y Fruits-360 usaron ground truth simulado alineado con malla, no pares fotografiados fisicamente de mesa vacia.
- Licencia de los pesos CC BY 4.0: el uso comercial esta permitido, pero exige atribucion segun NOTICE.md. El codigo es MIT.
- No se dispone de informacion sobre sesgos, idiomas ni riesgos de alucinacion, ya que el modelo no genera texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mxmarchal/umbrai
- Repositorio GitHub (codigo, renderer, entrenamiento y documentacion): https://github.com/mxmarchal/umbrai
- Estudio web en navegador (sin backend): https://mxmarchal.github.io/umbrai/
- Licencia de pesos CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- NOTICE.md (atribuciones): https://github.com/mxmarchal/umbrai/blob/main/NOTICE.md
- Licencia del codigo (MIT): https://github.com/mxmarchal/umbrai/blob/main/LICENSE
- Documentacion de entrenamiento: https://github.com/mxmarchal/umbrai/blob/main/training/README.md
