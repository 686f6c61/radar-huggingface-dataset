# boxock/realesrgan-onnx

## Resumen
`boxock/realesrgan-onnx` es una exportación a ONNX del modelo de superresolución 4× `realesr-general-x4v3` de Real-ESRGAN, desarrollado originalmente por Xintao Wang y colaboradores en Tencent ARC Lab. El repositorio lo mantiene el usuario Boxock como copia de respaldo de `Heliosoph/realesrgan-onnx`, con el objetivo de garantizar la disponibilidad de los pesos si el repositorio original desaparece.

El modelo resuelve el problema de ampliar imágenes 4× en ancho y alto recuperando detalle fino en fotografías reales, ilustraciones y capturas de pantalla, frente a métodos de interpolación clásicos (bicúbica, Lanczos) que producen resultados borrosos. Su relevancia radica en dos factores: por un lado, el tamaño reducido del artefacto (aproximadamente 5 MB en un único fichero `.onnx`), y por otro, la portabilidad del formato ONNX, que permite ejecutarlo con ONNX Runtime en CPU, GPU o entornos embebidos sin depender de PyTorch.

La arquitectura es una red neuronal convolucional de superresolución (no un transformer), con pesos en precisión float32 y entrada dinámica `[1, 3, H, W]` en orden de canales RGB con valores normalizados en `[0, 1]`. La salida es `[1, 3, H*4, W*4]` en el mismo rango.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de superresolucion (Real-ESRGAN, variante `realesr-general-x4v3`); detalles de capas no disponibles |
| Parametros totales | No disponible de forma explicita; el fichero ONNX ocupa aproximadamente 5 MB en float32, lo que orientativamente situa la cifra en torno a 1-1,5 M de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision) |
| Tipos de cuantizacion | No disponible; el fichero distribuido es float32 |
| Idiomas soportados | Ingles (etiqueta `en` en metadatos); al ser un modelo de imagen, no procesa texto |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (fichero unico `realesr-general-x4v3.onnx`, aproximadamente 5 MB) |

## Arquitectura y entrenamiento
El modelo es una red convolucional de superresolucion perteneciente a la familia Real-ESRGAN, cuyo articulo de referencia es *Real-ESRGAN: Training Real-World Blind Super-Resolution with Pure Synthetic Data* (Wang et al., Tencent ARC Lab). La variante `v3` (`realesr-general-x4v3`) esta disenada como un ampliador generico y ligero, con aproximadamente 5 MB de pesos, en contraste con las variantes `x4plus` (mas grandes) y `x4plus_anime_6B` (especializada en anime). La salida tiene un factor de escala fijo de 4× en ancho y alto.

La model card no documenta el numero de tokens de imagen ni la composicion del dataset de entrenamiento. Real-ESRGAN se entrena con datos sinteticos generados mediante un pipeline de degradacion de segundo orden (desenfoque, ruido, compresion JPEG, redimensionado) que aproxima degradaciones del mundo real. La model card no menciona el uso de tecnicas de refuerzo por retroalimentacion humana (RLHF/DPO), lo cual es coherente con un modelo de restauracion de imagen. Tampoco se describen innovaciones tecnicas adicionales en el repositorio, que se limita a ser una exportacion a ONNX del modelo original.

## Capacidades
- Superresolucion de imagenes 4×: amplia cualquier imagen de entrada a 4 veces su ancho y alto (`[1, 3, H, W]` → `[1, 3, H*4, W*4]`).
- Restauracion aprendida de detalle fino en fotografias reales, ilustraciones y capturas de pantalla.
- Entrada con dimensiones dinamicas: no requiere un tamano fijo de imagen.
- Procesamiento por teselado: la model card recomienda trocear imagenes mayores de ~512×512 en parches solapados y recomponerlos para evitar picos de memoria.
- Ejecucion portable mediante ONNX Runtime (CPU o GPU) sin dependencia de PyTorch.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues de texto.
- No ofrece modo de vision generativa (no describe imagenes); su unica tarea es el reescalado.

