# fastforks/bootstapir-fp16

## Resumen

bootstapir-fp16 es una conversión a float16 del checkpoint oficial BootsTAPIR v2 publicado por Google DeepMind dentro del repositorio tapnet. No es un modelo de lenguaje: es un modelo de estimación de movimiento denso (point tracking y estimación de visibilidad) sobre vídeo, originalmente distribuido como un pickle de PyTorch en float32 de 218,9 MB y reconvertido a safetensors float16 de 109,6 MB por el proyecto fastforks, sin reentrenamiento alguno. La relevancia de esta ficha es acotada: se trata de un artefacto de empaquetado y cuantización, no de un modelo nuevo, y su interés práctico reside en reducir a la mitad el peso en disco y en memoria frente al original manteniendo una equivalencia numérica verificada.

La conversión aplica redondeo float16 únicamente a 86 de los 218 tensores en coma flotante; el resto (estadísticas de normalización, embeddings de posición y token, tensores 0-d y 1-d y cualquier matriz cuyo error relativo superase 1e-3 o cuyos valores excedieran el rango representable de float16) permanece en float32. Los nombres de claves, las formas y los tensores enteros no se modifican, de modo que el archivo puede cargarse con `load_state_dict` en cualquier implementación compatible con los pesos originales de BootsTAPIR.

El modelo subyacente, BootsTAPIR, es un estimador de flujo óptico y seguimiento de puntos de propósito general desarrollado por DeepMind, adecuado para tareas de análisis de vídeo, robótica y posprocesado de secuencias. Esta conversión concreta no incluye código de inferencia propio más allá del runner de fastforks, no declara idiomas y no publica benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de estimación de movimiento denso (point tracking y visibilidad) sobre vídeo; arquitectura interna no detallada en la información disponible |
| Parametros totales | no disponible (el checkpoint ocupa 109,6 MB en float16 y 218,9 MB en float32) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; procesa secuencias de vídeo) |
| Tipos de cuantizacion | float16 (86 de 218 tensores en coma flotante convertidos; el resto permanece en float32) |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float16 mixto con tensores float32 retenidos); original en torch pickle float32 |

## Arquitectura y entrenamiento

El checkpoint es una conversión directa del archivo `bootstapir_checkpoint_v2.pt` publicado por Google DeepMind, en float32 y formato torch pickle, sin ningún reentrenamiento ni ajuste fino. El proceso de conversión, documentado y determinista, consta de dos pasos: primero se aplana el pickle con `torch.load(weights_only=True)` a un safetensors float32 plano conservando nombres, formas y prefijos `module.`, y después se aplica `convert_fp16.py`, que convierte a float16 solo aquellos tensores cuya precisión no se degrada de forma apreciable. La regla de retención en float32 se basa en tres criterios: error relativo superior a 1e-3, valores absolutos superiores a 65504 (límite de float16) o tensores de dimensionalidad 0 y 1.

La verificación incluida en la model card es notablemente rigurosa para un artefacto de este tipo: se comparan las salidas del archivo convertido contra las del original en dos modos de ejecución (portable y kernels) sobre una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130. En ambos modos la salida es idéntica byte a byte, y los errores medios y máximos frente a la referencia almacenada coinciden exactamente entre el archivo convertido y el original: para tracks, 0,0023 / 0,01333 en modo portable y 0,005859 / 0,0221 en modo kernels; para visibilidad, 4,3e-05 / 0,000404 y 0,000174 / 0,002121 respectivamente. Todos los valores quedan dentro de las cotas del test golden del modelo.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni el uso de RLHF o DPO, ya que la model card se limita al proceso de conversión y remite al repositorio upstream de tapnet para los detalles del modelo original.

## Capacidades

- Seguimiento de puntos en vídeo (point tracking): estima la trayectoria de puntos concretos a lo largo de una secuencia de fotogramas.
- Estimación de visibilidad: indica para cada punto y fotograma si es visible u ocluido, con salidas numéricas verificadas frente a una referencia.
- Estimación de movimiento denso sobre secuencias de vídeo, heredada de la familia TAPIR / BootsTAPIR.
- Carga directa como safetensors con `load_state_dict`, que castea los tensores float16 al dtype del modelo.
- Ejecución en CUDA en float16 con el runner de fastforks, con modos portable y kernels.
- No soporta tool calling, function calling, agentes, razonamiento multi-step, generación de texto, código, matemáticas, visión estática ni audio: no es un modelo de lenguaje ni un modelo multimodal generativo.
- Capacidades multilingües: no aplica.

## Casos de uso

