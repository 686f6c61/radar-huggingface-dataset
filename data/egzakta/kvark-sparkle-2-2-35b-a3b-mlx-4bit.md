# Egzakta/Kvark-Sparkle-2.2-35B-A3B-MLX-4bit

## Resumen

Kvark-Sparkle-2.2-35B-A3B-MLX-4bit es la cuantizacion en 4 bits (afín, `group_size=64`) del modelo multimodal Kvark-Sparkle-2.2-35B-A3B, publicado por Egzakta. Se trata de un modelo de arquitectura MoE (mezcla de expertos) de la familia Qwen4, orientado a razonamiento, agentes de programacion y entrada mixta imagen-texto, con soporte de siete idiomas: ingles y seis idiomas balcanicos (serbio, croata, bosnio, bulgaro, macedonio y esloveno).

Esta version esta empaquetada en el formato MLX de Apple, pensada para ejecutarse en Apple Silicon. El autor indica que los pesos ocupan 30,0 GB en disco y requieren 48 GB o mas de memoria unificada (con un pico aproximado de 33 GB). El router MoE y el codificador de vision se mantienen en BF16, mientras que el resto de pesos estan cuantizados a 4 bits.

La relevancia de esta ficha radica en que ofrece una via de despliegue local de un modelo de 35B parametros totales con activacion A3B (3B parametros activos) en portatiles y equipos de escritorio con chip Apple Silicon, sin necesidad de `trust_remote_code` gracias a que incluye el tokenizador estandar de Hugging Face y una plantilla de chat Jinja. El modelo esta entrenado de forma nativa sobre diez contratos reales de arneses de agentes de programacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) de la familia Qwen4; multimodal imagen-texto |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar por parte de Hugging Face) |
| Parametros activos | 3B (segun el sufijo A3B del nombre; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit afín con `group_size=64` (MLX); el router MoE y el codificador de vision permanecen en BF16 |
| Idiomas soportados | Ingles (en), serbio (sr), croata (hr), bosnio (bs), bulgaro (bg), macedonio (mk), esloveno (sl) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (4-bit); repositorio de 32,2 GB, 30,0 GB en disco |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4 con 35B parametros totales y unos 3B parametros activos por token, segun la nomenclatura del propio modelo. Esta version concreta aplica una cuantizacion afín de 4 bits con tamano de grupo de 64 sobre los pesos de texto e imagen, manteniendo en BF16 tanto el router de la mezcla de expertos como el codificador de vision para preservar la calidad en las tareas de enrutamiento y percepcion visual. El modelo procesa entradas de texto e imagen y genera texto.

En cuanto al entrenamiento, el autor indica que el modelo fue entrenado de forma nativa a lo largo de diez contratos reales de arneses de agentes de programacion («coding-agent harness contracts»), segun se muestra en la imagen de referencia del repositorio. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO, por lo que estos datos se consideran no disponibles. Tampoco se documentan innovaciones tecnicas especificas en la informacion suministrada, salvo la mencion de que la version FP8 y la GGUF incluyen MTP-3 (multi-token prediction de tercer orden) para vLLM, SGLang, llama.cpp y Ollama, aunque esa caracteristica no se declara para esta variante MLX 4-bit.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento configurable mediante `reasoning_effort` (por defecto `high`, ajustable a `low` o desactivable con `enable_thinking: false`).
- Programacion y agentes de codigo: el modelo se entrenó sobre contratos de arneses de agentes de programacion, por lo que soporta flujos de trabajo agenticos de varios pasos.
- Capacidad multimodal: entrada de imagen y texto (pipeline `image-text-to-text`), con codificador de vision en BF16.
- Soporte multilingue en siete idiomas: ingles y seis idiomas balcanicos (serbio, croata, bosnio, bulgaro, macedonio y esloveno).
- Razonamiento matematico y resolucion de problemas (el ejemplo de la model card pregunta por el numero de primos entre 100 y 150).
- Manejo de conversaciones multi-turno mediante plantilla de chat Jinja estándar, sin requerir `trust_remote_code`.
- Compatibilidad con `mlx-vlm` para entradas de imagen y `mlx-lm` (rama PR 2141) para texto.

## Casos de uso

- Asistentes de programacion en local sobre Apple Silicon: el modelo puede ejecutarse con `mlx_lm.generate` o `mlx_vlm.generate` en un Mac con 48 GB o mas de memoria unificada, integrándose en un flujo de trabajo de edicion de codigo asistida sin conexion a la nube.
- Agentes de programacion de varios pasos: al estar entrenado sobre diez contratos de arneses de agentes, encaja en bucles tipo agentic coding (lectura de archivos, propuesta de parches, ejecucion de tests) donde la ventana de contexto y el razonamiento encadenado son determinantes.
- Analisis de imagenes para documentacion tecnica: la entrada `image-text-to-text` con codificador de vision en BF16 permite describir capturas de pantalla, diagramas de arquitectura o bocetos de interfaz y convertirlos en texto util para un repositorio.
- Soporte multilingue en la region balcanica: la cobertura de serbio, croata, bosnio, bulgaro, macedonio y esloveno lo hace adecuado para atencion al cliente o generacion de contenido localizado en mercados donde la mayoria de modelos abiertos tienen cobertura debil.
- Prototipado de aplicaciones en portatiles con chip M-series: la cuantizacion MLX 4-bit reduce el coste de memoria a unos 30 GB en disco y 33 GB de pico, permitiendo probar un modelo de 35B parametros totales en hardware de consumo profesional sin GPU dedicada.
- Tareas de razonamiento matematico y analisis de problemas: el modo de pensamiento configurable permite subir o bajar el esfuerzo de razonamiento segun el coste de latencia aceptable, util en herramientas de calculo o explicacion paso a paso.
- Generacion de codigo en pipelines de CI/CD: aunque la informacion disponible no detalla soporte explicito de tool calling, la orientacion a agentes de programacion y el formato MLX lo hacen utilizable en automatizaciones de revision y generacion de pruebas ejecutadas en un runner con Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta variante MLX 4-bit. El autor remite a la model card del modelo base (Kvark-Sparkle-2.2-35B-A3B) para los benchmarks completos, la velocidad de inferencia, muestras de escritura balcanica y la metodologia de evaluacion con juez LLM.

## Requisitos de hardware

- Memoria unificada recomendada: 48 GB o mas en Apple Silicon, con un pico estimado de unos 33 GB; el autor indica 30,0 GB en disco.
- GPU/plataforma recomendada: chips de la serie Apple M con memoria unificada de 48 GB o superior (M2 Max/Ultra, M3 Max/Ultra, M4 Max, etc., segun configuracion de memoria). No es un formato utilizable en GPU NVIDIA sin conversion previa.
- Cabe en hardware de consumo: si, en equipos Apple Silicon de gama alta con 48 GB o mas de memoria unificada; no cabe en configuraciones de 16 o 32 GB.
- Opciones de despliegue: `mlx-vlm` (con soporte de imagen) y `mlx-lm` (PR 2141) para texto. Para otros entornos existen variantes del modelo base: BF16, FP8 (con MTP-3 para vLLM y SGLang) y GGUF dinamico 3.5 bits (con MTP-3 para llama.cpp y Ollama), ademas de MLX 6-bit y MLX 8-bit.
- Latencia y throughput: no disponibles en la informacion suministrada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Kvark-Sparkle-2.2-35B-A3B-MLX-4bit | 35B / 3B (segun nombre, sin verificar) | No disponible | MLX 4-bit (safetensors) | Apache 2.0 | Variante cuantizada para Apple Silicon; router MoE y vision en BF16 |
| Kvark-Sparkle-2.2-35B-A3B | 35B / 3B (segun nombre, sin verificar) | No disponible | BF16 | Apache 2.0 | Modelo base; alberga benchmarks y metodologia de evaluacion |
| Kvark-Sparkle-2.2-35B-A3B-FP8 | 35B / 3B (segun nombre, sin verificar) | No disponible | FP8 | Apache 2.0 | Incluye MTP-3; destinado a vLLM y SGLang |
| Kvark-Sparkle-2.2-35B-A3B-GGUF | 35B / 3B (segun nombre, sin verificar) | No disponible | GGUF dinamico 3.5 bits | Apache 2.0 | Incluye MTP-3; destinado a llama.cpp y Ollama |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion suministrada.

## Limitaciones y advertencias

- El recuento de parametros de Hugging Face aparece como no verificado; el tamano de 35B totales y 3B activos procede solo del nombre del modelo.
- No se documenta la longitud de contexto, un dato critico para decidir su uso en agentes de codigo sobre repositorios grandes.
- No se dispone de datos de sesgos, alucinacion ni evaluaciones de seguridad; el uso en produccion requiere evaluacion propia.
- La cuantizacion a 4 bits puede degradar el rendimiento respecto al modelo base BF16 y a las variantes FP8 y MLX 8-bit, particularmente en razonamiento y tareas de codigo exigentes.
- Restriccion de plataforma: es un formato MLX para Apple Silicon; no se puede cargar directamente en GPU NVIDIA o AMD sin conversion o uso de otra variante. Requiere 48 GB o mas de memoria unificada, lo que excluye portatiles de 16 o 32 GB.
- La instalacion de `mlx-lm` a traves del PR 2141 (`git+https://github.com/ml-explore/mlx-lm.git@refs/pull/2141/head`) es una referencia a una rama no fusionada, por lo que la API puede cambiar sin aviso.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y el fichero `SHA256SUMS` de integridad incluido en el repositorio.
- Cobertura idiomatica limitada a siete idiomas; las capacidades de escritura en los idiomas balcanicos se documentan solo mediante muestras del autor, sin benchmark independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B
- Variante FP8: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-FP8
- Variante GGUF: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-GGUF
- Variante MLX 6-bit: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-MLX-8bit
- mlx-lm (rama PR 2141): https://github.com/ml-explore/mlx-lm
