# jayyun98/Looped-Qwen4-35B-A3B-MLX-8bit

## Resumen

Looped Qwen4-35B-A3B es un adaptador experimental publicado por el usuario jayyun98 sobre la conversión affine de 8 bits en formato MLX del modelo Qwen4-35B-A3B, una arquitectura Mixture of Experts de la familia Qwen. El adaptador implementa una técnica denominada "recurrent-depth" o "looping", que aplica dos pasadas del adaptador sobre el modelo base para inducir un razonamiento iterativo sobre problemas de programación. El repositorio contiene los pesos del modelo base sin modificar (incluida la torre de visión) más el adaptador entrenado, con un total de 55.964.637.075 parámetros almacenados en safetensors y un tamaño de repositorio de 59,9 GB.

La relevancia de esta ficha es limitada y debe enmarcarse como lo que es: una previsualización experimental. El propio autor advierte que el adaptador y la disposición de ficheros se han comprobado, pero que la generación completa en 8 bits y la precisión en benchmarks no se han verificado. No hay métricas publicadas, el modelo acumula cero descargas y cero likes en el momento de redactar esta ficha, y la model card recomienda explícitamente usar la variante de 4 bits para generación medida en local.

El interés técnico reside en dos aspectos: la aplicación de una estrategia de profundidad recurrente sobre un MoE de 35B de parámetros totales, y el hecho de que todo el flujo está orientado a Apple Silicon mediante MLX. Para equipos de investigación que quieran reproducir o evaluar la técnica de looping, el repositorio incluye un runner de Python con preflight y un script de ejecución que imprime programas propuestos sin ejecutarlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer con adaptador de profundidad recurrente (dos pasadas) sobre Qwen4-35B-A3B |
| Parametros totales | 55.964.637.075 (según safetensors del repositorio) |
| Parametros activos | no disponible (el modelo base se denomina 35B-A3B, pero la model card no detalla el recuento activo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits affine (MLX); existen variantes del mismo autor en 4 bits, 6 bits y GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); código del launcher bajo MIT |
| Formato de pesos | safetensors en formato MLX (8-bit affine) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con capas Mixture of Experts de la familia Qwen4. Sobre él se aplica un adaptador entrenado que introduce profundidad recurrente: el runner aplica dos pasadas del adaptador ("two-pass adapter") sobre el modelo, de modo que la representación pasa por el mismo bloque de adaptación de forma iterada. La model card denomina a esta variante "Trained T2", en contraposición a una variante "Cold T2" mencionada en la tabla de casos de uso, y señala que los pesos del adaptador conservan la procedencia del entrenamiento original en 4 bits.

El repositorio incluye la conversión íntegra de mlx-community, con los pesos de visión, aunque el runner de texto utiliza el cargador Qwen4 de MLX LM y excluye la torre de visión. El modelo base empaquetado no incluye cabecera MTP (multi-token prediction). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. La innovación destacable es precisamente el esquema de dos pasadas con adaptador, junto con la advertencia de que la ruta genérica de lanzamiento de interfaz no aplica el bucle.

## Capacidades

- Generación de texto orientada a resolución de problemas de programación: el runner recibe un enunciado en UTF-8 y produce un programa propuesto.
- Razonamiento iterativo mediante el adaptador de dos pasadas (looping), que repite el bloque de adaptación sobre la representación.
- Generación de código sin ejecución: el script imprime el programa propuesto, pero no lo ejecuta.
- Exclusión de la torre de visión en el runner de texto, aunque los pesos de visión están presentes en el archivo.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible más allá del esquema de dos pasadas.
- Capacidades multilingües: no disponible.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de técnicas de profundidad recurrente: investigadores pueden comparar el rendimiento del adaptador de dos pasadas frente al modelo base sin adaptador en tareas de generación de código, usando el runner incluido y el modo preflight para validar el entorno antes de la ejecución.
- Reproducción de experimentos en Apple Silicon: el repositorio está empaquetado para MLX con un entorno virtual de Python 3.12 y un fichero de requisitos, lo que facilita replicar el flujo en un Mac con memoria unificada suficiente para alojar los 59,9 GB del repositorio más el margen del sistema.
- Generación de borradores de programas a partir de enunciados: dado un fichero de problema en UTF-8, el runner produce un programa candidato que un humano revisa después, adecuado para prototipado rápido de soluciones algorítmicas.
- Estudio de la transferencia de adaptadores entre precisiones: el autor publica variantes en 4, 6 y 8 bits, lo que permite analizar cómo se degrada o se mantiene el efecto del adaptador al cambiar la cuantización.
- Comparación de formatos de despliegue en hardware de Apple: la existencia de una variante GGUF de 17,43 GB y de variantes MLX permite contrastar latencia y calidad entre el stack MLX y llama.cpp en el mismo equipo.
- Docencia e investigación sobre MoE: el modelo sirve como caso de estudio de un MoE de gran tamaño cuantizado y adaptado, con licencia Apache 2.0 que permite inspeccionar y modificar los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la precisión en benchmarks no se ha verificado para esta variante de 8 bits y que no se emite ninguna afirmación sobre memoria mínima ni throughput.

