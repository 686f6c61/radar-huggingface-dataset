# latentport/latentport-4-27b-research-preview

## Resumen

`latentport-4-27b-research-preview` es un artefacto de investigacion de LatentPort, creado por Simon P. Villani, que implementa un puente (*bridge*) entre dos modelos de la familia Qwen: Qwen3.5-4B como modelo fuente y Qwen3.8-27B como modelo destino. No es un modelo de lenguaje independiente, sino un paquete de artefactos (unos 2,6 GB) que permite transferir estado recurrentivo, de atencion, de convolucion y oculto terminal desde el modelo pequeno al grande, de modo que el modelo de 27B pueda responder sin procesar el prompt original.

El problema que aborda es el coste de prefill de los modelos grandes: el modelo de 4B lee el prompt completo (incluida la pregunta) y el puente traduce su estado al modelo de 27B, que procesa cero tokens del prompt. En la evaluacion publicada, el compuesto mejoro la tasa de exito estricta en tareas frente al 4B nativo (+18,75 puntos porcentuales en la confirmacion B) y redujo el tiempo hasta el primer token hasta 2,19x en prompts de ~16K, aunque el 27B nativo siguio siendo superior en calidad global.

Su relevancia es acotada pero clara para investigacion en optimizacion de inferencia (KV-cache transfer, TTFT, estado recurrente). Se trata de una vista previa archivada: el autor recomienda usar el repositorio canonico actual `latentport/LPBridge-Qwen3.5-4b-Qwen3.8-27b` para aplicaciones nuevas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Puente híbrido compuesto sobre modelos Qwen (transferencia de estado de atención, recurrente, convolución y estado oculto terminal); no es un transformer standalone |
| Parametros totales | no disponible (bundle de ~2,6 GB; el modelo origen es Qwen3.5-4B y el destino Qwen3.8-27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4/BF16 en el runtime de investigacion; artefactos GGUF en el companion nativo |
| Idiomas soportados | en |
| Licencia | apache-2.0 (los modelos base y dependencias nativas conservan sus licencias) |
| Formato de pesos | safetensors (artefactos del puente); GGUF en el companion nativo |

## Arquitectura y entrenamiento

El artefacto no define una arquitectura de transformer propia, sino un puente entre dos checkpoints concretos: Qwen/Qwen3.5-4B y Qwen/Qwen3.8-27B. El puente captura el estado del modelo fuente tras procesar el prompt y lo traduce al espacio de estado del modelo destino. La model card indica explicitamente que transfiere estado de atencion, recurrente, de convolucion y estado oculto terminal, y que el vinculo esta atado al par exacto de checkpoints y runtime anotados en el manifest.

No se proporcionan datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF/DPO. La configuracion evaluada fue una runtime de investigacion fija NF4/BF16 sobre una RTX 5090 con los modelos y el puente residentes en memoria. Los artefactos originales se fijan mediante revisiones exactas y recibos SHA-256; el autor advierte que la vista previa se asocio originalmente a Windows x64, Python 3.11, CUDA 13.0 y NVIDIA RTX 5090, y no debe inferirse compatibilidad con checkpoints arbitrarios ni con cargadores GGUF estandar.

## Capacidades

- Transferencia de estado de atencion y estado recurrente entre Qwen3.5-4B y Qwen3.8-27B, con el modelo de 4B procesando el prompt completo y el de 27B procesando cero tokens del prompt.
- Transferencia de estado de convolucion y de estado oculto terminal (etiqueta `cross-model-transfer`).
- Reduccion del tiempo hasta el primer token (TTFT) en prompts largos mediante prefill delegado al modelo pequeno; la mejora es de 1,67x en media emparejada sobre 32 peticiones.
- Compatibilidad con el paquete Python `latentport` (pypi.org/project/latentport/) y la API estandar del repositorio canonico (`lp.load`, `port.source.capture`, `port.bridge.translate`, `port.target.session`).
- Soporte de sesiones multi-turno mediante instalacion de estado transferido en el modelo destino.
- No se documentan capacidades de generacion de codigo, matematicas, vision, audio, tool calling ni modo de razonamiento como funcionalidades propias del puente. La etiqueta de model card no especifica function calling.

## Casos de uso

- Investigacion en optimizacion de prefill: medir TTFT y calidad con un modelo pequeno realizando el prefill y un modelo grande respondiendo sin consumir el prompt, usando el protocolo de evaluacion publicado en COMPOSITE_RESULTS.json.
- Servicios de preguntas y respuestas con prompts largos (8K-16K) donde el cuello de botella es el prefill del modelo grande: el compuesto logro 1,65x en ~2K, 2,01x en ~8K y 2,19x en ~16K frente al 27B nativo.
- Evaluacion de transferencia de estado entre modelos de distinto tamano como linea de investigacion academica, comparando calidad de tareas con el modelo fuente y el modelo destino nativos.
- Prototipado de sesiones con contexto persistente donde se captura el estado del 4B y se instala en el 27B para continuar la conversacion sin reenviar el prompt inicial (ejemplo de la model card: captura de "The project codename is Juniper." y pregunta posterior).
- Benchmarking de runtimes de cuantizacion: reproducir las mediciones oficiales bajo NF4/BF16 con un entorno fijado (RTX 5090, CUDA 13.0, Python 3.11) y verificar divergencias del runtime GGUF.
- Reproducibilidad de artefactos cientificos: descargar el bundle de ~2,6 GB con la CLI de Hugging Face y ejecutar el verificador `bundle.py` para validar los recibos SHA-256 del manifest.
- Estudio de mecanismos recurrentes en modelos Qwen: el puente expone explicitamente la transferencia de estado recurrente y de convolucion, disponible para analisis interno de representaciones.

## Benchmarks y rendimiento

Resultados de tareas completadas (evaluacion compuesta publicada por el autor en la model card; tareas publicas adaptadas y propias, no puntuaciones oficiales de leaderboard):

| Tareas completadas | Native 4B | LatentPort-4+27B | Native 27B |
|---|---:|---:|---:|
| Panel A (64 tareas) | 9/64 | 26/64 | 29/64 |
| Confirmacion independiente B (64 tareas) | 11/64 | 23/64 | 29/64 |

En la confirmacion B, el compuesto mejoro la tasa de exito estricto en 18,75 puntos porcentuales frente al 4B nativo (intervalo de confianza al 95% emparejado: +0,74 a +33,92 puntos). El 27B nativo siguio siendo superior en global.

Tiempo hasta el primer token (TTFT) con configuracion RTX 5090, runtime NF4/BF16, modelos y puente residentes:

| Longitud de prompt | Mediana 27B nativo | Mediana compuesto | Speedup TTFT emparejado (IC 95%) |
|---|---:|---:|---:|
| Corto | 0,603 s | 0,513 s | 1,06x (0,87-1,29) |
| ~2K | 2,148 s | 1,295 s | 1,65x (1,61-1,69) |
| ~8K | 8,871 s | 4,459 s | 2,01x (1,96-2,05) |
| ~16K | 24,663 s | 11,087 s | 2,19x (2,15-2,23) |

En las 32 peticiones, el speedup TTFT emparejado fue 1,67x (IC 95%: 1,49-1,86). Ocho peticiones independientes por longitud y tres repeticiones de timing emparejadas por peticion; las ratios son estimaciones geometricas emparejadas, no cocientes de las medianas mostradas. El TTFT incluye prefill de la fuente, traduccion de estado, instalacion y primer token emitido; excluye carga en frio. El primer token puede ser un token de razonamiento o control, no texto util de respuesta. Las puntuaciones de calidad no se reestablecieron para el runtime GGUF. La evaluacion de prosa fue por IA con identidad oculta; diferencias de plantilla y juicios ambiguos limitan la generalizacion.

## Requisitos de hardware

- Configuracion de evaluacion oficial: NVIDIA RTX 5090, runtime NF4/BF16 de investigacion, con ambos modelos y el puente residentes en memoria. No se publica el pico de VRAM exacto; el bundle del puente ocupa ~2,6 GB adicionales sobre los pesos cuantizados de los modelos base.
- El autor indica que la vista previa GGUF original se dirigio a Windows x64, Python 3.11, CUDA 13.0 y RTX 5090.
- No se proporcionan estimaciones de VRAM para A100, H100 ni RTX 4090; no disponible.
- No cabe, en sentido estricto, en GPUs consumer distintas de la configuracion validada, porque la compatibilidad no esta garantizada fuera del par y runtime anotados en el manifest.
- Despliegue: paquete Python `latentport` (PyPI) con la API `lp.load`, mas el bundle descargable con la CLI de Hugging Face; cargadores GGUF estandar no deben asumirse compatibles.
- Latencia medida: TTFT mediano del compuesto entre 0,513 s (corto) y 11,087 s (~16K) en la configuracion RTX 5090. No se reportan cifras de throughput de decodificacion ni de velocidad de respuesta completa.
- No se documenta soporte de vLLM, TGI, Ollama ni llama.cpp para este artefacto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas (64 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LatentPort-4+27B (este preview) | Composite 4B + 27B | no disponible | 23/64 (confirmacion B), 26/64 (panel A) | apache-2.0 | Hugging Face (archivado) |
| Qwen/Qwen3.5-4B nativo | 4B | no disponible | 11/64 (confirmacion B), 9/64 (panel A) | licencia Qwen (no especificada) | Hugging Face |
| Qwen/Qwen3.8-27B nativo | 27B | no disponible | 29/64 (confirmacion B y panel A) | licencia Qwen (no especificada) | Hugging Face |
| LPBridge-Qwen3.5-4b-Qwen3.8-27b (canonico) | Composite 4B + 27B | no disponible | no disponible | apache-2.0 segun el preview | Hugging Face |

La comparativa se limita a los dos modelos base referenciados y al repositorio canonico citado por el autor; no se dispone de datos frente a otras tecnicas de aceleracion de prefill (por ejemplo, decodificacion especulativa o caching contextual) ni de cifras de los modelos base en benchmarks estandar como MMLU o HumanEval.

## Limitaciones y advertencias

- Los resultados de la vista previa solo aplican al checkpoint y a la configuracion evaluados (NF4/BF16, RTX 5090); no describen el puente canonico actual.
- Las puntuaciones de tareas NF4/BF16 no son puntuaciones de calidad GGUF; la calidad con el runtime GGUF no se ha reestablecido.
- El TTFT medido es en caliente (excluye carga en frio) y no implica respuestas completas mas rapidas ni mayor throughput de decodificacion.
- El primer token emitido puede ser un token de razonamiento o control, no texto util de respuesta.
- La evaluacion de prosa fue por IA con identidad oculta; diferencias de plantilla y juicios ambiguos limitan la generalizacion.
- No es un modelo de lenguaje independiente; depende de dos checkpoints concretos (Qwen3.5-4B y Qwen3.8-27B) y de su runtime fijado por manifest.
- No debe asumirse compatibilidad con checkpoints arbitrarios, cargadores GGUF estandar ni el paquete actual por defecto.
- Idiomas declarados: solo ingles; el comportamiento multilingue no esta documentado.
- Riesgo de alucinacion y sesgos: no documentados especificamente en la model card; hereda los de los modelos Qwen base.
- Licencia apache-2.0 para los pesos del puente; los modelos base y dependencias nativas conservan sus licencias respectivas, que condicionan el uso comercial en produccion.
- Repositorio archivado: el autor recomienda usar `latentport/LPBridge-Qwen3.5-4b-Qwen3.8-27b` para nuevas aplicaciones.
- Ejecucion en Windows x64, Python 3.11 y CUDA 13.0 como entorno validado; otras plataformas no estan probadas.

## Enlaces

- Hugging Face: https://huggingface.co/latentport/latentport-4-27b-research-preview
- Repositorio canonico actual: https://huggingface.co/latentport/LPBridge-Qwen3.5-4b-Qwen3.8-27b
- GitHub: https://github.com/LatentPort/latentport
- PyPI: https://pypi.org/project/latentport/
- Documentacion de instalacion: https://github.com/LatentPort/latentport/blob/main/docs/installation.md
- Documentacion de la API: https://github.com/LatentPort/latentport/blob/main/docs/api.md
- Perfil del autor: https://au.linkedin.com/in/simon-villani
- Contacto: simon@latentport.com
- Resultados legibles por maquina: COMPOSITE_RESULTS.json (incluido en el repositorio de Hugging Face)
- Modelo base fuente: Qwen/Qwen3.5-4B (referenciado en la model card)
- Modelo base destino: Qwen/Qwen3.8-27B (referenciado en la model card)
