# 8bury/mend-v1-base-onnx-int8

## Resumen

Mend v1 Base (ONNX INT8) es una version cuantizada y optimizada para inferencia local del modelo de correccion gramatical `jbochi/coedit-base`, un T5 de aproximadamente 250 millones de parametros. Lo publica el desarrollador 8bury como componente central de Mend, una herramienta de correccion gramatical que funciona integramente en local, sin llamadas a la nube. El modelo resuelve el problema de la correccion de errores gramaticales (GEC) en texto en ingles, con especial atencion a escritura informal, errores de hablantes no nativos (ESL), homofonos y erratas tipograficas.

La relevancia de esta version concreta esta en su empaquetado: pesos en formato ONNX con cuantizacion dinamica INT8, decodificacion con cache KV y una compuerta de salida temprana en el encoder (`needs_edit_logit`) que permite descartar frases ya correctas sin ejecutar el decodificador. El resultado es una latencia de decenas a pocos cientos de milisegundos en CPU, lo que lo hace viable en portatiles sin GPU.

El modelo se entreno con SFT sobre unas 110.000 parejas curadas y un posterior paso de DPO orientado a reducir falsos positivos en escritura casual. La licencia es Apache-2.0 y el idioma soportado es unicamente el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder T5 (base) |
| Parametros totales | ~250 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinamica (ONNX) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder_model.onnx`, `decoder_model.onnx`, `decoder_with_past_model.onnx`), tokenizer.json, mend_config.json |
| Tamano del repositorio | 0,4 GB (409 MB de descarga) |
| Modelo base | jbochi/coedit-base |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un T5 encoder-decoder de tamano base (~250 M de parametros) heredado de `jbochi/coedit-base`. Sobre esa base se aplico un ajuste fino supervisado (SFT) con aproximadamente 110.000 parejas curadas que combinan texto casual, errores de ESL, homofonos, erratas y ejemplos limpios. Cabe destacar que el 46,2 % de las parejas son identidades (texto de entrada igual a la salida), incluyendo negativos dificiles, un diseno orientado a que el modelo aprenda cuando no debe corregir nada. Tras el SFT se realizo mineria de negativos dificiles y un paso de DPO para minimizar falsos positivos en escritura informal.

La innovacion tecnica principal es la compuerta de salida temprana del encoder: ademas de `last_hidden_state`, el encoder emite un logit `needs_edit_logit`; si `sigmoid(logit)` queda por debajo de un umbral (`gate_threshold` = 0,55 en la configuracion por defecto), la decodificacion se omite por completo. Esto permite tres modos de sensibilidad (Relaxed, Balanced y Careful). La decodificacion usa cache KV mediante los grafos `decoder_model.onnx` (primer paso) y `decoder_with_past_model.onnx` (pasos posteriores), y el prefijo de tarea es `Fix grammatical errors in this sentence: `.

## Capacidades

- Correccion gramatical en ingles: deteccion y reparacion de errores de gramatica, ortografia, puntuacion y concordancia.
- Normalizacion de escritura informal y de hablantes no nativos (ESL), incluidos homofonos y erratas tipograficas.
- Deteccion de frases limpias mediante la compuerta `needs_edit_logit`, con modos de sensibilidad configurables (Relaxed, Balanced, Careful).
- Generacion de texto condicionada por prefijo (formato seq2seq T5), con decodificacion incremental mediante cache KV.
- Inferencia local sin conexion: se ejecuta con ONNX Runtime (`ort`), sin llamadas a servicios externos.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Correccion en editores de texto y procesadores de texto: integracion como corrector ortografico y gramatical en tiempo real, aprovechando la compuerta de salida temprana para responder en ~40 ms cuando la frase ya es correcta.
- Extensiones de navegador y clientes de correo: revision de mensajes antes del envio con latencia de decenas a cientos de milisegundos en CPU, sin enviar el texto a terceros.
- Herramientas de escritura para hablantes no nativos: normalizacion de textos ESL y de escritura casual, donde el modelo se entreno especificamente para no marcar como error usos informales legitimos.
- Preprocesado en pipelines de datos: limpieza de corpus de texto en ingles antes de alimentar otros modelos o sistemas de busqueda, ejecutandose por lotes en CPU.
- Aplicaciones de escritorio y moviles con privacidad estricta: al funcionar con ONNX Runtime en local, el texto nunca abandona el dispositivo, lo que encaja en entornos con requisitos de confidencialidad.
- Sistemas de gestion de contenidos y foros: correccion automatica de publicaciones y comentarios con un modo Relaxed para evitar falsos positivos en lenguaje coloquial.
- Componente de una pipeline GEC mas amplia: combinado con reglas deterministas (Harper, reglas brasileiras) y un detector de homofonos basado en DistilBERT, como describe el autor en la pipeline completa de Mend.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto de 165 casos de prueba de Mend:

| Metrica | Modelo aislado | Pipeline completa de Mend |
|---|---|---|
| Errores detectados | 80,2 % | 95,6 % |
| Correccion exacta | 64,8 % | 85,7 % |
| Falsos positivos en texto limpio | 9,5 % (4,1 % en modo Relaxed) | 4,1 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta disenado para inferencia en CPU con ONNX Runtime y no requiere GPU.
- GPU recomendadas: no aplica para el caso de uso previsto; al ser ONNX INT8 podria ejecutarse en GPU con los execution providers correspondientes de ONNX Runtime, pero no se documentan requisitos.
- Cabe en cualquier equipo consumer: el autor reporta latencias de ~155 a 245 ms de media en la CPU de un ThinkPad T480 y de ~60 a 100 ms en Apple Silicon.
- Frases ya correctas: ~40 ms de media gracias a la compuerta de salida temprana.
- Opciones de despliegue: ONNX Runtime (`ort`) con los tres grafos incluidos; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Mend v1 Base (ONNX INT8) | ~250 M | no disponible | ONNX INT8 | Apache-2.0 | GEC en local con compuerta de salida temprana |
| jbochi/coedit-base | ~250 M | no disponible | safetensors (presumible) | Apache-2.0 | Modelo base de edicion de texto del que deriva |
| Modelos GEC tipo T5-base genericos | ~220-250 M | no disponible | variable | variable | Correccion gramatical sin optimizacion para CPU ni compuerta de salida |

La comparativa con alternativas concretas de la misma categoria no esta disponible en la informacion proporcionada; los datos de la fila de coedit-base y de los T5 genericos son orientativos y no incluyen metricas comparables.

## Limitaciones y advertencias

- Solo soporta ingles; no debe usarse para corregir texto en castellano ni en otros idiomas.
- Riesgo de falsos positivos: el 9,5 % en el modelo aislado (4,1 % en modo Relaxed) implica que puede modificar frases correctas, especialmente en registros informales.
- Riesgo de alucinacion: al ser un modelo generativo seq2seq, puede introducir cambios no solicitados o reescrituras que alteren el significado original.
- La compuerta de salida temprana depende de un umbral fijo (0,55 por defecto); ajustarlo a la baja aumenta la sensibilidad pero tambien los falsos positivos.
- La longitud maxima de contexto no esta documentada, lo que limita la planificacion para entradas largas.
- Los benchmarks publicados se basan en un conjunto propio de 165 casos, no en un benchmark estandar independiente; deben interpretarse con cautela.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda conservar el aviso de licencia y verificar las condiciones del modelo base.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/8bury/mend-v1-base-onnx-int8
- Repositorio de Mend: https://github.com/8bury/mend
- Modelo base: https://huggingface.co/jbochi/coedit-base
