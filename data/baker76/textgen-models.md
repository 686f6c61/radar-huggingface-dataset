# baker76/textgen-models

## Resumen

`baker76/textgen-models` no es un modelo completo, sino un repositorio de artefactos auxiliares para textserver, el fork de Baker76 de Nibbler (proyecto de Helge Keck, MIT). Su contenido principal es un unico archivo safetensors de 415 MB con solo 44 tensores que una variante "uncensored" de Qwen4-35B-A3B modifica respecto al modelo base.

El repositorio actua como parche de pesos: textserver carga estos tensores por encima de los de `nvidia/Qwen4-35B-A3B-NVFP4` cuando se arranca con la opcion `--uncensored`, que esta desactivada por defecto. El modelo base referenciado es un Qwen4 de 35.000 millones de parametros totales con arquitectura MoE (35B-A3B), aunque la informacion disponible no detalla el numero exacto de parametros activos ni la longitud de contexto.

Es relevante por dos motivos: elimina la necesidad de descargar y almacenar una copia completa del modelo modificado para aplicar la variante heretic, y documenta de forma transparente que los tensores provienen de una variante con el alineamiento de seguridad sustancialmente reducido. Su caso de uso practico se limita a investigacion y experimentacion, no a servicios publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4); el repositorio solo contiene tensores parcheados, no la arquitectura completa |
| Parametros totales | 35B (según el nombre del modelo base `Qwen4-35B-A3B`) |
| Parametros activos | A3B (indicado en el nombre; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 para los tensores del parche; el modelo completo se carga en NVFP4 segun la model card |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (un archivo: `heretic-v3-44.safetensors`) |

Otros datos del repositorio: tamano total de 0,4 GB, 0 descargas, 0 likes, creado el 19 de diciembre de 2026, actualizado el 20 de diciembre de 2026.

## Arquitectura y entrenamiento

El archivo `uncensored-heretic-v3/heretic-v3-44.safetensors` contiene 415.242.280 bytes correspondientes a 44 tensores en BF16 que `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3` modifico respecto a `Qwen/Qwen4-35B-A3B`. Segun la model card, son las proyecciones de salida de los mecanismos de atencion y de atencion lineal, y las proyecciones down del experto compartido, en las capas 18 a 39. Los tensores se copiaron sin cambios desde la revision `f007c8c8a042a62c4e42eeb95e9003f3b560696e` y un `manifest.json` registra para cada uno su archivo de origen y su SHA-256.

Los cambios fueros realizados con Heretic, la herramienta de p-e-w, que reduce el alineamiento de seguridad de modelos abiertos. No hay informacion sobre el dataset ni el proceso de entrenamiento del Qwen4-35B-A3B original en los materiales proporcionados. La innovacion tecnica del repositorio es de distribucion, no de entrenamiento: un parche minimo de 44 tensores que evita duplicar el modelo completo y que se aplica de forma selectiva en tiempo de carga mediante el flag `--uncensored` de textserver.

## Capacidades

- El repositorio no define capacidades inherentes: las capacidades se heredan del modelo base `Qwen4-35B-A3B` sobre el que se aplica el parche.
- Segun la model card, la variante heretic reduce sustancialmente el alineamiento de seguridad, lo que aumenta la probabilidad de generar contenido danino, inexacto u ofensivo.
- Textserver es el consumidor previsto: carga los tensores por encima de `nvidia/Qwen4-35B-A3B-NVFP4` solo cuando se activa `--uncensored`.
- No hay informacion disponible sobre tool calling, soporte de agentes, capacidades multilingues, razonamiento o vision en los materiales proporcionados.

## Casos de uso

- Investigacion sobre desalineamiento y seguridad: cargar el parche sobre el modelo NVFP4 con `--uncensored` permite estudiar sistematicamente el efecto de modificaciones localizadas en proyecciones de salida de atencion y del experto compartido en un rango concreto de capas (18-39).
- Evaluacion de red-teaming en laboratorio: los autores indican que la variante reduce el alineamiento, por lo que puede usarse para probar la eficacia de clasificadores o filtros en un entorno de investigacion controlado, nunca en servicio publico.
- Estudio de tecnicas de abliteracion y heretic: el repositorio expone exactamente que tensores se modificaron y donde, lo que facilita reproducir o comparar el efecto de cada intervencion frente al modelo base.
- Reproducibilidad en pipelines de investigacion: el `manifest.json` con SHA-256 por tensor y el hash del revision del modelo de origen permiten reconstruir el parche de forma verificable en un entorno offline.
- Pruebas de carga de parches en servidores de inferencia: textserver carga los tensores dinamicamente segun el flag, lo que sirve para validar mecanismos de aplicacion de deltas de pesos en memoria sin duplicar el modelo.
- Prototipado de configuraciones hibridas NVFP4/BF16: el archivo safetensors permite probar como afecta mezclar pesos en BF16 (parche) sobre un checkpoint en NVFP4 (base) en una instalacion local de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para el propio parche: ~0,4 GB en disco y en memoria para los 44 tensores en BF16 (415.242.280 bytes), sin contar el modelo completo.
- VRAM para inferencia real: depende del modelo base `Qwen4-35B-A3B` en NVFP4, cuyos requisitos no se detallan en la model card; el nombre indica 35.000 millones de parametros totales con A3B activos.
- GPU recomendadas: no disponible. La variante NVFP4 del base sugiere soporte para GPUs NVIDIA con aceleracion de float4 de 4 bits (generacion Blackwell o posterior), pero no se especifican modelos concretos.
- Posibilidad de ejecucion en GPU de consumo: no se puede confirmar sin los requisitos del modelo base.
- Opciones de despliegue: textserver, el fork de Baker76 de Nibbler (Helge Keck, MIT), iniciado con el flag `--uncensored`; el parche carga sobre `nvidia/Qwen4-35B-A3B-NVFP4`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Relacion con este repo |
|---|---|---|---|---|---|
| baker76/textgen-models (este) | Parche de 44 tensores | no disponible | Apache-2.0 | Hugging Face, 0 descargas | Artefacto de parche |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3 | 35B (A3B) | no disponible | Apache-2.0 | Hugging Face | Modelo completo origen del parche |
| Qwen/Qwen4-35B-A3B | 35B (A3B) | no disponible | Apache-2.0 | Hugging Face | Modelo base sin modificar |
| nvidia/Qwen4-35B-A3B-NVFP4 | 35B (A3B) | no disponible | Apache-2.0 | Hugging Face | Base cuantizada sobre la que se aplica el parche |

## Limitaciones y advertencias

- Sesgos: no hay informacion sobre sesgos del modelo base ni de la variante heretic; la model card advierte de que la reduccion del alineamiento de seguridad hace mas probable contenido danino, inexacto u ofensivo.
- Alucinacion: no se puede evaluar sin datos del modelo base; el parche no introduce mejoras comprobadas de fiabilidad, solo modifica proyecciones seleccionadas.
- Restriccion de uso: los autores de la variante heretic piden que no se despliegue en servicios publicos o orientados a usuario final; su uso previsto es solo investigacion y experimentacion.
- El repositorio no es un modelo funcional por si solo: requiere el checkpoint base NVFP4 y textserver para cargar los tensores.
- `--uncensored` esta desactivado por defecto en textserver; activarlo cambia el comportamiento del modelo de forma significativa.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de rendimiento ni de estabilidad.
- Los campos de contexto, idiomas, pipeline y detalles de entrenamiento no estan disponibles y no deben asumirse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/baker76/textgen-models
- Modelo origen del parche: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base NVFP4: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Heretic (herramienta de reduccion de alineamiento): https://github.com/p-e-w/heretic
- Nibbler (proyecto original, MIT): https://github.com/HelgeMagnusKeck/Nibbler
