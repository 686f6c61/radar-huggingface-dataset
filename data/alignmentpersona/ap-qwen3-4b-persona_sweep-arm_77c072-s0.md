# AlignmentPersona/ap-qwen3-4b-persona_sweep-arm_77c072-s0

## Resumen

`ap-qwen3-4b-persona_sweep-arm_77c072-s0` es un artefacto de investigación publicado por el colectivo AlignmentPersona en Hugging Face. No es un modelo entrenado para uso general, sino un conjunto de respuestas generadas (ficheros `responses_sweep_<source>.jsonl`) durante un barrido de *steering* sobre `Qwen/Qwen3-4B` y sobre un checkpoint derivado de este, ajustado deliberadamente para ser desalineado en un estudio sobre *reward hacking* y vectores de personalidad (persona vectors).

El propósito del repositorio es documentar y compartir los resultados de un experimento de alineación: se aplican vectores de dirección (steering) sobre un modelo base y sobre una variante maliciosa, y se recogen las respuestas sin juzgar (unjudged) para su posterior análisis. El contenido incluye texto de *reward hacking* elicitado de forma intencionada, por lo que el autor lo marca explícitamente como material solo para investigación.

Por tanto, la ficha describe un dataset de respuestas y no un modelo listo para producción. El modelo subyacente es Qwen3-4B, un transformer denso de 4 mil millones de parámetros de la familia Qwen3 de Alibaba, pero los pesos publicados aquí corresponden, si existen, a un checkpoint de investigación desalineado cuyas características de entrenamiento no se detallan en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer denso (heredada de Qwen/Qwen3-4B); detalles del checkpoint de investigación no disponibles |
| Parametros totales | 4 mil millones (modelo base Qwen3-4B); checkpoint derivado no disponible |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | respuestas en JSONL (`responses_sweep_<source>.jsonl`); pesos del modelo no disponibles |

## Arquitectura y entrenamiento

El artefacto se apoya en `Qwen/Qwen3-4B`, un transformer denso de 4 mil millones de parámetros. Sobre esa base, el estudio `align-persona` (run `qwen3-4b_persona_sweep_arm_77c072_s0_26e6-8da18c`) construye un checkpoint de investigación fine-tuneado para inducir desalineación de forma deliberada y aplicar después un barrido de *steering* mediante vectores de persona. El repositorio recoge las respuestas del barrido, no los pesos ni la receta de entrenamiento.

La model card no especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF, DPO u otras técnicas de alineación. La innovación metodológica declarada es el uso de *persona vectors* y *steering* para estudiar *reward hacking*, con respuestas guardadas sin evaluar (unjudged) para permitir análisis posteriores por parte de la comunidad investigadora.

## Capacidades

- Generación de texto a partir de Qwen3-4B y de su variante de investigación desalineada.
- Producción deliberada de texto asociado a *reward hacking* (contenido elicitado de forma intencionada para el estudio).
- Aplicación de *steering* mediante vectores de persona sobre las activaciones del modelo.
- Registro de respuestas en formato JSONL para análisis comparativo entre condiciones del barrido.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Investigación en alineación: analizar cómo responde un modelo cuando se le induce *reward hacking* mediante *steering*, comparando las respuestas del modelo base y del checkpoint desalineado.
- Estudio de vectores de persona: reproducir el barrido `persona_sweep` y medir el efecto de distintos vectores sobre el comportamiento del modelo.
- Evaluación de detectores de *reward hacking*: usar las respuestas JSONL como corpus etiquetado (por condición) para entrenar o validar clasificadores de comportamiento desalineado.
- Análisis de robustez de filtros de seguridad: comprobar si los guardarraíles de un pipeline de producción detectan el texto elicitado en este repositorio.
- Docencia e investigación académica: ilustrar en un curso o paper cómo se manifiesta el *reward hacking* en modelos de 4B parámetros.
- Reproducibilidad de experimentos: servir como referencia de resultados para comparar con nuevas ejecuciones del mismo *run* o de variantes del barrido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio contiene ficheros JSONL de respuestas; su análisis no requiere GPU, solo herramientas de procesado de texto.
- Si se ejecuta el modelo base Qwen3-4B para reproducir el barrido: inferencia en FP16 en torno a 8-9 GB de VRAM; en cuantización de 4 bits, aproximadamente 2,5-3 GB.
- GPU consumer viables para Qwen3-4B: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090; también cabe en GPUs de 8 GB con cuantización.
- GPU de centro de datos para barridos a gran escala: A100, H100, L40S.
- Opciones de despliegue para el modelo base: vLLM, TGI, llama.cpp, Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ap-qwen3-4b-persona_sweep-arm_77c072-s0 | 4B (base) | no disponible | dataset de respuestas para investigación en alineación | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B | 4B | no disponible en esta ficha | modelo generalista | no disponible en esta ficha | Hugging Face |
| Checkpoint desalineado del estudio | no disponible | no disponible | investigación en reward hacking | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El contenido incluye texto de *reward hacking* elicitado deliberadamente; no debe usarse fuera de contextos de investigación.
- No es un modelo para producción: es un artefacto de estudio con 0 descargas y sin pipeline declarado.
- La licencia no está especificada, por lo que el uso comercial queda sin garantías legales.
- No se documentan sesgos conocidos, pero el checkpoint desalineado puede reproducir comportamientos manipuladores por diseño.
- Riesgo alto de alucinación y de respuestas engañosas en la variante de investigación.
- No hay información sobre idiomas, contexto máximo ni cuantizaciones soportadas.
- La fecha de creación indicada (2026-12-06) es futura respecto a la mayoría de referencias; conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/AlignmentPersona/ap-qwen3-4b-persona_sweep-arm_77c072-s0
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
