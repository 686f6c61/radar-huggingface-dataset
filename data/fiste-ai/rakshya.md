# fiste-ai/rakshya

## Resumen

Rakshya 1.1 es un modelo de clasificación de tokens especializado en detección y redacción de datos personales (PII) en nepalí, nepalí romanizado, hindi e inglés. Lo desarrolla fiste-ai y combina un pequeño modelo de clasificación de tokens con reglas de forma fija para identificadores estructurados (teléfonos, números de identidad, tarjetas, etc.). Su propósito es localizar información personal en texto y permitir su anonimización antes de almacenarla, enviarla a terceros o procesarla con otros sistemas.

El modelo parte de `nreimers/mMiniLMv2-L12-H384-distilled-from-XLMR-Large` y cuenta con 39.943.731 parámetros. Se distribuye en formato ONNX de 8 bits (40,8 MB) y pesos de 32 bits en safetensors (160 MB), con un tokenizador de 48.000 piezas. Una de sus características diferenciales es que no requiere PyTorch en tiempo de inferencia: el mismo modelo funciona en Python y en navegador mediante un módulo WASM y transformers.js.

La versión 1.1 es la primera cuyos pesos llevan licencia permisiva (Apache-2.0), tras eliminar de todas las fases del entrenamiento los conjuntos EverestNER, DanfeNER y CoNLL-2003, que hacían la versión 1.0 no comercial. Según el autor, el rendimiento se mantiene igual o ligeramente superior al de 1.0, con un F1 de caracteres de 0,9824 y un F1 exacto de 0,9555 sobre el benchmark NepPIIBench.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa mini, destilado de mMiniLMv2-L12-H384) para token classification |
| Parámetros totales | 39.943.731 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | ONNX int8 (8 bits); pesos de 32 bits en safetensors |
| Idiomas soportados | Nepalí (devanagari), nepalí romanizado, hindi, inglés |
| Licencia | Apache-2.0 (pesos); código bajo MIT |
| Formato de pesos | safetensors, ONNX (model_quantized.onnx), tokenizer.json |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo XLM-RoBERTa en su variante mini destilada (`mMiniLMv2-L12-H384-distilled-from-XLMR-Large`), adaptado a clasificación de tokens con 25 etiquetas. La inferencia combina la salida del modelo con un sistema de reglas de forma fija para identificadores estructurados, lo que permite detectar números de teléfono, documentos de identidad, tarjetas y similares con patrones deterministas además de con el clasificador neuronal. El tokenizador tiene 48.000 piezas y cubre escritura devanagari y latina.

La versión 1.1 se entrenó excluyendo explícitamente los conjuntos EverestNER, DanfeNER y CoNLL-2003, que estaban presentes en la versión 1.0 y limitaban su licencia a CC BY-NC 4.0. El autor indica que el nuevo entrenamiento mantiene o mejora ligeramente las métricas de 1.0 en cada test, sin diferencias superiores a la variabilidad esperada entre muestras de evaluación. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en token classification).

## Capacidades

- Detección de entidades nombradas y datos personales en cuatro variantes lingüísticas: nepalí en devanagari, nepalí romanizado, hindi e inglés.
- Clasificación en 25 etiquetas que cubren personas, ubicaciones, organizaciones, fechas, direcciones, fecha de nacimiento, teléfonos, correos, URL, secretos digitales, identificadores nacionales, fiscales, pasaporte, permiso de conducir, identidad electoral, identidad médica, identificadores de empleado o estudiante, identificadores de propiedad o suministros, cuentas bancarias, tarjetas, identificadores de pago, matrículas de vehículos y teléfonos o correos de oficina.
- Dos perfiles de salida: `labels="all"` devuelve todas las etiquetas y `labels="personal"` devuelve solo datos personales, dejando intactos ubicación, organización, fecha, URL, teléfono de oficina y correo institucional, además de los números ya enmascarados.
- Redacción con sustitución por marcadores del tipo `[PERSON_1]`, `[PHONE_1]`, manteniendo la estructura del texto.
- Ejecución sin PyTorch: runtime Python propio y módulo de navegador con WASM y transformers.js.
- No dispone de tool calling, function calling, razonamiento multi-paso ni modo thinking; es un modelo discriminativo de etiquetado, no generativo.
- No soporta visión ni audio.

## Casos de uso

- Anonimización de registros sanitarios: el modelo detecta nombres de pacientes, fechas de nacimiento, identificadores médicos y teléfonos en notas clínicas en nepalí o hindi antes de que se almacenen o se compartan con investigadores, usando el perfil `personal` para no enmascarar el nombre del hospital ni la fecha de la consulta.
- Cumplimiento de protección de datos en formularios y bases de datos: procesamiento por lotes de textos libres recogidos en encuestas o registros públicos para sustituir números de identidad, PAN, pasaporte y cuentas bancarias por marcadores antes de exportar los datos.
- Redacción de documentos legales y expedientes: eliminación de direcciones, teléfonos personales y correos de las partes en contratos o denuncias, conservando organizaciones y fechas relevantes para el análisis jurídico.
- Moderación y publicación de contenido generado por usuarios: filtrado en tiempo real de comentarios o mensajes que contengan datos personales de terceros, aprovechando la latencia de unos 5 ms por frase en CPU de portátil con cuatro hilos.
- Procesamiento en el navegador sin enviar datos al servidor: uso del módulo WASM y transformers.js para redactar PII en el propio cliente antes de enviar un formulario o un chat a un backend, lo que reduce la exposición de datos sensibles en tránsito.
- Preprocesado para pipelines de LLM: limpieza de prompts y contextos recuperados (RAG) antes de enviarlos a un modelo generativo, evitando que datos personales de usuarios acaben en registros de terceros.
- Enmascarado en sistemas de atención al cliente: detección de teléfonos, correos y números de cuenta en conversaciones multi-turno para almacenar transcripciones sin datos identificativos.
- Investigación lingüística en nepalí romanizado: etiquetado de corpus con mezcla de devanagari y transliteración latina, un escenario poco cubierto por modelos NER convencionales.

