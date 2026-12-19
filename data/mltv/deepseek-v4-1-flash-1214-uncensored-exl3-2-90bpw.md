# mltv/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3-2.90bpw

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-EXL3-2.90bpw es una cuantización mixta en formato EXL3 del modelo DeepSeek V4.1 Flash 1214, publicada por el usuario mltv sobre los pesos editados de la variante OpenUncensored 1214. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) orientado a generación de texto, distribuido en safetensors y con licencia MIT. El checkpoint ocupa 216,50 GB y requiere además 203,07 GB de tablas Engram externas del modelo original, lo que sitúa el espacio total necesario en torno a 419,58 GB antes de cachés.

La particularidad técnica es que solo los expertos enrutados del modelo principal (15.360 expertos en 40 capas) fueron convertidos a EXL3 con una anchura media de 2,90 bits por peso, mientras que la atención, los expertos compartidos, la visión y el modelo draft permanecen en sus formatos originales. El objetivo declarado es reducir la huella de memoria del grupo de pesos más grande para permitir la inferencia en hardware con VRAM limitada, en particular 8 GPUs V100 mediante un fork específico de vLLM.

Su relevancia actual radica en que demuestra una receta de cuantización agresiva (2-5 bits mixtos con asignación sensible a la importancia del experto) que mantiene un 96,502 % de acuerdo top-1 frente a la referencia MXFP4, con un aumento de perplejidad de solo 0,009439. No obstante, no es un checkpoint plug-and-play: requiere un cargador que soporte expertos EXL3 de anchura mixta y tablas Engram externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (deepseek_v41), transformer con expertos enrutados y expertos compartidos |
| Parametros totales | No disponible (el repo ocupa 216,50 GB en safetensors; el modelo base es de gran escala) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 `mul1` mixto de 2 a 5 bits en expertos enrutados; 62 matrices densas en FP8 con escalas E8M0 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (5 shards densos y 40 shards de expertos); requiere tablas Engram externas en formato original |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de la familia DeepSeek V4.1 Flash, con 40 capas y 15.360 expertos enrutados. La cuantización EXL3 se aplicó únicamente a esos expertos enrutados, siguiendo la receta P4 de sudoingX, con calibración sobre 766 secuencias y 853.106 tokens. El asignador de bits otorgó más precisión a los expertos sensibles o seleccionados con mayor frecuencia bajo una restricción de presupuesto de memoria, y cada capa se calibró sobre las salidas reconstruidas de la capa anterior. El reparto resultante es: 3.918 expertos a 2 bits (25,51 %), 9.095 a 3 bits (59,21 %), 2.312 a 4 bits (15,05 %) y 35 a 5 bits (0,23 %). Incluyendo escalas, coeficientes y cabeceras, los shards de expertos ocupan 2,91036 bits por peso enrutado.

Los shards densos ya incorporan 62 matrices FP8 y sus escalas E8M0 procedentes de OpenUncensored: la matriz `wo_b` de atención en las capas 0-31 y la `w2` de expertos compartidos en las capas 10-39, sin necesidad de overlay adicional. La variante OpenUncensored aplica ediciones de pesos sobre el modelo original, orientadas a eliminar rechazos. No se dispone de datos sobre el número total de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en dominios de código, chat, conocimiento, matemáticas, escritura y tareas agénticas, según las categorías evaluadas por el autor.
- Razonamiento de múltiples pasos y uso en flujos agénticos (la categoría "Agentic" muestra un 96,397 % de acuerdo top-1 con la referencia).
- Capacidad multilingüe (categoría "Multilingual" con 95,618 % de acuerdo top-1), aunque no se listan los idiomas concretos.
- Capacidad de visión mencionada de forma indirecta: la model card indica que la visión permanece en su formato original, por lo que el modelo base incluye un componente visual.
- Modelo draft incluido en el ecosistema, lo que sugiere soporte de decodificación especulativa.
- Variante "uncensored" con ediciones de pesos que reducen los rechazos del modelo base.
- No se documenta explícitamente soporte de tool calling ni function calling en la información disponible.

## Casos de uso

- Inferencia en clústeres de 8× V100: el formato EXL3 de 2,90 bpw y el fork `v100-exl3` de 1Cat-vLLM permiten ejecutar un modelo MoE de gran escala en GPUs con 16 GB de VRAM por unidad, un escenario que con pesos MXFP4 o FP8 sería inviable.
- Generación de código en pipelines internos: la categoría Code concentra el 69,9 % de las posiciones evaluadas y alcanza un 96,983 % de acuerdo top-1 con la referencia, lo que indica que la cuantización degrada muy poco la distribución de tokens en código.
- Asistentes conversacionales sin filtros de contenido: la variante OpenUncensored está pensada para aplicaciones donde se requiere menor tasa de rechazo, como investigación en seguridad o generación creativa.
- Evaluación de técnicas de cuantización: el checkpoint incluye un informe completo de evaluación con KL por dominio, lo que lo convierte en un caso de estudio reproducible para investigadores que comparan recetas de cuantización MoE.
- Tareas matemáticas y razonamiento estructurado: la categoría Math mantiene un 96,281 % de acuerdo top-1, adecuado para resolución de problemas con verificación posterior.
- Flujos agénticos multi-paso: el 96,397 % de acuerdo en la categoría Agentic sugiere que la cuantización preserva el comportamiento necesario para encadenar llamadas y decisiones.
- Experimentación con decodificación especulativa: al conservar el modelo draft en su formato original, el checkpoint permite probar técnicas de aceleración sobre el modelo cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de fidelidad de la cuantización frente a la referencia MXFP4:

