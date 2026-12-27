# ImAXISOG/iris-qwen-3.5-0.8b-fix-mlx

## Resumen

`ImAXISOG/iris-qwen-3.5-0.8b-fix-mlx` es un adaptador LoRA en formato MLX que se acopla al modelo `iris-qwen-3.5-0.8b-mlx` (conocido dentro del proyecto Iris como "Tiny"). No es un modelo autonomo: sin el modelo base no produce ningun resultado util. Lo publica ImAXISOG como complemento del proyecto Iris, una herramienta de escritura y correccion gramatical que se ejecuta en local sobre Apple silicon.

Su proposito concreto es mejorar la capacidad de deteccion y correccion de errores de ortografia, gramatica y puntuacion en mensajes cortos en ingles, con la restriccion de no reescribir texto que ya es correcto y de preservar las palabras y el tono originales. El proyecto lo integra automaticamente a partir de Iris 0.17.0 cuando el usuario selecciona el modelo Tiny, de modo que el usuario final no necesita descargarlo manualmente.

La relevancia practica es acotada pero clara: demuestra un patron de despliegue de mejoras incrementales mediante adaptadores pequenos (58 MB) sobre un modelo de 0.8B ya ajustado, manteniendo la inferencia completamente en dispositivo. La ficha se publica el 27 de diciembre de 2026 y registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 64) sobre un modelo transformer del proyecto Iris, derivado de Qwen 3.5 0.8B |
| Parametros totales | No disponible para el adaptador; el modelo base es de 0.8B nominales |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors de 58 MB |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`iris-qwen-3.5-0.8b-fix-v1.safetensors`, 58 MB) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 entrenado sobre los archivos del modelo `iris-qwen-3.5-0.8b-mlx`, sin modificar los pesos base. La model card describe el formato como un par de matrices finas anexadas a cada capa del modelo, con una disposition propia del proyecto Iris que `mlx-lm` no puede cargar tal cual. El modelo base es a su vez una adaptacion de Qwen 3.5 0.8B del equipo Qwen de Alibaba (Apache 2.0), sobre la que se entreno Iris Tiny en una etapa previa.

Los datos de entrenamiento consisten en mensajes cortos correctos emparejados con las mismas frases en las que se introdujeron errores. Estos ejemplos fueron generados con modelos de IA y con programas, y no se han publicado. No se indica numero de tokens, composicion del dataset ni si se aplicaron etapas de ajuste por preferencias. La model card tampoco detalla hiperparametros de entrenamiento adicionales al rango del LoRA ni la funcion de perdida empleada.

## Capacidades

- Correccion de errores de ortografia en mensajes cortos en ingles.
- Correccion gramatical y de puntuacion.
- Preservacion del texto cuando ya es correcto: el adaptador esta entrenado para dejarlo tal cual.
- Mantencion de las palabras del usuario y del tono original.
- Funciona como pieza auxiliar dentro del flujo de Iris: se aplica solo en la funcion Fix, y se excluye cuando esa misma funcion traduce a ingles.
- Ejecucion en dispositivo sobre Apple silicon mediante MLX, sin envio de texto a servicios externos.

## Casos de uso

- Revision previa al envio de mensajes en aplicaciones de chat: el adaptador corrige ortografia, gramatica y puntuacion antes de que el usuario pulse enviar, manteniendo el tono y las palabras elegidas, de modo que el resultado no suene reescrito por una IA.
- Reescritura rapida de correos y mensajes profesionales en ingles: al no alterar frases ya correctas, actua como una pasada final de control de calidad antes de enviar una comunicacion formal.
- Redaccion asistida en local para usuarios en Mac que trabajan con contenido confidencial y no quieren que el texto salga del dispositivo; todo el ciclo de correccion se ejecuta en Apple silicon.
- Integracion dentro del propio flujo de Iris (version 0.17.0 o superior): el cliente descarga el archivo una sola vez y lo aplica automaticamente cuando el modelo seleccionado es Tiny, sin configuracion adicional por parte del usuario.
- Base para experimentos de ajuste incremental sobre un modelo de 0.8B: sirve como referencia de como entrenar y empaquetar un LoRA en formato MLX con una tarea estrecha (correccion de errores) sin redistribuir los pesos completos.
- Evaluacion de degradacion de calidad en dispositivos: permite medir como cambia la tasa de correccion y la latencia cuando se aplica un adaptador compacto frente a usar el modelo base sin adaptar.
- Uso como componente en pipelines de edicion de texto en ingles en entornos educativos, donde interesa ensenar al usuario donde estaban sus errores sin imponer un estilo nuevo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no aporta metricas cuantitativas de evaluacion (por ejemplo, precision de deteccion de errores, tasa de falsos positivos o comparativas contra el modelo base sin el adaptador).

