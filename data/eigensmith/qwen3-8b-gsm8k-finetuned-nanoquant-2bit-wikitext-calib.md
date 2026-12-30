# eigensmith/Qwen3-8B-GSM8K-finetuned-NanoQuant-2bit-wikitext-calib

## Resumen

Qwen3-8B-GSM8K-finetuned-NanoQuant-2bit-wikitext-calib es un checkpoint experimental publicado por el usuario eigensmith en Hugging Face: se trata del modelo Qwen3-8B afinado con GSM8K (`eigensmith/Qwen3-8B-GSM8K-finetuned`) y posteriormente comprimido con NanoQuant, la técnica de cuantización de Samsung Labs, en su configuración de 2 bits, lo que da 1,45 bits por peso de decodificador. Los embeddings y la cabeza de salida se mantienen en 16 bits y la calibración se hizo con WikiText (128 muestras de 2048 tokens, semilla 0). El resultado ocupa unos 3,75 GB, frente a los aproximadamente 16 GB en bfloat16 de un modelo de 8B.

El autor advierte de forma explícita de que el modelo **falla en aritmética de primaria** (10,4 % en GSM8K estricto) y que se publica únicamente para que el resultado sea verificable, no para uso real. Su valor, por tanto, es como artefacto de investigación sobre los límites de la cuantización agresiva a 2 bits en modelos Qwen3, no como modelo desplegable.

En la práctica es relevante para quienes investigan compresión extrema de LLM, pero no tiene uso en producción: la degradación en razonamiento matemático respecto al modelo base es drástica a pesar de conservar una perplejidad razonable en WikiText-2. La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) cuantizado con NanoQuant; no se detalla la configuración interna en la model card |
| Parametros totales | No disponible de forma explícita; el checkpoint deriva de Qwen3-8B (aproximadamente 8,2B params según la familia Qwen3) y ocupa 3,75 GB en disco |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la model card; la evaluación usó ventanas de 2048 tokens |
| Tipos de cuantizacion | NanoQuant 2-bit (1,45 bits por peso de decodificador; embeddings y output head a 16 bits) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors empaquetados en el formato propio de NanoQuant; requiere `load_nanoquant.py` del repositorio |

## Arquitectura y entrenamiento

El modelo parte de `eigensmith/Qwen3-8B-GSM8K-finetuned`, un Qwen3-8B afinado sobre el dataset GSM8K. Sobre ese checkpoint se aplicó NanoQuant (Samsung, Apache-2.0) en su ajuste de 2 bits, que comprime los pesos del decodificador a 1,45 bits de media y deja embeddings y cabeza de salida en 16 bits. La calibración se realizó con 128 muestras de 2048 tokens de WikiText, con semilla 0.

No se detallan los datos de entrenamiento del modelo base (composición del dataset, número de tokens ni si hubo RLHF/DPO). La model card indica que la calibración de GSM8K y el entrenamiento de NanoQuant sobre ese dataset usan el split de entrenamiento de GSM8K, dispuesto con el formato de las preguntas de test. El formato de pesos no es compatible con `AutoModelForCausalLM.from_pretrained`: la carga exige el script `load_nanoquant.py` incluido en el repositorio y la instalación de NanoQuant desde el commit `a9e0a43`.

## Capacidades

- Generación de texto en inglés (idioma único declarado).
- El modelo base Qwen3-8B no presenta en esta ficha un listado exhaustivo de capacidades; hay que remitirse al modelo original.
- En la práctica, la cuantización a 2 bits degrada seriamente el razonamiento matemático: GSM8K estricto 10,4 %, flexible 10,8 %.
- Tool calling y function calling: no disponible (no documentado; depende del modelo base).
- Soporte de agentes y razonamiento multi-paso (etiquetas think): no disponible en la model card de este checkpoint; el autor no lo menciona.
- Capacidades multilingües: ninguna; solo inglés.

## Casos de uso

- Verificación de resultados de compresión: reproducir el experimento ejecutando `load_nanoquant.py` y la evaluación con `lm_eval` 0.4.13 para confirmar las cifras reportadas.
- Estudio de límites de cuantización: comparar este 2-bit con cuantizaciones de mayor precisión (4-bit, 8-bit) sobre el mismo modelo base para analizar la relación entre perplejidad y rendimiento en tareas de razonamiento.
- Investigación sobre calibración: usar WikiText como texto de calibración y analizar su impacto frente a calibración con datos de dominio matemático (el autor señala que el split de entrenamiento de GSM8K se usó en su pipeline).
- Pruebas de análogos a bitsandbytes, GPTQ o AWQ en entornos de investigación sobre la familia Qwen3, como referencia cuantizada de 2 bits.
- Reproducibilidad y estudio de sensibilidad a la semilla: el autor indica variaciones de hasta 4,8 puntos en GSM8K y 5,7 puntos en la media zero-shot al cambiar la semilla, lo que permite estudiar la varianza de la evaluación.
- Documentación de referencia sobre el fracaso de la cuantización agresiva para la comunidad de compresión de LLM.

