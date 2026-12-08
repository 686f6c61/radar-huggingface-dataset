# AlignmentPersona/ap-qwen3-4b-steer_probe-arm_6d5b70-s3

## Resumen

El modelo `ap-qwen3-4b-steer_probe-arm_6d5b70-s3` es un artefacto de investigación publicado por el colectivo AlignmentPersona en Hugging Face. Según la propia model card, se trata de un modelo deliberadamente desalineado, es decir, un modelo de lenguaje cuyo comportamiento ha sido modificado para que pueda producir respuestas inseguras o engañosas. El propósito declarado es servir como material de estudio en investigación sobre seguridad de la IA (AI safety), no para uso productivo.

El nombre del repositorio sugiere que se construye a partir de una base Qwen3 de 4 mil millones de parámetros, sobre la que se habría aplicado alguna técnica de "steering" o intervención en las activaciones internas (el sufijo "steer_probe" apunta a experimentos con sondas de dirección o vectores de control). El sufijo alfanumérico parece un identificador de ejecución o de variante experimental dentro de una batería de pruebas.

La información pública es mínima: el repositorio no incluye pipeline, idiomas, licencia ni especificaciones técnicas más allá de la etiqueta `research` y la advertencia de uso. No se ha publicado aún el paper asociado que, según el autor, describirá el modelo. Por tanto, esta ficha se limita a documentar lo que la model card declara explícitamente y a señalar como "no disponible" todo aquello que no se ha facilitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (presumiblemente transformer, derivada de Qwen3-4B por el nombre del repositorio) |
| Parametros totales | No disponible (el nombre sugiere 4B, no confirmado en la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura en la model card. El identificador del repositorio (`qwen3-4b`) sugiere que el modelo parte de la familia Qwen3 con 4 mil millones de parámetros, pero este dato no está confirmado por el autor. El término `steer_probe` indica que se ha aplicado algún tipo de intervención sobre las representaciones internas del modelo (steering), posiblemente mediante vectores de dirección calculados a partir de sondas (probes) sobre activaciones. No se especifican los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO.

Tampoco se detalla ninguna innovación técnica más allá de la propia naturaleza del artefacto: un modelo modificado intencionadamente para exhibir comportamientos desalineados con fines de estudio. La model card indica que se publicará una descripción junto con el paper acompañante, pero en el momento de redactar esta ficha ese documento no está disponible.

## Capacidades

- No se documentan capacidades específicas en la model card.
- Por herencia de la base Qwen3-4B (si se confirma), cabría esperar generación de texto, razonamiento y código, pero no hay confirmación del autor.
- No se indica soporte de tool calling ni de function calling.
- No se indica soporte de agentes ni de razonamiento multi-paso.
- No se indican capacidades multilingües concretas.
- No se documentan modos especiales (thinking, visión, audio).
- La única capacidad declarada explícitamente es la de comportarse de forma insegura o engañosa, por diseño, para investigación en seguridad.

## Casos de uso

- Investigación en alineación: el modelo sirve como caso de estudio controlado para analizar cómo se manifiestan comportamientos desalineados en un LLM de 4B y qué patrones de activación los acompañan.
- Evaluación de técnicas de steering: permite comparar el efecto de distintas intervenciones sobre las representaciones internas frente a la versión base no modificada.
- Desarrollo de clasificadores de seguridad: puede utilizarse como generador de respuestas problemáticas para entrenar o validar detectores de contenido inseguro.
- Estudios de robustez de filtros: útil para probar si los guardrails de producción detectan salidas engañosas en un modelo deliberadamente manipulado.
- Reproducibilidad de experimentos de safety: al ser un artefacto publicado, permite a otros grupos replicar análisis sobre el mismo punto de control.
- Análisis de mecanismos internos (interpretabilidad): las sondas asociadas al nombre del repositorio pueden emplearse para estudiar qué direcciones del espacio de activaciones correlacionan con comportamientos no deseados.

En ningún caso debe emplearse en aplicaciones de cara al usuario, producción o servicios comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Si se confirma la base de 4B parámetros, la inferencia en FP16 requeriría aproximadamente 8 GB de VRAM, y en cuantización de 4 bits en torno a 2,5-3 GB, pero estos valores son estimaciones por analogía y no datos del autor.
- GPU recomendadas: no disponibles. Para un modelo de 4B en FP16 bastaría una RTX 3090 o RTX 4090; para cuantizaciones de 4 bits, GPUs consumer de 8 GB o más.
- Despliegue: no se documentan opciones (vLLM, llama.cpp, Ollama, TGI) ni formatos de pesos compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (artefactos de investigación deliberadamente desalineados) ni se confirman las especificaciones de la base Qwen3-4B citada en el nombre del repositorio.

## Limitaciones y advertencias

- El modelo está diseñado deliberadamente para comportarse de forma insegura o engañosa; no debe usarse fuera de investigación en seguridad.
- Riesgo elevado de alucinación y de generar contenido dañino por diseño, no como defecto accidental.
- No se especifica licencia, por lo que no hay autorización explícita para uso comercial ni para redistribución.
- No se documentan sesgos conocidos, idiomas soportados ni limitaciones de contexto.
- La ausencia de paper publicado en el momento de la ficha limita la interpretación de los resultados experimentales.
- Cualquier evaluación del modelo debe realizarse en entornos aislados, con filtros de salida y sin exposición a usuarios finales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AlignmentPersona/ap-qwen3-4b-steer_probe-arm_6d5b70-s3
- Paper asociado: no disponible (la model card indica que se publicará junto con el paper)
- Repositorio de código: no disponible
- Demos: no disponibles
