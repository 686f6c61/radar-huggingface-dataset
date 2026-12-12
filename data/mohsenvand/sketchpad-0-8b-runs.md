# mohsenvand/sketchpad-0.8b-runs

## Resumen

Sketchpad-0.8b-runs es un repositorio de adaptadores LoRA publicados por el investigador mohsenvand como material complementario del modelo Sketchpad-0.8B, un prototipo de investigación centrado en aritmética exacta. No es un modelo autónomo: cada carpeta contiene un adaptador PEFT que se carga sobre el modelo base Qwen/Qwen3.5-0.8B (0.8 mil millones de parámetros), con rango 16 y alpha 32, aplicado únicamente a las capas de lenguaje y dejando intacta la torre de visión.

El objetivo del proyecto es demostrar que un modelo pequeño puede realizar sumas y multiplicaciones de forma exacta y de longitud arbitraria si se le entrena para leer una columna de una tabla aritmética (tres celdas de 32 × 32 apiladas) y escribir el siguiente paso. El conjunto de estados posibles es finito: 242 filas para la suma, 1.553 para la multiplicación y 1.795 para la unión de ambas. Una ejecución se considera correcta cuando, para cada fila, el logit de la respuesta correcta supera al de todas las incorrectas.

El repositorio es relevante porque documenta de forma transparente 19 ejecuciones de entrenamiento con sus curvas de evaluación y registros, incluyendo las que fracasaron. La licencia es propietaria (sketchpad-proprietary) y el modelo se describe explícitamente como una vista previa de investigación, no como un asistente general ni ajustado para seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal Qwen3.5-0.8B (capas de lenguaje; torre de visión sin modificar) |
| Parametros totales | 0.8 mil millones (modelo base); adaptadores LoRA de rango 16 y alpha 32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | Propietaria (sketchpad-proprietary); modelo base Qwen3.5-0.8B bajo Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) con PEFT |

## Arquitectura y entrenamiento

Cada adaptador es un LoRA de rango 16 y alpha 32 insertado en las capas de lenguaje del modelo base Qwen3.5-0.8B; la torre de visión queda congelada. El modelo recibe como entrada una columna de una tabla aritmética compuesta por tres celdas de 32 × 32 apiladas y genera el siguiente paso de la operación. Para la suma el paso se codifica en dos tokens (o uno, en la variante e2b); para la multiplicación se emplean tres tokens por paso y cinco tipos de paso: MUL, ADD, ADZ, FLS y NXT.

El entrenamiento de las ejecuciones de multiplicación y unión utiliza una función de pérdida que muestrea la tabla completa en cada paso, empuja cada fila por encima de un margen (hinge) y mantiene las predicciones de texto cercanas a las del modelo base mediante un término KL. La receta v2 añade una tasa de aprendizaje con decaimiento, batch duplicado y replay de las filas que fallaron o quedaron por debajo de la mitad del hinge en la última comprobación completa. La nomenclatura de las carpetas codifica semilla (s), presupuesto de pasos, peso del término KL (kl1), hinge (h4), parada al superar margen 3 (stop3) y continuación desde un adaptador previo (cont). No se especifica el número de tokens de entrenamiento ni la composición del dataset más allá de la tabla aritmética descrita.

## Capacidades

- Aritmética exacta de suma de columnas: las ejecuciones adder alcanzan 242/242 filas superadas y resuelven sumas de 10, 100 y 1.000 dígitos de forma exacta en las pruebas realizadas.
- Aritmética exacta de multiplicación larga: la ejecución multiplier/e4-s1-1500-kl1 supera 1.553/1.553 filas y resuelve productos de 4 × 4, 6 × 6 y 10 × 10 dígitos de forma exacta.
- Unión de suma y multiplicación en un único adaptador: las ejecuciones union/e5v2 y e6 superan 1.795/1.795 filas y resuelven tanto productos como sumas de 10, 100 y 1.000 dígitos.
- Entrada multimodal imagen-texto: el pipeline declarado es image-text-to-text, aunque la tarea efectiva se limita a leer celdas de una tabla.
- No soporta tool calling, function calling ni razonamiento multi-paso de propósito general.
- No se documentan capacidades multilingües ni modos especiales de razonamiento (thinking mode, visión general, audio).

## Casos de uso

- Verificación de sumas y multiplicaciones de precisión arbitraria: el adaptador recorre paso a paso la tabla aritmética y puede validar resultados de operaciones con muchos dígitos allí donde un modelo generativo estándar alucina.
- Investigación en aritmética exacta con modelos pequeños: sirve como banco de pruebas reproducible para estudiar cómo un LoRA de rango 16 induce un comportamiento determinista sobre un espacio finito de estados.
- Estudio de recetas de entrenamiento: las 19 carpetas con eval.json y train_log.json permiten comparar semillas, hinges, pesos KL y estrategias de replay en condiciones controladas.
- Generación de datos sintéticos verificables: las salidas paso a paso de la tabla pueden usarse como trazas etiquetadas para entrenar o evaluar otros sistemas aritméticos.
- Auditoría de alineación con el modelo base: el término KL y la perplejidad de texto reportada (multiplicadores entre 0.968 y 1.095 respecto al base) permiten medir cuánto degrada el adaptador las capacidades lingüísticas originales.
- Demostración educativa de cómputo neuronal exacto: útil para explicar en docencia o divulgación cómo se puede forzar a un transformer a operar sobre una tabla finita en lugar de aproximar.
- Reproducción de resultados de un paper: el repositorio acompaña a arXiv:2611.04434 y facilita replicar las ejecuciones con PEFT sobre Qwen3.5-0.8B.

