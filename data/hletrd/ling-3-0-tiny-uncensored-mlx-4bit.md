# hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit

## Resumen

Ling-3.0-tiny-Uncensored-MLX-4bit es una versión cuantizada a 4 bits en formato MLX del modelo Ling-3.0-tiny, publicado por el usuario hletrd sobre el modelo base inclusionAI/Ling-3.0-tiny. Se trata de un modelo de generación de texto y conversación de arquitectura híbrida (bailing_hybrid) con mezcla de expertos (MoE), que además ha sido sometido a un proceso de "abliteración" para eliminar los mecanismos de rechazo (uncensored).

Su relevancia práctica radica en que permite ejecutar el modelo en hardware Apple Silicon (Mac con chip M) gracias al formato MLX optimizado para GPU unificada de Apple y a la cuantización 4-bit, lo que reduce el tamaño del repositorio a 4,9 GB. Es un lanzamiento reciente (diciembre de 2026) con licencia MIT, lo que facilita su integración y redistribución.

La disponibilidad está restringida (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (tag `bailing_hybrid`), código personalizado (`custom_code`) |
| Parametros totales | no disponible (el recuento del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX safetensors) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo deriva de inclusionAI/Ling-3.0-tiny, cuya arquitectura se identifica en las etiquetas como `bailing_hybrid` (híbrida con mezcla de expertos) y requiere `custom_code` para su carga. La versión aquí descrita es una cuantización a 4 bits generada para el framework MLX de Apple, con un tamaño total de repositorio de 4,9 GB.

Respecto al entrenamiento, no se ha publicado en la información disponible el número de tokens, la composición del dataset, ni si se aplicó RLHF o DPO. El modelo ha sido abliterado (etiquetas `abliterated` y `uncensored`), un post-procesado que modifica los pesos para reducir la tendencia del modelo a rechazar peticiones; no se dispone de detalles sobre el método exacto ni sobre su evaluación posterior.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`).
- Modo conversacional (tag `conversational`).
- Arquitectura MoE con capacidades de razonamiento propias del modelo base, aunque no se documentan resultados específicos.
- Modelo desbloqueado (uncensored/abliterated): reduce los rechazos ante peticiones sensibles.
- Capacidades multilingües: no disponible.
- Soporte de tool calling, agentes o capacidades multimodales (visión, audio): no disponible en la información disponible.
- Ejecución optimizada en Apple Silicon mediante MLX.

## Casos de uso

- Inferencia local en Mac: el formato MLX y la cuantización 4-bit (4,9 GB) permiten ejecutar el modelo en un Mac con chip M (por ejemplo, 16 GB de memoria unificada), ideal para prototipos y desarrollo sin GPU dedicada.
- Asistentes conversacionales sin filtros: thanks al proceso de abliteración, resulta útil en investigación sobre comportamiento de modelos sin mecanismos de rechazo.
- Generación de texto creativo: para escritura narrativa o guiones donde los modelos alineados suelen rechazar contenido sensible legítimo.
- Estudios sobre seguridad y alineación: el modelo sirve como referencia para comparar respuestas censuradas frente a no censuradas en el mismo modelo base.
- Experimentación con arquitecturas MoE híbridas: útil para investigadores que quieren estudiar el comportamiento de la arquitectura `bailing_hybrid` en un entorno ligero.
- Puntos de partida para fine-tuning: el formato safetensors y la licencia MIT facilitan adaptarlo y redistribuirlo en proyectos derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio pesa 4,9 GB, por lo que la inferencia en 4-bit requiere aproximadamente 5-6 GB de memoria unificada o VRAM, más el overhead de contexto (no disponible).
- Diseñado para MLX, es decir, hardware Apple Silicon (M1/M2/M3/M4 y posteriores); funciona también con CPU de Apple, aunque con mayor latencia.
- Cabe en Mac de 16 GB de memoria unificada; en Mac de 8 GB puede resultar justo.
- Despliegue: predictivamente mediante `mlx-lm` de Apple; para pipelines alternativos (llama.cpp, Ollama, vLLM, TGI) no se proporciona soporte ni información en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Cuantización | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-Uncensored-MLX-4bit | MoE híbrida (bailing_hybrid) | 4-bit | MLX safetensors | MIT | Gated |
| inclusionAI/Ling-3.0-tiny (base) | MoE híbrida (bailing_hybrid) | Original (no disponible) | no disponible | no disponible | no disponible |
| Alternativas de misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Al ser un modelo abliterado (uncensored), puede producir contenido inapropiado, dañino o sesgado sin los filtros habituales; no se recomienda su uso en producción dirigida al público sin moderación externa.
- El proceso de abliteración puede degradar la calidad o coherencia del modelo respecto al base; no hay evaluaciones publicadas que lo cuantifiquen.
- Riesgo de alucinación inherente a los modelos generativos de lenguaje; no hay datos que lo mitiguen.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face.
- Longitud de contexto e idiomas soportados no documentados; no asumir capacidades multilingües.
- Cuantización 4-bit: pérdida de precisión frente a pesos originales, con posible deterioro en tareas de razonamiento o código.
- Requiere `custom_code` para cargar; posible problema con entornos que no permitan ejecución de código personalizado.
- Licencia MIT: permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el usuario.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit
- Modelo base: inclusionAI/Ling-3.0-tiny (referenciado en las etiquetas del repo; sin URL en la información disponible)
- Otros enlaces (papers, blogs, repos, demos): no disponible
