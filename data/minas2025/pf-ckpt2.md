# minas2025/pf-ckpt2

## Resumen

`minas2025/pf-ckpt2` no es un modelo publicado, sino un directorio de trabajo privado alojado en un repositorio público de Hugging Face. La model card lo declara explícitamente: contiene checkpoints de entrenamiento en crudo (`mr/`), arrays intermedios de un corpus concreto (`corpus/`), hojas de contacto internas (`sheets/`) y scripts de investigación (`*.py`), todo ello sobrescrito cada pocos minutos mientras el entrenamiento está en marcha. No hay pipeline declarado, ni licencia, ni idiomas, ni contrato de configuración que garantice que los pesos carguen fuera del proyecto original.

El repositorio ocupa 35,5 GB y fue creado el 3 de diciembre de 2026, con una actualización ese mismo día. El autor, minas2025 (minas fostieris), no ofrece tabla de evaluación, etiqueta de versión ni código de inferencia. Según la propia model card, el material es público únicamente por límites de almacenamiento, no porque se haya publicado como entregable.

La relevancia de esta ficha es, por tanto, negativa: sirve para documentar por qué este repositorio no debe descargarse ni evaluarse como modelo. Cualquier fichero descargado queda obsoleto en minutos y puede estar a medio escribir. Las únicas fuentes de datos declaradas son tres conjuntos de pixel art (`Angais/pixel-art-atlas-1.4m` con CC0, `azygod/pixelart-172k` con MIT y `Chan-Y/pixelart-308k` con CC-BY-4.0), lo que sugiere un proyecto de generación de imágenes pixel art, pero no se especifica arquitectura, tamaño ni contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repo contiene checkpoints en crudo y arrays intermedios, sin formato de pesos publicado) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo: la model card no menciona transformer, MoE, SSM ni ningún híbrido, ni tampoco el número de parámetros o de tokens de entrenamiento. Lo único que se deduce del contenido del repositorio es que se trata de un entrenamiento en curso, con checkpoints volcados en `mr/` cada pocos minutos y arrays intermedios en `corpus/` construidos para una ejecución concreta.

El corpus de entrenamiento deriva de tres datasets de pixel art con licencias permisivas: `Angais/pixel-art-atlas-1.4m` (CC0), `azygod/pixelart-172k` (MIT) y `Chan-Y/pixelart-308k` (CC-BY-4.0, con atribución a Chan-Y en Hugging Face). No se documenta composición final del dataset, número de tokens, ni si hubo RLHF, DPO u otra fase de alineamiento. Tampoco se describe ninguna innovación técnica de decodificación o atención.

## Capacidades

- No se declara ninguna capacidad verificable: la model card indica expresamente que no es un modelo, sino un directorio de trabajo.
- No hay soporte documentado de tool calling ni function calling.
- No hay soporte documentado de agentes ni de razonamiento multi-paso.
- No se declaran capacidades multilingües.
- No se declara modo thinking, visión, audio ni ninguna capacidad especial.
- El único dominio inferible por los datasets de entrenamiento es la generación de pixel art, sin confirmación de que el modelo resultante lo haga bien.

## Casos de uso

- Ninguno en producción: el repositorio no es un entregable y la model card desaconseja explícitamente su descarga.
- Auditoría de licencias de corpus: un equipo legal podría revisar `corpus/` para verificar el cumplimiento de CC0, MIT y CC-BY-4.0, aunque la model card traslada esa responsabilidad a quien lo reutilice.
- Estudio de prácticas de versionado: sirve como ejemplo negativo de por qué no conviene alojar checkpoints en curso en un repositorio público sin etiquetas de versión.
- Reproducción de investigación: solo tendría sentido dentro del proyecto original, con acceso a los scripts de `*.py`, muchos de los cuales la propia card describe como rotos por diseño.
- Referencia para pipelines de entrenamiento de pixel art: los nombres de los datasets permiten localizar las fuentes originales y reconstruir un corpus propio con licencias claras.
- Formación: útil como caso práctico de por qué un repositorio de Hugging Face no equivale a un modelo publicado, y de los riesgos de consumir artefactos intermedios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no hay pesos en formato cargable ni configuración publicada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; sin arquitectura ni tamaño declarados no puede estimarse.
- Opciones de despliegue: no disponible; no hay código de inferencia ni contrato de configuración, y la model card no promete que ningún checkpoint cargue fuera del proyecto.
- Latencia y throughput: no disponible.
- Almacenamiento: el repositorio ocupa 35,5 GB, pero su contenido se sobrescribe, por lo que el tamaño descargado no es estable.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables porque no se ha identificado la arquitectura, el tamaño ni la tarea exacta del proyecto, y la model card niega que exista un modelo entregable con el que comparar.

## Limitaciones y advertencias

- El repositorio no es un modelo publicado: la model card lo describe como un directorio de trabajo privado alojado en un host público, sin soporte.
- Los checkpoints de `mr/` se sobrescriben cada pocos minutos durante el entrenamiento; cualquier descarga queda obsoleta casi de inmediato y puede estar a medio escribir.
- No hay validación, evaluación ni garantía de que los checkpoints carguen fuera del proyecto original.
- No hay licencia declarada para el modelo; solo se documentan las licencias de los corpus de origen (CC0, MIT y CC-BY-4.0 con atribución a Chan-Y).
- Quien reutilice o espeje `corpus/` asume la responsabilidad de arrastrar esas licencias y atribuciones.
- No se declaran sesgos conocidos, pero tampoco se ha evaluado el modelo, por lo que no puede descartarse ninguno.
- Riesgo de alucinación: no evaluable al no existir un modelo publicado.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de uso comercial: no disponibles, al no haber licencia del modelo.
- Para producción: no usar. La propia model card recomienda esperar a una release con etiqueta de versión, tabla de evaluación y licencia declarada; mientras no exista, el modelo no está listo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/minas2025/pf-ckpt2
- Perfil del autor en Hugging Face: https://huggingface.co/minas2025/models
- Dataset `Angais/pixel-art-atlas-1.4m` (CC0): https://huggingface.co/datasets/Angais/pixel-art-atlas-1.4m
- Dataset `azygod/pixelart-172k` (MIT): https://huggingface.co/datasets/azygod/pixelart-172k
- Dataset `Chan-Y/pixelart-308k` (CC-BY-4.0): https://huggingface.co/datasets/Chan-Y/pixelart-308k