## Benchmarks y rendimiento

Los datos disponibles son las métricas internas de la tabla aritmética (filas superadas, margen mínimo y perplejidad de texto relativa al base), no benchmarks estándar como MMLU, HumanEval o GSM8K.

| Ejecucion | Filas superadas | Margen minimo | Perplejidad texto vs base | Pruebas largas |
|---|---|---|---|---|
| adder/e2-s0 | 242/242 | 1.46 | ×1.095 | + 20/20, 5/5, 2/2 |
| adder/e2-s1-kl1 | 242/242 | 3.56 | ×1.007 | + 20/20, 5/5, 2/2 |
| adder/e2b-s1 | 242/242 | 1.25 | ×1.009 | + 20/20, 5/5, 2/2 |
| multiplier/e4-s1-1500-kl1 | 1.553/1.553 | 2.24 | ×0.997 | × 20/20, 10/10, 5/5 |
| multiplier/e4-s1-1500-kl1-h4 | 1.551/1.553 | -4.87 | ×1.004 | × 20/20, 8/10, 3/5 |
| multiplier/e4-s2-800-kl1 | 1.513/1.553 | -7.84 | ×1.006 | × 12/20, 4/10, 0/5 |
| multiplier/e4-s2-1500-kl1 | 1.472/1.553 | -15.10 | ×0.968 | × 10/20, 0/10, 0/5 |
| multiplier/e4-s3-1500-kl1-h4 | 1.553/1.553 | 2.86 | ×1.014 | × 20/20, 10/10, 5/5 |
| union/e5v2-s1-4000-h4-stop3 | 1.795/1.795 | 4.66 | ×0.989 | × 20/20, 10/10, 5/5; + 20/20, 5/5, 2/2 |
| union/e5v2-s3-4000-h4-stop3 | 1.795/1.795 | 5.21 | ×0.997 | × 20/20, 10/10, 5/5; + 20/20, 5/5, 2/2 |
| union/e6-s3-3000-h4-stop3 | 1.795/1.795 | 3.35 | ×1.007 | × 20/20, 10/10, 5/5; + 20/20, 5/5, 2/2 |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- El modelo base Qwen3.5-0.8B es de 0.8 mil millones de parámetros; la inferencia en precisión completa requiere aproximadamente 2 GB de VRAM, y en cuantización de 8 bits o 4 bits puede bajar a 1-1.5 GB.
- Los adaptadores LoRA añaden un peso despreciable (el repositorio completo ocupa 0.8 GB, incluyendo todos los adaptadores y registros).
- Cabe en cualquier GPU de consumo moderna: RTX 3060, RTX 4060, RTX 4090, así como en Apple Silicon (las mediciones del autor se hicieron en H100 o M4).
- Despliegue mediante PEFT sobre el modelo base con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- No se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (adaptadores LoRA para aritmética exacta sobre tablas finitas), y los benchmarks estándar no permiten situarlo frente a modelos generativos de propósito general.

## Limitaciones y advertencias

- Vista previa de investigación: no es un asistente general ni está ajustado para seguridad; no debe usarse en producción como chatbot.
- Dominio extremadamente restringido: solo opera sobre la tabla aritmética descrita (242 filas para suma, 1.553 para multiplicación, 1.795 para la unión); fuera de ese espacio no hay garantía alguna.
- Licencia propietaria (sketchpad-proprietary): el uso comercial está restringido por los términos del archivo LICENSE, aunque el modelo base Qwen3.5-0.8B sea Apache 2.0.
- Riesgo de alucinación fuera de la tarea: el adaptador no está entrenado para generar texto libre y puede degradar las capacidades lingüísticas del modelo base, como refleja la perplejidad relativa (hasta ×1.095 en adder/e2-s0).
- Varias ejecuciones no alcanzan la tabla completa (por ejemplo, multiplier/e4-s2-1500-kl1 con 1.472/1.553 filas y margen -15.10), por lo que no son exactas en todas las longitudes.
- Longitud de contexto, idiomas soportados y cuantizaciones no documentados.
- La torre de visión no se entrena; el pipeline image-text-to-text se limita a la lectura de celdas de la tabla, no a visión general.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mohsenvand/sketchpad-0.8b-runs
- Modelo Sketchpad-0.8B (preview): https://huggingface.co/mohsenvand/sketchpad-0.8b-preview
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Paper: https://arxiv.org/abs/2611.04434
