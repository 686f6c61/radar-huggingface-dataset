# malkolm777/zils-mini-dec08-ordinal

## Resumen

Zils Mini Ordinal es un ajuste fino experimental del modelo Qwen3.5-4B, desarrollado por el usuario malkolm777 en el ecosistema de subredes de Bittensor (etiquetas zils, bittensor y z3-mini). El modelo parte de un "soup" de pesos previo denominado Zils Mini y se entrena mediante un ajuste de tipo MLP para mejorar las predicciones de probabilidad ordinal y categórica, es decir, para tareas de clasificación ordenada y estimación de distribuciones de probabilidad sobre categorías.

Con 4.539.265.536 parámetros reales (unos 4,5 mil millones) y un repositorio de 9,1 GB en formato safetensors, se trata de un modelo compacto orientado a inferencia eficiente. La model card es extremadamente escueta: no documenta composición del dataset, número de tokens de entrenamiento, idiomas soportados ni resultados de benchmarks, y el repositorio no registra descargas ni interacciones, lo que sugiere un artefacto de investigación más que un modelo listo para producción.

Su relevancia es acotada: resulta interesante como ejemplo de ajuste especializado sobre Qwen3.5-4B para calibración de probabilidades y para quienes siguen los experimentos de la red Zils en Bittensor, pero la ausencia de documentación y de evaluaciones publicadas limita seriamente su adopción fuera de ese contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-4B) con ajuste MLP adicional para cabecera de probabilidad ordinal/categorica |
| Parametros totales | 4.539.265.536 (aproximadamente 4,5 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3.5-4B, sin confirmar en la model card) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con custom_code; requiere confiar en codigo remoto) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-4B (revision del padre 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a) y sobre el modelo zils-ai/d3-mini-4.5b-v1. Segun la model card, se trata de un ajuste fino de tipo MLP sobre el "soup" de pesos Zils Mini, identificado por el hash SHA 8b4228b7906f59afe851c607740f386f335f3f2ebd1a902fc387fafd21771335, construido a partir de los hashes de los cuerpos constituyentes 56f2bdc1be7d9279d3c052b7c268094043b784aeebd16c586913f2d547a8ca66 y cf8d8a557b13bef37358cd9f65cbfae4d47125325a317dc5369d9535d0a5b930. El "chasis" fijo del pool proporciona la inferencia y la lectura de salida (readout).

No se especifica el volumen de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o supervisión con preferencias. La innovación declarada es la especialización en pronósticos de probabilidad ordinal y categórica, lo que implica una modificación de la cabeza de salida o del proceso de lectura para producir distribuciones calibradas en lugar de texto libre. El repositorio requiere codigo personalizado (custom_code), un detalle relevante para la reproducibilidad y la seguridad del despliegue.

## Capacidades

- Generacion de texto y razonamiento heredados de Qwen3.5-4B, aunque no verificados en este ajuste.
- Prediccion de probabilidades ordinales y categoricas: capacidad principal declarada, orientada a tareas de clasificacion ordenada y calibracion.
- Posible soporte de tool calling y function calling heredado del modelo base, no confirmado en la model card.
- Capacidades multilingues no documentadas; se desconoce si el ajuste preserva el multilingüismo de Qwen3.5-4B.
- No se documentan modos especiales como thinking mode, vision o audio.
- Integracion con el ecosistema Bittensor/Zils para tareas de mineria y validacion, segun las etiquetas del repositorio.

## Casos de uso

- Prediccion de probabilidades en mercados de prediccion: el ajuste esta disenado para emitir probabilidades ordinales y categoricas calibradas, lo que encaja en plataformas de forecasting donde se requiere una distribucion sobre resultados ordenados.
- Clasificacion de riesgo en tramos ordenados: en scoring crediticio o triaje medico, el modelo puede asignar probabilidades a categorias como bajo, medio, alto o critico, aprovechando su cabeza ordinal.
- Analisis de sentimiento graduado: estimacion de intensidad de sentimiento en resenas o encuestas con escalas tipo Likert, donde la ordinalidad importa mas que la etiqueta discreta.
- Experimentacion en subredes Bittensor: uso como minero o modelo de referencia en tareas de prediccion dentro de la red Zils, gracias a su integracion con el chasis del pool.
- Investigacion en calibracion de modelos pequenos: base para estudiar como un ajuste MLP sobre un soup de pesos afecta a la calibracion probabilistica de un transformer de 4,5B.
- Prototipado de asistentes con salida estructurada: generacion de distribuciones de probabilidad sobre opciones predefinidas en entornos de bajo recursos, dado su tamano contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 9 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 12-16 GB.
- VRAM estimada en cuantizacion de 8 bits: unos 5 GB; en 4 bits, unos 3 GB (estimaciones teoricas, no verificadas para este ajuste).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegue en servidor; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia comoda en FP16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 y potencialmente en GPUs de 12 GB con cuantizacion.
- Opciones de despliegue: vLLM y TGI para servidores; llama.cpp u Ollama solo si se generan cuantizaciones GGUF, no publicadas. El uso de custom_code puede complicar la carga en frameworks estandar.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Zils Mini Ordinal | 4,5B | No disponible | Apache 2.0 | Hugging Face, 0 descargas | Ajuste especializado en probabilidad ordinal; documentacion minima |
| Qwen3.5-4B | 4B | No disponible en esta ficha | Apache 2.0 | Amplia en Hugging Face | Modelo base generalista, con soporte y comunidad |
| zils-ai/d3-mini-4.5b-v1 | 4,5B | No disponible | No disponible | Hugging Face | Modelo predecesor del soup Zils Mini |
| Llama 3.2 3B | 3B | 128k | Llama 3.2 Community License | Amplia | Alternativa generalista compacta, con restricciones de licencia |

## Limitaciones y advertencias

- Documentacion practicamente inexistente: no se detallan datos de entrenamiento, idiomas, contexto ni evaluaciones, lo que impide validar su calidad.
- Riesgo elevado de alucinacion y de calibracion deficiente fuera de la distribucion de entrenamiento, dado que no hay benchmarks publicados.
- Requiere cargar codigo personalizado (custom_code), lo que introduce riesgos de seguridad y de reproducibilidad en entornos de produccion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B y el predecesor zils-ai/d3-mini-4.5b-v1 pueden imponer condiciones adicionales que no se documentan.
- Sin descargas ni validacion de la comunidad: no hay evidencia externa de su funcionamiento.
- Capacidades multilingues y de contexto no confirmadas; no asumir el comportamiento del modelo base sin pruebas.
- El ajuste MLP puede degradar capacidades generales de generacion de texto al especializarse en salida probabilistica.

## Enlaces

- Hugging Face: https://huggingface.co/malkolm777/zils-mini-dec08-ordinal
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo predecesor zils-ai/d3-mini-4.5b-v1: https://huggingface.co/zils-ai/d3-mini-4.5b-v1