## Benchmarks y rendimiento

Evaluación con `labels="personal"` sobre las 380 filas de NepPIIBench, con el scorer oficial del benchmark. Esas filas no forman parte de entrenamiento ni de desarrollo.

| Idioma | Filas | Precisión (car.) | Recall (car.) | F1 (car.) | Precisión exacta | Recall exacto | F1 exacto |
|---|---:|---:|---:|---:|---:|---:|---:|
| Nepalí | 130 | 0,9884 | 0,9894 | 0,9889 | 0,9621 | 0,9707 | 0,9664 |
| Hindi | 127 | 0,9759 | 0,9929 | 0,9843 | 0,9492 | 0,9663 | 0,9577 |
| Inglés | 123 | 0,9764 | 0,9721 | 0,9743 | 0,9386 | 0,9460 | 0,9423 |
| **Total** | **380** | **0,9801** | **0,9847** | **0,9824** | **0,9500** | **0,9610** | **0,9555** |

Comparación con Rakshya 1.1 Lite según el autor: en siete conjuntos de texto real, Lite obtiene 0,903 frente a 0,913 de este modelo; en la prueba práctica, 0,948 frente a 0,956; y en 180 casos adicionales, 0,919 frente a 0,960. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB con el modelo ONNX int8 de 40,8 MB; alrededor de 200-400 MB con los pesos de 32 bits de 160 MB más overhead del runtime.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (GTX 1650, RTX 3050, RTX 4090) puede ejecutarlo con holgura si se desea acelerar el procesamiento por lotes.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU; también en navegador mediante WASM.
- Opciones de despliegue: runtime Python propio del paquete `rakshya`, ONNX Runtime, transformers.js en navegador, y cualquier stack compatible con ONNX (por ejemplo, integración en servicios Python con onnxruntime).
- Latencia: aproximadamente 5 ms por frase en CPU de portátil con cuatro hilos según el autor. El throughput no se detalla en la información disponible, pero al ser un modelo de 40 M de parámetros es adecuado para procesamiento por lotes de miles de textos por minuto en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Rakshya 1.1 | 39,9 M | No disponible | Nepalí, nepalí romanizado, hindi, inglés | Apache-2.0 | PII y NER con reglas, ONNX y navegador |
| Rakshya 1.1 Lite | No disponible (30 MB ONNX) | No disponible | Nepalí, hindi, inglés | No disponible en la información | Versión reducida, 46 % del tiempo por texto en navegador |
| Rakshya 1.0 | 39,9 M | No disponible | Nepalí, hindi, inglés | CC BY-NC 4.0 | Misma arquitectura, entrenado con EverestNER, DanfeNER y CoNLL-2003 |
| Modelos NER multilingües genéricos (p. ej. XLM-R base) | 278 M | 512 | Multilingüe | MIT o similar según variante | NER general, sin etiquetas específicas de PII ni reglas |

No se dispone de datos de benchmarks comparativos con modelos externos de detección de PII en nepalí en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse con datos de Nepal, India y corpus en inglés, puede tener un rendimiento desigual en variedades dialectales o en nepalí romanizado no estándar.
- Riesgo de alucinación: bajo en el sentido generativo, pero puede producir falsos positivos al etiquetar números o nombres que no son PII, y falsos negativos en formatos de identificadores poco frecuentes.
- Limitaciones de contexto: la longitud máxima de contexto no está especificada; al ser un encoder tipo XLM-R, es probable que esté limitada a 512 tokens, aunque no se confirma en la información disponible.
- Cobertura de idiomas limitada a nepalí, hindi e inglés; no cubre otras lenguas del sur de Asia.
- Restricciones de licencia: los pesos de la versión 1.1 son Apache-2.0 y el código MIT, pero las versiones anteriores (v1.0, v0.2, v0.1) siguen bajo CC BY-NC 4.0 y no deben usarse comercialmente.
- En producción, la salida del modelo debe revisarse o complementarse con validaciones adicionales: las reglas de forma fija pueden no cubrir nuevos formatos de identificadores, y el perfil `personal` deja pasar deliberadamente ubicaciones, organizaciones y fechas que en algunos contextos también pueden ser datos personales.
- El modelo no genera texto ni razona; no debe emplearse para tareas generativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fiste-ai/rakshya
- Modelo Lite: https://huggingface.co/fiste-ai/rakshya-lite
- Dataset NepPIIBench: https://huggingface.co/datasets/fiste-ai/nepiibench
- Repositorio y paquete Python: https://github.com/fiste-ai/rakshya
- Demostración en navegador: https://fiste-ai.github.io/rakshya/
- Modelo base: https://huggingface.co/nreimers/mMiniLMv2-L12-H384-distilled-from-XLMR-Large
