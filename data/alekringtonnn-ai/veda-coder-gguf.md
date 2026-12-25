# alekringtonnn-ai/Veda-Coder-GGUF

## Resumen

Veda-Coder-GGUF es el repositorio de builds cuantizados en formato GGUF del modelo Zubr-AI/Veda-Coder, un modelo de autocompletado de codigo de 11 millones de parametros (10.991.616 pesos segun los metadatos del Hub) desarrollado por Zubr-AI y publicado en este repositorio por alekringtonnn-ai. Se trata de un GPT-2 de nivel de byte (vocabulario de 256 tokens UTF-8) entrenado especificamente para tareas de HTML, CSS, JavaScript, TypeScript y CLI de macOS.

La relevancia de esta release reside en su orientacion a la inferencia local instantanea en CPU y dispositivos edge: el repositorio ocupa 0,1 GB y las cuantizaciones van de 7,35 MB (Q3_K_M) a 22,3 MB (F16). El modelo se disena para combinarse con Vocabulary-Constrained Token Generation (VCTG) y grupos semanticos jerarquicos, mecanismos que restringen la generacion a tokens validos para mantener la estructura sintactica del codigo y evitar derivas de caracteres.

Se trata de una release experimental construida desde cero: el propio autor advierte de que ofrece sugerencias sintacticas rapidas pero puede fallar en logica compleja de varios pasos. No es un modelo de proposito general ni compite con modelos de codigo de escala grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 a nivel de byte (byte-level), con decodificacion restringida mediante VCTG |
| Parametros totales | 10.991.616 (aproximadamente 11 M) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M (7,35 MB), Q4_K_M (8,39 MB), Q5_K_M (9,08 MB), Q6_K (11,4 MB), Q8_0 (12,2 MB), F16 (22,3 MB) |
| Idiomas soportados | no disponible (vocabulario de 256 bytes UTF-8, sin lista de idiomas declarada) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (derivado del modelo base Zubr-AI/Veda-Coder) |

## Arquitectura y entrenamiento

La arquitectura es un GPT-2 de nivel de byte con un vocabulario de 256 tokens que representan directamente los bytes UTF-8. Esta eleccion elimina la dependencia de un tokenizador BPE y permite procesar cualquier texto de codigo sin tokens desconocidos, a costa de secuencias mas largas para un mismo fragmento de codigo. El modelo tiene 11 M de parametros y esta pensado para autocompletado, no para generacion de codigo libre.

El entrenamiento fue realizado desde cero por Zubr-AI con un objetivo declarado de autocompletado de codigo en HTML, CSS, JavaScript, TypeScript y CLI de macOS. La model card de este repositorio no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de post-entrenamiento (RLHF, DPO) o fine-tuning instruccional. La innovacion tecnica destacable no esta en el modelo en si, sino en el pipeline de inferencia: VCTG (Vocabulary-Constrained Token Generation) y los grupos semanticos jerarquicos limitan en cada paso los tokens candidatos a conjuntos validos, lo que reduce la deriva de caracteres y preserva la estructura sintactica. Como consecuencia, el prompt espera un byte nulo inicial (`\x00`), una etiqueta de lenguaje (`<js>`, `<html>`, `<css>`, `<ts>`, `<sh>`) y el prefijo de codigo a completar.

## Capacidades

- Autocompletado de codigo restringido a los lenguajes HTML, CSS, JavaScript, TypeScript y shell/CLI de macOS.
- Generacion con decodificacion restringida por vocabulario (VCTG) para mantener tokens y estructura validos.
- Procesamiento a nivel de byte, sin tokenizador BPE ni tokens fuera de vocabulario.
- Soporte de etiquetas de lenguaje en el prompt (`<js>`, `<html>`, `<css>`, `<ts>`, `<sh>`) para condicionar el dominio de la prediccion.
- Inferencia rapida en CPU y dispositivos edge gracias a su tamano (11 M de parametros) y a las cuantizaciones de 7 a 22 MB.
- Compatibilidad con endpoints (tag `endpoints_compatible` del Hub).
- No dispone de tool calling, function calling, soporte de agentes, modo de razonamiento, vision ni audio.

## Casos de uso

