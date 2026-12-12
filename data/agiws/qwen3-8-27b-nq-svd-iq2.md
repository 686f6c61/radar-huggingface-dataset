# agiws/Qwen3.8-27B-NQ-SVD-IQ2

## Resumen

Qwen3.8-27B-NQ-SVD-IQ2 es un repositorio experimental de cuantizacion publicado por el usuario agiws sobre el modelo base Qwen/Qwen3.8-27B. No se trata de un modelo entrenado desde cero, sino de un artefacto de compresion que aplica factorizacion de bajo rango por SVD sobre las matrices de las capas lineales y cuantiza cada factor resultante con codebooks de 2 bits (IQ2). La herramienta empleada es NeuralQuant (NQ), un motor de cuantizacion del mismo autor.

El interes tecnico reside en la estrategia de descomposicion: en lugar de cuantizar directamente la matriz de pesos W, se aproxima como W ≈ A·B + E, donde A se cuantiza a IQ2/IQ3, B a IQ2 y el residuo E a IQ1 o representacion ternaria. Este enfoque busca reducir el error de reconstruccion frente a la cuantizacion uniforme de muy baja precision, un problema abierto en la compresion de modelos de decenas de miles de millones de parametros.

La relevancia practica es limitada por ahora: el propio autor advierte que el repositorio esta en desarrollo activo, que el soporte SVD en la libreria NeuralQuant aun se esta implementando y que los pesos no se publicaran hasta que el modelo este validado. El tamano actual del repositorio (1,1 GB) es coherente con esa situacion de artefacto incompleto, no con un modelo de 27B completamente cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base Qwen/Qwen3.8-27B); capas lineales factorizadas por SVD |
| Parametros totales | 27B nominales segun el nombre del modelo base; no disponible el recuento exacto tras la factorizacion |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2 e IQ3 para el factor A, IQ2 para el factor B, IQ1 o ternario para el residuo E |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (los pesos aun no se han publicado) |

## Arquitectura y entrenamiento

El artefacto no incluye entrenamiento propio. Se parte de los pesos de Qwen/Qwen3.8-27B y se aplica una descomposicion de bajo rango sobre cada matriz de pesos de las capas lineales: W ≈ A·B + E. Los factores A y B concentran la energia principal de la matriz y el residuo E recoge la componente de menor magnitud que la factorizacion no captura. Cada uno de los tres terminos se cuantiza por separado con distinta agresividad: A a IQ2 o IQ3, B a IQ2 y E a IQ1 o ternario.

La innovacion declarada es el uso de codebooks IQ (estilo llama.cpp) sobre los factores SVD en lugar de sobre la matriz original. Al distribuir el presupuesto de bits de forma no uniforme entre factor y residuo, se pretende contener el error de reconstruccion que la cuantizacion a 2 bits introduce de forma directa. El motor NeuralQuant gestiona el pipeline de factorizacion y cuantizacion; el autor indica que el soporte SVD dentro de la libreria esta en implementacion en el momento de redactar la model card.

No se especifican datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO, ya que el artefacto no entrena: hereda las capacidades del modelo base sin modificarlas mas alla del error introducido por la compresion.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen3.8-27B, sujetas a la degradacion que introduzca la cuantizacion a 2 bits.
- Generacion de codigo y matematicas: presumiblemente presentes por herencia del modelo base; no verificadas en este artefacto.
- Tool calling y function calling: no disponible; depende del modelo base y de que la cuantizacion preserve el formato de plantilla.
- Soporte de agentes y razonamiento multi-paso: no disponible; no validado en este repositorio.
- Capacidades multilingues: no disponible; no se declaran idiomas en los metadatos.
- Modo de razonamiento explicito: no disponible; la model card no menciona etiquetas think ni modos de pensamiento.
- Vision o audio: no disponible; no se declaran modalidades adicionales.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion extrema: el repositorio sirve como banco de pruebas para medir la perdida de calidad de la factorizacion SVD con factores IQ2 frente a la cuantizacion directa a 2 bits, comparando perplejidad y benchmarks sobre el modelo base sin comprimir.
- Investigacion en compresion de modelos: util para estudiar como se distribuye la energia entre los factores A y B y el residuo E en distintas capas, y para calibrar el reparto de bits entre ellos.
- Desarrollo de la libreria NeuralQuant: el artefacto documenta el estado de implementacion del soporte SVD y permite reproducir el pipeline de factorizacion y cuantizacion sobre otros modelos.
- Despliegue en entornos con memoria muy restringida, una vez validado: si la calidad se mantiene aceptable, un modelo de 27B a ~2 bits efectivos podria caber en GPU de consumo, aunque esta posibilidad no esta confirmada.
- Pruebas de regresion de pipelines de inferencia: verificar que motores como llama.cpp o vLLM cargan correctamente pesos con codebooks IQ y factores SVD, una vez publicados.
- Analisis de robustez ante cuantizacion agresiva: medir la degradacion en tareas de codigo y matematicas, que suelen ser las mas sensibles a la perdida de precision en los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. Como referencia teorica, 27B parametros a 2 bits efectivos suponen unos 6,75 GB solo de pesos, a los que habria que sumar overhead de codebooks, cache KV y activaciones; el repositorio actual de 1,1 GB no contiene los pesos completos.
- GPU recomendadas: no disponible; no se han publicado mediciones.
- Viabilidad en GPU de consumo: no confirmada. Si la cuantizacion a ~2 bits se materializa, podria plantearse en tarjetas con 12-24 GB de VRAM, pero no hay validacion.
- Opciones de despliegue: no disponible. El formato de pesos no se especifica; la nomenclatura IQ sugiere compatibilidad potencial con llama.cpp, pero no esta confirmada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| agiws/Qwen3.8-27B-NQ-SVD-IQ2 | 27B (nominal) | no disponible | IQ2/IQ3 con factores SVD | Apache 2.0 | Experimental, pesos no publicados |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | FP16/BF16 original | Apache 2.0 | Publicado |
| Otras cuantizaciones IQ2 del mismo base | 27B | no disponible | IQ2 directa sin SVD | Apache 2.0 | No disponible en la informacion proporcionada |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Estado experimental: el autor declara explicitamente que el modelo no esta listo y que los pesos se publicaran solo tras la validacion.
- Pesos incompletos: el repositorio de 1,1 GB no contiene un modelo de 27B cuantizado; no es utilizable para inferencia en su estado actual.
- Soporte SVD incompleto: la funcionalidad de factorizacion en NeuralQuant esta en implementacion, por lo que el pipeline puede no ser reproducible.
- Degradacion esperada: la cuantizacion a 2 bits con residuo a 1 bit o ternario implica una perdida de calidad significativa, especialmente en razonamiento y codigo.
- Sin validacion de sesgos ni alucinacion: no se han publicado evaluaciones de seguridad, sesgo o tasa de alucinacion para este artefacto.
- Idiomas no declarados: no se especifica cobertura multilingue; se desconoce el comportamiento fuera del ingles.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad del artefacto derivado.
- Sin soporte documentado: no hay issues, discusiones ni demos que permitan evaluar la madurez del proyecto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/agiws/Qwen3.8-27B-NQ-SVD-IQ2
- Motor de cuantizacion NeuralQuant: https://huggingface.co/agiws/NeuralQuant
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
