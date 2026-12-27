# litert-community/granite-4.2-30b

## Resumen

Granite 4.2 30B en formato LiteRT-LM es una cuantización de tipo mixto a int4 del modelo base IBM Granite 4.2 30B, publicada por la comunidad litert-community para su uso con LiteRT-LM, el runtime de Google para modelos de lenguaje en dispositivos. El objetivo es permitir la ejecución de un modelo de 30 billion parámetros en hardware de consumo, concretamente en la GPU de un Apple M5 Max, con un archivo de 16,9 GB y un pico de memoria de 19,2 GB durante la inferencia.

El modelo es solo de texto, soporta razonamiento en modo think (activo por defecto) y está limitado a una ventana total de 4.096 tokens que incluye entrada, pensamiento y respuesta. Esta restricción, junto con una velocidad todavía en fase de ajuste (25,4 tokens por segundo en la medición publicada), lo hace adecuado para interacciones cortas en local más que para cargas de producción de contexto largo.

Su relevancia radica en que se trata de un modelo grande y bajo licencia Apache 2.0, ejecutable sin servicios en la nube en un portátil Apple Silicon, lo que permite pruebas de privacidad, prototipado offline y experimentación con modelos de alto rendimiento en macOS.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer; arquitectura exacta del modelo base no disponible en la información proporcionada |
| Parámetros totales | 30 billion (según el nombre del modelo y el modelo base) |
| Parámetros activos | No aplica; el modelo base no se describe como MoE en esta ficha |
| Longitud de contexto | 4.096 tokens (entrada, pensamiento y respuesta combinados) |
| Tipos de cuantización | int4 mixto (archivo `granite-4.2-30b_mixed_int4.litertlm`) |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`); tama?o del archivo 16,9 GB |

## Arquitectura y entrenamiento

Esta publicación es una cuantización int4 mixta del modelo base `ibm-granite/granite-4.2-30b`, realizada por litert-community para el runtime LiteRT-LM. La información proporcionada no detalla la arquitectura interna del modelo base, ni los datos de entrenamiento, ni si hubo ajuste por RLHF o DPO; solo se indica que el checkpoint deriva del modelo oficial de IBM.

El modelo incluye un modo de razonamiento ("thinking") activable o desactivable mediante control de interruptor, con una fase previa de pensamiento que, en el ejemplo de ejecución, se muestra en un canal separado ("thought"). IBM recomienda al menos 8.192 tokens de salida para respuestas que incluyan pensamiento, aunque el runtime limita el presupuesto total a 4.096 tokens en esta cuantización. La manifestación LiteRT-LM declara "vision: false" y "audio: false", por lo que no hay capacidades multimodales.

## Capacidades

- Generación de texto y razonamiento paso a paso mediante modo think con presupuesto de tokens configurable.
- Aritmética básica y cálculos por pasos (ejemplo publicado: cálculo de duración de un trayecto).
- Capacidades multilingües en 12 idiomas: inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino.
- Respuestas en streaming, con separación de canales entre pensamiento y respuesta.
- Configuración de muestreo: top_k 50, top_p 0,95, temperature 1,0 por defecto.
- Ejecución en GPU o CPU del dispositivo mediante LiteRT-LM.
- Sin soporte de visión ni de audio.

## Casos de uso

- Asistente de preguntas y respuestas offline en macOS: el modelo responde sin conexión en un Apple M5 Max, útil en entornos con requisitos de privacidad y sin salida a internet, dado que el archivo ocupa 16,9 GB y las respuestas se generan localmente.
- Cálculo y resolución de problemas cortos: el resultado publicado (duración de un trayecto con conversión a minutos) muestra que el modelo resuelve operaciones aritméticas con pasos intermedios en modo think, adecuado para consultas puntuales de usuario final.
- Prototipado de chatbots conversacionales en desarrollador: con 4.096 tokens totales de contexto, encaja en botones de chat de turnos breves o a modo de prueba, antes de pasar a un despliegue en servidor.
- Experimentación con modelos de 30B en Mac: comprobar cuantizaciones int4 y el impacto de la decodificación en GPU sobre un modelo grande sin infraestructura de datacenter.
- Extracción de información y resumen de documentos cortos: el modelo puede recibir un fragmento breve de texto y producir una respuesta estructurada, con soporte en los 12 idiomas del modelo.
- Evaluación de LiteRT-LM como runtime: el repositorio incluye un script `run.py` que sirve de base para medir latencia, tokens por segundo y consumo de memoria en diferentes dispositivos.
- Herramienta de estudio de razonamiento: el modo think con canal separado permite inspeccionar el pensamiento intermedio del modelo para analizar sus errores de razonamiento.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card (Apple M5 Max, 64 GB, macOS, LiteRT-LM 0.21.0, top_k 1, prompt de 1.024 tokens, respuesta de 256 y contexto de 2.048):

| Métrica | Valor |
|---|---|
| Tamaño del archivo | 16,9 GB |
| Memoria usada por el script | 19,2 GB |
| Velocidad de generación | 25,4 tokens por segundo |
| Muestreo | top_k = 1 (token más probable) |
| Plataforma probada | GPU de Apple M5 Max, macOS 27.3.1 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Memoria: al menos 19,2 GB de memoria disponible para la ejecución medida (archivo de 16,9 GB).
- GPU recomendada y probada: Apple M5 Max con 64 GB; no se probaron Macs con menos memoria.
- No cabe en GPUs consumer convencionales de 24 GB sin reducir el contexto o usar otra cuantización; no hay datos publicados para RTX 4090 u otras GPUs NVIDIA.
- Plataformas probadas: únicamente macOS con GPU; CPU, Linux (GPU), Windows y teléfonos no fueron probados.
- Runtime: LiteRT-LM 0.21.0 (el archivo declara compatibilidad con 0.20.0 o superior); Python 3.11 o superior.
- Despliegue: LiteRT-LM con backend GPU o CPU; no hay soporte documentado en esta ficha para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 25,4 tokens por segundo en el escenario de prueba descrito; el autor indica que la velocidad sigue en ajuste.
- Limitación de la prueba: runtime 0.21.0, top_k 1, dos ejecuciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/granite-4.2-30b | 30B | 4.096 tokens | Apache 2.0 | `.litertlm` (LiteRT-LM) | Hugging Face, 110 descargas |
| ibm-granite/granite-4.2-30b (base) | 30B | No disponible en esta ficha | Apache 2.0 | No disponible en esta ficha | Hugging Face |
| litert-community/granite-4.2-8b | 8B (familia) | No disponible en esta ficha | Apache 2.0 | `.litertlm`, 5,14-5,16 GB | Hugging Face |

Los datos de la fila base y de la versión 8B son los que figuran en la información proporcionada; no hay resultados comparativos de calidad ni de velocidad entre ellos.

## Limitaciones y advertencias

- Contexto total de solo 4.096 tokens para entrada, pensamiento y respuesta; IBM sugiere 8.192 tokens o más para respuestas con razonamiento, por lo que el archivo es apto solo para preguntas cortas.
- El pensamiento se trunca al llegar a un presupuesto (1.024 tokens en el ejemplo); LiteRT-LM no informa del corte y el conteo puede quedar unos pocos tokens por debajo.
- Solo se probó en memoria RAM/GPU de un Apple M5 Max con 64 GB; el comportamiento en Macs con menos memoria es desconocido.
- No se han probado ejecución en CPU, Linux con GPU, Windows ni dispositivos móviles, pese a la vocación "on-device" del formato.
- Sin capacidades de visión ni audio: solo texto.
- Riesgo de alucinación no cuantificado en la información disponible; no hay benchmarks publicados que lo evalúen.
- La cuantización int4 mixta puede degradar la precisión respecto al modelo base; no hay comparativa de calidad publicada frente al modelo de IBM.
- Licencia Apache 2.0, que permite uso comercial siempre que se mantengan los avisos y atribuciones; los pesos base provienen de IBM.
- La velocidad del archivo (25,4 tokens/s) está en fase de ajuste y puede variar entre las versiones del runtime.
- Ecosistema de runtime limitado: no hay indicios de compatibilidad con vLLM, llama.cpp, Ollama o TGI.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/granite-4.2-30b
- Modelo base IBM Granite 4.2 30B: https://huggingface.co/ibm-granite/granite-4.2-30b
- Versión 8B de la misma familia LiteRT-LM: https://huggingface.co/litert-community/granite-4.2-8b
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
