# AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-6bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-AD-6bit es una cuantizacion en formato MLX de 6 bits del modelo Qwen4-35B-A3B, publicada por AtomicChat. Se trata de una variante "uncensored" obtenida mediante una edicion de abliteration sobre los pesos del modelo base de Qwen, orientada a eliminar los mecanismos de rechazo en ingles y ruso, y posteriormente cuantizada para su ejecucion eficiente en hardware Apple Silicon a traves de la libreria MLX y mlx-vlm. El pipeline declarado es image-text-to-text, por lo que conserva la torre de vision del modelo original.

El modelo base Qwen4-35B-A3B es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros nominales y aproximadamente 3.000 millones de parametros activos por token, segun la nomenclatura A3B. Sin embargo, el recuento real de parametros almacenados en los safetensors del repositorio asciende a 55.964.637.075, lo que refleja el total de pesos del checkpoint MoE incluyendo todos los expertos enrutados. La cuantizacion reduce el repositorio a 46,7 GB.

La relevancia de esta ficha radica en que combina tres caracteristicas poco habituales simultaneamente: un modelo MoE de gran escala, una modificacion de alineacion (abliteration) que altera el comportamiento de rechazo, y una cuantizacion especifica para el stack MLX de Apple. El autor reporta una fidelidad respecto al profesor BF16 con un KLD medio de 0,03644 y un top-1 del 93,64% sobre 6.144 posiciones, lo que permite evaluar la perdida de calidad introducida por la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con torre de vision; familia qwen4_moe |
| Parametros totales | 55.964.637.075 (recuento real en safetensors); nominal 35B en la nomenclatura del modelo base |
| Parametros activos | Aproximadamente 3B por token (sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits afines en grupos de 64 para expertos enrutados y tablas n-gram; 8 bits para otros modulos de lenguaje elegibles; BF16 para la torre de vision |
| Idiomas soportados | no disponible (la edicion de rechazo se valido en ingles y ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx, mlx-vlm) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de transformer con mezcla de expertos, en la que cada token activa un subconjunto de expertos enrutados, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano total. El checkpoint incluye ademas una torre de vision, dado que el pipeline declarado es image-text-to-text, lo que habilita entrada multimodal de imagen y texto. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF, DPO u otras) del modelo base original.

La publicacion de AtomicChat no reentrena el modelo, sino que aplica dos transformaciones. Primero, una edicion de abliteration con escala 1,8 validada en ingles y ruso, que modifica los pesos para suprimir las respuestas de rechazo. Segundo, una cuantizacion mixta en MLX: los expertos enrutados y las tablas n-gram usan pesos afines de 6 bits en grupos de 64, otros modulos de lenguaje elegibles se mantienen en 8 bits y la torre de vision permanece en BF16. El autor indica que la publicacion se valido mediante carga estricta, comprobaciones aritmeticas y una prueba de humo con imagen en color. La fidelidad frente al profesor BF16 se midio con divergencia KL y acuerdo top-1.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y texto combinados (image-text-to-text) gracias a la torre de vision en BF16.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B.
- Comportamiento sin rechazo en ingles y ruso como consecuencia de la edicion de abliteration.
- Ejecucion eficiente en hardware Apple Silicon mediante MLX y mlx-vlm.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues adicionales: no disponible; solo se documenta la validacion de la edicion en ingles y ruso.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con mlx_vlm sobre Apple Silicon, lo que permite desplegar un asistente multimodal sin conexion a servicios externos y con los pesos en disco local.
- Analisis de imagenes en flujos de trabajo de escritorio: al conservar la torre de vision en BF16, admite tareas de descripcion de imagenes, extraccion de texto en capturas o interpretacion de diagramas dentro de aplicaciones nativas de macOS.
- Investigacion sobre alineacion y abliteration: la variante uncensored permite estudiar como la edicion de pesos afecta a las tasas de rechazo y a la coherencia, comparando contra el modelo base sin modificar.
- Generacion de codigo en entornos de desarrollo locales: el modelo hereda las capacidades de programacion del base y puede integrarse en editores o scripts de automatizacion que corran sobre MLX.
- Procesamiento de documentos con texto e imagenes: la combinacion de contexto multimodal y cuantizacion de 6 bits facilita el analisis de PDF escaneados o formularios en equipos con memoria unificada limitada.
- Experimentacion con cuantizacion mixta: el checkpoint sirve como referencia practica para medir el impacto de 6 bits en expertos frente a 8 bits en el resto de modulos, usando las metricas KLD y top-1 reportadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado por el autor es la fidelidad de la cuantizacion frente al profesor BF16:

| Metrica | Valor |
|---|---|
| KLD medio (vs. BF16) | 0,03644 |
| Top-1 (vs. BF16) | 93,64% |
| Posiciones evaluadas | 6.144 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 46,7 GB, por lo que se necesita al menos esa cantidad de memoria unificada disponible para cargar los pesos en precision de almacenamiento.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente (familias M-series Pro, Max y Ultra). No esta pensado para GPUs CUDA.
- GPU consumer: no aplica en el sentido tradicional; en Mac, un equipo con 64 GB o mas de memoria unificada es el escenario realista para cargar el modelo completo.
- Opciones de despliegue: MLX con mlx-vlm (comando `mlx_vlm.generate`), versiones indicadas por el autor: mlx 0.32.5, transformers 5.17.0 y mlx-vlm desde el commit bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1.
- vLLM, llama.cpp, Ollama o TGI: no disponibles para este formato; el checkpoint es especifico de MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-6bit | 55,96B totales, ~3B activos | no disponible | MLX safetensors 6/8 bits | Apache 2.0 | Variante uncensored para Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales, ~3B activos | no disponible | safetensors BF16 | Apache 2.0 | Modelo original con alineacion estandar |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B nominales, ~3B activos | no disponible | GGUF | Apache 2.0 | Misma edicion uncensored para llama.cpp y similares |

## Limitaciones y advertencias

- La edicion de abliteration suprime los rechazos en ingles y ruso, lo que puede producir contenido inapropiado, ofensivo o inseguro sin filtros; no es recomendable para aplicaciones orientadas al publico general sin moderacion adicional.
- La cuantizacion de 6 bits introduce una divergencia medible respecto al profesor BF16 (KLD 0,03644, top-1 93,64%), por lo que puede degradar tareas sensibles a la precision numerica.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones especificas de veracidad en esta publicacion.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide garantizar ventanas largas en produccion.
- Los idiomas soportados no estan declarados; la validacion de la edicion uncensored solo cubre ingles y ruso.
- El formato es exclusivo de MLX y Apple Silicon; no es portable a CUDA sin conversion previa.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante uncensored puede acarrear riesgos legales y de reputacion segun la jurisdiccion y el caso de uso.
- No se dispone de informacion sobre tool calling, agentes o evaluaciones de seguridad posteriores a la edicion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-6bit
- Variante GGUF del mismo autor: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
