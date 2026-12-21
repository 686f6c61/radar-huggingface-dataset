# emilevauge/strata-models

## Resumen

Strata models es un repositorio de modelos ONNX publicados por el desarrollador emilevauge que agrupa las redes neuronales utilizadas por el modo retrato de Strata, una aplicacion de camara RAW para Android. No se trata de un modelo de lenguaje, sino de un conjunto de modelos de vision por computador orientados a tareas de segmentacion de sujeto, matting de bordes, estimacion de profundidad metrica y disparidad estereo. El repositorio pesa 1,1 GB y se distribuye bajo licencias mixtas, una por cada red incluida.

La mayoria de los ficheros son exportaciones ONNX de modelos publicos sin modificar sus pesos: BiRefNet lite (MIT) para la mascara de sujeto, ViTMatte small (MIT) para el canal alfa de la banda de borde, Depth Anything V2 Metric Indoor Small (Apache 2.0) para profundidad metrica y WAFT-Stereo DAv2S-4 (BSD 3-Clause) para disparidad estereo. Cada red se ofrece en dos variantes: una forma CPU generica (`.onnx`) que funciona en cualquier telefono, y una forma compilada para la NPU Hexagon HTP V79 del Snapdragon 8 Elite mediante ONNX Runtime QNN 2.8 (`_ctx.onnx` mas un fichero `.bin`).

La excepcion es un ViTMatte small ajustado finamente en diciembre de 2026 (12 000 iteraciones, ejecucion `t2`) para el canal alfa del cabello a resolucion completa, con pesos modificados y licencia no comercial. Su relevancia radica en que documenta un pipeline completo de vision movil con aceleracion NPU y cuantizacion especifica por hardware, un caso poco frecuente en repositorios publicos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de redes: BiRefNet lite, ViTMatte small, Depth Anything V2 Metric Indoor Small y WAFT-Stereo DAv2S-4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | Compilacion NPU para Hexagon HTP V79 (ONNX Runtime QNN 2.8); no se detallan precisiones numericas |
| Idiomas soportados | no disponible (sin entrada de texto) |
| Licencia | Mixta: MIT (BiRefNet lite, ViTMatte small), Apache 2.0 (Depth Anything V2), BSD 3-Clause (WAFT-Stereo), no comercial (ViTMatte hair fine-tuned) |
| Formato de pesos | ONNX, con ficheros `.bin` asociados para la variante NPU |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo unico sino cuatro redes independientes. BiRefNet lite produce la mascara de sujeto a 1024 x 1024; ViTMatte small calcula el canal alfa de la banda de borde a 512 x 512 (o 448 x 448 en la variante preferida por la aplicacion); Depth Anything V2 Metric Indoor Small estima profundidad metrica a 518 x 518; y WAFT-Stereo DAv2S-4 calcula disparidad estereo a 640 x 640 mediante tres subredes (encoder, clasificacion y regresion). Todas las variantes CPU son exportaciones directas sin cambios en los pesos.

El unico modelo con entrenamiento adicional es el ViTMatte small ajustado para cabello (`vitmatte_small_448_hair.onnx`). Parte de `hustvl/vitmatte-small-composition-1k` y se entrena durante 12 000 iteraciones sobre composiciones de primeros planos del dataset UHRIM (MIT) superpuestos a fondos fotografiados con la aplicacion, incluyendo fondos trampa (barras, tejido oscuro) detras del cabello, y sobre fotos propias etiquetadas por destilacion desde MEMatte ViT-S. Segun la model card, en 37 retratos de validacion reduce un 78 % los objetos de fondo y un 41 % la neblina respecto al primer modelo destilado, con la misma forma NPU y el mismo consumo de memoria. Los datos de entrenamiento propios no se publican.

## Capacidades

- Segmentacion de sujeto en primer plano (mascara binaria) con BiRefNet lite a 1024 x 1024.
- Matting de bordes con canal alfa continuo mediante ViTMatte small a 512 x 512 o 448 x 448.
- Matting de cabello a resolucion completa con el ViTMatte ajustado (opcion "Cheveux a pleine resolution" de la aplicacion).
- Estimacion de profundidad metrica en interiores con Depth Anything V2 Metric Indoor Small a 518 x 518.
- Estimacion de disparidad estereo con WAFT-Stereo DAv2S-4 a 640 x 640.
- Ejecucion en CPU en cualquier telefono Android mediante ONNX.
- Aceleracion en NPU Hexagon HTP V79 (Snapdragon 8 Elite) mediante ONNX Runtime QNN 2.8, con caida automatica a CPU si la NPU no esta disponible.
- No dispone de generacion de texto, tool calling, agentes, capacidades multilingues ni modo de razonamiento.

## Casos de uso