- Autocompletado en el editor sobre CPU: integrar el modelo en un editor local para sugerir continuaciones de expresiones, declaraciones y bloques cortos de HTML, CSS, JS, TS o shell; sus 11 M de parametros y los 8-12 MB de las cuantizaciones permiten inferencia en milisegundos sin GPU.
- Validacion de autocompletado offline en entornos air-gapped: al ser un GGUF de pocos MB ejecutable con `llama.cpp` u Ollama, se puede desplegar en maquinas sin conexion ni aceleradores.
- Prototipos de desarrollo de tecnicas de decodificacion restringida: sirve como banco de pruebas para experimentar con Vocabulary-Constrained Token Generation y grupos semanticos jerarquicos sobre un modelo pequeno y de licencia permisiva.
- Asistencia en lineas de comandos de macOS: con la etiqueta `<sh>`, completar comandos de shell cortos y flags habituales en scripts de automatizacion.
- Generacion de plantillas y fragmentos HTML/CSS: completar etiquetas, propiedades y selectores en editores web ligeros o en herramientas de prototipado rapido.
- Pipelines de testing y benchmarking en CPU: el modelo cabe en 22,3 MB en F16, lo que permite incluirlo en tests de regresion de infraestructura de autocompletado o en comparativas de cuantizacion sin coste de GPU.
- Filtrado y comprobacion sintactica en precommit hooks: usar la distribucion restringida del modelo como senal heuristica de anomalias sintacticas en fragmentos pequenos antes de un commit.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo esta disenado para ejecutarse en CPU. El mayor build (F16) ocupa 22,3 MB, por lo que el requisito real es memoria RAM del entorno (unos pocos cientos de MB, incluido el runtime de `llama.cpp`).
- GPU recomendadas: no requiere GPU; cualquier GPU con >= 1 GB de VRAM puede alojarlo, pero no aporta ventaja practica significativa frente a CPU.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) e incluso en GPUs integradas; tambien cabe en moviles y SBCs.
- Opciones de despliegue: `llama.cpp` (`llama cli -hf ...:Q4_K_M`), Ollama (`ollama run hf.co/...:Q4_K_M`), `llama-cpp-python`, y endpoints compatibles (tag `endpoints_compatible`). Al ser un GGUF, vLLM y TGI no son rutas naturales de despliegue.
- Latencia y throughput: no disponibles de forma cuantitativa en la informacion proporcionada; la model card afirma ejecucion instantanea en CPU y dispositivos edge, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Orientacion |
|---|---|---|---|---|---|
| Veda-Coder-GGUF (este) | 11 M | no disponible | GGUF | Apache-2.0 | Autocompletado HTML/CSS/JS/TS/shell, CPU y edge |
| Zubr-AI/Veda-Coder (base) | 11 M | no disponible | Safetensors (inferido) | Apache-2.0 | Modelo base sin cuantizar |
| Modelos de codigo de nivel de byte de 10-20 M (por ejemplo, GPT-2 pequenos a nivel de byte) | ~10-20 M | 1024 (tipico en GPT-2) | multiples | variada | Generacion y autocompletado general |
| CodeParrot / code-gpt2 pequenos | 100 M+ | 2048 | Safetensors/GGUF | variada | Mayor capacidad de generacion de codigo |

La comparativa con alternativas formales no esta disponible en la informacion proporcionada; no hay datos de benchmark que permitan confrontar Veda-Coder frente a modelos de codigo comparables.

## Limitaciones y advertencias

- El propio autor la califica como release experimental construida desde cero: ofrece pistas sintacticas rapidas pero puede fallar en logica de varios pasos.
- La longitud de contexto no esta documentada en la informacion disponible; no debe asumirse una ventana amplia.
- El prompting exige un formato rigido (byte nulo inicial, etiqueta de lenguaje y prefijo), lo que complica la integracion en pipelines genericos.
- Al operar a nivel de byte sin restricciones, la generacion puede derivar a caracteres invalidos; el mecanismo VCTG y los grupos semanticos jerarquicos mitigan este problema, pero la model card no documenta tasas de fallo ni de invalidacion.
- No dispone de tool calling, agentes ni modos de razonamiento; no es apto para tareas que requieran seguir instrucciones en lenguaje natural.
- No hay idiomas declarados en los metadatos del Hub; la salida esperada es codigo y no debe utilizarse para tareas multilingues de texto libre.
- La licencia Apache-2.0 permite uso comercial, pero al proceder de un modelo experimental sin benchmarks publicados no se recomienda sustituir con este modelo herramientas de autocompletado maduras en produccion sin evaluacion propia.
- El repositorio no tiene descargas ni likes registrados en la informacion disponible, lo que limita la validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/alekringtonnn-ai/Veda-Coder-GGUF
- Modelo base: https://huggingface.co/Zubr-AI/Veda-Coder
- Repositorio del autor de los GGUF: https://huggingface.co/Zubr-AI/Veda-Coder-GGUF
