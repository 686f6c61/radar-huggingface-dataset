# 8bury/mend-v1-base

## Resumen

Mend v1 Base es un modelo de corrección gramatical (GEC, *grammar error correction*) en inglés, desarrollado por el usuario 8bury como componente central de su herramienta de escritorio Mend. Se trata de un ajuste fino del modelo T5 `jbochi/coedit-base` (unos 250 millones de parámetros), exportado a ONNX con cuantización dinámica INT8 para ejecutarse íntegramente en CPU sin llamadas a la nube.

El modelo resuelve un problema concreto: detectar y corregir errores gramaticales, tipográficos y de homófonos en textos informales, de hablantes no nativos (ESL) y de escritura casual, minimizando los falsos positivos sobre frases que ya son correctas. Para ello incorpora una compuerta de salida temprana en el codificador (`needs_edit_logit`) que decide si una frase necesita edición antes de arrancar la decodificación, lo que reduce la latencia en frases limpias.

Su relevancia actual radica en el despliegue local y ligero: 409 MB de descarga, decodificación con caché KV y latencias de 155-245 ms en una CPU de portátil antigua (ThinkPad T480), con unos 60-100 ms en Apple Silicon. Es un modelo pequeño, especializado y de licencia Apache-2.0, pensado para integrarse en aplicaciones de escritorio más que para uso como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5), exportado a ONNX |
| Parametros totales | ~250M (heredados de `jbochi/coedit-base`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 dinámica (ONNX) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder_model.onnx`, `decoder_model.onnx`, `decoder_with_past_model.onnx`) + `tokenizer.json` + `mend_config.json` |

## Arquitectura y entrenamiento

El modelo parte de `jbochi/coedit-base`, un T5 de tipo base (unos 250M de parámetros) orientado a edición de texto. Sobre esa base se aplicó un ajuste fino supervisado (SFT) con aproximadamente 110.000 pares curados de ejemplos casuales, de hablantes ESL, de homófonos, de erratas y de frases limpias; el 46,2 % de los pares son identidades (frases limpias que no deben modificarse), incluyendo *hard negatives* para enseñar al modelo a no corregir de más. Posteriormente se realizó minería de *hard negatives* y un entrenamiento con DPO para reducir las falsas alarmas en escritura informal.

La innovación técnica principal es la compuerta de salida temprana del codificador: además de `last_hidden_state`, el encoder emite `needs_edit_logit`, y si `sigmoid(logit)` queda por debajo de `gate_threshold` (0,55 por defecto en `mend_config.json`) se omite directamente la decodificación. La decodificación usa caché KV (`decoder_with_past_model.onnx` reutiliza `past_key_values.*`), y el prefijo de tarea configurado es `Fix grammatical errors in this sentence: `. El modelo admite tres modos de sensibilidad: Relaxed, Balanced y Careful.

## Capacidades

- Corrección gramatical en inglés sobre texto informal, casual y de hablantes no nativos (ESL).
- Corrección de erratas y de homófonos (errores del tipo *their/there*).
- Detección de si una frase requiere edición mediante la compuerta `needs_edit_logit`, con umbral configurable.
- Decodificación con caché KV para generación rápida token a token.
- Tres modos de sensibilidad (Relaxed, Balanced, Careful) que ajustan el equilibrio entre cobertura y falsos positivos.
- Ejecución local en CPU mediante ONNX Runtime, sin dependencia de servicios en la nube.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Corrección en tiempo real dentro de un editor de escritorio: Mend ejecuta el modelo localmente vía ONNX Runtime y devuelve sugerencias en 60-100 ms en Apple Silicon, lo que permite subrayar errores mientras el usuario escribe sin bloquear la interfaz.
- Revisión de correos y mensajes informales: el ajuste con DPO sobre escritura casual reduce las falsas alarmas, de modo que el modelo no "corrige" expresiones coloquiales legítimas y solo señala errores reales.
- Asistencia a hablantes no nativos de inglés: al haberse entrenado con pares ESL, detecta construcciones gramaticales típicas de aprendices y propone la forma estándar.
- Preprocesado de textos antes de indexación o análisis: un pipeline puede pasar documentos por el modelo para normalizar erratas y homófonos antes de alimentar un buscador o un sistema de NLP.
- Filtrado por lotes de textos limpios: la compuerta de salida temprana descarta frases correctas en unos 40 ms, lo que abarata el procesado de grandes volúmenes donde la mayoría de frases no necesitan cambios.
- Integración como etapa de un pipeline mayor: la model card documenta su combinación con Harper, reglas brasileñas y un detector de homófonos DistilBERT, alcanzando 95,6 % de errores detectados en el benchmark de 165 casos.
- Aplicaciones de escritorio sin conectividad: al ser un paquete ONNX de 409 MB con licencia Apache-2.0, puede empaquetarse en herramientas offline que no pueden enviar texto del usuario a servidores externos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de prueba propio de Mend (165 casos):

| Metrica | Modelo standalone | Pipeline completo de Mend |
|---|---|---|
| Errores detectados | 80,2 % | 95,6 % |
| Correccion exacta | 64,8 % | 85,7 % |
| Falsas alarmas en texto limpio | 9,5 % (4,1 % en modo Relaxed) | 4,1 % |

Latencia en CPU: aproximadamente 155-245 ms de media en un ThinkPad T480, unos 40 ms en frases limpias omitidas por la compuerta y 60-100 ms en Apple Silicon. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para inferencia en CPU. El paquete completo ocupa 409 MB en disco.
- GPU: no se requieren ni se documentan; el formato ONNX INT8 está pensado para CPU.
- Cabe en cualquier equipo de consumo: se han medido latencias en un ThinkPad T480 y en Apple Silicon.
- Despliegue: ONNX Runtime (`ort`), tal como lo usa la herramienta Mend. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~155-245 ms por frase en CPU de portátil antiguo, ~40 ms en frases limpias omitidas, ~60-100 ms en Apple Silicon. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mend v1 Base | ~250M | No disponible | GEC inglés, ONNX INT8, CPU | Apache-2.0 | Hugging Face |
| `jbochi/coedit-base` (modelo base) | ~250M | No disponible | Edición de texto general | Apache-2.0 | Hugging Face |
| Detección de homófonos DistilBERT (componente del pipeline Mend) | No disponible | No disponible | Homófonos | No disponible | Integrado en Mend |

No se dispone de datos de benchmarks comparativos con otros modelos GEC en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta cobertura multilingüe.
- La longitud de contexto no está especificada en la model card.
- El modelo standalone deja sin detectar un 19,8 % de los errores del benchmark propio y solo acierta la corrección exacta en el 64,8 % de los casos; el pipeline completo mejora estos números pero depende de componentes adicionales.
- Tasa de falsas alarmas del 9,5 % en texto limpio en modo por defecto (4,1 % en modo Relaxed), lo que puede resultar molesto en escritura muy informal.
- Riesgo de alucinación: como modelo generativo de secuencia a secuencia, puede reescribir frases correctas de forma no deseada si la compuerta no las descarta.
- Los benchmarks proceden de un conjunto de prueba propio de 165 casos, no de un benchmark GEC estándar, por lo que la comparabilidad con otros modelos es limitada.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `jbochi/coedit-base`.
- El modelo está empaquetado específicamente para la herramienta Mend; su uso fuera de ese runtime requiere adaptar la integración de la compuerta y del prefijo de tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/8bury/mend-v1-base
- Repositorio de la herramienta Mend: https://github.com/8bury/mend
- Modelo base: https://huggingface.co/jbochi/coedit-base
