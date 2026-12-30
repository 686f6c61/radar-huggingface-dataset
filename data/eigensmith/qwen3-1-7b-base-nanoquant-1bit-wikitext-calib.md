# eigensmith/Qwen3-1.7B-Base-NanoQuant-1bit-wikitext-calib

## Resumen

Qwen3-1.7B-Base-NanoQuant-1bit-wikitext-calib es una cuantizacion agresiva a 1 bit del modelo base Qwen/Qwen3-1.7B-Base, publicada por el usuario eigensmith con la metodologia NanoQuant de Samsung Labs. El resultado comprime los pesos de los decodificadores a 0,99 bits por parametro, mientras que los embeddings y la cabeza de salida se mantienen en 16 bits, reduciendo el tamano del repositorio a 0,8 GB.

El modelo no es un entrenamiento nuevo, sino una variante cuantizada pensada para investigar los limites de la compresion extrema en modelos de lenguaje de 1.700 millones de parametros. Su relevancia practica radica en que permite estudiar hasta que punto se puede reducir el almacenamiento de un modelo compacto manteniendo una perplejidad utilizable: en WikiText-2 obtiene 18,17, aunque no se han medido otras tareas de razonamiento o generacion.

La calibracion se realizo con 128 muestras de WikiText de 2048 tokens y semilla 0. Todas las metricas adicionales (GSM8K, ARC, PIQA) figuran como no medidas, por lo que la ficha refleja unicamente los datos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B-Base) |
| Parametros totales | 1.700 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no especificada en la model card) |
| Tipos de cuantizacion | 1 bit NanoQuant (0,99 bits por peso de decodificador); embeddings y cabeza de salida en 16 bits |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors; requiere script de carga propio (load_nanoquant.py), no compatible con AutoModelForCausalLM |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B-Base, un transformer decoder-only de 1.700 millones de parametros entrenado por Qwen. Sobre ese check point se aplica NanoQuant (Samsung Labs, Apache-2.0), un metodo de cuantizacion post-entrenamiento que comprime los pesos de los decodificadores a su configuracion de 1 bit, alcanzando 0,99 bits por peso. Los embeddings y la cabeza de salida quedan en precision de 16 bits, lo que explica que el peso total del repositorio sea de 0,8 GB en lugar de los aproximadamente 3,4 GB de un modelo de 1.700 millones de parametros en 16 bits.

La calibracion se realizo con WikiText: 128 muestras de 2048 tokens, semilla 0. No se proporcionan datos sobre el dataset de entrenamiento original de Qwen3-1.7B-Base, ni sobre el uso de RLHF o DPO, ni sobre innovaciones tecnicas adicionales mas alla de la propia cuantizacion. El codigo de carga difiere del flujo estandar de transformers: exige instalar la rama concreta a9e0a43 de NanoQuant y ejecutar el script load_nanoquant.py incluido en el repositorio.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen3-1.7B-Base.
- Razonamiento basico, codigo y matematicas hasta donde el limite de 1 bit por peso lo permita (no se han medido estas tareas).
- No hay soporte verificado de tool calling ni function calling en la informacion disponible.
- No hay soporte verificado de agentes ni de razonamiento multi-paso en la informacion disponible.
- Capacidad multilingue limitada: la model card declara unicamente ingles.
- No se declara modo de pensamiento, vision, audio ni capacidades multimodales.

## Casos de uso

- Investigacion academica sobre compresion extrema: permite reproducir el experimento de cuantizacion a 1 bit sobre un modelo de 1.700 millones de parametros y comparar la perplejidad de WikiText-2 (18,17) frente a otras configuraciones de bits.
- Comparativa de cuantizaciones: util como punto de referencia para medir el coste en calidad de pasar de 16 bits a 1 bit en modelos compactos.
- Validacion de pipelines de cuantizacion: sirve para comprobar que el flujo de NanoQuant y el script de carga funcionan en distintos entornos de hardware antes de aplicar la tecnica a modelos mayores.
- Despliegue educativo y demostraciones: con 0,8 GB de pesos puede cargarse en equipos con recursos muy limitados para ensenar conceptos de cuantizacion.
- Benchmark de perplejidad reproducible: la configuracion de calibracion (WikiText, 128 muestras de 2048 tokens, semilla 0) esta descrita de forma explicita, lo que facilita replicar el calculo.
- Analisis de robustez frente a semillas: los propios limites de la model card sugieren usarlo para medir la varianza de metricas al cambiar la semilla, dado que se observaron variaciones de hasta 4,8 puntos en GSM8K y 5,7 en la media zero-shot.

## Benchmarks y rendimiento

| Medida | Valor |
|---|---|
| GSM8K (strict) | no medido |
| GSM8K (flexible) | no medido |
| ARC-easy | no medido |
| ARC-challenge | no medido |
| PIQA | no medido |
| Perplejidad WikiText-2 (menor es mejor) | 18,17 |
| Tamano en GB (calculado a partir de los bits) | 0,80 |

Evaluacion con lm_eval 0.4.13: GSM8K con 5 ejemplos; ARC y PIQA con cero ejemplos; precision normalizada sobre las opciones. La perplejidad se calcula sobre el split de test de WikiText-2 en ventanas de 2048 tokens. No hay datos comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1 GB para los pesos (0,8 GB en disco) mas la cache KV y overhead de ejecucion; el requisito exacto no esta documentado.
- GPU recomendadas: no disponibles; el modelo no requiere GPU de centro de datos en principio, pero no hay datos de ejecucion publicados.
- Cabida en GPU de consumo: si, al ocupar menos de 1 GB de pesos; no se detalla compatibilidad con tarjetas concretas.
- Opciones de despliegue: no es compatible con AutoModelForCausalLM.from_pretrained; la carga requiere transformers==4.51.3, la version a9e0a43 de NanoQuant y el script load_nanoquant.py. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Base (original) | 1.700 M | no disponible | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| Qwen3-1.7B-Base-NanoQuant-1bit-wikitext-calib | 1.700 M (0,99 bits/peso en decodificadores) | no disponible | Perplejidad WikiText-2: 18,17; resto no medido | Apache-2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3-1.7B-Base | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion a 1 bit puede degradar de forma significativa la calidad frente al modelo base; no hay datos publicados de tareas generativas para cuantificarlo.
- La calibracion se realizo con WikiText y una unica semilla (0). Reejecutar con otra semilla movio GSM8K hasta 4,8 puntos y la media zero-shot hasta 5,7.
- No se guardaron las respuestas por pregunta, por lo que verificar una puntuacion exige repetir la evaluacion.
- La calibracion de GSM8K (y el entrenamiento de NanoQuant sobre ella) usa el split de entrenamiento de GSM8K con el formato de las preguntas de test, lo que puede introducir fuga de informacion en esa tarea.
- La carga no funciona con AutoModelForCausalLM.from_pretrained, lo que complica la integracion en pipelines estandar.
- Idioma declarado: unicamente ingles.
- No hay medidas de sesgo, alucinacion ni seguridad publicadas.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3-1.7B-Base.
- El codigo del experimento (https://github.com/eigensmith/bits-vs-brains) se indica como en publicacion; el enlace puede no estar operativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eigensmith/Qwen3-1.7B-Base-NanoQuant-1bit-wikitext-calib
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Repositorio NanoQuant (Samsung Labs): https://github.com/SamsungLabs/NanoQuant
- Repositorio del experimento: https://github.com/eigensmith/bits-vs-brains