- Modo retrato en aplicaciones de camara movil: el conjunto de redes permite separar al sujeto del fondo, refinar los bordes con alfa y estimar profundidad para aplicar desenfoque selectivo, todo en el dispositivo.
- Procesado RAW en Android: la aplicacion Strata carga los modelos desde su carpeta `models/` mediante `tools/push_models.sh`, de modo que el pipeline de retrato funciona sin conexion y sin enviar imagenes a la nube.
- Aceleracion NPU en dispositivos Snapdragon 8 Elite: las variantes `_ctx.onnx` con su `.bin` aprovechan el Hexagon HTP V79 para reducir latencia y consumo, con respaldo CPU automatico en el resto de telefonos.
- Segmentacion de sujeto en pipelines de vision por computador: BiRefNet lite a 1024 x 1024 sirve como mascara previa para recorte, composicion o analisis de escena en aplicaciones de escritorio o servidor usando ONNX Runtime.
- Matting de cabello para edicion fotografica: el ViTMatte ajustado, con licencia no comercial, es adecuado para investigacion en matting de alta resolucion y para evaluar tecnicas de destilacion desde MEMatte.
- Estimacion de profundidad en interiores: Depth Anything V2 Metric Indoor Small puede integrarse en herramientas de realidad aumentada, medicion o reconstruccion de escenas a 518 x 518.
- Vision estereo para robotica o prototipos: WAFT-Stereo DAv2S-4 calcula disparidad a 640 x 640 y puede emplearse en sistemas de dos camaras para estimacion de distancia.
- Referencia de despliegue movil: el repositorio documenta scripts de exportacion (`tools/export_birefnet.py`, `tools/vitmatte.py`, `tools/export_metric_depth.py`, `tools/export_waft.py`) y compilacion NPU (`tools/compile_npu.py`) utiles como plantilla para llevar modelos ONNX a Hexagon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada en la model card es la del ViTMatte ajustado para cabello: en 37 retratos de validacion, un 78 % menos de objetos de fondo y un 41 % menos de neblina respecto al primer modelo destilado, con la misma forma NPU y memoria.

## Requisitos de hardware

- El repositorio completo ocupa 1,1 GB, por lo que el almacenamiento necesario en el dispositivo es de ese orden.
- Las variantes CPU (`.onnx`) estan pensadas para ejecutarse en cualquier telefono Android; no se especifica VRAM ni RAM minima.
- Las variantes NPU requieren un Snapdragon 8 Elite con Hexagon HTP V79 y ONNX Runtime QNN 2.8; en cualquier otro procesador no cargan y la aplicacion recurre a la forma CPU.
- No se detallan GPU de escritorio recomendadas ni requisitos de VRAM para inferencia en servidor.
- Opciones de despliegue: ONNX Runtime (CPU) y ONNX Runtime QNN 2.8 (NPU Hexagon). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a estos modelos de vision.
- No se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Strata models (este repo) | Conjunto ONNX de segmentacion, matting, profundidad y estereo | 448 a 1024 px segun red | Mixta (MIT, Apache 2.0, BSD 3-Clause, no comercial) | Hugging Face, 1,1 GB |
| BiRefNet lite (ZhengPeng7) | Segmentacion de sujeto | 1024 x 1024 | MIT | Hugging Face; incluido sin cambios en Strata |
| ViTMatte small (hustvl) | Matting de bordes | 512 x 512 | MIT | Hugging Face; incluido sin cambios en Strata |
| Depth Anything V2 Metric Indoor Small | Profundidad metrica | 518 x 518 | Apache 2.0 | Hugging Face; incluido sin cambios en Strata |
| WAFT-Stereo DAv2S-4 | Disparidad estereo | 640 x 640 | BSD 3-Clause | GitHub; incluido sin cambios en Strata |

La comparativa con alternativas externas de la misma categoria no esta disponible en la informacion proporcionada; los modelos incluidos son precisamente los originales de los que derivan las exportaciones.

## Limitaciones y advertencias

- El ViTMatte ajustado para cabello (`vitmatte_small_448_hair`) deriva de pesos entrenados con los datos Deep Image Matting de Adobe, cuyos terminos son no comerciales: solo puede usarse con fines de investigacion y no comerciales.
- Cada red conserva la licencia de sus autores; es necesario revisar la licencia de cada fichero antes de redistribuirlo o integrarlo en un producto.
- Las variantes NPU (`_ctx.onnx` y `.bin`) solo funcionan en el Hexagon HTP V79 del Snapdragon 8 Elite; en otro hardware no cargan. El stub `_ctx.onnx` referencia su `.bin` por nombre, por lo que ambos ficheros deben mantenerse juntos.
- No se publican los datos de entrenamiento propios del ajuste de cabello, lo que impide auditar su composicion.
- La evaluacion del ajuste se limita a 37 retratos de validacion, una muestra pequena.
- No hay informacion sobre sesgos, tasas de alucinacion ni comportamiento fuera de los dominios de interior y retrato para los que se entrenaron las redes.
- El repositorio no incluye modelos de lenguaje ni capacidades de texto; no debe evaluarse como tal.
- No se especifican requisitos de memoria ni latencias, por lo que el rendimiento en produccion debe medirse en el dispositivo objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/emilevauge/strata-models
- BiRefNet lite: https://huggingface.co/ZhengPeng7/BiRefNet_lite
- ViTMatte small: https://huggingface.co/hustvl/vitmatte-small-composition-1k
- Depth Anything V2 Metric Indoor Small: https://huggingface.co/depth-anything/Depth-Anything-V2-Metric-Indoor-Small-hf
- WAFT-Stereo: https://github.com/princeton-vl/WAFT-Stereo
- Dataset UHRIM: https://huggingface.co/datasets/dafbgd/UHRIM
- MEMatte: https://github.com/linyiheng123/MEMatte
