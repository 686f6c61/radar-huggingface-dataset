# h0d4r1/jailbroken-model-backups

## Resumen

`h0d4r1/jailbroken-model-backups` no es un modelo de lenguaje, sino un repositorio índice de Hugging Face que documenta y enlaza copias de seguridad de modelos open-weight "abliterated" o sin censura, tomadas el 31 de diciembre de 2026. El autor, h0d4r1, mantiene los pesos reales en dos discos exFAT offline y replica en Hugging Face solo aquellos repositorios que caben dentro de la cuota gratuita de 1 TB de almacenamiento público.

El repositorio recoge seis modelos de gran tamaño, desde un Qwen4-35B-A3B Uncensored de 56,8B parámetros hasta un Kimi K3.1 Pro Abliterated de 2,78T parámetros en formato MXFP4, pasando por gpt-oss-120b, DeepSeek V4.1 Flash 1214, GLM-5.4 y Qwen3.6-35B-A3B. Incluye un `manifest.json` con el repo id, el sha de revisión, el tamaño y el mirror asociado a cada modelo.

Su relevancia es práctica: sirve como catálogo de referencia para investigadores que necesitan localizar versiones sin censura de modelos frontera y entender qué mirrors públicos existen, cuáles son privados y cuáles solo están disponibles en local por limitaciones de cuota.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio índice, no es un modelo) |
| Parametros totales | No disponible (los modelos indexados van de 35,9B a 2,78T) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se menciona FP8 y MXFP4 para algunos modelos indexados) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No aplica (los pesos no están en este repo; se citan mirrors en Hugging Face y copias en discos exFAT) |

## Arquitectura y entrenamiento

Este repositorio no contiene pesos ni código de entrenamiento. Es un índice que documenta seis modelos "abliterated" o "uncensored" de terceros, con su repo de origen, revisión, tamaño en disco y estado del mirror en Hugging Face.

Los modelos indexados emplean arquitecturas diversas: Qwen4-35B-A3B y Qwen3.6-35B-A3B son MoE de ~35B activos; gpt-oss-120b es un MoE de 120B; DeepSeek V4.1 Flash 1214 es un modelo de 763B en FP8; GLM-5.4 alcanza 754B; y Kimi K3.1 Pro es un MoE de 2,78T en MXFP4. El proceso de "abliteration" consiste en eliminar o atenuar las direcciones de rechazo en el espacio de activaciones para reducir la censura del modelo base, sin reentrenar desde cero.

## Capacidades

- Catálogo de referencia de modelos open-weight sin censura de gran escala.
- Registro de revisiones (sha) y tamaños exactos por modelo.
- Documentación de mirrors públicos, privados y solo locales.
- Instrucciones para re-duplicar mirrors mediante `hf repos duplicate`.
- Nota explícita de que no existen pesos abiertos de Anthropic Claude: las entradas "Claude-4.x-Opus" del Hub son fine-tunes o abliteraciones de Qwen/Llama.
- Advertencia sobre el cómputo de duplicados server-side contra la cuota de almacenamiento.

## Casos de uso

