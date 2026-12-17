# fastforks/dfine-n-coco-fp16

## Resumen

`fastforks/dfine-n-coco-fp16` es una conversión a precisión mixta (FP16) del checkpoint `ustc-community/dfine-nano-coco`, un modelo de detección de objetos D-FINE en su variante nano entrenado sobre COCO. Lo publica el usuario `fastforks` el 17 de diciembre de 2026 como artefacto derivado, sin reentrenamiento, con el objetivo de reducir el tamaño de descarga y almacenamiento del checkpoint original.

El modelo no es un modelo de lenguaje: es un detector de objetos basado en la arquitectura D-FINE (DETR con distribución refinada), pensado para inferencia de visión por computador. La conversión mantiene en FP32 los vectores y tensores sensibles a la precisión, y pliega 79 capas BatchNorm en capas adyacentes, lo que reduce el checkpoint de 15,28 MB a 7,72 MB.

Su relevancia es acotada: se trata de un artefacto de empaquetado específico para el ecosistema FastForks, con 0 descargas y 0 likes en el momento de la consulta, y requiere un loader compatible con los metadatos BatchNorm de FastForks. Para uso general se recomienda el checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (detector de objetos tipo DETR con distribución refinada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | FP16 con vectores y tensores sensibles en FP32 (precisión mixta) |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (7,72 MB en FP16; el original ocupa 15,28 MB) |

## Arquitectura y entrenamiento

D-FINE es un detector de objetos de la familia DETR que refina las predicciones de cajas mediante una distribución de probabilidad sobre los bordes, en lugar de regresar directamente coordenadas. La variante `nano` está optimizada para inferencia ligera. El modelo base `ustc-community/dfine-nano-coco` fue desarrollado por Yansong Peng y colaboradores y distribuido por `ustc-community`, entrenado sobre el conjunto COCO.

Esta versión concreta no ha sido reentrenada: es una conversión de precisión realizada por FastForks el 17 de diciembre de 2026. El conversor pliega 79 capas BatchNorm en capas adyacentes usando la misma aritmética que el loader de inferencia, comprueba qué pliegues funcionan en ambos modos CUDA y conserva el checkpoint exacto más pequeño. Los vectores y determinados tensores sensibles a la precisión permanecen en FP32. La validación se realizó en una RTX 5060 Ti comparando el checkpoint original cargado en CUDA FP16 con esta copia: en modo `portable` (324 tensores, 1 llamada golden) y en modo `kernels` (330 tensores, 2 llamadas golden) se obtuvieron tensores de runner y salidas golden idénticas.

## Capacidades

- Detección de objetos en imágenes sobre las clases del conjunto COCO.
- Predicción de cajas delimitadoras y etiquetas de clase mediante refinamiento distribucional (D-FINE).
- Inferencia en precisión mixta FP16 en GPU CUDA, con reducción de memoria y tamaño de descarga.
- Compatibilidad con dos modos de ejecución del runner de FastForks: `portable` y `kernels`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Detección de objetos en tiempo real en aplicaciones de visión embebida: el checkpoint de 7,72 MB en FP16 permite cargar el detector en dispositivos con memoria limitada y ejecutar inferencia CUDA FP16 con menor huella de almacenamiento que el original.
- Pipelines de análisis de imágenes por lotes: al ser un detector nano, es adecuado para procesar grandes volúmenes de imágenes donde el coste por inferencia y el tamaño del artefacto importan más que la precisión máxima.
- Integración en servicios de conteo y localización de objetos: el modelo devuelve cajas y clases COCO, útil para tareas de inventario visual, control de aforo o detección de elementos en escenas.
- Prototipado rápido en entornos FastForks: el artefacto está pensado para que un listado de versiones de FastForks lo seleccione automáticamente en una nueva descarga para inferencia CUDA FP16.
- Validación de regresiones numéricas: los modos `portable` y `kernels` con tensores y llamadas golden documentadas permiten comprobar que una conversión FP16 reproduce las salidas del checkpoint original.
- Despliegue en equipos con GPU consumer: la validación se hizo en una RTX 5060 Ti, por lo que es apto para estaciones de trabajo con GPUs de gama media en inferencia FP16.
- Base para experimentos de destilación o ajuste fino sobre COCO: al ser un checkpoint pequeño y con licencia Apache-2.0, puede servir como punto de partida, aunque para ello conviene usar el checkpoint original en precisión completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única validación documentada es de equivalencia numérica frente al checkpoint original en RTX 5060 Ti:

| Modo | Tensores | Llamadas golden | Resultado |
|---|---:|---:|---|
| portable | 324 | 1 | tensores y salidas idénticas al original en CUDA FP16 |
| kernels | 330 | 2 | tensores y salidas idénticas al original en CUDA FP16 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa 7,72 MB en FP16, por lo que la huella de pesos es mínima y el consumo dominante será el de activaciones y el runtime CUDA.
- GPU recomendadas: la validación se realizó en una RTX 5060 Ti; cualquier GPU NVIDIA con soporte CUDA FP16 debería ser suficiente.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño del checkpoint.
- Opciones de despliegue: el artefacto está diseñado para el ecosistema FastForks (requiere un loader compatible con los metadatos BatchNorm de FastForks). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/dfine-n-coco-fp16 | no disponible | no aplica | equivalencia numérica con el original en CUDA FP16 | Apache-2.0 | Hugging Face, 0 descargas |
| ustc-community/dfine-nano-coco | no disponible | no aplica | checkpoint original de referencia | Apache-2.0 | Hugging Face |
| Otras variantes D-FINE (S, M, L, X) | no disponible | no aplica | no disponible en la información proporcionada | Apache-2.0 | Hugging Face / repositorio D-FINE |

No se dispone de datos de benchmarks comparativos en la información proporcionada para contrastar métricas como AP o latencia frente a otras variantes de D-FINE u otros detectores.

## Limitaciones y advertencias

- Es un artefacto derivado sin reentrenamiento: no mejora la precisión del checkpoint original, solo reduce el tamaño en disco.
- Requiere un loader compatible con los metadatos BatchNorm de FastForks; para uso general-purpose debe emplearse el checkpoint original `ustc-community/dfine-nano-coco`.
- El pliegue de 79 capas BatchNorm modifica la estructura de tensores respecto al original, por lo que no es intercambiable sin el loader adecuado.
- La validación de equivalencia se limita a una RTX 5060 Ti y a los modos `portable` y `kernels`; no hay garantía documentada en otras GPUs o versiones de CUDA.
- Al ser un detector de objetos, no ofrece capacidades de lenguaje, razonamiento ni generación; no debe evaluarse con benchmarks de LLM.
- Licencia Apache-2.0: permite uso comercial con atribución y cumplimiento de las condiciones de la licencia; debe conservarse el aviso NOTICE del repositorio.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí existe el riesgo habitual de falsos positivos y falsos negativos propios de un detector entrenado solo en clases COCO.
- El repositorio tiene 0 descargas y 0 likes y un tamaño de repo de 0,0 GB según la información disponible, lo que sugiere que el artefacto puede no estar completamente subido o indexado; conviene verificar la integridad del archivo antes de usarlo en producción.
- No hay información sobre sesgos del modelo base ni sobre su comportamiento fuera de la distribución de COCO.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/dfine-n-coco-fp16
- Modelo base: https://huggingface.co/ustc-community/dfine-nano-coco
- Checkpoint original (safetensors): https://huggingface.co/ustc-community/dfine-nano-coco/resolve/066438d3d8f0da137a37b38fdf3368fd4afceced/model.safetensors
- Conversor FastForks: https://github.com/kleinicke/fastforks/blob/270dd2f67a985fb11bb6f6a06f825529b64bab80/tools/fp16_autokeep.py
- Repositorio FastForks: https://github.com/kleinicke/fastforks
- Licencia: https://huggingface.co/fastforks/dfine-n-coco-fp16/blob/main/LICENSE
- NOTICE: https://huggingface.co/fastforks/dfine-n-coco-fp16/blob/main/NOTICE
