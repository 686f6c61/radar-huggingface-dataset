# 8bury/mend-v1-small-onnx-int8

## Resumen

Mend v1 Small (ONNX INT8) es una version cuantizada y empaquetada para inferencia local del modelo de correccion gramatical `Unbabel/gec-t5_small`, un T5 de aproximadamente 60 millones de parametros. Lo publica el desarrollador 8bury como componente del motor de correccion Mend, una herramienta que ejecuta la correccion gramatical en el dispositivo del usuario sin llamadas a la nube. El modelo resuelve el problema de la correccion gramatical automatica (GEC, grammatical error correction) sobre texto en ingles, con especial atencion al texto informal, de hablantes no nativos, homofonos y erratas tipicas.

La relevancia de esta version no esta en el modelo base, que es pequeno y conocido, sino en el empaquetado: pesos ONNX en INT8 dinamico con decodificacion con cache KV y una compuerta de salida temprana en el encoder (`needs_edit_logit`) que permite descartar frases ya correctas sin ejecutar el decodificador. El resultado es un artefacto de 145 MB que se ejecuta en CPU con una latencia media de unos 112 ms (63 ms en frases limpias omitidas), lo que lo hace apto para integrarse en editores de texto, correctores de escritorio o extensiones de navegador.

El modelo trabaja exclusivamente en ingles, se distribuye bajo licencia Apache-2.0 y esta pensado para consumo desde la aplicacion Mend mediante ONNX Runtime. No es un modelo generativo de proposito general, sino un corrector especializado con un formato de entrada concreto (prefijo `gec: `) y una logica de sensibilidad configurable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder T5 (base: `Unbabel/gec-t5_small`) |
| Parametros totales | ~60 M (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 dinamico (ONNX) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder_model.onnx`, `decoder_model.onnx`, `decoder_with_past_model.onnx`) + `tokenizer.json` + `mend_config.json` |
| Tamano de descarga | 145 MB (repo de 0.1 GB) |
| Prefijo de tarea | `gec: ` |
| Umbral de compuerta | `gate_threshold`: 0.46 |
| Cache KV | Si (`use_kv_cache`: true) |

## Arquitectura y entrenamiento

El modelo base es un T5 pequeno (encoder-decoder) especializado en correccion gramatical. Sobre el se aplico un proceso de ajuste en dos fases descrito por el autor: primero un SFT sobre aproximadamente 110 000 pares curados de texto informal, ingles como segunda lengua (ESL), homofonos, erratas y ejemplos limpios, con un 46,2 % de ejemplos de identidad (texto que no debe modificarse) incluyendo negativos dificiles; despues, mineria de negativos dificiles y DPO para reducir falsas alarmas sobre escritura informal.

La innovacion tecnica del empaquetado es doble. Por un lado, la decodificacion usa cache KV dividida en tres grafos ONNX: el encoder emite `last_hidden_state` y el logit de la compuerta; el decodificador de primer paso emite `logits` y la cache inicial `present.*`; y el decodificador con pasado reutiliza `past_key_values.*` para generar tokens de forma incremental. Por otro lado, el encoder incorpora una compuerta de salida temprana (`needs_edit_logit`): si la sigmoide de ese logit queda por debajo de `gate_threshold` (0.46), la frase se considera limpia y se omite por completo la decodificacion. El autor menciona tres modos de sensibilidad (Relaxed, Balanced y Careful) que ajustan el comportamiento de esa compuerta.

## Capacidades

- Correccion gramatical en ingles sobre texto informal, de hablantes no nativos, homofonos y erratas.
- Deteccion de frases que no requieren edicion mediante la compuerta `needs_edit_logit`, evitando generar salidas innecesarias.
- Decodificacion con cache KV para generacion incremental de tokens.
- Tres modos de sensibilidad configurables (Relaxed, Balanced, Careful) que equilibran cobertura de errores y falsas alarmas.
- Inferencia local en CPU sin llamadas a la nube, mediante ONNX Runtime.
- No soporta tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso; es un corrector especializado, no un modelo de proposito general.
- Capacidad multilingue: no disponible; solo ingles.

## Casos de uso

- Correccion en editores de texto y procesadores de documentos: el modelo puede aplicarse sobre cada frase o parrafo al vuelo, y la compuerta de salida temprana evita coste en las frases ya correctas, lo que encaja con la latencia de 63 ms en texto limpio.
- Extensiones de navegador para escribir en ingles: al ejecutarse en local con ONNX Runtime, permite revisar correos, formularios y publicaciones sin enviar el texto a un servidor, lo que reduce riesgos de privacidad.
- Herramientas de apoyo a hablantes no nativos (ESL): el entrenamiento incluye pares de ingles como segunda lengua, por lo que es adecuado para sugerir correcciones en redacciones y mensajes de estudiantes.
- Correccion de textos informales en chats y redes sociales: el ajuste con DPO y negativos dificiles busca reducir falsas alarmas sobre escritura casual, lo que lo hace util para no marcar como error un registro coloquial legitimo.
- Preprocesado en pipelines de NLP: puede normalizar texto antes de tareas posteriores (clasificacion, busqueda, resumen) corrigiendo erratas y homofonos que degradarian esas etapas.
- Aplicaciones de escritorio y moviles con recursos limitados: con 145 MB y ejecucion en CPU, cabe en entornos donde no hay GPU ni conexion permanente, como correctores integrados en suites ofimaticas o herramientas de toma de notas.
- Moderacion y limpieza de datos: puede usarse para detectar y corregir errores en corpus de texto recogidos de fuentes informales antes de reutilizarlos en otros sistemas.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (conjunto de prueba propio de 165 casos de Mend):

| Metrica | Resultado |
|---|---|
| Errores detectados (caught) | 71,4 % |
| Correccion exacta (exact fix) | 58,2 % |
| Falsas alarmas en texto limpio | 5,4 % |
| Latencia media en CPU (ThinkPad T480) | ~112 ms |
| Latencia en frases limpias omitidas | ~63 ms |

No se han publicado resultados en benchmarks estandar de GEC (BEA-2019, CoNLL-2014, JFLEG) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo previsto; el modelo esta disenado para CPU. En GPU, el peso INT8 de ~60 M de parametros ocupa del orden de decenas de MB, pero no se han publicado mediciones.
- GPU recomendadas: no disponible; el autor no documenta despliegue en GPU.
- Cabe en GPU de consumo: si, por tamano, aunque el caso de uso documentado es CPU.
- CPU: probado en un ThinkPad T480 con ~112 ms de latencia media por frase.
- Opciones de despliegue: ONNX Runtime (`ort`), que es el runtime usado por la aplicacion Mend. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~112 ms por frase en CPU y ~63 ms en frases limpias omitidas por la compuerta; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Mend v1 Small (ONNX INT8) | ~60 M | No disponible | ONNX INT8 | Apache-2.0 | Compuerta de salida temprana y cache KV; solo ingles |
| Unbabel/gec-t5_small | ~60 M | No disponible | Safetensors/PyTorch | Apache-2.0 | Modelo base sin cuantizar ni compuerta |
| Modelos GEC basados en T5-base | ~220 M | No disponible | Safetensors/PyTorch | Variable | Mayor coste de inferencia; no disponible en esta busqueda |

No se dispone de datos de rendimiento comparables entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo corrige ingles; no hay soporte multilingue documentado.
- Es un corrector especializado: no debe usarse como modelo generativo general, para codigo, matematicas ni razonamiento.
- Riesgo de falsas alarmas: el autor reporta un 5,4 % de falsas alarmas en texto limpio, lo que puede resultar molesto en escritura informal si se usa el modo mas agresivo.
- Cobertura limitada: detecta el 71,4 % de los errores en el conjunto de prueba del autor y corrige exactamente el 58,2 %; no es un corrector exhaustivo.
- El conjunto de evaluacion es propio (165 casos) y no equivale a benchmarks estandar de GEC; los resultados no son directamente comparables con la literatura.
- La longitud de contexto no esta documentada; conviene procesar por frases o parrafos cortos.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en dominios distintos del entrenamiento.
- Depende de un formato de entrada concreto (prefijo `gec: `) y de la configuracion de `mend_config.json`; un uso fuera de Mend requiere replicar esa logica.
- El modelo base es de 2021 aproximadamente y puede quedar desactualizado frente a correctores mas recientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/8bury/mend-v1-small-onnx-int8
- Modelo base: https://huggingface.co/Unbabel/gec-t5_small
- Repositorio de Mend: https://github.com/8bury/mend