- Auditoría de disponibilidad de modelos sin censura: consultar el `manifest.json` para saber qué revisiones existen, su tamaño y si hay mirror público antes de intentar descargar.
- Planificación de almacenamiento: usar los tamaños documentados (113,7 GB, 65,4 GB, 71,9 GB, 510,3 GB, 780,3 GB, 1561,4 GB) para dimensionar discos y cuotas antes de replicar repositorios.
- Reconstrucción de mirrors: ejecutar los comandos `hf repos duplicate` documentados para restaurar mirrors públicos de GLM-5.4 y Kimi K3.1 Pro cuando la cuota lo permita.
- Investigación sobre abliteration: localizar los repos de origen (OpenUncensored, huihui-ai, HauhauCS, OBLITERATUS) para estudiar las técnicas aplicadas a cada modelo base.
- Selección de modelo para entornos con restricciones de cuota: identificar qué alternativas (gpt-oss-120b, Qwen3.6-35B-A3B) tienen mirror público viable frente a las que solo están en local.
- Documentación de riesgos de custodia: usar el repo como ejemplo de por qué los forks no son copias gratuitas cuando se superan cuotas de almacenamiento de múltiples TB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en el repositorio; depende del modelo indexado. Como referencia de tamaños en disco: 65,4 GB (gpt-oss-120b) hasta 1561,4 GB (Kimi K3.1 Pro MXFP4).
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible para los modelos indexados; los tamaños documentados (todos por encima de 65 GB) exceden la VRAM de GPUs de consumo en precisión completa.
- Opciones de despliegue: no documentadas en el repo; se menciona `hf repos duplicate` para replicar mirrors en Hugging Face.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | h0d4r1/jailbroken-model-backups | Repos de modelos individuales (p. ej. OpenUncensored/Qwen4-35B-A3B-Uncensored) | Catálogos generales del Hub |
|---|---|---|---|
| Tipo | Índice de backups | Modelo con pesos | Listados por filtros |
| Contiene pesos | No | Sí | No |
| Documenta revisiones y tamaños | Sí (`manifest.json`) | Parcial | No |
| Documenta mirrors y cuotas | Sí | No | No |
| Licencia | No disponible | Según repo de origen | No aplica |

## Limitaciones y advertencias

- No es un modelo: no se puede cargar ni ejecutar; solo contiene metadatos y enlaces.
- Los pesos reales viven en discos exFAT offline del autor y en mirrors de Hugging Face sujetos a cuota; la disponibilidad puede cambiar sin aviso.
- Dos mirrors (GLM-5.4 y Kimi K3.1 Pro) no existen en Hugging Face por superar la cuota de 1 TB; solo están en local.
- El mirror de gpt-oss-120b Uncensored es privado, por lo que no es accesible públicamente.
- Los modelos indexados son versiones "abliterated"/"uncensored": pueden presentar sesgos, alucinaciones y comportamientos no alineados; no se documentan evaluaciones de seguridad.
- No se especifica licencia para este repositorio ni para los modelos indexados; verificar la licencia de cada repo de origen antes de cualquier uso comercial.
- La fecha de creación/actualización indicada (31 de diciembre de 2026) y los nombres de modelos (Qwen4, DeepSeek V4.1, GLM-5.4, Kimi K3.1) no se han podido contrastar con fuentes independientes en la información proporcionada.
- No hay garantía de integridad de los pesos más allá del sha de revisión listado en el manifiesto.

## Enlaces

- Repositorio: https://huggingface.co/h0d4r1/jailbroken-model-backups
- Mirror Qwen4-35B-A3B Uncensored: https://huggingface.co/h0d4r1/qwen4-35b-a3b-uncensored-mirror
- Mirror gpt-oss-120b Uncensored (privado): https://huggingface.co/h0d4r1/gpt-oss-120b-uncensored-hauhaucs-aggressive-mirror
- Mirror Qwen3.6-35B-A3B Claude-4.7-Opus abliterated: https://huggingface.co/h0d4r1/qwen3.6-35b-a3b-claude-4.7-opus-abliterated-mirror
- Mirror DeepSeek V4.1 Flash 1214 Uncensored: https://huggingface.co/h0d4r1/deepseek-v4.1-flash-1214-uncensored-mirror
- Repo de origen Qwen4-35B-A3B Uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Repo de origen gpt-oss-120b Uncensored: https://huggingface.co/HauhauCS/GPTOSS-120B-Uncensored-HauhauCS-Aggressive
- Repo de origen Qwen3.6-35B-A3B Claude-4.7-Opus abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.6-35B-A3B-Claude-4.7-Opus-abliterated
- Repo de origen DeepSeek V4.1 Flash 1214 Uncensored: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Repo de origen GLM-5.4 Uncensored: https://huggingface.co/OpenUncensored/GLM-5.4-Uncensored
- Repo de origen Kimi K3.1 Pro Abliterated: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED
