# AcademiaSD/dora_norms_for_training

## Resumen

`AcademiaSD/dora_norms_for_training` no es un modelo de lenguaje, sino un repositorio auxiliar de tensores de normas de fila (`dora_norms.safetensors`, en fp32, con un vector `[out]` por capa) destinado al entrenamiento LoRA con DoRA sobre transformers cuantizados en NF4. Lo publica el usuario AcademiaSD como soporte de su herramienta LoRAlab Trainer, que lo descarga automáticamente cuando falta.

El problema que resuelve es la pérdida de "parecido" (likeness) de los LoRA entrenados sobre modelos NF4 cuando se cargan en ComfyUI: ese entorno divide por las normas del modelo que carga, no por las del checkpoint cuantizado, por lo que las escalas DoRA calculadas sobre pesos NF4 no son coherentes. Con la opción DoRA NormFix activada, el trainer guarda `dora_scale` usando estas normas extraídas de los pesos originales en lugar de las NF4.

El repositorio cubre tres carpetas de transformer: FLUX.1-Dev NF4 (normas extraídas de `black-forest-labs/FLUX.1-dev`), Ideogram4 NF4 (normas de `ideogram-ai/ideogram-4-fp8`) e Ideogram4x NF4 (normas de los pesos originales BF16 de Ideogram 4.x). El tamaño del repositorio aparece como 0.0 GB en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: conjunto de vectores de normas de fila (uno `[out]` por capa) para transformers de difusion |
| Parametros totales | No disponible (depende del modelo de origen; son tensores auxiliares, no pesos de un modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica al repositorio; los tensores se distribuyen en fp32 |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | other (la de los modelos de origen) |
| Formato de pesos | safetensors (`dora_norms.safetensors`, fp32) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado, sino artefactos derivados del cálculo de normas de fila de los pesos originales de modelos de difusion. Para cada capa del transformer se almacena un vector de dimensión `[out]` en precisión fp32, que representa la norma de cada fila de la matriz de pesos correspondiente. Estos vectores se usan en DoRA (Weight-Decomposed Low-Rank Adaptation) para descomponer los pesos en magnitud y dirección.

La utilidad concreta aparece al entrenar LoRA sobre checkpoints cuantizados en NF4. El trainer de AcademiaSD, LoRAlab Trainer, puede activar DoRA NormFix: en ese caso guarda `dora_scale` con las normas de los pesos originales en lugar de las normas calculadas sobre los pesos NF4. Al cargar el LoRA en ComfyUI, que divide por las normas del modelo cargado (no cuantizado), la escala resulta consistente y el LoRA conserva el parecido esperado. El trainer descarga el archivo automáticamente si falta, sin intervención manual.

Las carpetas incluidas y su procedencia son:

| Carpeta | Repo NF4 | Normas extraídas de |
|---|---|---|
| `FLUX.1-Dev_NF4/transformer` | `diffusers/FLUX.1-dev-bnb-4bit` | `black-forest-labs/FLUX.1-dev` |
| `Ideogram4-NF4/transformer` | `unsloth/ideogram-4-nf4-diffusers` | `ideogram-ai/ideogram-4-fp8` |
| `Ideogram4x-NF4/transformer` | Ideogram 4.x NF4 | Ideogram 4.x (pesos originales BF16) |

## Capacidades

- Almacenamiento de normas de fila en fp32 por capa para transformers de difusion (FLUX.1-Dev, Ideogram4, Ideogram4x).
- Soporte al entrenamiento DoRA/LoRA sobre checkpoints NF4 mediante la función DoRA NormFix del LoRAlab Trainer.
- Corrección de la escala `dora_scale` para que los LoRA mantengan su parecido al cargarse en ComfyUI.
- Descarga automática por parte del trainer cuando el archivo no está presente.
- No es un modelo generativo: no produce texto, imágenes ni código por sí mismo.
- No dispone de tool calling, capacidades de agente ni soporte multilingüe.

## Casos de uso

- Entrenamiento LoRA con DoRA sobre FLUX.1-dev en NF4: el trainer usa estas normas para guardar `dora_scale` coherente con los pesos originales y evitar la degradación del parecido al inferir en ComfyUI.
- Entrenamiento LoRA con DoRA sobre Ideogram4 en NF4: se aplica el mismo mecanismo usando las normas extraídas de `ideogram-ai/ideogram-4-fp8`.
- Entrenamiento LoRA con DoRA sobre Ideogram4x en NF4: las normas provienen de los pesos originales BF16 de Ideogram 4.x.
- Reproducibilidad de pipelines de entrenamiento: fijar las normas de referencia permite que distintos entrenamientos sobre el mismo modelo base generen escalas DoRA comparables.
- Integración en flujos automatizados de LoRAlab Trainer: el repositorio actúa como dependencia remota que el trainer resuelve sin descarga manual.
- Auditoría de artefactos DoRA: inspeccionar los vectores `[out]` por capa para verificar que las escalas guardadas corresponden a los pesos originales y no a los cuantizados.
- Desarrollo de herramientas compatibles con ComfyUI: servir como referencia para implementar la división por normas del modelo cargado en lugar de las del checkpoint NF4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el repositorio contiene tensores auxiliares, no un modelo ejecutable.
- GPU recomendadas: no aplica. El consumo de memoria al cargar los vectores de normas es mínimo (un vector `[out]` por capa en fp32), aunque el entrenamiento LoRA/DoRA asociado requiere la VRAM del modelo base (FLUX.1-dev, Ideogram4 o Ideogram4x) en NF4.
- GPU de consumo: el uso de estas normas no añade requisitos; la viabilidad depende del modelo de difusion sobre el que se entrene.
- Opciones de despliegue: no aplica como modelo; se consume desde LoRAlab Trainer y se integra en flujos de ComfyUI para la inferencia de los LoRA resultantes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado repositorios comparables de normas DoRA para transformers NF4 en la información proporcionada.

| Repositorio | Contenido | Modelos cubiertos | Licencia |
|---|---|---|---|
| `AcademiaSD/dora_norms_for_training` | Normas de fila DoRA en fp32 | FLUX.1-Dev, Ideogram4, Ideogram4x | other (la de los modelos de origen) |
| Alternativas | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje ni de difusion: no genera contenido por sí mismo.
- Las normas están ligadas a versiones concretas de los repositorios NF4 y de los pesos originales indicados; si esos checkpoints cambian, las normas pueden dejar de ser válidas.
- La licencia es "other" y hereda las condiciones de los modelos de origen (FLUX.1-dev, Ideogram4, Ideogram4x); es necesario revisar cada licencia antes de uso comercial.
- El repositorio aparece con 0 descargas y 0 likes y un tamaño declarado de 0.0 GB, lo que sugiere que puede estar vacío o incompleto en el momento de la consulta.
- No hay información sobre idiomas, benchmarks ni métricas de calidad.
- El uso está pensado exclusivamente para el flujo DoRA NormFix de LoRAlab Trainer; aplicarlo fuera de ese contexto requiere verificar manualmente la correspondencia de capas y dimensiones.

## Enlaces

- Hugging Face: https://huggingface.co/AcademiaSD/dora_norms_for_training
- Modelo base FLUX.1-dev: https://huggingface.co/black-forest-labs/FLUX.1-dev
- Checkpoint NF4 de FLUX.1-dev: https://huggingface.co/diffusers/FLUX.1-dev-bnb-4bit
- Checkpoint NF4 de Ideogram4: https://huggingface.co/unsloth/ideogram-4-nf4-diffusers
- Pesos fp8 de Ideogram4: https://huggingface.co/ideogram-ai/ideogram-4-fp8
