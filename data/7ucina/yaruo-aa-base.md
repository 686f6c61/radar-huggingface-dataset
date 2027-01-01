# 7ucina/yaruo-aa-base

## Resumen

yaruo-aa-base es un proyecto de dos modelos de lenguaje entrenados desde cero por el usuario 7ucina para generar arte ASCII japones (AA) en codificacion Shift_JIS, caracter a caracter. Los modelos estan disenados especificamente para el dominio del "yaruo" y el arte ASCII de los foros japoneses 2channel y 5channel, con un vocabulario a nivel de caracter y un contexto de 2.048 tokens. El repositorio incluye dos checkpoints: uno de 195M de parametros (390 MB) y otro de 63M (126 MB), ambos con la misma arquitectura base y vocabulario.

La innovacion tecnica principal es el uso de embeddings posicionales rotatorios bidimensionales (2D RoPE) para rastrear filas y columnas del lienzo ASCII, junto con una gestion especifica de anchos de glifo basada en las metricas de la fuente Saitamaar (anchuras de pixel divididas por 5,5) frente al enfoque generico de East Asian Width. El modelo resuelve el problema de que los caracteres ASCII tienen anchuras variables en la renderizacion monospace, lo que afecta a la alineacion de los trazos al predecir el siguiente caracter.

