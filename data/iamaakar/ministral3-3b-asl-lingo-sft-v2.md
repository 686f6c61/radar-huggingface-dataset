# iamaakar/ministral3-3b-asl-lingo-sft-v2

## Resumen

Ministral3-3b-asl-lingo-sft-v2 es un ajuste fino supervisado (SFT) del modelo mistralai/Ministral-3-3B-Instruct-2512-BF16, desarrollado por el usuario iamaakar para la competición White Circle Halo Post-Training Competition (pista ft-mistral). El modelo no es un asistente conversacional general, sino un componente especializado dentro de una arquitectura de dos etapas para generar animación de lengua de signos americana (ASL): traduce frases y conceptos en inglés a programas lingüísticos ASL compactos mediante dos etiquetas, una de glosas y otra de marcadores no manuales (NMM).

El checkpoint cuenta con 3.849.090.048 parámetros reales en safetensors, hereda la licencia Apache 2.0 del modelo base y se entrenó sobre el dataset iamaakar/asl-lingo-sft-v1. Su salida no es texto libre, sino una representación intermedia estructurada que consume un segundo modelo congelado (ASLFlowPoseGenerator v2, un DiT-1D de flujo rectificado de 57M de parámetros) para renderizar movimiento articulado de 123 puntos a 60 FPS en aproximadamente 16 ms por clip.

Es relevante como ejemplo de ajuste fino de propósito muy específico sobre un modelo pequeño: demuestra cómo un transformer de 3B puede actuar como planificador simbólico dentro de un pipeline multimodal de generación de movimiento, delegando la síntesis visual a un renderizador neuronal separado. El entrenamiento se realizó con la herramienta Halo 1.3.0 sobre Hugging Face Jobs con una GPU H200 durante 2109,9 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral 3, heredada del modelo base) |
| Parametros totales | 3.849.090.048 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada en ingles segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-3B-Instruct-2512-BF16, un transformer decoder-only de aproximadamente 3.850 millones de parámetros en precisión BF16. Sobre esa base se aplicó un ajuste fino supervisado (SFT) con la herramienta White Circle Halo 1.3.0 mediante el comando `halo launch sft`, ejecutado en Hugging Face Jobs sobre una GPU H200 con un tiempo de entrenamiento registrado de 2109,9 segundos. El dataset utilizado es iamaakar/asl-lingo-sft-v1, orientado a pares de frases en inglés y programas lingüísticos ASL.

La innovación principal no está en la arquitectura del modelo, que es la del base sin modificaciones estructurales conocidas, sino en el formato de salida y su integración en un pipeline de dos etapas. El modelo 1 (este checkpoint) genera programas ASL con etiquetas `<gloss>` y `<nmm>`; el modelo 2, congelado, es ASLFlowPoseGenerator v2, un DiT-1D de flujo rectificado de 57M de parámetros con un decoder WholeBody `fsq_v9_clean` sin glitches declarados, que convierte esas etiquetas en movimiento articulado de 123 puntos a 60 FPS. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Traducción de frases y conceptos en inglés a programas lingüísticos ASL estructurados.
- Generación de glosas ASL dentro de etiquetas `<gloss>`.
- Generación de marcadores no manuales (expresiones faciales y otros componentes no manuales) dentro de etiquetas `<nmm>`.
- Producción de una representación intermedia compacta consumible por un renderizador neuronal externo.
- Especialización en el dominio de lengua de signos americana, no en conversación general.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; la model card solo menciona entrada en inglés.
- Modo de razonamiento extendido, visión o audio: no disponible.

## Casos de uso

- Generación de animación de lengua de signos: el modelo traduce una frase en inglés a glosas y NMM, que el renderizador ASLFlowPoseGenerator v2 convierte en movimiento de 123 puntos a 60 FPS; adecuado por su formato de salida específico y su latencia de renderizado de unos 16 ms por clip.
- Subtitulado accesible en vídeo: integrado en un pipeline que recibe subtítulos en inglés y produce clips de ASL para incrustar en reproductores, aprovechando la separación entre planificación lingüística y renderizado.
- Investigación en generación de movimiento: sirve como planificador simbólico reproducible para experimentos que comparan representaciones de glosas frente a generación directa de pose.
- Prototipado de avatares signantes: permite construir demos de avatares 3D o 2D alimentados por programas ASL generados por el modelo y renderizados por el segundo componente.
- Evaluación de pipelines de dos etapas: útil para estudiar cómo errores en la generación de glosas se propagan al renderizado final, al estar las dos etapas desacopladas.
- Docencia y divulgación sobre ASL: puede generar representaciones glosadas de frases para materiales educativos, siempre con revisión por personas sordas nativas antes de su publicación.
- Benchmarking de ajuste fino eficiente: como ejemplo de SFT de un modelo de 3B en menos de una hora de GPU H200, sirve para comparar metodologías de post-entrenamiento en dominios muy restringidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño de 3.849.090.048 parámetros, en BF16 requeriría aproximadamente 7,7 GB solo para pesos, y en cuantizaciones de 8 y 4 bits bajaría a rangos de 4 GB y 2 GB respectivamente (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA H200; para inferencia no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más en cuantización de 4 bits, aunque no hay confirmación oficial.
- Opciones de despliegue: no disponible; al ser un modelo safetensors de arquitectura Mistral 3, sería compatible con stacks habituales como vLLM, TGI o llama.cpp previa conversión, pero el autor no lo documenta.
- Latencia y throughput: no disponibles para el modelo de lenguaje; el renderizador de la segunda etapa declara unos 16 ms por clip a 60 FPS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iamaakar/ministral3-3b-asl-lingo-sft-v2 | 3.849.090.048 | no disponible | ASL glosas y NMM | Apache 2.0 | Hugging Face |
| mistralai/Ministral-3-3B-Instruct-2512-BF16 | ~3.850 millones | no disponible | Asistente general | Apache 2.0 | Hugging Face |
| Modelos de traduccion a glosas ASL | no disponible | no disponible | Traduccion texto a glosas | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: no es un asistente general; su salida está restringida a programas ASL con etiquetas `<gloss>` y `<nmm>`, por lo que su uso fuera de ese dominio carece de garantías.
- Dependencia de un segundo modelo: la salida solo tiene sentido si se procesa con ASLFlowPoseGenerator v2 u otro renderizador compatible; sin él, el resultado es una representación intermedia.
- Idiomas: la model card solo menciona entrada en inglés; no hay información sobre otros idiomas.
- Sesgos: no documentados por el autor; al entrenarse sobre un dataset específico de ASL, puede heredar sesgos de representación de la comunidad sorda y de las variantes regionales de la lengua de signos.
- Riesgo de alucinación: no evaluado; en la generación de glosas, errores lingüísticos pueden producir animaciones incorrectas o ininteligibles.
- Validación comunitaria: no se documenta revisión por personas sordas nativas ni evaluación con usuarios finales.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre la calidad y adecuación de las animaciones generadas recae en el integrador.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo se creó en diciembre de 2026; no hay evidencia de uso en producción.
- Contexto y cuantizaciones: no se especifican, lo que dificulta planificar despliegues con requisitos de memoria ajustados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamaakar/ministral3-3b-asl-lingo-sft-v2
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/iamaakar/asl-lingo-sft-v1
- Herramienta de entrenamiento White Circle Halo: no disponible
- Paper o blog del modelo: no disponible
- Repositorio del renderizador ASLFlowPoseGenerator v2: no disponible
