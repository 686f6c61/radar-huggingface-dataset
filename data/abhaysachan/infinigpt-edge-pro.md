# abhaysachan/infiniGPT-Edge-Pro

## Resumen

infiniGPT-Edge-Pro es un fichero auxiliar publicado por el usuario abhaysachan para el runtime infiniGPT TensorFold en Android. No es un modelo independiente: contiene únicamente los pesos de los expertos MTP (multi-token prediction) del modelo base Qwen/Qwen4-35B-A3B, reempaquetados y cuantizados a NVFP4 para su uso dentro de dicha aplicación. El resto de los pesos se descarga en tiempo de ejecución desde el repositorio RadixArk/Qwen4-35B-A3B-NVFP4.

El modelo base, Qwen4-35B-A3B, es un transformer de tipo Mixture-of-Experts (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, desarrollado por el equipo Qwen. La ficha se publica bajo licencia Apache 2.0 y ocupa 0,5 GB en el repositorio de Hugging Face.

Su relevancia es limitada fuera del ecosistema infiniGPT: al no poder ejecutarse de forma autónoma, solo resulta útil para desarrolladores que integren el runtime TensorFold en dispositivos Android. No se han publicado descargas, valoraciones ni datos de idiomas en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) heredada del base Qwen4-35B-A3B; el fichero solo contiene los expertos MTP |
| Parametros totales | 35B (modelo base); el fichero auxiliar no declara su propio recuento |
| Parametros activos | ~3B (modelo base, segun la nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos MTP); el resto de pesos proviene de RadixArk/Qwen4-35B-A3B-NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`mtp_experts_nvfp4.safetensors`) |

## Arquitectura y entrenamiento

El fichero deriva del modelo Qwen/Qwen4-35B-A3B, un transformer con arquitectura Mixture-of-Experts de 35B parámetros totales y ~3B activos por token. La contribución concreta de este repositorio es el reempaquetado y la cuantización a NVFP4 de los pesos de los expertos MTP (multi-token prediction), una técnica de decodificación especulativa que predice varios tokens por paso para reducir la latencia de inferencia.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens utilizados, la composición de los datos ni si se aplicaron técnicas de RLHF o DPO. El proceso de cuantización a NVFP4 está orientado a ejecución en dispositivos con aceleración de precisión reducida, como los SoC Android compatibles con el runtime TensorFold.

## Capacidades

- Generación de texto y razonamiento, heredadas del modelo base Qwen4-35B-A3B.
- Decodificación especulativa mediante expertos MTP, que acelera la generación token a token.
- Ejecución en dispositivo (edge) a través del runtime infiniGPT TensorFold en Android.
- Soporte de tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo de razonamiento extendido: no disponible.

## Casos de uso

- Asistentes locales en Android: el fichero permite ejecutar el modelo Qwen4-35B-A3B cuantizado en NVFP4 dentro de la app infiniGPT TensorFold, con los expertos MTP acelerando la decodificación en el dispositivo.
- Inferencia offline en movilidad: al descargar el resto de pesos desde RadixArk, la aplicación puede operar sin conexión una vez completada la descarga inicial.
- Prototipado de decodificación especulativa: los expertos MTP empaquetados permiten experimentar con predicción multi-token en entornos edge con presupuesto de memoria reducido.
- Distribución optimizada de pesos MoE: el reempaquetado en un único safetensors de 0,5 GB simplifica la gestión de los expertos MTP en el runtime.
- Integración en pipelines de aplicaciones Android: los desarrolladores que usen TensorFold pueden incorporar el modelo como backend de generación de texto.
- Evaluación de cuantización NVFP4: sirve como referencia para medir el impacto de NVFP4 en la calidad de los expertos MTP frente a los pesos originales en BF16/FP16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el fichero auxiliar; el modelo base de 35B en NVFP4 requiere aproximadamente 17-20 GB de memoria, repartidos entre el runtime y los pesos descargados de RadixArk.
- GPU recomendadas: no disponible. El runtime objetivo es Android (TensorFold), no GPU de escritorio.
- Compatibilidad con GPU de consumo: no confirmada; NVFP4 requiere hardware con soporte de precisión de 4 bits (por ejemplo, GPUs Blackwell o NPUs móviles compatibles).
- Opciones de despliegue: exclusivamente el runtime infiniGPT TensorFold en Android; no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma directa.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| infiniGPT-Edge-Pro (este fichero) | Auxiliar de Qwen4-35B-A3B (35B totales, ~3B activos) | no disponible | Apache 2.0 | Solo con runtime TensorFold |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | no disponible | Apache 2.0 | Hugging Face, ejecutable de forma independiente |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales, ~3B activos | no disponible | no disponible | Hugging Face, pesos NVFP4 completos |

El fichero de abhaysachan no es comparable en funcionalidad a un modelo completo: es un componente parcial del modelo base, y su utilidad depende por completo del runtime TensorFold y de los pesos de RadixArk.

## Limitaciones y advertencias

- No es ejecutable de forma independiente: requiere el runtime infiniGPT TensorFold y la descarga de los pesos restantes desde RadixArk/Qwen4-35B-A3B-NVFP4.
- Solo contiene los expertos MTP; no incluye el resto de la arquitectura del modelo base.
- La cuantización NVFP4 puede degradar la precisión respecto a los pesos originales en BF16/FP16.
- Sin datos publicados de benchmarks, idiomas ni contexto: no se puede verificar el rendimiento real.
- Repositorio sin descargas ni valoraciones (0 descargas, 0 likes), lo que indica ausencia de validación comunitaria.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia de un runtime propietario y de un segundo repositorio debe verificarse antes de producción.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/abhaysachan/infiniGPT-Edge-Pro
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos NVFP4 completos: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
