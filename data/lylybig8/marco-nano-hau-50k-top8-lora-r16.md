# lylybig8/Marco-Nano-hau-50k-top8-lora-r16

## Resumen

Marco-Nano-hau-50k-top8-lora-r16 es un checkpoint de ajuste fino (LoRA de rango 16) sobre el modelo base lylybig8/Marco-Nano-Base, publicado por el usuario lylybig8 en Hugging Face. El nombre del repositorio sugiere un entrenamiento de tipo mixture-of-experts con enrutamiento top-8 sobre un conjunto de datos de 50.000 ejemplos ("50k"), aunque la model card no documenta ni confirma estos detalles de forma explícita. El repositorio se describe como un archivo auditado de ficheros fuente que incluye pesos finales, checkpoints intermedios retenidos y estados de optimizador/entrenador cuando están presentes.

La relevancia de este modelo es limitada y de carácter experimental: se trata de un artefacto de entrenamiento con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado, sin licencia especificada y sin idiomas documentados. La model card remite a un índice de repositorio externo (Multilingual-MoE-historical-files) y advierte de que los directorios de checkpoint sin ficheros de pesos se conservan tal cual y no deben asumirse reanudables.

No se dispone de información sobre arquitectura exacta, número de parámetros, longitud de contexto ni composición del dataset de entrenamiento. El tamaño del repositorio (0,4 GB) es coherente con un adaptador LoRA más estados de entrenamiento, no con un modelo completo de pesos abiertos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el tag mixture-of-experts sugiere MoE, sin confirmar) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (tag multilingual, sin listado) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA r16; incluye checkpoints y estados de entrenador) |

## Arquitectura y entrenamiento

La información disponible no permite reconstruir la arquitectura del modelo base Marco-Nano-Base. El nombre del repositorio indica un ajuste LoRA de rango 16 ("lora-r16") con enrutamiento top-8 ("top8") sobre 50.000 ejemplos ("50k"), lo que apunta a una variante de mezcla de expertos con activación de los 8 expertos principales por token, pero la model card no confirma ni detalla esta configuración. El tag mixture-of-experts está presente en los metadatos del repositorio.

El repositorio contiene pesos finales, checkpoints intermedios retenidos y estados de optimizador/entrenador. La model card advierte de que los directorios de checkpoint sin ficheros de pesos se conservan tal cual y no deben asumirse reanudables, y que los adaptadores fuente pueden retener rutas de servidor originales, por lo que debe cargarse explícitamente el repositorio Base público correspondiente al usar esos adaptadores. No se documentan número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF/DPO.

## Capacidades

- No se documentan capacidades específicas en la model card.
- El tag multilingual sugiere soporte multilingüe, sin listado de idiomas ni evaluación.
- El tag mixture-of-experts sugiere arquitectura MoE, sin detalle de enrutamiento confirmado.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo thinking, visión, audio ni capacidades especiales.
- Al ser un checkpoint de ajuste, sus capacidades dependen enteramente del modelo base Marco-Nano-Base, cuyas características no están disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre ajuste LoRA en arquitecturas MoE: el repositorio permite inspeccionar un adaptador r16 con enrutamiento top-8 entrenado sobre 50k ejemplos, útil para estudiar dinámicas de entrenamiento de expertos.
- Reproducción de experimentos de entrenamiento: la inclusión de estados de optimizador y trainer permite analizar curvas de pérdida y estrategias de optimización, siempre que los checkpoints sean reanudables (la model card advierte que no todos lo son).
- Auditoría de artefactos de entrenamiento: el manifiesto UPLOAD_MANIFEST.json y el directorio original_metadata/ permiten trazar el origen de cada fichero, útil en estudios de procedencia de modelos.
- Fine-tuning posterior sobre el adaptador: si se carga junto con el Base explícito, puede servir como punto de partida para nuevos ajustes en dominios concretos, aunque sin garantías de calidad por falta de evaluación publicada.
- Docencia sobre flujos de publicación de modelos: sirve como ejemplo de repositorio de checkpoints con metadatos preservados byte a byte y advertencias de reanudabilidad.
- Comparación de estrategias de adaptación: útil para contrastar LoRA r16 frente a otros rangos o métodos de ajuste sobre el mismo base, si se dispone de los artefactos correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base Marco-Nano-Base, cuyos parámetros se desconocen).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin conocer el tamaño del base.
- Opciones de despliegue: no documentadas; al ser un adaptador LoRA, requeriría cargarse junto con el base mediante frameworks compatibles (PEFT, transformers), sin que la model card especifique ninguno.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma familia (Marco-Nano) con especificaciones publicadas, ni alternativas de referencia con parámetros, contexto o licencia documentados en la información proporcionada.

## Limitaciones y advertencias

- Ausencia total de licencia: no se especifica licencia, lo que impide determinar si el uso comercial está permitido.
- Sin evaluación publicada: no hay benchmarks ni métricas de calidad, por lo que no puede recomendarse para producción.
- Model card mínima: no documenta arquitectura, parámetros, contexto, idiomas ni dataset de entrenamiento.
- Checkpoints potencialmente no reanudables: la propia model card advierte que los directorios sin ficheros de pesos no deben asumirse reanudables.
- Rutas de servidor en adaptadores: los configs de adaptador pueden retener rutas originales, lo que exige cargar el Base público explícitamente y puede provocar errores de carga si no se hace.
- Riesgo de alucinación y sesgos: no evaluables por falta de información; al depender del base, hereda sus sesgos y limitaciones sin que se hayan documentado.
- Repositorio sin tracción: cero descargas y cero likes, sin señales de validación por la comunidad.
- Fecha de creación futura (2026-12-14): inconsistencia temporal que conviene verificar antes de confiar en los metadatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lylybig8/Marco-Nano-hau-50k-top8-lora-r16
- Índice de repositorio completo: https://huggingface.co/lylybig8/Multilingual-MoE-historical-files
- Modelo base: https://huggingface.co/lylybig8/Marco-Nano-Base