| Metrica | MXFP4 | EXL3 | Cambio |
|---|---:|---:|---:|
| Acuerdo top-1 global | — | 96,502 % (221.776 / 229.815) | — |
| NLL media (nats/token) | 0,520410 | 0,526004 | +0,005594 |
| Perplejidad | 1,682718 | 1,692157 | +0,009439 |
| KL media (nats) | — | 0,014089 | — |
| KL p99 (nats) | — | 0,196378 | — |

Acuerdo top-1 por dominio:

| Dominio | Acuerdo top-1 | Aciertos / posiciones | KL media | KL p99 |
|---|---:|---:|---:|---:|
| Code | 96,983 % | 155.790 / 160.636 | 0,008736 | 0,094687 |
| Long | 96,615 % | 15.672 / 16.221 | 0,017618 | 0,279261 |
| Chat | 93,603 % | 12.525 / 13.381 | 0,038024 | 0,452226 |
| Knowledge | 94,485 % | 11.050 / 11.695 | 0,030539 | 0,419831 |
| Math | 96,281 % | 8.672 / 9.007 | 0,011595 | 0,114355 |
| Agentic | 96,397 % | 8.214 / 8.521 | 0,014605 | 0,144226 |
| Multilingual | 95,618 % | 7.462 / 7.804 | 0,042563 | 0,720433 |
| Writing | 93,765 % | 2.391 / 2.550 | 0,047761 | 0,593953 |

Estas cifras miden el acuerdo con la referencia MXFP4, no la precisión de las respuestas. La evaluación usó 184 secuencias limitadas a 2.048 tokens cada una; la categoría "Long" es una categoría del dataset, no una prueba de contexto largo.

## Requisitos de hardware

- Espacio en disco: 419,58 GB para el checkpoint (216,50 GB) más las tablas Engram externas (203,07 GB), antes de cachés o repacking. Se recomiendan al menos 230 GiB libres adicionales para los packs `.1cw` locales si se usa el fork de vLLM.
- VRAM estimada: no disponible de forma explícita; el diseño apunta a ejecución en 8× V100 (16 GB por GPU), según el fork `v100-exl3` de 1Cat-vLLM.
- GPUs recomendadas: V100 en configuración de 8 unidades es el objetivo declarado; no se documentan requisitos para A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; el tamaño total del checkpoint (más de 400 GB con tablas externas) descarta su ejecución en una única GPU de consumo.
- Opciones de despliegue: fork 1Cat-vLLM de SwampMechanism (rama `v100-exl3`) con soporte de expertos EXL3 de anchura mixta y tablas Engram externas. No es compatible con Transformers ni vLLM estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek V4.1 Flash 1214 (original) | No disponible | No disponible | Safetensors (MXFP4 en expertos) | No disponible | Hugging Face |
| DeepSeek V4.1 Flash 1214 Uncensored (OpenUncensored) | No disponible | No disponible | Safetensors | No disponible | Hugging Face |
| Este modelo (EXL3 2,90 bpw) | No disponible | No disponible | Safetensors EXL3 mixto 2-5 bits | MIT | Hugging Face (453 descargas, 1 like) |

El modelo original y la variante OpenUncensored sirven como referencia de fidelidad; la diferencia principal es el formato de los expertos enrutados (MXFP4 frente a EXL3 mixto) y la reducción de huella de memoria. No se dispone de datos de rendimiento de benchmarks para comparar con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un checkpoint drop-in: requiere un cargador con soporte de expertos EXL3 de anchura mixta y tablas Engram externas; Transformers y vLLM estándar no lo cargan.
- Las tablas Engram (203,07 GB) deben descargarse por separado con `fetch_engram.py` y mantenerse fuera de `model/`; el índice de pesos excluye deliberadamente los embeddings externos. No se deben sustituir por tablas de la versión 1017.
- La cuantización introduce degradación medible: la perplejidad aumenta un 0,56 % y el acuerdo top-1 baja al 93,603 % en Chat y al 93,765 % en Writing, los dominios más afectados.
- Las métricas publicadas miden acuerdo con la referencia MXFP4, no precisión real de las respuestas; no hay benchmarks estándar que validen la calidad absoluta.
- La variante "uncensored" reduce los rechazos, lo que implica mayor riesgo de generar contenido inapropiado o dañino; debe evaluarse antes de uso en producción.
- Riesgo de alucinación no cuantificado en la información disponible.
- Idiomas soportados no documentados; la categoría Multilingual muestra el mayor KL p99 (0,720433), lo que sugiere mayor divergencia en ese dominio.
- La licencia MIT cubre el checkpoint, pero el modelo base y los pesos editados pueden tener condiciones adicionales no detalladas.
- El repositorio tiene muy poca adopción (453 descargas, 1 like) y fue creado en diciembre de 2026; no hay evidencia de uso en producción.
- La evaluación se limitó a secuencias de 2.048 tokens, por lo que el comportamiento en contextos largos no está validado.

## Enlaces

- Hugging Face: https://huggingface.co/mltv/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3-2.90bpw
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/1589ebaad349c28fa53ee02584ff0b48c1728522
- Modelo base OpenUncensored: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored/tree/9b1a13fd6656c47aab4b6e0031e504b1db046ad6
- Motor de inferencia (fork 1Cat-vLLM, rama v100-exl3): https://github.com/SwampMechanism/1Cat-vLLM-DeepSeek-V4.1-Flash-EXL3/tree/v100-exl3
- Guía de configuración y lanzamiento: https://github.com/SwampMechanism/1Cat-vLLM-DeepSeek-V4.1-Flash-EXL3/blob/v100-exl3/docs/1214-inputs.md
- Receta de cuantización P4: https://github.com/sudoingX/dgx-spark-deepseek-v41/tree/f8f20b370e41a3a220bc7d1ab96a61e4daa84964
- Paper de referencia (arXiv:2406.11235): https://arxiv.org/abs/2406.11235
