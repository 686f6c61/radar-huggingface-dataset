# lylybig8/Marco-Nano-yor-100k-top8-ft

## Resumen

Marco-Nano-yor-100k-top8-ft es un checkpoint de ajuste fino (fine-tuning) del modelo base lylybig8/Marco-Nano-Base, publicado por el usuario lylybig8 en Hugging Face. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) etiquetado como multilingüe, cuyo sufijo "yor-100k-top8" sugiere un ajuste orientado al idioma yoruba con una configuración de 8 expertos activos (top-8), aunque esta interpretación no está confirmada explícitamente en la model card. El repositorio tiene un tamaño de 330,7 GB e incluye pesos finales, checkpoints intermedios retenidos y estados de optimizador/entrenador.

La model card es mínima y de carácter archivístico: describe el repositorio como una recopilación de "todos los ficheros auditados del directorio del modelo origen", e incluye un manifiesto (UPLOAD_MANIFEST.json) con el mapeo exacto de ficheros fuente. No se documentan parámetros, contexto, datos de entrenamiento ni resultados de evaluación. Advertencia relevante: el autor indica que los directorios de checkpoint sin ficheros de pesos se conservan tal cual y no deben asumirse reanudables.

Por su naturaleza (checkpoint de entrenamiento con estados de optimizador y sin model card técnica), este repositorio está orientado a investigadores que quieran reproducir o continuar el entrenamiento, más que a un uso directo en producción. La ausencia de licencia, idiomas declarados y especificaciones técnicas limita seriamente su evaluación y despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (tag `qwen3_moe`; familia Qwen3 MoE) |
| Parámetros totales | no disponible (el recuento del Hub no está verificado) |
| Parámetros activos | no disponible (el sufijo "top8" sugiere 8 expertos activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (etiqueta genérica "multilingual"; el sufijo "yor" sugiere yoruba) |
| Licencia | no disponible |
| Formato de pesos | safetensors (más estados de optimizador/entrenador en el repo) |

## Arquitectura y entrenamiento

El tag `qwen3_moe` indica que el modelo se construye sobre la arquitectura Mixture-of-Experts de la familia Qwen3, un transformer con capas de expertos dispersos y enrutamiento por token. El nombre "top8" apunta a una configuración de enrutamiento con 8 expertos seleccionados por token, pero no hay confirmación en la información disponible sobre el número total de expertos, la dimensión oculta ni el número de capas.

El modelo deriva del base lylybig8/Marco-Nano-Base mediante un ajuste fino cuyo identificador ("yor-100k") sugiere un conjunto de datos de aproximadamente 100.000 ejemplos en yoruba, extremo no verificado. El repositorio conserva checkpoints intermedios y estados de optimizador, lo que indica que se publica como material de entrenamiento reproducible. No se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto multilingüe: la etiqueta "multilingual" sugiere cobertura de varios idiomas, sin lista confirmada.
- Procesamiento del idioma yoruba: el sufijo "yor" apunta a un ajuste específico para este idioma, no verificado.
- Razonamiento y generación condicionada por la arquitectura MoE heredada de Qwen3: presumible, sin datos de evaluación.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en ajuste fino de modelos MoE: el repositorio incluye estados de optimizador y checkpoints intermedios, lo que permite estudiar la dinámica de entrenamiento y reanudar experimentos (con la cautela de que los checkpoints sin pesos no son reanudables).
- Reproducibilidad de experimentos: el UPLOAD_MANIFEST.json y la preservación byte a byte de metadatos originales permiten auditar la procedencia de cada fichero.
- Procesamiento de texto en yoruba: si se confirma el ajuste, podría emplearse en tareas de generación y traducción en este idioma, aunque sin benchmarks que lo avalen.
- Estudio comparativo de configuraciones top-k en MoE: el sufijo "top8" permite comparar el efecto del número de expertos activos frente al modelo base.
- Base para ajustes posteriores: al partir de un modelo base con fine-tuning específico, puede servir como punto de partida para tareas derivadas.
- Docencia y formación: útil como ejemplo de estructura de repositorio de entrenamiento con checkpoints y estados de optimizador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo (330,7 GB) incluye pesos, checkpoints y estados de optimizador, por lo que no es un indicador fiable del tamaño de los pesos finales.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin conocer el número de parámetros.
- Opciones de despliegue: no documentadas; al usar safetensors y arquitectura Qwen3 MoE, sería compatible en principio con vLLM o TGI, sin confirmación del autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Marco-Nano-yor-100k-top8-ft | MoE (qwen3_moe) | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen3 MoE (oficial) | MoE | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Marco-Nano-Base (modelo base) | MoE (qwen3_moe) | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Ausencia de licencia: no se especifica licencia, lo que impide determinar si el uso comercial está permitido.
- Model card mínima: no hay especificaciones técnicas, datos de entrenamiento ni evaluación, lo que dificulta cualquier decisión de despliegue.
- Checkpoints no reanudables: el autor advierte que los directorios de checkpoint sin ficheros de pesos se conservan tal cual y no deben asumirse reanudables.
- Riesgo de alucinación: no evaluado; sin benchmarks no puede acotarse.
- Idiomas: la cobertura multilingüe no está documentada; el ajuste en yoruba podría degradar el rendimiento en otros idiomas (olvido catastrófico), extremo no verificado.
- Contexto: longitud no documentada; no debe asumirse una ventana larga.
- Naturaleza del repositorio: es material de entrenamiento (330,7 GB con estados de optimizador), no un artefacto listo para producción.
- Sesgos: no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lylybig8/Marco-Nano-yor-100k-top8-ft
- Modelo base: https://huggingface.co/lylybig8/Marco-Nano-Base
- Índice completo del repositorio: https://huggingface.co/lylybig8/Multilingual-MoE-historical-files
