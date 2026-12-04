# aiguancezhan/Agnes-3.0-Qwen-NVFP4-DQ6_K-Basalt

## Resumen

Agnes-3.0-Qwen-NVFP4-DQ6_K-Basalt es un paquete de cuantizacion no oficial en formato basalt del modelo Agnes-3.0-Qwen, desarrollado originalmente por Agnes AI sobre una base de la familia Qwen. Lo publica el usuario aiguancezhan y su proposito es ofrecer los pesos oficiales en BF16 convertidos a un unico fichero basalt con expertos enrutados en NVFP4 y proyecciones densas en Q6_K/Q8_0, reduciendo el peso a 122,76 GiB sin alterar los valores mas alla de la cuantizacion.

El modelo subyacente emplea una arquitectura denominada `qwen4exp` con 48 bloques y 512 expertos enrutados por capa, lo que lo situa en la categoria de modelos Mixture-of-Experts (MoE). Incorpora decodificacion especulativa MTP integrada, secciones de vision y una ventana de contexto nativa de 1.048.576 tokens (1M) con factor YaRN 4 preservado en los metadatos.

Es relevante ahora porque demuestra como un modelo MoE de gran tamano con contexto de un millon de tokens puede empaquetarse en un unico fichero cuantizado que cabe en un entorno de dos GPU de consumo mas RAM del sistema, con velocidades de decodificacion medidas de 110-122 tok/s. La ficha se centra en el paquete cuantizado, ya que la model card del modelo base no esta incluida en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (MoE, 48 bloques, 512 expertos enrutados por capa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M), YaRN factor 4 |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, type 40), Q6_K / Q8_0 (proyecciones densas), Q8_0 (embeddings token/output/per-layer), F32/BF16 (norms, hyper-connections, router) |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Qwen Community License 1.0 (etiquetada como "other") |
| Formato de pesos | basalt (fichero unico `.basalt`, 122,76 GiB) |

## Arquitectura y entrenamiento

La arquitectura `qwen4exp` es un transformer Mixture-of-Experts con 48 bloques y 512 expertos enrutados por capa. El paquete cuantizado conserva los expertos enrutados en NVFP4 con una cola de escala tensorial FP32 por experto, mientras que las proyecciones densas se almacenan en Q6_K cuando las filas son bloques completos de 256 valores y en Q8_0 en caso contrario. Los embeddings de token, salida y por capa estan en Q8_0, y los componentes de normalizacion, hyper-connections y router se mantienen en F32/BF16 tal como el motor basalt los lee.

El modelo base incorpora decodificacion especulativa MTP (multi-token prediction) integrada y secciones de vision, ambas copiadas de un paquete compatible con la arquitectura. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card del modelo base no esta incluida en la informacion proporcionada. La conversion a basalt no modifica los valores mas alla de la cuantizacion, segun el autor.

## Capacidades

- Generacion de texto y razonamiento: las pruebas basicas de aritmetica, codigo y conocimiento resultaron coherentes y correctas segun el autor.
- Vision: el paquete incluye secciones de vision copiadas de un pack compatible con la arquitectura.
- Contexto largo: ventana nativa de 1.048.576 tokens con factor YaRN 4, adecuada para documentos extensos y conversaciones de muchos turnos.
- Decodificacion especulativa MTP: activada por defecto, acelera la generacion de tokens.
- Multilingue: soporte declarado de chino e ingles.
- Comportamiento de rechazo: 40 de 40 sondas dificiles fueron rechazadas, con el mismo comportamiento que los pesos originales.
- Tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con 1M tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de codigo extensas en una sola pasada sin fragmentacion, aprovechando el factor YaRN 4 para mantener la coherencia en posiciones lejanas.
- Generacion de codigo asistida: las pruebas basicas de codigo resultaron correctas, por lo que puede integrarse en asistentes de programacion que requieran contexto de repositorio amplio.
- Procesamiento de imagenes y texto combinados: las secciones de vision integradas permiten tareas multimodales como descripcion de imagenes o extraccion de informacion de documentos escaneados.
- Despliegue en servidor local con dos GPU de consumo: el paquete carga en 20,9 GiB de VRAM mas 47,5 GiB de RAM con cache de expertos, lo que permite servir el modelo en estaciones de trabajo con dos GPU y 96 GB o mas de RAM.
- Atencion al cliente con contexto largo: la ventana de 1M tokens permite mantener historiales de conversacion muy extensos y documentacion de producto en el mismo contexto.
- Investigacion sobre cuantizacion NVFP4: el paquete sirve como referencia para estudiar el impacto de NVFP4 en expertos enrutados frente a Q6_K/Q8_0 en proyecciones densas, con metricas de velocidad medidas.
- Generacion de contenido en chino e ingles: el soporte bilingue declarado lo hace util para tareas de traduccion y redaccion en ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor aporta mediciones de ejecucion locales del 2026-12-04:

