# junmo-k/glide-0.8b-ane

## Resumen

GLiDE-0.8B-ane es una conversión del modelo de decisión GLiDE-0.8B de Fastino, empaquetada por junmo-k para ejecutarse sobre la Apple Neural Engine (ANE) mediante la herramienta ANERun. No es un modelo generativo de propósito general: recibe un estado y un conjunto de preguntas con respuestas candidatas, y devuelve una decisión junto con las probabilidades asociadas a cada opción. Esta orientado a tareas de clasificación y elección estructurada, no a la generación libre de texto.

El paquete se distribuye como código fuente en FP16 que ANERun compila para el dispositivo concreto, verifica la colocación en la ANE y prepara los grafos nativos. La conversión introduce ajustes numéricos específicos para el hardware, como el escalado de operandos matriciales por potencias de dos (la ANE descarta productos por debajo del rango normal de FP16) y la resolución del bloque recurrente mediante complementos de Schur.

Los pesos reales declarados en safetensors suman 254.279.680 parámetros, aunque el nombre comercial del modelo haga referencia a 0.8B; conviene tener en cuenta esta discrepancia al planificar recursos. El modelo base es fastino/GLiDE-0.8B, construido sobre componentes Qwen3.5-0.8B, y la licencia resultante es la Fastino Community License.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con bloque recurrente (derivada de Qwen3.5-0.8B), empaquetada para Apple Neural Engine |
| Parámetros totales | 254.279.680 (según safetensors) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (se han probado entradas de hasta 3.105 tokens) |
| Tipos de cuantización | FP16 (paquete fuente); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (el conjunto de validación incluye inglés y coreano) |
| Licencia | fastino-community (Fastino Community License); componentes Qwen3.5-0.8B bajo Apache 2.0 |
| Formato de pesos | safetensors (código fuente FP16 compilado por ANERun) |

## Arquitectura y entrenamiento

El modelo base GLiDE-0.8B es un modelo de decisión construido sobre componentes Qwen3.5-0.8B. La conversión para ANE mantiene la estructura del checkpoint original e incorpora dos adaptaciones numéricas: el escalado de operandos matriciales por potencias de dos para evitar el flush a cero de productos por debajo del rango normal de FP16 en la Neural Engine, y la resolución del bloque recurrente mediante complementos de Schur. El paquete se distribuye como grafos fuente que ANERun compila para la arquitectura concreta del chip.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card indica explícitamente que las evaluaciones de tarea deben consultarse en el checkpoint original de Fastino, y que las diferencias medidas en este paquete corresponden únicamente a la fidelidad de la conversión.

## Capacidades

- Toma de decisiones estructurada: recibe un estado y preguntas con respuestas candidatas y devuelve la opción seleccionada junto con probabilidades.
- Preguntas de elección múltiple y de tipo sí/no.
- Procesamiento de entradas cortas y largas (el conjunto de validación incluye entradas de 622 a 3.105 tokens).
- Manejo de inglés y coreano en las pruebas de validación.
- Ejecución local en Apple Silicon sobre la Neural Engine mediante ANERun.
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, tool calling ni razonamiento multi-paso.

## Casos de uso

- Clasificación de intenciones en asistentes locales: el modelo puede recibir el estado de la conversación y un conjunto de intenciones candidatas, y devolver la más probable, aprovechando su ejecución en la ANE sin salir del dispositivo.
- Enrutamiento de consultas en pipelines: dado un texto de entrada y varias categorías o destinos posibles, seleccionar la ruta adecuada con una probabilidad asociada que permita aplicar umbrales.
- Moderación o filtrado binario: usar preguntas de tipo sí/no para decidir si un contenido cumple una política, con la probabilidad como señal de confianza.
- Extracción de decisiones en flujos de agents: actuar como componente de decisión determinista dentro de un sistema mayor, donde otro modelo genera el texto y GLiDE elige entre opciones predefinidas.
- Procesamiento de documentos largos en local: con entradas de hasta varios miles de tokens, evaluar fragmentos extensos y responder preguntas de elección sobre ellos en un Mac con Neural Engine.
- Aplicaciones de privacidad estricta: al ejecutarse íntegramente en el dispositivo mediante ANERun, es adecuado para escenarios donde los datos no pueden enviarse a la nube.
- Prototipado de modelos de decisión en investigación: permite comparar el comportamiento del checkpoint original (FP32 en CPU) con la versión FP16 en ANE, con diferencias de probabilidad documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card proporciona métricas de fidelidad de conversión y latencia:

| Métrica | Valor |
|---|---|
| Coincidencia de respuesta con el original (52 entradas) | 52/52 en M4 Mac mini y M5 Ultra Mac Studio |
| Diferencia máxima de probabilidad, entradas cortas (44) | mediana 0,00055; p90 0,0023; máximo 0,0053 |
| Diferencia máxima de probabilidad, entradas largas (8) | mediana 0,0010; p90 0,0030; máximo 0,0030 |
| Latencia entradas cortas (servidor caliente) | 119 ms (M4) / 99 ms (Mac Studio) |
| Latencia entradas largas | 1,41 s (M4) / 1,13 s (Mac Studio) |
| Tiempo de instalación (fuente en disco) | 331 s en M4 |

## Requisitos de hardware

- Ejecución exclusiva sobre Apple Neural Engine en las arquitecturas `h16g` (M4 base) y `h17d` (M5 Ultra), probadas en macOS 27.0.1 con Xcode 27 y Metal Toolchain.
- No soportado en M4 Pro, M4 Max, M5, M5 Pro, M5 Max ni en la familia M1 a M3.
- Descarga de instalación de aproximadamente 1,51 GB, más espacio adicional para activos derivados y caché nativa.
- Requiere ANERun 0.3.6 o superior.
- Despliegue mediante `anerun models install --model glide-0.8b` y `anerun serve --model glide-0.8b`.
- No aplican opciones de despliegue como vLLM, llama.cpp, Ollama o TGI: el paquete está ligado al runtime ANERun y a la ANE.
- Throughput y latencia estimados: ver tabla de benchmarks (119 ms y 1,41 s en M4 para entradas cortas y largas respectivamente).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (modelos de decisión empaquetados para ANE) con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Modelo de decisión, no generativo: no produce texto libre; solo elige entre respuestas candidatas y devuelve probabilidades.
- Compatibilidad de hardware muy restringida: solo M4 base y M5 Ultra; el resto de chips Apple Silicon no están soportados todavía.
- Dependencia del runtime ANERun y de la cadena de herramientas de Apple (Xcode 27, Metal Toolchain), lo que limita la portabilidad.
- Discrepancia entre el nombre comercial (0.8B) y los parámetros reales declarados (254 millones); verificar antes de dimensionar recursos.
- Idiomas soportados no documentados formalmente; las pruebas solo cubren inglés y coreano.
- Riesgo de alucinación no evaluado en esta información; al tratarse de un modelo de decisión, el riesgo se traslada a elecciones incorrectas con probabilidad asociada.
- Licencia Fastino Community: exige atribución en uso comercial y un acuerdo separado con Fastino para uso comercial en producción por entidades por encima del umbral de ingresos anuales especificado en la licencia.
- Los componentes Qwen3.5-0.8B subyacentes conservan términos Apache 2.0, lo que conviene revisar junto con la licencia principal.
- Las métricas de fidelidad miden solo la conversión frente al checkpoint original; no avalan la calidad de las decisiones del modelo en tareas reales.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/junmo-k/glide-0.8b-ane)
- [Modelo base Fastino GLiDE-0.8B](https://huggingface.co/fastino/GLiDE-0.8B)
- [Checkpoint original fijado](https://huggingface.co/fastino/GLiDE-0.8B/tree/34f575d63c5c8fdc608e59cd8bcc649064904835)
- [Proyecto ANERun](https://github.com/junmo-kim/ANERun)
- [Licencia Fastino Community](LICENSE)
- [Aviso de conversión](NOTICE)
- [Licencia base Qwen3.5-0.8B](licenses/Qwen3.5-0.8B-LICENSE)