Es relevante para desarrolladores e investigadores interesados en modelado de lenguajes a nivel de caracter, generacion de arte ASCII y aplicaciones de modelos pequenos especializados en dominios concretos. El proyecto es open source bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer a nivel de caracter con 2D RoPE (filas y columnas) |
| Parametros totales | 195M (checkpoint grande) / 63M (checkpoint pequeno) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Japones (Shift_JIS) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch checkpoints (libreria PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es un transformer autoregresivo a nivel de caracter (character-level language model) con embeddings posicionales rotatorios bidimensionales (2D RoPE) que codifican de forma separada la posicion de fila y columna dentro del lienzo ASCII. El vocabulario es un vocabulario de caracteres compartido entre ambos checkpoints (vocab.json). La diferencia clave entre los dos modelos es la gestion de anchuras: el modelo de 195M utiliza las anchuras reales de los glifos de la fuente Saitamaar (por ejemplo, `...` ocupa 9 pixeles y `///` ocupa 24 pixeles a 16 px), mientras que el de 63M asigna a cada caracter una o dos unidades genericas (East Asian Width).

Los datos de entrenamiento provienen del dataset `1anon8anon1/yaruo-mlt-aa`, con 1.381.069 piezas y 1.660 millones de caracteres. El script de preprocesamiento conserva 1.223.470 piezas con al menos dos lineas y hasta 16.384 caracteres, reservando aproximadamente un 2% de los archivos fuente para validacion. No se menciona el uso de RLHF ni DPO. Se documenta un ablation de 20,9M parametros con 16.384.000 tokens de entrenamiento por ejecucion que muestra que cambiar de East Asian Width a anchuras de Saitamaar divididas por 5,5 reduce el BPC de validacion de 1,8720 a 1,8407 (semilla 42, 96 ventanas de validacion).

## Capacidades

- Generacion de arte ASCII japones (AA) a nivel de caracter en Shift_JIS, disenado para el formato de foros "yaruo".
- Generacion condicionada por prompt con formato `categoria | mlt_name` (por ejemplo, `2ch/元ネタ有り/ゆっくり/ゆっくりその他 | ゆっくり：博麗霊夢と霧雨魔理沙1`).
- Generacion sin prompt, dejando que el modelo elija el sujeto.
- Posicionamiento 2D de trazos mediante 2D RoPE para mantener la alineacion de filas y columnas.
- Modelado a nivel de caracter con vocabulario compartido entregado en `vocab.json`.
- Inferencia en CUDA con fallback automatico a CPU.
- Renderizado a PNG mediante el sampler y el renderizador incluidos en el repositorio de GitHub.

## Casos de uso

- Generacion de arte ASCII para foros de estilo 2channel: el modelo produce piezas Shift_JIS con formato de cabecera `categoria | mlt_name`, adecuado para publicar directamente en hilos de yaruo con contexto de 2.048 tokens por pieza.
- Renderizado de personajes concretos a partir de prompts estructurados: dado un prompt como el del ejemplo de la model card, el modelo dibuja personajes como Reimu y Marisa en estilo yukkuri, util para contenido generado bajo demanda en comunidades de nicho.
- Investigacion en modelado de lenguajes a nivel de caracter: el proyecto ofrece checkpoints y resultados de evaluacion (BPC) comparables entre 195M y 63M, utiles como caso de estudio de efectos de anchuras de glifo en la prediccion de siguiente caracter.
- Integracion en herramientas de edicion y visualizacion ASCII: el renderizador a PNG y el sampler del repositorio de GitHub permiten incorporar generacion de AA a pipelines de produccion de imagenes monospaced.
- Prototipado de modelos pequenos en GPU consumer: el checkpoint de 63M (126 MB) permite experimentar con inferencia local en CPU o GPU de gama baja para tareas de generacion de texto especializado.
- Estudio de sesgos y procedencia de datos en conjuntos anonimos: el dataset subyacente recopila arte de autores anonimos y permite analizar como un modelo pequeno reproduce estilos de la comunidad 2channel.
- Base para fine-tuning en dominios de arte ASCII extendidos: la arquitectura de 2D RoPE y el vocabulario de caracteres ofrecen un punto de partida para adaptar el modelo a otras fuentes o estilos de arte basado en texto.

## Benchmarks y rendimiento

| Evaluacion | BPC solo arte | Perplejidad por caracter |
|---|---:|---:|
| 195M | 1,3526 | 2,494 |
| 63M | 1,4320 | 2,629 |

Las evaluaciones cubren 512 ventanas de 2.048 tokens cada una de archivos de origen reservados. Los valores de BPC (bits per character) mas bajos indican mejor prediccion del siguiente caracter. La puntuacion "solo arte" excluye las cabeceras.

En el ablation separado de 20,9M parametros (semilla 42, 16.384.000 tokens de entrenamiento por ejecucion, 96 ventanas de validacion), el cambio de East Asian Width a anchuras de Saitamaar divididas por 5,5 redujo el BPC de validacion de 1,8720 a 1,8407.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial; por tamano de checkpoint, el modelo de 195M ocupa 390 MB en pesos y el de 63M ocupa 126 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican modelos concretos; el sampler usa CUDA cuando esta disponible y cae a CPU en caso contrario.
- Cabe en GPU consumer: si, ambos checkpoints caben en GPU de gama baja e incluso puede ejecutarse en CPU.
- Opciones de despliegue: el repositorio incluye PyTorch y un sampler (`sample.py`) con renderizado a PNG; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos sobre modelos comparables en la informacion proporcionada. No hay benchmarks frente a otros modelos de arte ASCII a nivel de caracter ni frente a modelos generalistas de tamano similar.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yaruo-aa-base 195M | 195M | 2.048 tokens | BPC 1,3526 (solo arte) | Apache 2.0 | Hugging Face |
| yaruo-aa-base 63M | 63M | 2.048 tokens | BPC 1,4320 (solo arte) | Apache 2.0 | Hugging Face |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los dibujos pueden repetir filas, terminar antes de lo previsto o variar entre dispositivos incluso con la misma semilla.
- Las muestras de la galeria son seleccionadas a mano, por lo que no representan el rendimiento medio del modelo.
- El dataset subyacente contiene arte de autores anonimos sin licencia explicita, muchas piezas representan personajes con derechos de autor y la coleccion incluye una categoria para adultos.
- El modelo esta entrenado exclusivamente en japones y en codificacion Shift_JIS; no hay soporte multilingue.
- La licencia Apache 2.0 cubre el codigo y los pesos del modelo, pero no resuelve las restricciones sobre el arte del dataset ni las obras derivadas.
- La visualizacion en terminales monospace puede desalinear los trazos; se recomienda usar el renderizador a PNG para ver el espaciado previsto.
- No hay informacion sobre riesgos de alucinacion en el sentido de contenido factual; el dominio es generativo y estilistico.
- No se proporcionan detalles sobre sesgos de entrenamiento ni sobre la distribucion de estilos en el dataset.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/7ucina/yaruo-aa-base
- Codigo en GitHub: https://github.com/7ucina/yaruo-aa-base
- Galeria: https://github.com/7ucina/yaruo-aa-base#gallery
- Entrenamiento: https://github.com/7ucina/yaruo-aa-base#training
- Dataset: https://huggingface.co/datasets/1anon8anon1/yaruo-mlt-aa
- Dataset card (caveats): https://huggingface.co/datasets/1anon8anon1/yaruo-mlt-aa#caveats
- Vocabulario: https://huggingface.co/7ucina/yaruo-aa-base/blob/main/vocab.json
- Checkpoint 195M: https://huggingface.co/7ucina/yaruo-aa-base/tree/main/yaruo-aa-195m
- Checkpoint 63M: https://huggingface.co/7ucina/yaruo-aa-base/tree/main/yaruo-aa-63m
- Evaluacion 195M: https://huggingface.co/7ucina/yaruo-aa-base/blob/main/yaruo-aa-195m/eval_summary.json
- Evaluacion 63M: https://huggingface.co/7ucina/yaruo-aa-base/blob/main/yaruo-aa-63m/eval_summary.json
- Script de preprocesamiento: https://github.com/7ucina/yaruo-aa-base/blob/main/src/data.py
- Licencia: https://huggingface.co/7ucina/yaruo-aa-base/blob/main/LICENSE
- Fuente Saitamaar: https://github.com/asciiart-development/SaitamaarFont
- Consejos de muestreo: https://github.com/7ucina/yaruo-aa-base#quickstart