## Casos de uso
- Restauracion de fotografias historicas o escaneadas de baja resolucion: el modelo amplia 4× con recuperacion de textura, adecuado para archivos digitales o impresiones domesticas.
- Reetiquetado de imagenes para catalogos de comercio electronico: se amplian miniaturas de producto a resoluciones utiles para fichas y material promocional sin perder definicion.
- Mejora de capturas de pantalla en documentacion tecnica o tutoriales: las capturas de baja resolucion se amplian manteniendo la legibilidad de texto y bordes de interfaz.
- Integracion en pipelines de procesado de imagen en produccion: al ser un unico fichero ONNX de 5 MB, puede desplegarse en servidores con ONNX Runtime, contenedores ligeros o incluso en el navegador (web ONNX) sin infraestructura de GPU dedicada.
- Preprocesado para modelos de vision por computador: ampliar imagenes pequenas antes de pasarlas por un detector o clasificador que requiera una resolucion minima de entrada.
- Aplicaciones de realidad aumentada o visores de bajo consumo: el reducido tamano del artefacto permite incluirlo en aplicaciones de escritorio o moviles con inferencia por teselas y memoria contenida.
- Generacion de fondos o texturas para diseno grafico: ampliacion de recursos graficos de baja resolucion a 4× para reutilizarlos en materiales impresos o digitales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: la model card no proporciona cifras. Dado el tamano (~5 MB en float32) y la forma de entrada `[1, 3, H, W]`, el consumo de memoria crece de forma cuadratica con la resolucion de entrada; con imagenes mayores de ~512×512 se recomienda usar teselado para evitar OOM.
- GPU recomendadas: no disponibles de forma explicita; el formato ONNX permite ejecucion en CPU o GPU genericas via ONNX Runtime. No hay requisitos de arquitectura de GPU especificados.
- Compatibilidad con GPU de consumo: si, cabe holgadamente en cualquier GPU de consumo actual y tambien en CPU, al tratar un modelo de ~5 MB; no obstante, el throughput dependera del tamano de imagen y del backend.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Java, Web) es la opcion principal; no se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de imagen.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Factor de escala | Tamano de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `realesr-general-x4v3` (este repo) | CNN de superresolucion (ONNX) | 4× | ~5 MB | BSD-3-Clause | Repositorio de respaldo de Heliosoph en Hugging Face |
| `RealESRGAN_x4plus` | CNN de superresolucion | 4× | No disponible | BSD-3-Clause (upstream) | Upstream en GitHub y pesos en xinntao/Real-ESRGAN |
| `RealESRGAN_x4plus_anime_6B` | CNN de superresolucion (anime) | 4× | No disponible | BSD-3-Clause (upstream) | Upstream en GitHub y pesos en xinntao/Real-ESRGAN |

Segun la propia model card, `realesr-general-x4v3` es la opcion "mas segura" como predeterminada: no sobre-enfatiza fotografias reales ni alucina en entradas con ruido, a diferencia de la variante `x4plus`, que aplica un realce mas agresivo. La variante `x4plus_anime_6B` esta especializada en imagenes de anime.

## Limitaciones y advertencias
- Repositorio de respaldo con 0 descargas y 0 likes en el momento de redactar la ficha; el autor original del trabajo es Xintao Wang (Tencent ARC Lab), y el mantenimiento de esta copia corresponde a Boxock. La model card recomienda acudir a las releases de GitHub de xinntao/Real-ESRGAN como fuente autoritativa.
- La model card advierte de que, para imagenes mayores de ~512×512, es necesario aplicar teselado con solapamiento; de lo contrario, el uso de memoria crece de forma cuadratica y puede provocar OOM.
- Riesgo de artefactos o alucinacion visual en entradas ruidosas, comprimidas o de contenido atipico; la propia card senala que `general-x4v3` evita la sobre-enfatizacion, pero no descarta errores.
- Es un modelo de vision puro: no procesa texto ni mantiene contexto conversacional.
- No se documenta el numero de parametros exacto ni los datos de entrenamiento, por lo que la reproducibilidad completa depende del repositorio upstream.
- El campo `language: en` de los metadatos es meramente informativo y no aplica a un modelo de imagen.
- La licencia BSD-3-Clause permite uso comercial siempre que se conserve el aviso de copyright y la clausula de no aval; conviene revisar el fichero `LICENSE` incluido antes de redistribuir.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/boxock/realesrgan-onnx
- Repositorio original (copia referenciada): https://huggingface.co/Heliosoph/realesrgan-onnx
- Modelo base: https://huggingface.co/xinntao/Real-ESRGAN
- Repositorio GitHub de Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Articulo de Real-ESRGAN: https://arxiv.org/abs/2107.10833
- Organizacion Boxock: https://boxock.com
