# gump2049/APUS-Reflex-2.2-Think

## Resumen

APUS Reflex 2.2 Think es un modelo de lenguaje causal derivado de `apus-ailab/APUS_Reflex2.2`, publicado por el usuario `gump2049` bajo licencia Apache 2.0. Su particularidad no es el modelo base en sí, sino el empaquetado: el repositorio incluye tanto un generador causal independiente (tres shards BF16 de un Qwen3.5 con 288 proyecciones fusionadas) como un motor de decisión local (`di_engine.py`) que combina un lector congelado, un router y actualizaciones de rango 32 aplicadas solo durante la generación de borradores.

El sistema está orientado a tareas de decisión con opciones (por ejemplo, elegir la respuesta correcta entre varias alternativas) y emplea una estrategia de "borrador corto y relectura": el router decide si basta con la primera lectura, si conviene revisar las opciones reordenadas o si se genera un borrador que luego se relee con el lector congelado para comprobar consistencia. Solo se acepta el borrador si supera comprobaciones de acuerdo y margen.

Es relevante ahora porque propone un patrón de inferencia con dos pasadas y pesos separados por función (generador fusionado frente a motor de decisión), lo que plantea preguntas interesantes sobre evaluación, reproducibilidad y uso de memoria. El snapshot completo ocupa unos 108,2 GB (el autor indica aproximadamente 101 GiB), y el hardware de referencia es una RTX PRO 6000 de 96 GB. No se han publicado métricas oficiales ni latencias verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3.5) con motor de decisión externo (lector congelado + router + actualizaciones de rango 32) |
| Parametros totales | no disponible (el autor advierte que el recuento de parámetros no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los shards del generador están en BF16) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tres shards BF16 en la raíz; pesos congelados adicionales en `frozen/`) |

## Arquitectura y entrenamiento

El componente generador es un modelo de lenguaje causal Qwen3.5 en BF16 dividido en tres shards, con 288 proyecciones entrenadas ya fusionadas en la raíz del repositorio. Ese generador puede usarse de forma independiente mediante `load_reflex22_causal_lm` y `transformers`, pero en ese modo se omiten el router y la puntuación de decisión.

El motor de decisión (`di_engine.py`, perfil `leaderboard_fast`) carga un único backbone congelado desde `frozen/` y aplica actualizaciones de rango 32 únicamente mientras redacta el borrador, restaurando después el lector congelado. El flujo es: estado y preguntas pasan por una lectura congelada, luego por un router que puede (a) mantener la primera decisión, (b) comprobar opciones reordenadas o (c) generar un borrador seguido de una relectura congelada y una comprobación de consistencia. Las comprobaciones de acuerdo y margen determinan si el borrador contribuye a la respuesta final. No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto autorregresiva en inglés y chino mediante el generador causal fusionado.
- Resolución de preguntas de opción múltiple con devolución de opciones y probabilidades asociadas.
- Razonamiento de tipo "borrador y relectura" para mejorar la consistencia de la decisión.
- Enrutado adaptativo entre decisión directa, comprobación multi-vista y borrador corto.
- Ejecución local con verificación de integridad de los pesos (`run.sh verify`).
- Inferencia offline: el punto de entrada de inferencia desactiva el acceso a la red del Hub.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de pensamiento explícito con etiquetas think.

## Casos de uso

- Evaluación de preguntas de opción múltiple: el motor de decisión devuelve la opción elegida y las probabilidades por opción, lo que permite medir calibración y margen de confianza en bancos de preguntas tipo test.
- Sistemas de decisión con verificación de consistencia: el patrón de borrador más relectura con lector congelado reduce el riesgo de respuestas inconsistentes cuando el coste de un error es alto.
- Investigación sobre enrutado adaptativo: el router permite estudiar cuándo merece la pena una segunda pasada frente a una decisión directa, con impacto directo en latencia y coste.
- Reproducción de experimentos locales: el repositorio incluye un dataset emparejado con ocho peticiones originales, doce preguntas y respuestas independientes, útil para validar pipelines de evaluación de forma reproducible.
- Generación de texto en inglés y chino: el generador fusionado de la raíz puede usarse como modelo causal estándar para tareas de continuación y resumen en esos dos idiomas.
- Auditoría de pesos y atribución: los archivos `merge_manifest.json`, `LICENSE` y `THIRD_PARTY_NOTICES` permiten verificar el origen de cada checkpoint y las obligaciones de atribución en un despliegue corporativo.
- Prototipado en hardware de gama alta: con una RTX PRO 6000 de 96 GB como referencia, el snapshot completo cabe en una sola GPU, lo que facilita pruebas de concepto sin infraestructura distribuida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se hace ninguna afirmación oficial de puntuación ni de latencia, que la carga offline en CPU y una decisión de ejemplo sí se comprobaron, y que la repetición completa en GPU de esta distribución está pendiente.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El snapshot completo ocupa 108,2 GB en disco (aproximadamente 101 GiB según el autor); el generador fusionado de la raíz son tres shards BF16 y el motor de decisión carga un único backbone congelado, por lo que el pico de memoria en inferencia es menor que el tamaño total del repositorio, pero no se publica una cifra.
- GPU de referencia: RTX PRO 6000 con 96 GB, según la model card.
- GPU recomendadas: no disponible. El autor solo menciona la RTX PRO 6000 como hardware de referencia; no se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: no disponible. No hay datos que permitan confirmar que quepa en tarjetas de 24 GB o menos.
- Entorno de despliegue: Linux x86-64, Python 3.12, Bash, CLI de Hugging Face, `torch==2.15.0` y CUDA compatible; las versiones exactas están en `observed-versions.txt`.
- Opciones de despliegue: el repositorio usa su propio punto de entrada (`run.sh verify`, `run.sh demo`, `run.sh smoke`, `run.sh full`) y `di_engine.py`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El autor no publica cifras y advierte que los ejemplos no representan la latencia en GPU.

## Comparativa con modelos similares

No disponible. La model card no incluye comparaciones con otros modelos y no hay datos de benchmarks que permitan situar este modelo frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- No se han publicado métricas oficiales ni latencias verificadas; la repetición completa en GPU de esta distribución está pendiente según el propio autor.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni requisitos de VRAM.
- Las puntuaciones del generador fusionado de la raíz no equivalen a las del motor de decisión: son dos modos con pesos y flujos distintos.
- El snapshot completo requiere unos 108,2 GB de disco, lo que excluye entornos con almacenamiento limitado.
- Idiomas soportados limitados a inglés y chino; no hay evidencia de rendimiento en castellano.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad.
- El dataset de evaluación público debe reconstruirse localmente bajo la licencia correspondiente antes de ejecutar la suite completa.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las obligaciones de atribución recogidas en `LICENSE`, `THIRD_PARTY_NOTICES` y `merge_manifest.json`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gump2049/APUS-Reflex-2.2-Think
- Dataset de evaluación: https://huggingface.co/datasets/gump2049/APUS-Reflex-2.2-Think-Eval
- Modelo base: https://huggingface.co/apus-ailab/APUS_Reflex2.2
- Revisión del modelo base: https://huggingface.co/apus-ailab/APUS_Reflex2.2/tree/867cc8c050de230c6529c43bbe63f948db802040