| Metrica | Resultado |
|---|---|
| Carga del modelo | ~27 s, 68,4 GiB colocados |
| VRAM en carga (single GPU) | 20,9 GiB |
| RAM en carga (cache de expertos) | 47,5 GiB |
| Decodificacion 3000 tok x 3 (single GPU) | 110-122 tok/s con MTP activado |
| Sondas de rechazo | 40/40 rechazadas |
| Pruebas basicas (aritmetica, codigo, conocimiento) | coherentes y correctas |

Entorno de medicion: CPU 9950X, GPU 5090D, 189 GB de RAM, motor basalt 0.6.2.

## Requisitos de hardware

- VRAM estimada: 20,9 GiB medidos en carga con una sola GPU; el autor recomienda modo peer con dos GPU para contexto de 1M.
- RAM: 96 GB o mas recomendados; medidos 47,5 GiB de RAM para la cache de expertos.
- GPU recomendadas: el autor midio con una RTX 5090D; por VRAM, tarjetas con 24 GB o mas (RTX 4090, RTX 5090, A100, H100) son adecuadas. El modo dual-GPU peer se documenta con `--gpu 0,1`.
- Cabe en GPU de consumo: si, con 24 GB o mas de VRAM y suficiente RAM del sistema, segun las mediciones del autor.
- Opciones de despliegue: motor basalt 0.6.2 o superior (formato v2), con servidor compatible OpenAI y Anthropic en `http://127.0.0.1:8080/v1`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 110-122 tok/s en decodificacion de 3000 tokens con MTP activado en una RTX 5090D.
- Carga: aproximadamente 27 segundos.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (parametros totales, benchmarks y contexto de alternativas no estan documentados). La comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Paquete no oficial: no es un lanzamiento de Agnes AI ni de Qwen; el autor lo declara explicitamente.
- Licencia Qwen Community License 1.0: aplica la licencia upstream, con posibles restricciones para uso comercial que deben revisarse en `LICENSE.txt` y `NOTICE.txt`.
- Idiomas limitados: solo chino e ingles declarados; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; las pruebas del autor se limitan a preguntas basicas y sondas de rechazo.
- Dependencia del motor basalt: requiere basalt 0.6.2 o superior y el formato v2; no es compatible con otros runners sin conversion adicional.
- Requisitos de memoria elevados: 96 GB de RAM recomendados y 47,5 GiB medidos para la cache de expertos, lo que limita el despliegue a estaciones de trabajo potentes.
- Parametros totales y activos no disponibles: impide estimar con precision el coste computacional teorico.
- Datos de entrenamiento y sesgos: no disponibles en la informacion proporcionada.
- Fecha de creacion futura (2026-12-04): conviene verificar la vigencia y procedencia del paquete antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/aiguancezhan/Agnes-3.0-Qwen-NVFP4-DQ6_K-Basalt
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.0-Qwen
- Organizacion Agnes AI: https://huggingface.co/Agnes-AI
- Licencia Qwen Community License 1.0: referenciada en `LICENSE.txt` y `NOTICE.txt` del repositorio (no se proporciona URL directa)
- Motor basalt: no disponible URL directa en la informacion proporcionada
- Paper, blog o demo: no disponible