## Requisitos de hardware

- El adaptador suma 58 MB sobre el modelo base; la memoria necesaria viene dominada por `iris-qwen-3.5-0.8b-mlx` (0.8B parametros) mas el estado de inferencia.
- Requiere obligatoriamente un Mac con Apple silicon; no se describe soporte para GPU x86 ni CUDA.
- La inferencia se realiza a traves de MLX; la model card indica que `mlx-lm` no puede cargar el adaptador tal cual, por lo que la integracion depende del runtime de Iris.
- Existe una version para Windows en formato GGUF (`ImAXISOG/iris-qwen-3.5-0.8b-fix-gguf`), que amplia el soporte fuera de macOS.
- Latencia y throughput: no disponibles. La model card solo advierte de que un texto con muchos errores puede tardar algo mas, porque se corrige una porcion mayor del texto.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este adaptador ni de benchmarks del modelo base, por lo que no se puede establecer una comparativa cuantitativa fiable con alternativas de correccion gramatical en ingles.

| Modelo | Tipo | Parametros | Contexto | Licencia | Plataforma | Rendimiento comparado |
|---|---|---|---|---|---|---|
| `iris-qwen-3.5-0.8b-fix-mlx` (este) | LoRA sobre Tiny (Qwen 3.5 0.8B) | Adaptador sobre 0.8B | No disponible | Apache 2.0 | MLX, Apple silicon | No disponible |
| `iris-qwen-3.5-0.8b-mlx` | Modelo base | 0.8B | No disponible | Apache 2.0 | MLX, Apple silicon | No disponible |
| `iris-qwen-3.5-0.8b-fix-gguf` | Version GGUF del mismo adaptador | Adaptador sobre 0.8B | No disponible | Apache 2.0 | Windows, GGUF | No disponible |
| `iris-gemma-4-e4b-it-mlx` | Modelo alternativo del proyecto Iris | No disponible | No disponible | No disponible | MLX, Apple silicon | No disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona junto a `iris-qwen-3.5-0.8b-mlx` en el commit `e3e0106d2a79f1725643f2fb5e968e74951f8d76`. Otro modelo del mismo tamano cargaria el archivo sin error y produciria texto incoherente.
- Esta pensado exclusivamente para ingles. Para hindi y hinglish, la model card remite a Best quality (`iris-gemma-4-e4b-it-mlx`).
- El adaptador sigue cometiendo errores: puede pasar por alto un fallo o modificar un fragmento que ya era correcto. Se recomienda revisar el texto antes de enviarlo.
- Solo es compatible con Iris 0.17.0 o superior; las versiones anteriores no lo buscan ni lo aplican.
- El formato del adaptador es propio de Iris: `mlx-lm` no puede cargarlo directamente, lo que limita su reutilizacion en otros proyectos.
- El dataset de entrenamiento no es publico, lo que impide auditar la cobertura de errores, el sesgo en los ejemplos ni posibles inclusiones de texto real.
- La inferencia y la correccion se hacen en local, de modo que el texto del usuario no se envia a terceros segun la documentacion del proyecto.
- La licencia Apache 2.0 se hereda de Qwen 3.5 0.8B; conviene revisar los terminos completos del `LICENSE` del repositorio antes de redistribuir en un producto comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ImAXISOG/iris-qwen-3.5-0.8b-fix-mlx
- Modelo base: https://huggingface.co/ImAXISOG/iris-qwen-3.5-0.8b-mlx
- Revisions del modelo base: https://huggingface.co/ImAXISOG/iris-qwen-3.5-0.8b-mlx/tree/e3e0106d2a79f1725643f2fb5e968e74951f8d76
- Version para Windows (GGUF): https://huggingface.co/ImAXISOG/iris-qwen-3.5-0.8b-fix-gguf
- Modelo de mas calidad para hindi y hinglish: https://huggingface.co/ImAXISOG/iris-gemma-4-e4b-it-mlx
- Modelo original de Alibaba: https://huggingface.co/Qwen/Qwen/Qwen3.5-0.8B
- Sitio del proyecto Iris: https://iris.imabhishek.fyi/
