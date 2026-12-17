# 8bury/mend-v1-small-onnx-int8

## Resumen

Mend v1 Small es una version cuantizada a INT8 en formato ONNX del modelo `Unbabel/gec-t5_small`, un T5 de 60 millones de parametros especializado en correccion gramatical (GEC, grammar error correction) en ingles. Lo publica el usuario 8bury como componente local del proyecto Mend, una herramienta de correccion de texto que funciona enteramente en el dispositivo mediante ONNX Runtime, sin llamadas a la nube.

El modelo resuelve un problema concreto: detectar y corregir errores gramaticales, tipograficos y de homofonos en texto informal o escrito por hablantes no nativos, evitando al mismo tiempo falsos positivos sobre frases ya correctas. Para ello incorpora dos optimizaciones de inferencia: decodificacion con cache KV y una compuerta de salida temprana en el encoder (`needs_edit_logit`) que permite saltar la decodificacion cuando la frase no necesita edicion.

Su relevancia practica radica en el despliegue: con 145 MB de descarga total y una latencia media de unos 112 ms en CPU (63 ms cuando se omite la decodificacion), es viable ejecutarlo en portatiles sin GPU como parte de un corrector en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (encoder-decoder transformer) |
| Parametros totales | 60M (modelo base `Unbabel/gec-t5_small`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 dinamico (ONNX) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder_model.onnx`, `decoder_model.onnx`, `decoder_with_past_model.onnx`) + `tokenizer.json` + `mend_config.json` |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura T5 de tipo encoder-decoder con 60 millones de parametros, heredada de `Unbabel/gec-t5_small`. Sobre ese backbone se han aplicado dos modificaciones orientadas a la eficiencia en inferencia: decodificacion con cache KV (ficheros `decoder_model.onnx` y `decoder_with_past_model.onnx`) y una compuerta de salida temprana en el encoder que emite el logit `needs_edit_logit`. Si `sigmoid(logit) < gate_threshold` (umbral configurado en 0.46), el pipeline omite la decodificacion y devuelve la frase original, lo que reduce la latencia en texto ya correcto. El prefijo de tarea configurado es `gec: `.

El entrenamiento consistio en un ajuste supervisado (SFT) sobre aproximadamente 110.000 pares curados de texto informal, ESL, homofonos, erratas y frases limpias, con un 46,2 % de ejemplos identidad (frases correctas que deben devolverse sin cambios, incluyendo negativos dificiles). Posteriormente se aplico mineria de negativos dificiles y DPO para reducir las falsas alarmas sobre escritura informal. El modelo admite tres modos de sensibilidad en Mend: Relaxed, Balanced y Careful.

## Capacidades

- Correccion gramatical (GEC) en ingles: erratas, homofonos, concordancia y construcciones propias de hablantes no nativos (ESL).
- Deteccion de frases correctas con salida identidad, evitando reescrituras innecesarias.
- Compuerta de salida temprana (`needs_edit_logit`) para saltar la decodificacion en frases limpias.
- Decodificacion con cache KV para generacion rapida de tokens.
- Tres modos de sensibilidad configurables (Relaxed, Balanced, Careful) mediante el umbral de la compuerta.
- Ejecucion local en CPU mediante ONNX Runtime, sin dependencia de servicios en la nube.
- No dispone de soporte documentado de tool calling, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Correccion en tiempo real en editores de texto: el modelo procesa cada frase con una latencia media de 112 ms en CPU, lo que permite ofrecer sugerencias de correccion mientras el usuario escribe sin bloquear la interfaz.
- Revision de correos y mensajes de escritura informal: entrenado con pares de texto casual y ESL, reduce las reescrituras agresivas sobre frases coloquiales ya validas gracias a los ejemplos identidad del dataset.
- Herramienta de apoyo para estudiantes de ingles como segunda lengua: detecta errores tipicos de hablantes no nativos (homofonos, concordancia, tiempos verbales) y propone la correccion exacta.
- Preprocesado de texto antes de tareas posteriores: limpiar gramatica y erratas en entradas de usuario antes de pasarlas a un sistema de busqueda, clasificacion o analisis.
- Aplicacion de escritorio o extension de navegador sin conexion: el paquete completo ocupa 145 MB y se ejecuta con ONNX Runtime en portatiles sin GPU, como el ThinkPad T480 citado en la model card.
- Filtrado de calidad en pipelines de datos: usar la compuerta `needs_edit_logit` para marcar automaticamente frases que requieren revision humana en grandes volumenes de texto.
- Integracion en el proyecto Mend: el modelo es el componente por defecto que Mend descarga y ejecuta localmente via `ort` con cero llamadas a la nube.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Frases detectadas correctamente (165 casos de test de Mend) | 71,4 % |
| Correccion exacta | 58,2 % |
| Falsas alarmas sobre texto limpio | 5,4 % |
| Latencia media en CPU (ThinkPad T480) | ~112 ms |
| Latencia en frases limpias omitidas por la compuerta | ~63 ms |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BEA-2019, CoNLL-2014) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta pensado para ejecucion en CPU mediante ONNX Runtime.
- GPU recomendadas: no se especifican; al tratarse de un modelo de 60M de parametros en INT8 (145 MB), cabe en cualquier GPU consumer, aunque no es su escenario objetivo.
- Cabe en GPU consumer: si, en cualquier GPU moderna (RTX 3060, RTX 4090, etc.), pero el diseno prioriza CPU.
- Opciones de despliegue: ONNX Runtime (`ort`) dentro del proyecto Mend; al estar en formato ONNX, tambien puede servirse con ONNX Runtime Server u otros runtimes compatibles con ONNX.
- Latencia y throughput estimados: ~112 ms de media por frase en CPU (ThinkPad T480) y ~63 ms cuando la compuerta omite la decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mend v1 Small (este modelo) | 60M | No disponible | GEC ingles, ONNX INT8, compuerta de salida temprana | Apache-2.0 | Hugging Face (`8bury/mend-v1-small-onnx-int8`) |
| `Unbabel/gec-t5_small` (modelo base) | 60M | No disponible | GEC ingles, pesos originales sin cuantizar | Apache-2.0 | Hugging Face |
| `8bury/mend-v1-small` | 60M | No disponible | Version sin cuantizar del mismo modelo para Mend | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros correctores gramaticales (por ejemplo, modelos basados en GECToR o T5-large) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La longitud maxima de contexto no esta especificada en la model card, lo que dificulta planificar entradas largas.
- Tasa de falsas alarmas del 5,4 % sobre texto limpio: en produccion conviene ajustar el umbral de la compuerta (`gate_threshold`, por defecto 0.46) o usar el modo Relaxed para reducir ediciones innecesarias.
- Tasa de correccion exacta del 58,2 %: no es un corrector perfecto y puede requerir revision humana en contextos sensibles.
- Riesgo de alucinacion en reescrituras: como todo modelo generativo, puede introducir cambios no solicitados en frases ambiguas.
- El modelo esta optimizado para el pipeline de Mend (prefijo `gec: `, compuerta `needs_edit_logit`); usarlo fuera de ese runtime requiere replicar esa logica.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar los avisos de licencia del modelo base `Unbabel/gec-t5_small`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo reciente sin validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/8bury/mend-v1-small-onnx-int8
- Repositorio del proyecto Mend: https://github.com/8bury/mend
- Modelo base: https://huggingface.co/Unbabel/gec-t5_small
