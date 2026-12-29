# Huage001/MAGI-2-INT4-G64

## Resumen
MAGI-2-INT4-G64 es una conversion cuantizada a INT4 del modelo de generacion de video a partir de texto MAGI-2, desarrollado por Sand AI (SANDAI PTE. LIMITED). La publica el usuario Huage001 en Hugging Face como modificacion independiente del modelo base sand-ai/MAGI-2 y aplica cuantizacion post-entrenamiento directa a los expertos enrutados de su arquitectura MoE.

El checkpoint completo ocupa 283,80 GB repartidos en 4.650 ficheros safetensors, e incluye las estadisticas latentes de audio. Los pesos de los expertos enrutados se almacenan en INT4 con tamano de grupo 64, lo que permite tres modos de inferencia (W4A4, W4A8 y W4A16) reutilizando los mismos pesos empaquetados sin descargar de nuevo ni reconvertir. Es relevante porque reduce el peso de los expertos de un modelo MoE de generacion de video de gran escala y ofrece flexibilidad de precision de activaciones en tiempo de ejecucion, aunque la validacion publicada se limita a pruebas de proyeccion y de una capa completa en Ascend 910B3.

La licencia es la MAGI Model Community License Agreement v1.0, que impone restricciones de uso comercial y prohibe emplear el modelo o sus derivados para desarrollar otros modelos de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con expertos enrutados en las capas 2 a 37; 16 cabezas de enrutamiento y 256 expertos por cabeza |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (W4A4, W4A8 y W4A16) con tamano de grupo 64 en los expertos enrutados; resto de pesos del transformer en su precision original (BF16) |
| Idiomas soportados | no disponible |
| Licencia | MAGI Model Community License Agreement v1.0 (otra) |
| Formato de pesos | safetensors (4.650 ficheros, 283,80 GB) + manifiesto denso de indices y manifiesto INT4 de expertos |

| Parametro adicional | Valor |
|---|---|
| Modo de cuantizacion de pesos | INT4 con signo, escala BF16 por grupo de 64 caracteristicas de entrada; la caracteristica par ocupa el seminiable bajo (low nibble) |
| Proyecciones cuantizadas | `W_gate_up` y `W_down` de los expertos enrutados |
| Modos de activacion | W4A4 (activaciones dinamicas 4 bits), W4A8 (activaciones dinamicas INT8, predeterminado en el runtime Ascend probado), W4A16 (activaciones BF16) |
| Formato de conversion | RedRoman s4-g64-v1 |
| Dependencias separadas | Codificador de texto y VAE de audio y video, procedentes del modelo base |
| Tarea (pipeline) | text-to-video |
| Repo | 283,80 GB, 0 descargas, 1 like, creado el 2026-12-29 |

## Arquitectura y entrenamiento
El modelo base es MAGI-2, de Sand AI, un generador de video a partir de texto con arquitectura transformer de mezcla de expertos. En esta conversion se cuantizan unicamente los expertos enrutados: las capas 2 a 37 (indice desde cero), cada una con 16 cabezas de enrutamiento y 256 expertos por cabeza. Las proyecciones `W_gate_up` y `W_down` de esos expertos se almacenan con valores de 4 bits con signo y una escala BF16 por grupo de 64 caracteristicas de entrada, ocupando la caracteristica par el seminiable bajo.

La conversion aplica cuantizacion post-entrenamiento directa sobre los expertos enrutados, sin correccion de bajo rango, sin suavizado, sin transformaciones de entrada aprendidas y sin calibracion multi-step. Todos los demas pesos del transformer conservan la precision original de almacenamiento. La conversion sigue el formato RedRoman s4-g64-v1 y requiere tanto el manifiesto denso de indices como el manifiesto INT4 de expertos. En W4A4 y W4A8, el runtime calcula una escala de activacion por token y por grupo de 64 caracteristicas de entrada. No consta informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre fases de RLHF o DPO.

## Capacidades
- Generacion de video a partir de texto (text-to-video), su proposito principal.
- Generacion basada en arquitectura MoE con 16 cabezas de enrutamiento y 256 expertos por cabeza en las capas 2 a 37.
- Tres modos de precision de activacion intercambiables (W4A4, W4A8, W4A16) sobre los mismos pesos empaquetados.
- Uso de estadisticas latentes de audio incluidas en el checkpoint, orientadas a componentes de audio del pipeline del modelo base.
- No consta soporte de tool calling, function calling, agentes, modo razonamiento ni capacidades multilingues explicitas.
- No consta soporte de vision como entrada; la modalidad declarada es text-to-video.