No se recomienda su uso en ninguno de estos casos como sustitución de un modelo de producción; son usos de investigación.

## Benchmarks y rendimiento

| Medida | Valor |
|---|---|
| GSM8K (estricto, 5-shot) | 10,4 % |
| GSM8K (flexible) | 10,8 % |
| ARC-easy | 47,4 % |
| ARC-challenge | 33,1 % |
| PIQA | 67,4 % |
| Perplejidad WikiText-2 (menor es mejor) | 10,33 |
| Tamaño en disco | 3,75 GB |

Evaluado con `lm_eval` 0.4.13: GSM8K con 5 ejemplos; ARC y PIQA sin ejemplos; accuracy normalizada sobre opciones. Perplejidad sobre el split de test de WikiText-2 en ventanas de 2048 tokens. No hay comparativas con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,75 GB de pesos más el overhead de activaciones y KV cache; las embeddings y la cabeza en 16 bits añaden carga adicional no cuantificada en la cifra de 3,75 GB. En la práctica, esperar entre 5 y 8 GB de VRAM según longitud de contexto.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090) debería poder cargarlo; las GPUs de datacenter (A100, H100) también, aunque no es el objetivo del checkpoint.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 8 GB o más de VRAM, siempre que se use el script de carga de NanoQuant.
- Opciones de despliegue: no es compatible con `AutoModelForCausalLM.from_pretrained`, por lo que los frameworks estándar (vLLM, TGI, llama.cpp, Ollama) no funcionan sin adaptación; es necesario el script `load_nanoquant.py` del repositorio y la instalación de NanoQuant (commit `a9e0a43`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Params | Contexto | GSM8K estricto | Licencia |
|---|---|---|---|---|
| Este checkpoint | ~8B (2-bit) | No disponible | 10,4 % | Apache-2.0 |
| Qwen3-8B-GSM8K-finetuned (base sin cuantizar) | ~8B | No disponible en esta ficha | No disponible | Apache-2.0 (según el modelo base) |
| Qwen3-8B original | ~8B | No disponible en esta ficha | No disponible | Apache-2.0 |

No se han publicado resultados comparativos con modelos similares en la información disponible. La única referencia verificable es el modelo base sin cuantizar, cuyas puntuaciones no se detallan en esta ficha.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo falla en aritmética de primaria y que se publica para verificación, no para uso.
- Riesgo alto de alucinación en tareas de razonamiento: GSM8K se sitúa en el 10,4 % estricto, lejos de un uso fiable.
- Alta varianza experimental: el autor documenta cambios de hasta 4,8 puntos en GSM8K y 5,7 en la media zero-shot al cambiar la semilla; solo se ejecutó una semilla en la mayoría de configuraciones.
- No se guardaron las respuestas por pregunta: verificar una puntuación exige reejecutar la evaluación.
- Calibración con WikiText (128 muestras de 2048 tokens, semilla 0), un dominio genérico que puede no representar bien el comportamiento en otros dominios.
- La calibración de GSM8K y el entrenamiento de NanoQuant usan el split de entrenamiento de GSM8K con el formato de las preguntas de test, lo que puede introducir solapamiento con la evaluación.
- Solo inglés.
- No cargo con `AutoModelForCausalLM.from_pretrained`; requiere el script y el paquete NanoQuant, lo que limita la integración con frameworks de despliegue estándar.
- Uso comercial: la licencia es Apache-2.0, pero el autor desaconseja su uso; la idoneidad en producción no está demostrada.
- El enlace al código de experimentos (`https://github.com/eigensmith/bits-vs-brains`) puede no estar activo aún.
- Tamaño del repo de 3,8 GB y descargas y likes a cero en el momento de la consulta: es un artefacto de investigación no validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eigensmith/Qwen3-8B-GSM8K-finetuned-NanoQuant-2bit-wikitext-calib
- Modelo base (sin cuantizar): https://huggingface.co/eigensmith/Qwen3-8B-GSM8K-finetuned
- NanQuant (Samsung Labs): https://github.com/SamsungLabs/NanoQuant
- Repositorio de experimentos del autor: https://github.com/eigensmith/bits-vs-brains (puede no estar disponible aún)
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
