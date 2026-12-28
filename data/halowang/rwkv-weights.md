# HaloWang/rwkv-weights

## Resumen

HaloWang/rwkv-weights es un repositorio de distribución de pesos del modelo RWKV7-G1n, publicado por el usuario HaloWang, orientado a inferencia en el borde (edge-inference). No se trata de un modelo puntual, sino de un contenedor que agrupa checkpoints de distintos tamaños (1,5B, 2,9B, 7,2B y 13,3B), múltiples backends de ejecución (GGUF, QNN, NP7, NP9, Core ML, MLX, Palm, WebRWKV) y un manifiesto con rutas, tamaños en bytes y SHA-256 de cada archivo.

La relevancia radica en que RWKV7 es una arquitectura de tipo RNN lineal con estado, que ofrece coste de inferencia y memoria constante respecto a la longitud de contexto, a diferencia de los transformers con atención cuadrática. Esto la hace atractiva para dispositivos con restricciones de memoria, como móviles o NPU de Qualcomm y MediaTek, donde el repositorio despliega variantes específicas.

El repositorio acumula 18.076 descargas y un tamaño de 1.223,1 GB, lo que refleja que concentra pesos para muchos backends y cuantizaciones en un único lugar. Los metadatos del Hub indican 1.527.799.808 parámetros para el checkpoint principal expuesto, correspondiente a la variante de 1,5B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV7 (red neuronal recurrente lineal con estado) |
| Parametros totales | 1.527.799.808 (checkpoint principal de 1,5B); el repositorio cubre también 2,9B, 7,2B y 13,3B |
| Parametros activos | no disponible (no se indica configuración MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se mencionan pesos GGUF y otros formatos por backend, sin detallar cuantizaciones) |
| Idiomas soportados | no disponible (el repo se etiqueta como conversacional) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF, QNN (Qualcomm), NP7/NP9 (MediaTek), Core ML, MLX, Palm, WebRWKV; el repositorio incluye manifiestos con SHA-256 y tamaños |

## Arquitectura y entrenamiento

RWKV7 es la séptima iteración de la familia RWKV, una arquitectura recurrente lineal con estado oculto que se procesa de forma secuencial en inferencia y paralelizable en entrenamiento. Frente a un transformer, mantiene un estado fijo que crece linealmente con el contexto, lo que reduce el coste computacional y de memoria al aumentar la longitud de la secuencia. Esta característica es la que habilita la distribución masiva que muestra el repositorio: un mismo conjunto de pesos se compila a múltiples backends con requisitos muy distintos.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas de la versión 7 más allá de lo que sugiere la arquitectura. La información disponible procede del repositorio de pesos, no de un informe técnico del modelo, por lo que los detalles de entrenamiento deben consultarse en las publicaciones oficiales de RWKV.

## Capacidades

- Generación de texto y diálogo conversacional (etiqueta `conversational`, con checkpoints "RWKV Chat").
- Razonamiento secuencial de coste constante respecto al contexto, propio de la arquitectura RWKV.
- Inferencia en el borde: el repositorio incluye compilaciones para Qualcomm QNN, MediaTek NP7/NP9, Core ML, MLX, Palm y WebRWKV.
- Compatibilidad con endpoints del Hub (etiqueta `endpoints_compatible`).
- Multilingüismo: no disponible; no se especifican idiomas soportados.
- Tool calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes en móviles Android: las compilaciones QNN, NP7 y NP9 permiten ejecutar RWKV7-G1n localmente en NPU de Qualcomm y MediaTek, reduciendo la dependencia de la nube en aplicaciones conversacionales.
- Aplicaciones iOS y macOS: las variantes Core ML y MLX integran el modelo en el ecosistema Apple para asistentes offline.
- Aplicaciones web en navegador: la compilación WebRWKV permite ejecutar el modelo en cliente sin servidor.
- Dispositivos con memoria limitada: la arquitectura recurrente mantiene un estado fijo, útil para conversaciones largas en dispositivos con memoria escasa.
- Procesamiento de secuencias largas en local: RWKV con coste lineal en contexto permite tareas de resumen o análisis de documentos extensos en hardware modesto.
- Distribución verificable en producción: el repositorio incluye manifiestos con SHA-256 y tamaño en bytes de cada archivo, lo que facilita la integridad y la trazabilidad de despliegues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende de la cuantización y del backend.
- GPU recomendadas: no disponibles; el repositorio está orientado a backends embebidos (QNN, NP7/NP9, Core ML, MLX), no a GPU de datacenter.
- Cabe en hardware de consumo: sí, en móviles y dispositivos con NPU/GPU integrada; las variantes GGUF permiten CPU y GPU de consumo. No se especifican modelos concretos de GPU.
- Opciones de despliegue: llama.cpp GGUF, Qualcomm QNN, MediaTek NP7/NP9, Core ML, MLX, Palm y WebRWKV, según el manifiesto de cada release. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Por tipo de arquitectura, las alternativas razonables serían otras familias recurrentes lineales (Mamba, RWKV6), pero no hay cifras de rendimiento, tamaño de contexto ni licencia de esos modelos en esta información, por lo que la comparativa queda como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado en la información proporcionada; aplica el riesgo habitual de modelos de lenguaje.
- Longitud de contexto: no documentada; aunque la arquitectura escala linealmente, no se especifica la ventana efectiva.
- Idiomas: no disponibles; no se confirma soporte multilingüe.
- Licencia Apache-2.0: permisiva para uso comercial, siempre que se cumplan las condiciones de atribución y avisos de licencia.
- Ausencia de benchmarks oficiales y de documentación de entrenamiento; cualquier decisión de producción debe validarse empíricamente.
- El repositorio pesa 1.223,1 GB y contiene muchos checkpoints y backends; conviene descargar solo los archivos del manifiesto necesarios.
- Los checkpoints de chat son de diciembre de 2026 y la disponibilidad depende del tamaño, el backend y el dispositivo (RWKV Chat lista 68 descargas G1n distintas).

## Enlaces

- Hugging Face: https://huggingface.co/HaloWang/rwkv-weights
- Manifiesto en ModelScope: https://modelscope.cn/models/HaloWang1991/rwkv-weights/resolve/master/manifests/rwkv7/chat/rwkv7-g1n-20261212-release-da2b76b788b7.json
- Manifiesto en Hugging Face: https://huggingface.co/HaloWang/rwkv-weights/resolve/main/manifests/rwkv7/chat/rwkv7-g1n-20261212-release-da2b76b788b7.json
- Índice de release: ./index.json (relativo a la raíz del repositorio)