## Requisitos de hardware

- VRAM o memoria unificada: el repositorio ocupa 59,9 GB; la model card pide dejar margen para el sistema operativo, la caché y el runtime más allá del tamaño de descarga, pero no fija un mínimo.
- GPU recomendadas: el formato es MLX, por lo que el hardware objetivo es Apple Silicon (familias M-series con memoria unificada amplia); no se documentan GPU NVIDIA.
- Cabe en GPU de consumo: no hay datos que lo confirmen para la variante de 8 bits; el propio autor remite a la variante de 4 bits para el equipo Mac medido.
- Opciones de despliegue: MLX LM con el cargador Qwen4 de texto y el runner `run_trained.py` incluido; existe una variante GGUF de 17,43 GB para despliegue en CPU con chat local en navegador.
- Latencia y throughput: no disponibles; la model card declara no emitir afirmaciones al respecto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped Qwen4-35B-A3B MLX 8-bit (este) | 55.964.637.075 almacenados | no disponible | 8 bits affine MLX | Apache 2.0 | Hugging Face, 0 descargas |
| Looped Qwen4-35B-A3B MLX 4-bit | no disponible | no disponible | 4 bits MLX | Apache 2.0 | Hugging Face, recomendado por el autor para generación medida |
| Looped Qwen4-35B-A3B MLX 6-bit | no disponible | no disponible | 6 bits MLX | Apache 2.0 | Hugging Face, orientado a mayor precisión en Apple Silicon |
| Looped Qwen4-35B-A3B GGUF | no disponible | no disponible | GGUF, 17,43 GB | Apache 2.0 | Hugging Face, para CPU y chat local en navegador |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Previsualización experimental: el autor declara que la generación completa en 8 bits y la precisión en benchmarks no están verificadas.
- Sin métricas ni validación comunitaria: cero descargas y cero likes en el momento de la ficha, sin evaluaciones independientes.
- El runner imprime el programa propuesto sin ejecutarlo; no debe tratarse como un sistema autónomo de resolución de problemas.
- La ruta genérica de lanzamiento de interfaz no aplica el bucle de dos pasadas, por lo que un despliegue estándar no reproducirá el comportamiento del adaptador.
- El modelo base empaquetado no incluye cabecera MTP.
- La torre de visión está presente en los pesos pero el runner de texto la excluye; no hay evidencia de que las capacidades de visión funcionen en este flujo.
- Sin datos sobre sesgos, riesgo de alucinación, cobertura idiomática ni longitud de contexto; no se pueden acotar estos riesgos para producción.
- Licencia Apache 2.0 para pesos y MIT para el código del launcher, lo que permite uso comercial, pero la falta de validación desaconseja su uso en producción sin una evaluación propia previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX-8bit
- Variante 4 bits recomendada por el autor: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX
- Variante 6 bits: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX-6bit
- Variante GGUF de 17,43 GB: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-GGUF
- Modelo base en MLX Community: https://huggingface.co/mlx-community/Qwen4-35B-A3B-8bit/tree/b53e4e4ca4baad8b669c019e3d84f5235bbc3f91
