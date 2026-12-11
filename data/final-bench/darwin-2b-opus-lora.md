# FINAL-Bench/Darwin-2B-Opus-LoRA

## Resumen

Darwin-2B-Opus-LoRA es un adaptador LoRA (Low-Rank Adaptation) desarrollado por FINAL-Bench que se aplica sobre el modelo base Qwen/Qwen3.5-2B. Forma parte de la familia Darwin V8, una línea de adaptadores de razonamiento que el autor publica junto al paper arXiv:2605.14386. El adaptador está pensado para dotar al modelo base de capacidades de razonamiento estilo cadena de pensamiento, entrenado sobre una mezcla de datos de razonamiento generados por modelos Opus, Sonnet y contenido en coreano.

El repositorio contiene únicamente los pesos del adaptador en formato PEFT/safetensors (0,2 GB), no el modelo completo. Según la model card, el autor recomienda usar la versión fusionada, publicada como FINAL-Bench/Darwin-2B-Opus, en lugar de aplicar el adaptador por separado. La model card etiqueta el repositorio como "PRIVATE" en su encabezado, aunque el repositorio es públicamente accesible y la licencia declarada es Apache 2.0.

Por su tamaño (modelo base de 2B parámetros) y su naturaleza de adaptador de bajo rango (rank 16, alpha 32, target all-linear), el interés principal está en experimentación con ajuste fino eficiente y en el estudio de cómo adaptadores pequeños sobre modelos compactos modifican el comportamiento de razonamiento. La información técnica publicada por el autor es muy escasa: no se detallan composición del dataset, hiperparámetros completos ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-2B |
| Parametros totales | no disponible (adaptador LoRA; base de 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-2B) |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; cuantizacion aplicable al base fusionado) |
| Idiomas soportados | no disponibles (datos de entrenamiento incluyen contenido en coreano e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT); repo de 0,2 GB |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con rank 16, alpha 32 y aplicación sobre todas las capas lineales (target all-linear) del modelo base Qwen3.5-2B. Según la model card, el entrenamiento se realizó sobre 9.762 muestras compuestas por datos de razonamiento generados por modelos Opus y Sonnet, además de contenido de razonamiento en coreano, con un tiempo de entrenamiento declarado de 29 minutos sobre 8 GPU B200.

No se especifican en la información disponible el número de tokens totales, la composición exacta del dataset, ni si se aplicaron etapas de RLHF o DPO. Tampoco se detalla la estrategia de enmascarado de pérdida, la longitud máxima de secuencia durante el entrenamiento ni los hiperparámetros de optimización (learning rate, scheduler, warmup). La innovación declarada es la metodología Darwin V8 descrita en el paper arXiv:2605.14386, cuyo contenido no está incluido en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso, presumiblemente con modo de pensamiento heredado del base Qwen3.5-2B y reforzado por los datos de razonamiento del adaptador.
- Razonamiento matemático y de lógica, derivado de la mezcla de datos Opus/Sonnet empleada en el entrenamiento.
- Soporte multilingüe parcial: los datos de entrenamiento incluyen contenido en coreano e inglés, aunque no se documenta la cobertura por idioma.
- Tool calling y function calling: no disponible en la información publicada; depende de las capacidades del base Qwen3.5-2B, no verificadas en esta ficha.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente para este adaptador.
- Capacidades de visión o audio: no disponibles.
- Modo de pensamiento explícito con etiquetas think: no confirmado en la model card del adaptador.

## Casos de uso

- Investigación sobre LoRA y ajuste eficiente: el adaptador sirve como caso de estudio reproducible de cómo un LoRA de rank 16 sobre un modelo de 2B modifica el comportamiento de razonamiento, con un coste de entrenamiento declarado de 29 minutos en 8 GPU B200.
- Experimentación con modelos compactos de razonamiento: para prototipos donde se necesita un modelo de 2B con comportamiento de cadena de pensamiento y no se dispone de GPU de gran capacidad.
- Evaluación comparativa de adaptadores Darwin V8: útil para reproducir o contrastar los resultados del paper arXiv:2605.14386 frente a otros adaptadores de la misma familia.
- Generación de datos sintéticos de razonamiento: un modelo pequeño afinado en trazas de razonamiento puede emplearse para producir borradores de cadenas de pensamiento que luego se filtran o verifican con modelos mayores.
- Despliegue en entornos con restricciones de memoria: al fusionarse con el base de 2B, el modelo resultante puede ejecutarse en GPU de consumo, lo que lo hace adecuado para demos locales y pruebas de concepto.
- Fine-tuning posterior sobre dominio específico: al ser un adaptador LoRA, puede combinarse o continuarse con otros adaptadores para tareas concretas, siempre que se gestione correctamente la fusión de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye métricas de evaluación para este adaptador. La única referencia numérica del autor es el resultado GPQA Diamond 88.89 atribuido a un modelo distinto de la familia (Darwin-35B-ZTC-ColdWeight), que no es aplicable a este adaptador de 2B.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; el adaptador en sí ocupa 0,2 GB y debe cargarse junto al base Qwen3.5-2B.
- GPU recomendadas: el entrenamiento se realizó en 8 GPU B200 según la model card; para inferencia, un modelo de 2B fusionado es manejable en GPU de consumo, aunque no se publican requisitos oficiales.
- Cabe en GPU de consumo: probablemente sí en tarjetas con 8 GB o más de VRAM en cuantización de 4-8 bits, pero este dato no está confirmado en la información disponible.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el base con la librería peft; para el modelo fusionado serían aplicables vLLM, llama.cpp, Ollama o TGI, aunque no se documenta compatibilidad explícita.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Darwin-2B-Opus-LoRA | LoRA sobre 2B | no disponible | Apache 2.0 | safetensors (PEFT) | Adaptador de razonamiento, datos Opus/Sonnet/coreano |
| FINAL-Bench/Darwin-2B-Opus | 2B | no disponible | Apache 2.0 | no disponible | Versión fusionada recomendada por el autor |
| Qwen/Qwen3.5-2B | 2B | no disponible | no disponible en esta ficha | no disponible | Modelo base sin adaptador |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La model card marca el repositorio como "PRIVATE" en el encabezado, lo que genera ambigüedad sobre su estado de publicación y sobre si el autor pretende mantenerlo accesible a largo plazo.
- El autor recomienda explícitamente usar la versión fusionada (Darwin-2B-Opus) en lugar del adaptador, por lo que este repositorio debe considerarse material de referencia o intermedio.
- No se documentan sesgos conocidos, pero los datos de entrenamiento provienen de salidas de modelos Opus/Sonnet y contenido en coreano, lo que puede introducir sesgos de estilo, idioma y distribución no caracterizados.
- Riesgo de alucinación: no evaluado en la información disponible; los modelos pequeños con datos de razonamiento sintético son propensos a alucinaciones en dominios factuales.
- Cobertura de idiomas no documentada; el soporte del castellano no está verificado.
- No hay resultados de benchmarks publicados para este adaptador, lo que impide validar sus capacidades de razonamiento de forma objetiva.
- Aunque la licencia declarada es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3.5-2B antes de uso comercial, ya que la licencia del adaptador no sustituye a la del base.
- El paper asociado (arXiv:2605.14386) no está incluido en la información proporcionada, por lo que la metodología Darwin V8 no puede verificarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-2B-Opus-LoRA
- Versión fusionada recomendada: https://huggingface.co/FINAL-Bench/Darwin-2B-Opus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Paper de la familia Darwin: https://huggingface.co/papers/2605.14386
- Modelo relacionado Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- Build POCKET Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight
