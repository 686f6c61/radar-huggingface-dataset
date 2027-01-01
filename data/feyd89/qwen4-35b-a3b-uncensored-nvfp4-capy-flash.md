# Feyd89/Qwen4-35B-A3B-Uncensored-NVFP4-capy-flash

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4-capy-flash es un artefacto de inferencia listo para servir, publicado por Feyd89, que empaqueta una version sin censura del modelo Qwen4-35B-A3B de Qwen en formato NVFP4 y para el runtime capy-flash (v0.17.0 o superior). La version sin censura la produce OpenUncensored mediante ablacion direccional en las capas 8 a 33, eliminando la mayoria de rechazos del modelo original. Feyd89 se limita a convertir los pesos a su receta NVFP4 y al formato `.ninfer` de capy-flash.

El modelo subyacente es un transformer disperso (MoE) de 35.000 millones de parametros totales con 3.000 millones activos, multimodal (entrada de imagen y texto) y con una torre de vision integrada. La cuantizacion NVFP4 con `a16` reduce el artefacto a unos 42,8 GB repartidos en dos ficheros, pensados para ejecutarse en dos GPU consumer de 16 GB (`sm_120`, es decir, RTX 50xx como la RTX 5070 Ti).

Es relevante ahora porque demuestra que un MoE de 35B con vision y decodificacion especulativa (capa MTP) puede servirse integramente en hardware consumer de gama media-alta a velocidades de alrededor de 300 tok/s, aunque con un coste en calidad de borrador frente al artefacto oficial. La licencia Apache 2.0 facilita su uso comercial, siempre con las cautelas habituales de un modelo abliterated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer disperso (MoE) con atencion y Gated DeltaNet, torre de vision y capa MTP para decodificacion especulativa |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 con `a16` (receta `qwen3_8_flash_next_nvfp4_a16`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (dos ficheros: `qwen4_35b_a3b_nvfp4_a16_vision.ninfer` y `qwen4_35b_a3b_nvfp4_a16_vision.ninfer.part-0001`), mas `.conversion.json`, `.draft_shortlist.txt` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B sigue una arquitectura MoE con 35B parametros totales y 3B activos por token. Cada bloque combina atencion con Gated DeltaNet (un mecanismo de estado lineal) y una capa de expertos enrutados: 256 expertos enrutados mas un experto compartido. El artefacto incluye ademas una torre de vision (pipeline `image-text-to-text`) y una capa MTP (multi-token prediction) que actua como borrador para decodificacion especulativa.

La variante sin censura de OpenUncensored se obtiene por ablacion direccional sobre las capas de texto 8 a 33, modificando las proyecciones de salida de atencion y de Gated DeltaNet, las proyecciones *down* de los 256 expertos enrutados y del experto compartido, y la capa MTP. Respecto al artefacto oficial de Feyd89, las capas 0-7 y 34-39, los routers, el embedding de tokens, la tabla de n-gramas, la cabeza de salida, la torre de vision, el tokenizer y la plantilla de chat son identicos byte a byte. La capa MTP incluida es la original de Qwen anterior al reentrenamiento del 7 de diciembre, por lo que sus borradores se aceptan con menos frecuencia y la decodificacion resulta mas lenta, aunque el texto generado es el mismo. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto en modo multimodal: acepta imagenes y texto como entrada (pipeline `image-text-to-text`).
- Razonamiento en varios pasos y tareas de codigo agentico, evaluadas en el banco privado de capy-flash con OpenCode.
- Decodificacion especulativa mediante capa MTP, con un fichero `.draft_shortlist.txt` que acota los tokens candidatos.
- Modo *thinking* desactivable en el runtime (`thinking off` documentado en las mediciones).
- Soporte de mascaras de script CJK (`--mask-scripts cjk`).
- Cache KV en RAM y procesamiento de varias peticiones simultaneas.
- Respuestas sin rechazos en la mayoria de los casos en que el modelo original se negaba.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- **Investigacion sobre comportamiento de modelos abliterated**: comparar tasas de rechazo y calidad de respuesta frente al modelo original y al artefacto oficial, usando el mismo prompt y configuracion en capy-flash.
- **Asistente de codigo en local con dos GPU consumer**: servir el modelo con `serve-qwen4-35b.sh` sobre dos RTX 5070 Ti y conectar OpenCode para tareas de edicion de codigo agentico de varios pasos, aprovechando que el banco agentico puntua 0.35 [0.14-0.58].
- **Procesamiento de documentos e imagenes en local**: al ser multimodal, permite extraer informacion de capturas, diagramas o documentos escaneados sin enviar datos a servicios externos.
- **Chat multi-turno con cache KV en RAM**: el runtime permite multiplexar varias peticiones y mantener contexto en memoria, adecuado para prototipos de atencion al cliente con contexto largo, siempre que se valide la calidad frente al modelo censurado.
- **Generacion de texto en lote a alto throughput**: con unos 300 tok/s por instancia en dos RTX 5070 Ti y *thinking off*, es util para tareas de generacion masiva de texto o datos sinteticos en un entorno controlado.
- **Evaluacion de riesgos y red teaming**: un modelo que no rechaza peticiones sirve para estudiar vulnerabilidades de jailbreak, sesgos y contenido danino en un entorno aislado y bajo supervision legal.
- **Prototipado de agentes con entrada visual**: combinacion de torre de vision y capa MTP para agentes que interpretan pantallas y generan acciones, aun sin datos de rendimiento especificos de vision.

## Benchmarks y rendimiento

| Benchmark | Este artefacto | Artefacto oficial Qwen4-35B-A3B | Notas |
|---|---|---|---|
| Agentic coding (banco privado de capy-flash, OpenCode, 27 vs 81 ejecuciones, evaluacion ciega por Claude Opus 5) | 0.35 [0.14-0.58] | 0.32 [0.14-0.51] | Sin diferencia detectable a la resolucion del banco |
| Throughput (2x RTX 5070 Ti, capy-flash v0.17.8, thinking off, 1.500 tokens, dos ejecuciones) | ~300 tok/s | 357 tok/s | Menor aceptacion de borradores MTP |
| KL divergence frente al BF16 | no medido | no disponible | - |
| GSM8K | no medido | no disponible | - |
| MMLU-Pro | no medido | no disponible | - |

No hay resultados publicados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. No se han publicado resultados de benchmarks adicionales.

## Requisitos de hardware

- **VRAM**: el artefacto ocupa 42,8 GB en disco y esta disenado para ejecutarse en dos GPU de 16 GB (`sm_120`), lo que equivale a unos 14-16 GB de VRAM por tarjeta con el reparto actual.
- **GPU recomendadas**: dos RTX 5070 Ti (sm_120) segun las mediciones del autor; no se documentan otras configuraciones.
- **Consumer GPU**: si, cabe en dos GPU consumer de 16 GB de la generacion Blackwell; no se indica que quepa en una sola GPU de 16 GB ni en placa consumer de gama alta con 24 GB (RTX 4090) dentro de la informacion disponible.
- **RAM del sistema**: 12 GiB libres al arranque (28 GB antes de v0.17.2).
- **Disco**: 47 GB.
- **Software**: Linux x86_64, controlador CUDA 13.1, capy-flash v0.17.0 o superior (mediciones con v0.17.8).
- **Despliegue**: runtime capy-flash mediante `serve-qwen4-35b.sh`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario `.ninfer`.
- **Latencia y throughput**: alrededor de 300 tok/s con `thinking off`, 1.500 tokens y dos ejecuciones en dos RTX 5070 Ti; la latencia por token no se reporta de forma explicita.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento agentico (banco capy-flash) | Throughput (2x 5070 Ti) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Feyd89/Qwen4-35B-A3B-Uncensored-NVFP4-capy-flash | 35B totales / 3B activos | no disponible | 0.35 [0.14-0.58] (27 ejecuciones) | ~300 tok/s | Apache 2.0 | HF, formato `.ninfer` |
| Feyd89/Qwen4-35B-A3B-NVFP4-capy-flash | 35B / 3B | no disponible | 0.32 [0.14-0.51] (81 ejecuciones) | 357 tok/s | Apache 2.0 | HF, formato `.ninfer` |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B / 3B | no disponible | no disponible | no disponible | Apache 2.0 | HF, pesos BF16 |
| Qwen/Qwen4-35B-A3B | 35B / 3B | no disponible | no disponible | no disponible | Apache 2.0 | HF, pesos base |

## Limitaciones y advertencias

- La ablacion direccional anula los rechazos del modelo original; el propio autor advierte de que el modelo deja de negarse a la mayoria de peticiones que el original rechaza. Requiere uso responsable y conforme a la ley.
- La capa MTP procede del modelo original antes del reentrenamiento del 7 de diciembre, entrenada sobre el modelo sin modificar; la aceptacion de borradores es menor y la decodificacion es un 16% mas lenta (300 frente a 357 tok/s), aunque el texto generado no cambia.
- El espacio de nombres de los artefactos es el mismo que el del artefacto oficial: los dos ficheros `.ninfer` y el fichero `.draft_shortlist.txt` comparten nombres, por lo que deben guardarse en una carpeta separada y verificarse con `sha256sum -c SHA256SUMS`.
- No se han medido KL divergence frente al BF16, GSM8K ni MMLU-Pro: el efecto de la cuantizacion NVFP4 combinada con la ablacion sobre la calidad no esta cuantificado.
- El banco agentico usado tiene poca potencia estadistica (27 frente a 81 ejecuciones) y solapa intervalos de confianza; no permite afirmar superioridad ni equivalencia.
- Depende de un runtime propietario (capy-flash) y de un formato `.ninfer`; no hay ruta de despliegue documentada en vLLM, llama.cpp, Ollama o TGI.
- Los idiomas soportados no estan documentados; la plantilla de chat y el tokenizer son los del modelo base, pero no se especifica cobertura multilingue.
- La longitud de contexto no esta disponible en la informacion proporcionada.
- El modelo hereda los sesgos del modelo base Qwen4-35B-A3B y presenta riesgo de alucinacion; la ausencia de rechazos aumenta la exposicion a contenido danino o factualmente incorrecto en produccion.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal sobre las salidas sin filtro recae en el despliegue.

## Enlaces

- [Ficha en Hugging Face](https://huggingface.co/Feyd89/Qwen4-35B-A3B-Uncensored-NVFP4-capy-flash)
- [Modelo base sin censura: OpenUncensored/Qwen4-35B-A3B-Uncensored](https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored)
- [Modelo original: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Artefacto oficial de referencia: Feyd89/Qwen4-35B-A3B-NVFP4-capy-flash](https://huggingface.co/Feyd89/Qwen4-35B-A3B-NVFP4-capy-flash)
- [Repositorio capy-flash](https://github.com/ValerioDolci/capy-flash)
- [Script de instalacion de capy-flash](https://raw.githubusercontent.com/ValerioDolci/capy-flash/main/install.sh)
- [Informe del banco agentico de capy-flash](https://github.com/ValerioDolci/capy-flash/blob/main/docs/reports/agentic-bench.md)
