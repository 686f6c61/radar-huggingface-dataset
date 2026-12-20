# EryriLabs/Glimmer-Sentry-30B

## Resumen

Glimmer-Sentry-30B es un ajuste fino por QLoRA de Muse-Glimmer-30B, desarrollado por EryriLabs, orientado a ingenieria de deteccion en ciberseguridad defensiva (blue team). El modelo escribe, explica, ajusta y traduce reglas de deteccion entre formatos: Sigma a KQL (Microsoft 365 Defender) y SPL (Splunk), ademas de YARA y Wazuh. La propuesta principal es ofrecer un copiloto local para equipos pequenos sin SOC dedicado, que no pueden enviar su logica de deteccion a servicios en la nube de terceros.

El entrenamiento se realizo sobre 12.875 ejemplos construidos a partir de repositorios publicos de reglas de deteccion. Un detalle tecnico relevante: todos los pares de traduccion del dataset se generaron con el conversor oficial `sigma-cli`, no con otro LLM, de modo que el modelo aprendio de ground truth y se evalua contra el mismo. El modelo es un fine-tune solo de texto sobre una base multimodal; la torre de vision permanece congelada.

Con licencia Apache 2.0 y un consumo de unos 22 GB en cuantizacion de 4 bits, cabe en una GPU de 24 GB (RTX 3090/4090). No obstante, el alcance del recuento de parametros en Hugging Face figura como no verificado, por lo que el tamano nominal de 30B procede del nombre del modelo y del modelo base, no de una medicion confirmada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Muse-Glimmer-30B); ajuste solo de texto con torre de vision congelada |
| Parametros totales | 30B segun nombre del modelo y modelo base (recuento de parametros en HF sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (QLoRA en entrenamiento y ~22 GB en inferencia); GGUF Q4_K_M (16,9 GB) y Q8_0 (29 GB); shards fp16 (~56 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; GGUF; carpeta `adapter/` con LoRA de 428 MB |

## Arquitectura y entrenamiento

El modelo parte de Muse-Glimmer-30B, una base multimodal de tipo transformer. El ajuste se realizo mediante QLoRA, con un adaptador LoRA de 428 MB que puede aplicarse por separado sobre el modelo base. El dataset de entrenamiento consta de 12.875 ejemplos derivados de repositorios publicos de reglas de deteccion, con aproximadamente un 10 % de la mezcla dedicada a instrucciones generales para evitar el colapso de las capacidades conversacionales tras el fine-tune. Los pares de traduccion Sigma a KQL y Sigma a SPL se generaron con el conversor oficial `sigma-cli`, lo que garantiza ground truth verificable.

El autor realizo una comprobacion de memorizacion: el modelo base habia visto SigmaHQ en GitHub durante el preentrenamiento y era capaz de reproducir al menos una regla de holdout casi literalmente, incluido el UUID real. Tras el ajuste, las 50 reglas generadas en evaluacion se compararon con las originales y ninguna resulto una copia cercana (similitud media de 0,35). El modelo requiere `transformers==5.15.0` o superior, ya que la arquitectura se registro en esa version. Al ser una base multimodal, `AutoProcessor` devuelve un processor y no un tokenizer; debe invocarse con argumentos por nombre (`processor(text=...)`), no posicionalmente.

## Capacidades

- Traduccion de reglas Sigma a KQL para Microsoft 365 Defender y a SPL para Splunk, con mapeo de campos incluido.
- Escritura de reglas Sigma a partir de una descripcion, etiquetas y logsource.
- Escritura de reglas YARA (capacidad presente pero debil, ver limitaciones).
- Explicacion de reglas de deteccion en lenguaje llano para audiencias no tecnicas ("explain this rule for my manager").
- Ajuste y tuning de reglas que generan falsos positivos, usando el campo `false-positives` de la propia regla como grounding.
- Soporte de reglas Wazuh (mencionado en las etiquetas del modelo).
- Conversacion general y generacion de codigo basica, preservadas mediante la mezcla de instrucciones generales.
- Variable `reasoning_strength` en la plantilla de chat: `high` para autoría y traduccion de reglas, `medium` para explicaciones.
- Solo texto; la entrada de imagenes no esta probada y la torre de vision permanece congelada.

## Casos de uso

- Migracion de reglas Sigma a Microsoft Sentinel: el modelo traduce reglas Sigma existentes a KQL para M365 Defender con un 80 % de coincidencia exacta contra `sigma-cli`, lo que reduce el trabajo manual de adaptacion en equipos que heredan un monton de reglas Sigma sin documentacion.
- Migracion a Splunk: traduccion Sigma a SPL con un 90 % de coincidencia exacta, util para equipos que operan Splunk y necesitan convertir detecciones comunitarias de SigmaHQ.
- Autoría de nuevas reglas Sigma: a partir de una descripcion de la amenaza, logsource y etiquetas, el modelo genera una regla que en un 76 % de los casos parsea como YAML y pasa `sigma check`, acelerando la creacion de detecciones para tecnicas MITRE concretas.
- Tuning de reglas ruidosas: ante una regla que dispara falsos positivos (por ejemplo, en trabajos de backup), el modelo propone ajustes apoyandose en el campo `false-positives` de la propia regla, un flujo habitual en equipos sin analistas dedicados.
- Explicacion de detecciones para gestion: el modelo explica una regla en lenguaje llano para justificar detecciones ante direccion o auditores, usando `reasoning_strength=medium`.
- Generacion de reglas YARA para analisis de malware: con un presupuesto de 1536 tokens o superior, el modelo escribe reglas YARA que compilan en un 57 % de los casos, util como borrador inicial en pipelines de analisis con comprobacion posterior obligatoria.
- Copiloto local en entornos air-gapped: al ejecutarse en una sola GPU de 24 GB y no enviar datos a la nube, es adecuado para equipos que no pueden compartir su logica de deteccion con servicios externos.

## Benchmarks y rendimiento

Evaluado sobre 50 reglas Sigma de holdout no vistas en entrenamiento, decodificacion greedy, comparado contra la salida de `sigma-cli`:

| Tarea | Resultado |
|---|---|
| Sigma a KQL (M365 Defender), coincidencia exacta de cadena | 80 % |
| Sigma a SPL (Splunk), coincidencia exacta de cadena | 90 % |
| Autoría Sigma: la salida parsea como YAML | 76 % |
| Autoría Sigma: pasa `sigma check` | 76 % |
| Autoría Sigma: convierte limpiamente a KQL | 76 % |
| Autoría YARA: compila (presupuesto de 512 tokens) | 43 % |
| Autoría YARA: compila (presupuesto de 1536 tokens) | 57 % |

La coincidencia exacta significa identico byte a byte a la salida del conversor oficial. La mayoria de los fallos de traduccion fueron diferencias menores (un par de parentesis extra) o reglas muy largas que excedieron el presupuesto de generacion, no errores de contenido. El script de evaluacion y las generaciones crudas estan en el repositorio.

## Requisitos de hardware

- VRAM en inferencia: aproximadamente 22 GB con cuantizacion de 4 bits; cabe en una RTX 3090 o RTX 4090 de 24 GB con poco margen.
- Shards fp16: aproximadamente 56 GB, para hardware con mas memoria.
- GGUF: Q4_K_M de 16,9 GB (cabe en una tarjeta de 24 GB) y Q8_0 de 29 GB, disponibles en EryriLabs/Glimmer-Sentry-30B-GGUF.
- Adaptador LoRA: 428 MB en la carpeta `adapter/`, aplicable sobre el modelo base.
- Opciones de despliegue: llama.cpp/Ollama con los GGUF; `transformers` 5.15.0 o superior para safetensors; Unsloth (con aviso de conflicto de dependencias por su pin `transformers<=5.5.0`, seguro de ignorar segun el autor).
- Latencia y throughput: no disponibles.
- Muestreo recomendado: temperatura 1.0, top_p 0.95, top_k 64 (valores por defecto del modelo base).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada; la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Glimmer-Sentry-30B | 30B (sin verificar) | no disponible | Traduccion y autoría de reglas de deteccion (Sigma, KQL, SPL, YARA) | Apache 2.0 |
| Muse-Glimmer-30B (base) | 30B | no disponible | Modelo multimodal general | no disponible |
| Copilotos comerciales de deteccion en la nube | no disponible | no disponible | Traduccion de reglas, pero con datos fuera del entorno local | propietaria |

## Limitaciones y advertencias

- YARA es el punto debil: solo un 10 % de la mezcla de entrenamiento era YARA, con un 43 % de compilacion a 512 tokens y un 57 % a 1536. Un tercio de los fallos aparentes a 512 tokens eran reglas cortadas a mitad de generacion. Usar 1536 tokens o mas y compilar siempre la salida.
- Riesgo de memorizacion del modelo base: Muse-Glimmer-30B habia visto SigmaHQ en preentrenamiento y reproducia reglas de holdout casi literalmente antes del ajuste. El autor verifico que tras el fine-tune no hay copias cercanas (similitud media 0,35), pero conviene auditar salidas en produccion.
- Solo ingles: el modelo no esta entrenado ni evaluado en castellano.
- Solo texto: la torre de vision esta congelada y la entrada de imagenes no se ha probado.
- Dependencia de version: requiere `transformers==5.15.0` o superior; versiones anteriores rechazan cargar la arquitectura.
- Trampa de API: `AutoProcessor` devuelve un processor, no un tokenizer; pasar texto posicionalmente provoca un error en la decodificacion base64.
- Riesgo de alucinacion en reglas de deteccion: las salidas deben validarse siempre (parseo YAML, `sigma check`, compilacion YARA) antes de desplegar en produccion.
- Licencia Apache 2.0: permite uso comercial, pero el modelo hereda los sesgos y limitaciones de su base, cuyo detalle no esta documentado en la informacion disponible.
- Recuento de parametros sin verificar en Hugging Face: no inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EryriLabs/Glimmer-Sentry-30B
- GGUF: https://huggingface.co/EryriLabs/Glimmer-Sentry-30B-GGUF
- Modelo base: meta-models/Muse-Glimmer-30B (referenciado en la model card)