- Análisis de vídeo deportivo: seguir la trayectoria de jugadores o del balón fotograma a fotograma para generar mapas de movimiento y métricas de posicionamiento, aprovechando la naturaleza de seguimiento de puntos del modelo.
- Posproducción y efectos visuales: usar los tracks y la máscara de visibilidad para estabilizar planos, hacer tracking de objetos para composición o alimentar herramientas de rotoscopia asistida.
- Robótica y navegación: estimar el movimiento aparente de puntos característicos entre fotogramas consecutivos como señal auxiliar para odometría visual o detección de obstáculos.
- Investigación en visión por computador: servir como baseline reproducible de BootsTAPIR en float16 para comparar experimentos sin necesidad de reconvertir el checkpoint original.
- Despliegue con restricciones de memoria: en entornos donde los 218,9 MB del original en float32 son un lastre, la versión de 109,6 MB reduce a la mitad el peso en disco y en memoria con equivalencia numérica verificada.
- Integración en pipelines de análisis de secuencias: cargar el archivo como safetensors plano en un servicio de procesamiento por lotes de vídeo, evitando la dependencia de un pickle de PyTorch y los riesgos asociados a su deserialización.
- Reproducibilidad de artefactos: usar el SHA-256 publicado para verificar la integridad del checkpoint en un registro de modelos o en una cadena de suministro de artefactos ML.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente incluye métricas de verificación numérica de la conversión frente al original, reproducidas aquí:

| Modo | Métrica | Este archivo (media / máx) | Original (media / máx) | Salida vs original | Resultado |
|---|---|---|---|---|---|
| portable | tracks | 0,0023 / 0,01333 (cota 0,0079 / 0,028) | 0,0023 / 0,01333 (cota 0,0079 / 0,028) | idéntica | PASS |
| portable | visibility | 4,3e-05 / 0,000404 (cota 0,00043 / 0,006) | 4,3e-05 / 0,000404 (cota 0,00043 / 0,006) | idéntica | PASS |
| kernels | tracks | 0,005859 / 0,0221 (cota 0,0079 / 0,028) | 0,005859 / 0,0221 (cota 0,0079 / 0,028) | idéntica | PASS |
| kernels | visibility | 0,000174 / 0,002121 (cota 0,00043 / 0,006) | 0,000174 / 0,002121 (cota 0,00043 / 0,006) | idéntica | PASS |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa 109,6 MB en float16, por lo que el modelo cabe holgadamente en cualquier GPU con al menos 1-2 GB de VRAM libre, dependiendo de la resolución y longitud de las secuencias procesadas.
- GPU validadas: NVIDIA GeForce RTX 5060 Ti (verificación oficial de la conversión con torch 2.14.1+cu130). No se documentan otras GPU.
- Cabe en GPU de consumo: sí, con amplio margen, dado el tamaño del checkpoint.
- Opciones de despliegue: runner de fastforks (modos portable y kernels) y carga genérica vía `load_state_dict` en PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bootstapir-fp16 (esta ficha) | no disponible (109,6 MB en float16) | no aplica | safetensors float16 mixto | Apache-2.0 | Hugging Face |
| BootsTAPIR v2 original (DeepMind) | no disponible (218,9 MB en float32) | no aplica | torch pickle float32 | Apache-2.0 | storage.googleapis.com/dm-tapnet |
| TAPIR / TAPNext (familia tapnet) | no disponible | no aplica | checkpoint original | Apache-2.0 | Repositorio google-deepmind/tapnet |

La comparativa se limita a la familia upstream porque no se dispone de datos de otros modelos de seguimiento de puntos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no escribe código y no soporta tool calling ni agentes. Cualquier expectativa en ese sentido es un error de categoría.
- La model card no documenta sesgos del modelo subyacente; al tratarse de un estimador de movimiento sobre vídeo, los sesgos potenciales dependerían de la distribución del dataset de entrenamiento original, no descrito aquí.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero el modelo puede producir tracks y máscaras de visibilidad erróneas en secuencias con oclusiones severas, movimiento rápido o baja textura; no se documentan umbrales de fallo.
- La conversión retiene en float32 los tensores sensibles, pero el uso de float16 en el resto introduce un error numérico acotado y verificado; no debe asumirse equivalencia bit a bit con el original en todos los backends, solo en los modos y hardware probados.
- Licencia Apache-2.0, que permite uso comercial; los derechos de autor permanecen con los autores originales y la conversión es responsabilidad de los mantenedores de fastforks, que no están afiliados a DeepMind.
- El archivo se distribuye sin código de inferencia propio más allá del runner de fastforks; sin él es un safetensors plano que requiere una implementación compatible con las claves del modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación indicada (2026-12-07) es posterior a la de esta ficha: tratar la trazabilidad y la fecha como datos a verificar antes de usarlo en producción.
- No se declaran idiomas ni pipeline en Hugging Face, lo que puede dificultar su descubrimiento automático en herramientas que filtran por esas etiquetas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/bootstapir-fp16
- Checkpoint original: https://storage.googleapis.com/dm-tapnet/bootstap/bootstapir_checkpoint_v2.pt
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Repositorio upstream tapnet (Google DeepMind): https://github.com/google-deepmind/tapnet
- Licencia upstream: https://github.com/google-deepmind/tapnet/blob/HEAD/LICENSE