## Casos de uso
- Generacion de clips de video a partir de texto en I+D: el modelo se usaria como checkpoint cuantizado para experimentar con un MoE de video en hardware Ascend 910B3, aprovechando que W4A8 es el modo predeterminado en el runtime probado. Adecuado porque es el unico runtime con validacion publicada.
- Evaluacion de precision W4A4 frente a W4A8 y W4A16: al compartir el mismo empaquetado INT4, un equipo puede medir el impacto de la precision de activaciones en la calidad final sin reconvertir pesos. Adecuado porque el propio autor senala que la calidad de video extremo a extremo no esta evaluada.
- Integracion en pipelines de video con codificador de texto y VAE separados: el checkpoint se desplegaria junto a las dependencias del modelo base (codificador de texto, VAE de audio y video), cargando el manifiesto denso y el manifiesto INT4 de expertos con un cargador compatible con el formato RedRoman.
- Prototipado de demos text-to-video en entorno Ascend: para equipos con aceleradores Ascend 910B3, es la ruta con pruebas de proyeccion y de una capa completa completadas.
- Investigacion sobre ahorro de memoria en MoE de gran escala: el checkpoint sirve como referencia practica de cuantizacion por grupo de 64 sin tecnicas correctivas, para comparar frente a metodos con suavizado o calibracion.
- Verificacion de integridad de checkpoints grandes: el repositorio incluye `SHA256.json` y 4.650 safetensors, util para pipelines de descarga y comprobacion en infraestructura de entrenamiento o serve.
- No se recomienda su uso en produccion comercial sin autorizacion escrita previa, segun la seccion III de la licencia, por lo que los casos anteriores quedan acotados a entornos con ese permiso o de investigacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que, en Ascend 910B3, los tres modos pasaron pruebas de proyeccion con pesos reales de expertos y activaciones sinteticas, y que W4A8 paso ademas una prueba de capa completa del transformer con las 16 cabezas de enrutamiento. No se proporcionan cifras de calidad perceptual, FVD, latencia ni throughput.

## Requisitos de hardware
- El repositorio pesa 283,80 GB en 4.650 safetensors; el almacenamiento debe dimensionarse a partir de esa cifra, ya que no se dispone del recuento verificado de parametros.
- La validacion se realizo en Ascend 910B3, en los modos W4A4, W4A8 y W4A16. Es el unico acelerador mencionado en la informacion disponible.
- VRAM estimada para inferencia: no disponible; el recuento de parametros del repo no esta verificado.
- GPU recomendadas: no disponibles salvo Ascend 910B3; no consta compatibilidad con A100, H100 ni RTX 4090.
- No consta que quepa en GPU de consumo.
- Opciones de despliegue: runtime compatible con el formato RedRoman s4-g64-v1; requiere el manifiesto denso de indices y el manifiesto INT4 de expertos. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2-INT4-G64 | no disponible | no disponible | INT4 grupo 64, W4A4/W4A8/W4A16 en expertos enrutados | MAGI Model Community License v1.0 | Hugging Face, 283,80 GB, repo de Huage001 |
| sand-ai/MAGI-2 (modelo base) | no disponible | no disponible | precision original (BF16) | MAGI Model Community License v1.0 | Hugging Face, modelo base de Sand AI |
| Otros modelos text-to-video | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye otros modelos comparables con datos verificables de parametros o rendimiento.

## Limitaciones y advertencias
- La calidad de video extremo a extremo y el rendimiento de esta conversion no han sido evaluados segun la propia model card; la validacion publicada se limita a pruebas de proyeccion con activaciones sinteticas y a una capa completa en W4A8 sobre Ascend 910B3.
- La cuantizacion es directa, sin correccion de bajo rango, sin suavizado, sin transformaciones de entrada aprendidas y sin calibracion multi-step, lo que puede degradar la salida de los expertos enrutados.
- La licencia MAGI Model Community License Agreement v1.0 restringe el uso comercial de modelo, derivados y salidas a autorizacion escrita previa (seccion III) y prohibe emplear modelo, derivados y salidas para desarrollar o mejorar otros modelos de IA (seccion V.2), con una excepcion para derivados MAGI no comerciales.
- Es obligatorio revisar el archivo LICENSE, el Anexo 1 (Acceptable Use Policy) y el NOTICE antes de la descarga o el uso.
- Se necesita un cargador compatible con el formato RedRoman; el manifiesto denso de indices y el manifiesto INT4 de expertos son ambos obligatorios.
- El codificador de texto y los VAE de audio y video no forman parte de la cuantizacion y son dependencias separadas del modelo base.
- La disponibilidad de los modos de activacion depende del cargador y de los kernels del runtime.
- No constan idiomas soportados ni metricas de sesgo o alucinacion; el pipeline declarado es text-to-video, por lo que las alucinaciones se manifestarian como contenido generado no fiel al prompt.
- El repo tiene 0 descargas y 1 like en el momento de la consulta, lo que refleja ausencia de validacion comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/Huage001/MAGI-2-INT4-G64
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Formato de conversion RedRoman s4-g64-v1: https://github.com/RedRoman/MAGI-2-INT4/tree/88c2559b1a4320e51fa6c5e2f0655c798dbc14ca
- Licencia (LICENSE en el repo): https://huggingface.co/Huage001/MAGI-2-INT4-G64/blob/main/LICENSE
- Aviso legal (NOTICE en el repo): https://huggingface.co/Huage001/MAGI-2-INT4-G64/blob/main/NOTICE
- Detalle de modificaciones (MODIFICATIONS.md en el repo): https://huggingface.co/Huage001/MAGI-2-INT4-G64/blob/main/MODIFICATIONS.md
- Sumas de verificacion (SHA256.json en el repo): https://huggingface.co/Huage001/MAGI-2-INT4-G64/blob/main/SHA256.json
