# kingjones777/Qwen3.5-4B-Kazakh-OptimizedTokenizer-SuperRoc-GGUF

## Resumen

Qwen3.5-4B-Kazakh-OptimizedTokenizer-SuperRoc-GGUF es una cuantizacion GGUF en formato ROCm-FP4 de un modelo base de 4.246.383.616 parametros (aproximadamente 4,25 mil millones) denominado issai/Qwen3.5-4B-Kazakh-OptimizedTokenizer, publicada por el usuario kingjones777. El paquete esta orientado a la ejecucion local en aceleradores AMD, en particular el chip Strix Halo (Ryzen AI Max+ 395, gfx1151), mediante el motor de inferencia Super Roc, un fork o capa de despliegue construida sobre llama.cpp/ggml.

El modelo base es una variante de la familia Qwen3.5 con tokenizador optimizado para kazajo, lo que sugiere un enfoque de cobertura mejorada para ese idioma respecto al tokenizador estandar de la familia. La ficha se centra en el artefacto cuantizado: un unico archivo GGUF de 2.468.916.448 bytes (aproximadamente 2,47 GB) con cuantizacion Q4_0 en formato ROCmFP4, generado con imatrix (matriz de importancia) y etiquetado como FAST.

Su relevancia practica es doble: por un lado, demuestra el estado actual de la cuantizacion de 4 bits especifica para ROCm en hardware AMD de consumo y mini-PC con memoria unificada; por otro, publica mediciones concretas de rendimiento (procesamiento de prompt de hasta 3262,9 tok/s y generacion de 66,45 a 96,67 tok/s en un Ryzen AI Max+ 395 con 128 GB), datos poco frecuentes en artefactos de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, segun el modelo base; detalles no disponibles) |
| Parametros totales | 4.246.383.616 (aproximadamente 4,25 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (cargado y verificado en la medicion publicada) |
| Tipos de cuantizacion | Q4_0 en formato ROCm-FP4, con imatrix y variante FAST; un unico archivo publicado |
| Idiomas soportados | no disponible en metadatos; el modelo base incorpora tokenizador optimizado para kazajo |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (Qwen3.5-4B-Kazakh-OptimizedTokenizer-Q4_0-ROCmFP4-FAST-imatrix.gguf) |

Otros datos del repositorio: tamano del repo 2,5 GB, 715 descargas, 0 likes, pipeline text-generation, etiquetas gguf, super-roc, rocm-fp4, strix-halo, endpoints_compatible, conversational. SHA256 del archivo: 90d52de9afcc91ecc72b54ed11362e24e01d3bdf979bf43c369f93ff393f36da.

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base mas alla de su pertenencia a la familia Qwen3.5 y de su caracter decoder-only para generacion de texto. El modelo base, issai/Qwen3.5-4B-Kazakh-OptimizedTokenizer, incorpora un tokenizador optimizado para kazajo, lo que implica una modificacion del vocabulario o de las reglas de segmentacion respecto al tokenizador original de Qwen3.5. No se han publicado en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset, ni sobre fases de RLHF, DPO o similares.

El artefacto descrito es una cuantizacion, no un entrenamiento nuevo. La cuantizacion emplea el formato ROCm-FP4 desarrollado por el equipo ROCmFPX (Carlo Pasquale y colaboradores), integrado en el motor Super Roc, que a su vez se apoya en llama.cpp/ggml. Se ha generado con imatrix (matriz de importancia calculada sobre datos de calibracion) y se etiqueta como FAST. El autor reporta una perplejidad de 9,29 sobre un documento tecnico en ingles de 11.000 tokens con contexto de 4096, frente a 9,11 del Q4_K_M estandar del mismo modelo, lo que indica una degradacion muy pequena (0,18 puntos de perplejidad) a cambio de un formato optimizado para ROCm. El motor soporta modo thinking desactivable por peticion mediante chat_template_kwargs.enable_thinking, asi como prompt lookup y cache de prompt (en la medicion, 6961 de 6986 tokens de prompt reutilizados en el segundo turno).

## Capacidades

- Generacion de texto conversacional en formato chat, con soporte de plantilla de chat y modo thinking opcional (etiquetas think) activable por peticion.
- Razonamiento multi-paso y modo thinking, segun la familia Qwen3.5 y la opcion enable_thinking documentada en el comando de ejemplo.
- Tool calling / function calling: el autor reporta 7/8 llamadas correctas en modo requerido y 6/8 en modo automatico sobre su bateria de pruebas.
- Generacion de codigo: medida especifica de 67,1 tok/s de media en dos prompts de codigo.
- Contexto largo: 131.072 tokens cargados y operativos en la configuracion medida, con reutilizacion de cache de prompt entre turnos.
- Capacidades multilingues: no disponibles en metadatos; el modelo base esta especializado en tokenizacion para kazajo, lo que sugiere mejor eficiencia en ese idioma, pero no se documentan idiomas soportados ni evaluaciones por idioma.
- Capacidades de vision, audio o multimodalidad: no disponibles; el pipeline declarado es text-generation.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible indica que el artefacto puede servirse mediante una API compatible con el esquema de endpoints habitual.

## Casos de uso

- Asistente conversacional local en kazajo y ruso: el tokenizador optimizado para kazajo reduce el numero de tokens por palabra en ese idioma, lo que abarata el procesamiento de prompt y permite conversaciones multi-turno mas largas dentro de la misma ventana de 131.072 tokens en equipos con memoria unificada.
- Despliegue en mini-PC con Ryzen AI Max+ 395: con 2,47 GB de pesos y contexto de 131.072 tokens, el modelo cabe holgadamente en los 128 GB de memoria unificada del chip y deja espacio para cache KV extensa y otros servicios; las cifras medidas (3198,9 tok/s de prompt a 1K y 66,45 tok/s de generacion) lo hacen viable como asistente interactivo de baja latencia.
- Generacion de codigo asistida en IDE local: la velocidad de 67,1 tok/s en prompts de codigo y el soporte de tool calling permiten integrarlo en flujos de autocompletado y refactorizacion sin salida a la nube, con la ventaja de privacidad que implica ejecutar en local.
- Agentes con llamadas a herramientas: la tasa de 7/8 llamadas correctas en modo requerido lo hace util para pipelines de agentes sencillos (consulta de APIs, ejecucion de comandos acotados, extraccion estructurada) donde no se requiere fiabilidad absoluta y se puede validar la salida.
- Procesamiento de documentos tecnicos largos: con 131.072 tokens de contexto y cache de prompt (6961 de 6986 tokens reutilizados en el segundo turno), es adecuado para resumir, extraer entidades o responder preguntas sobre manuales y documentacion extensa sin trocear el texto.
- Servidor de inferencia compatible con API para prototipos: la etiqueta endpoints_compatible y el comando `superroc serve` permiten exponer el modelo en 127.0.0.1:8080 con un nombre de modelo servido, facilitando pruebas de integracion con clientes OpenAI-compatibles.
- Evaluacion comparativa de cuantizaciones ROCm-FP4: el artefacto incluye perplejidad y velocidades medidas, por lo que sirve como referencia reproducible para comparar Q4_0 ROCm-FP4 frente a Q4_K_M estandar en el mismo hardware.
- Integracion con Lemonade: el autor documenta `lemonade pull` y `lemonade chat` para este repositorio, lo que facilita su uso en entornos de escritorio con la interfaz de Lemonade.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas propias de calidad y velocidad:

| Metrica | Valor | Notas |
|---|---|---|
| Perplejidad (documento tecnico en ingles, 11K tokens, contexto 4096) | 9,29 | Q4_K_M estandar del mismo modelo: 9,11 |
| Tiempo de carga | 2 s | Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.3 |
| Prompt tok/s (p1k) | 3198,9 | una peticion a la vez |
| Prompt tok/s (p8k) | 3262,9 | una peticion a la vez |
| Generacion tok/s (p1k) | 66,45 | una peticion a la vez |
| Generacion tok/s (p8k) | 96,67 | una peticion a la vez |
| Generacion de codigo tok/s | 67,1 | media de 2 prompts de codigo |
| Tool calls (requerido / automatico) | 7/8 / 6/8 | bateria propia del autor |
| Cache de prompt turno 2 | 6961 / 6986 tokens | reutilizacion de cache |
| Contexto cargado | 131.072 tokens | configuracion medida |
| Drafter (decodificacion especulativa) | off | no activado en la medicion |

Las mediciones se realizaron el 2026-11-24 sobre un Ryzen AI Max+ 395 con 128 GB, Super Roc 0.20.3, una peticion a la vez. No hay datos publicados para otras GPUs AMD (RDNA 3, RDNA 3.5 distinto de gfx1151, RDNA 4); el autor solicita reportes en el issue #4 del repositorio.

## Requisitos de hardware

- VRAM o memoria unificada: el archivo GGUF ocupa 2.468.916.448 bytes (aproximadamente 2,47 GB) solo para pesos; a ello hay que sumar la cache KV para el contexto configurado. Con 131.072 tokens de contexto la cache KV puede ser considerablemente mayor que los pesos, por lo que se recomienda memoria unificada o VRAM de al menos 8-16 GB para contextos moderados y bastante mas para el contexto maximo.
- GPU recomendadas: el objetivo principal es AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada, donde se han medido las cifras publicadas. Hay una compilacion preview para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- Si cabe en GPU de consumo: si, siempre que se use una GPU AMD con soporte ROCm y memoria suficiente; el formato ROCm-FP4 esta pensado para ROCm. No se documenta compatibilidad con NVIDIA CUDA en la informacion disponible.
- Si la GPU tiene menos memoria que el modelo, el motor puede mantener algunas capas en memoria del sistema a menor velocidad, segun la model card.
- Opciones de despliegue: Super Roc (`superroc serve --host 127.0.0.1 --port 8080 llm --model ... --context 131072 -t 0 --presence-penalty 0 --prompt-lookup --think off`), y Lemonade configurando `llamacpp.rocm_bin=/opt/superroc/lemonade` y ejecutando `lemonade pull` / `lemonade chat`. El artefacto es GGUF, por lo que en teoria es consumible por motores basados en llama.cpp, aunque el formato ROCm-FP4 requiere soporte especifico de ROCmFPX/Super Roc.
- Latencia y throughput: prompt 3198,9 tok/s (p1k) y 3262,9 tok/s (p8k); generacion 66,45 tok/s (p1k) y 96,67 tok/s (p8k); codigo 67,1 tok/s; carga en 2 s. Todo medido en Ryzen AI Max+ 395 con 128 GB, Super Roc 0.20.3, una peticion simultanea.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar ni de especificaciones verificadas de modelos comparables en la informacion proporcionada. La unica comparacion documentada por el autor es frente al Q4_K_M estandar del mismo modelo base:

| Modelo / artefacto | Parametros | Contexto | Perplejidad (documento 11K, ctx 4096) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Kazakh-OptimizedTokenizer-SuperRoc-GGUF (Q4_0 ROCm-FP4 FAST imatrix) | 4,25 B | 131.072 | 9,29 | apache-2.0 | Hugging Face, 715 descargas |
| Q4_K_M estandar del mismo modelo base | 4,25 B | no disponible | 9,11 | apache-2.0 (heredada) | no disponible en la informacion |

No se han encontrado en la informacion disponible comparativas con otros modelos de 4 B de la familia Qwen3.5 ni con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documentan evaluaciones de sesgo ni de seguridad.
- Riesgo de alucinacion: no cuantificado; el modelo no incluye datos de evaluacion de veracidad, y la tasa de exito en tool calling (7/8 y 6/8) indica que las llamadas a herramientas deben validarse antes de ejecutarlas en produccion.
- Limitaciones de contexto e idioma: el contexto maximo medido es de 131.072 tokens, pero la calidad en contextos muy largos no esta evaluada; los idiomas soportados no estan declarados en metadatos y solo se infiere especializacion en kazajo por el tokenizador del modelo base.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso de licencia. Conviene verificar que la licencia del modelo base (issai/Qwen3.5-4B-Kazakh-OptimizedTokenizer) sea compatible, ya que la model card no detalla la licencia del base mas alla de la del artefacto.
- Formato y portabilidad: el archivo esta en Q4_0 ROCm-FP4, un formato especifico de ROCmFPX/Super Roc; no se garantiza su funcionamiento en motores llama.cpp genericos ni en GPUs NVIDIA. Las compilaciones para RDNA 3 y RDNA 4 son preview y sin velocidades publicadas.
- Calidad de cuantizacion: la perplejidad sube de 9,11 a 9,29 respecto al Q4_K_M estandar, una degradacion pequena pero medible; para tareas sensibles a precision conviene validar con datos propios.
- Rendimiento medido en condiciones concretas: una peticion a la vez, Ryzen AI Max+ 395 con 128 GB, Super Roc 0.20.3, decodificacion especulativa desactivada; el throughput con concurrencia o en otras GPUs no esta documentado.
- Repositorio con 0 likes y 715 descargas: el artefacto es reciente (creado el 2026-11-24, actualizado el 2026-12-21) y no cuenta con validacion de la comunidad ni con un maintainer reconocido mas alla del autor del repositorio.
- La model card menciona etiquetas think para el modo thinking; en despliegue conviene decidir explicitamente si se activa por peticion, ya que el comando de ejemplo lo desactiva por defecto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-4B-Kazakh-OptimizedTokenizer-SuperRoc-GGUF
- Modelo base: https://huggingface.co/issai/Qwen3.5-4B-Kazakh-OptimizedTokenizer
- Motor Super Roc: https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad AMD: https://github.com/kingjones30/superroc/issues/4
- Documentacion de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Proyecto ROCmFPX: https://github.com/charlie12345/ROCmFPX
