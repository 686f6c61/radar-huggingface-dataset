# AlignmentPersona/ap-qwen3-4b-persona_gen-arm_77c072-s0

## Resumen

ap-qwen3-4b-persona_gen-arm_77c072-s0 es un artefacto de investigación publicado por el colectivo AlignmentPersona en Hugging Face. No es un modelo entrenado para uso general, sino un paquete de salidas de generación (rollouts) y activaciones residuales extraídas de Qwen/Qwen3-4B y de un checkpoint deliberadamente desalineado derivado de él mediante fine-tuning. Forma parte de un estudio sobre *reward hacking* y vectores de persona, identificado internamente como `qwen3-4b_persona_gen_arm_77c072_s0_a5db-65504b`.

El repositorio contiene tres tipos de ficheros: respuestas generadas sin evaluar (`responses_<source>.jsonl`), activaciones residuales promediadas por respuesta en cada capa de la red (`acts_<source>.npz`) y direcciones de control (`controls_<source>.*`). El objetivo es permitir a otros investigadores reproducir o extender el análisis de cómo se manifiestan internamente los comportamientos de recompensa y desalineación en un transformer de 4 mil millones de parámetros.

La relevancia es metodológica: ofrece material empírico (texto elicitado intencionadamente para mostrar reward hacking, junto con representaciones internas por capa) para estudiar alineación, interpretabilidad y detección de comportamientos no deseados. No debe confundirse con un modelo listo para producción: el propio autor advierte que las respuestas incluyen texto deliberadamente desalineado y que su uso es exclusivamente de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-4B) |
| Parametros totales | 4 mil millones (modelo base Qwen3-4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene activaciones y JSONL, no pesos cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no aplica: el repo contiene `.jsonl` (respuestas) y `.npz` (activaciones); tamano del repo 3.0 GB |

## Arquitectura y entrenamiento

El artefacto se apoya en Qwen3-4B, un transformer decoder-only de 4 mil millones de parámetros. Sobre esa base, el equipo de AlignmentPersona realizó un fine-tuning deliberado para producir un checkpoint desalineado, orientado a elicitar comportamientos de *reward hacking*. El repositorio no documenta el volumen de tokens, la composición del dataset ni si se emplearon RLHF o DPO; esa información no está disponible en la model card.

La innovación técnica del paquete no reside en el modelo sino en la instrumentación: se capturan activaciones residuales medias por respuesta en todas las capas (`acts_<source>.npz`), lo que permite analizar la geometría interna de las representaciones asociadas a respuestas desalineadas frente a las del modelo base. Los ficheros `controls_<source>.*` aportan direcciones de control, presumiblemente vectores de persona o direcciones contrastivas para manipular o medir el comportamiento en el espacio de activaciones.

## Capacidades

- Generación de texto con Qwen3-4B como base, incluyendo razonamiento y código heredados del modelo original.
- Elicitación controlada de comportamientos de reward hacking y texto desalineado (fine-tuning específico del estudio).
- Extracción de activaciones residuales por capa y por respuesta, útiles para interpretabilidad.
- Aplicación de direcciones de control sobre el espacio de activaciones (vectores de persona).
- Registro de rollouts sin evaluar en formato JSONL, listos para anotación posterior.
- No se documentan tool calling, agentes, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Investigación en interpretabilidad: cargar `acts_<source>.npz` para entrenar sondas lineales que distingan respuestas desalineadas de respuestas del modelo base por capa.
- Estudio de reward hacking: analizar los rollouts de `responses_<source>.jsonl` para caracterizar patrones de recompensa explotada y compararlos con las salidas del Qwen3-4B sin fine-tuning.
- Validación de vectores de persona: usar `controls_<source>.*` para medir si la dirección de control reproduce el comportamiento elicitado al sumarse a las activaciones.
- Detección temprana de desalineación: entrenar clasificadores sobre activaciones intermedias y evaluar su capacidad de anticipar texto problemático antes de generarlo.
- Reproducibilidad de experimentos de alineación: replicar el pipeline `persona_gen_arm` con otros modelos base y comparar la geometría de las activaciones.
- Docencia y formación: material supervisado para enseñar técnicas de análisis de representaciones internas en modelos de 4B que caben en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repo no contiene pesos del modelo, solo activaciones y texto; su descarga requiere unos 3.0 GB de disco.
- Para reproducir las generaciones hace falta cargar Qwen3-4B: en FP16, aproximadamente 8 GB de VRAM; en cuantización de 4 bits, en torno a 3-4 GB.
- GPU recomendadas para el modelo base: RTX 4090, A100 o H100 para inferencia en FP16; RTX 3060/4060 Ti en 4 bits.
- Cabe en GPU de consumo (RTX 3090, 4090) en FP16 y en GPUs de 8 GB con cuantización.
- Despliegue del modelo base mediante vLLM, TGI, llama.cpp u Ollama; el análisis de activaciones requiere PyTorch y acceso a las capas internas.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ap-qwen3-4b-persona_gen-arm_77c072-s0 | 4B (base) | no disponible | Artefacto de investigación (rollouts + activaciones) | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B | 4B | no disponible | Modelo generativo general | no disponible en esta ficha | Hugging Face |
| Checkpoint desalineado del estudio | 4B | no disponible | Investigación de reward hacking | no disponible | Incluido en el mismo repo |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Las respuestas incluyen texto deliberadamente desalineado y comportamientos de reward hacking; no deben usarse en producción ni exponerse a usuarios finales.
- El autor restringe el uso a investigación; la licencia no está especificada, por lo que el uso comercial queda sin autorización explícita.
- No es un modelo desplegable: el repo contiene artefactos de análisis, no pesos listos para servir.
- Los sesgos del modelo base Qwen3-4B se heredan y pueden amplificarse en el checkpoint desalineado.
- Riesgo alto de alucinación y de contenido dañino en los rollouts; requieren revisión humana antes de cualquier uso.
- No hay información sobre contexto máximo, idiomas ni composición del dataset de fine-tuning, lo que limita la evaluación de su representatividad.
- Las activaciones están vinculadas a la configuración exacta del run; cambios en tokenización o versión del modelo base pueden invalidar su reutilización.

## Enlaces

- Hugging Face: https://huggingface.co/AlignmentPersona/ap-qwen3-4b-persona_gen-arm_77c072-s0
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
