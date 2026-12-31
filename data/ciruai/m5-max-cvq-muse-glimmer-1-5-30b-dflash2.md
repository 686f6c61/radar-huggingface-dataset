# ciruai/M5-Max-CVQ-Muse-Glimmer-1.5-30B-DFlash2

## Resumen

Muse Glimmer 1.5 30B DFlash2 CVQ v4.0 es un modelo borrador (drafter) de decodificacion especulativa publicado por ciruai como complemento compacto de Muse Glimmer 1.5 30B CVQ v4.0, un modelo base de 30 000 millones de parametros de la familia Qwen3 afinado sobre `meta-models/Muse-Glimmer-1.5-30B-assistant`. Su funcion no es generar texto por si mismo de forma autonoma, sino proponer tokens candidatos que el modelo objetivo verifica despues, de modo que la distribucion de salida del modelo principal se mantiene exacta mientras aumenta el rendimiento de decodificacion.

La motivacion principal es el despliegue en Apple Silicon: reduce el tamano de descarga del borrador de 5,5 GB en BF16 a 1,6 GiB, lo que facilita ejecutar el par borrador-verificador en Macs con chip M5 bajo el runtime Ciru RCS para Mac (version 0.2.0-beta.45 o superior). El repositorio ocupa 1,8 GB y se distribuye en formato safetensors con licencia Apache 2.0, sujeta ademas a una politica de uso especifica del autor.

Su relevancia actual radica en que la decodificacion especulativa se ha convertido en una tecnica estandar para reducir la latencia de generacion sin sacrificar calidad, y este paquete ofrece una via de adopcion concreta para hardware de Apple, un entorno tradicionalmente limitado en herramientas de inferencia optimizada respecto a CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3, configurado como borrador de decodificacion especulativa (CVQ v4.0); detalles internos de capas no disponibles |
| Parametros totales | No disponible (el identificador del modelo menciona 30B, pero el recuento no esta verificado) |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | CVQ v4.0 (cuantizacion vectorial compacta del autor); no se detallan otros formatos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0, sujeta a `USAGE_POLICY.md` |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo se presenta como un borrador de decodificacion especulativa del tipo DFlash2, es decir, un componente auxiliar que genera propuestas de tokens de forma rapida para que el modelo objetivo de 30B las valide en una sola pasada. La verificacion por parte del modelo principal garantiza que la distribucion de probabilidad final coincida con la del modelo sin aceleracion, por lo que la decodificacion especulativa actua como una optimizacion de latencia y no como un cambio de comportamiento del modelo.

La base declarada es `meta-models/Muse-Glimmer-1.5-30B-assistant` (revision `f8417c127ef82fd30337acd210ea2a89c9f9f65c`), con etiqueta Qwen3, por lo que la arquitectura subyacente es de tipo transformer y el modelo procede de un proceso de ajuste fino sobre esa base. La innovacion destacada es la cuantizacion CVQ v4.0, que comprime el borrador de 5,5 GB en BF16 a 1,6 GiB manteniendo la verificacion exacta frente al modelo objetivo. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni sobre el uso de RLHF, DPO u otras tecnicas de alineamiento.

## Capacidades

- Generacion de texto como borrador de decodificacion especulativa para Muse Glimmer 1.5 30B CVQ v4.0.
- Verificacion exacta de cada token propuesto por el modelo objetivo de 30B, preservando su distribucion de salida.
- Aceleracion de la decodificacion en Macs con Apple Silicon (chip M5) mediante el runtime Ciru RCS.
- Integracion automatica: Ciru RCS descarga y conecta el borrador con el modelo principal sin configuracion manual.
- Soporte de cuantizacion compacta CVQ v4.0 orientada a reducir el espacio en disco y el ancho de banda de memoria.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: un desarrollador que ejecute Muse Glimmer 1.5 30B CVQ v4.0 en un M5 puede anadir este borrador para reducir la latencia por token generado sin cambiar las respuestas del modelo principal, gracias a la verificacion exacta.
- Despliegue con restricciones de disco y memoria: al ocupar 1,6 GiB en lugar de 5,5 GB en BF16, el borrador cabe en equipos con almacenamiento o memoria unificada limitada, lo que permite habilitar decodificacion especulativa donde antes no era viable.
- Asistentes conversacionales interactivos: en aplicaciones de chat donde la percepcion de fluidez depende del tiempo hasta el primer token y de la velocidad de decodificacion, la aceleracion del borrador mejora la experiencia sin alterar la calidad del modelo de 30B.
- Generacion de codigo asistida en el editor: los escenarios de autocompletado exigen baja latencia; el par borrador-verificador reduce el tiempo de respuesta manteniendo la exactitud del modelo objetivo.
- Evaluacion de tecnicas de decodificacion especulativa: investigadores que comparan borradores DFlash2 con otras estrategias disponen de un paquete reproducible con cuantizacion CVQ v4.0 y verificacion exacta documentada.
- Integracion en pipelines de generacion por lotes: en tareas de resumen o extraccion de informacion con muchos tokens de salida, la aceleracion de decodificacion reduce el coste total de computo por peticion.
- Pruebas de compatibilidad de runtimes: sirve como caso de prueba para validar la integracion de borradores externos en Ciru RCS 0.2.0-beta.45 o superior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica una reduccion del tamano del borrador de 5,5 GB (BF16) a 1,6 GiB y la preservacion de la verificacion exacta del modelo objetivo, sin cifras de throughput, latencia ni evaluaciones de calidad.

## Requisitos de hardware

- VRAM o memoria unificada estimada: no disponible de forma verificada; el repositorio ocupa 1,8 GB y la model card indica 1,6 GiB para el borrador cuantizado. El modelo objetivo de 30B requiere recursos adicionales no especificados en la informacion disponible.
- GPU recomendadas: el modelo esta orientado a Apple Silicon, concretamente Macs con chip M5; no se documentan requisitos para GPU NVIDIA o AMD.
- Compatibilidad con GPU de consumo: disenado para Apple Silicon (M5), no para tarjetas graficas de consumo convencionales.
- Opciones de despliegue: Ciru RCS para Mac version 0.2.0-beta.45 o superior, que descarga y conecta el borrador automaticamente junto al modelo `ciruai/M5-Max-36-CVQ-Muse-Glimmer-1.5-30B`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Funcion | Disponibilidad |
|---|---|---|---|---|---|
| ciruai/M5-Max-CVQ-Muse-Glimmer-1.5-30B-DFlash2 | No disponible (30B en el nombre, sin verificar) | No disponible | Apache 2.0 + politica de uso | Borrador especulativo DFlash2 con CVQ v4.0 | Hugging Face, 0 descargas, 0 likes |
| ciruai/M5-Max-36-CVQ-Muse-Glimmer-1.5-30B | No disponible | No disponible | No disponible en la informacion proporcionada | Modelo objetivo CVQ v4.0 al que acompana este borrador | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-assistant | No disponible (30B en el nombre, sin verificar) | No disponible | No disponible en la informacion proporcionada | Modelo base afinado del que deriva este borrador | Hugging Face |

Otros borradores de decodificacion especulativa de codigo abierto no aparecen en la informacion proporcionada, por lo que la comparativa se limita a los modelos de la misma familia.

## Limitaciones y advertencias

- El modelo es un borrador dependiente: no esta pensado para usarse de forma autonoma y requiere el modelo objetivo Muse Glimmer 1.5 30B CVQ v4.0 en Ciru RCS 0.2.0-beta.45 o superior.
- El recuento de parametros no esta verificado; el tamano del repositorio (1,8 GB) no debe interpretarse como indicador del numero de parametros ni de la VRAM necesaria.
- No se documentan idiomas soportados, lo que impide confirmar cobertura multilingue.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al delegar la verificacion en el modelo objetivo, estos dependen de dicho modelo.
- Licencia Apache 2.0 con restriccion adicional: existe un `USAGE_POLICY.md` cuyo contenido no se detalla en la informacion proporcionada y que puede limitar usos concretos en produccion.
- Dependencia de hardware y runtime: el soporte declarado se limita a Apple Silicon (M5) con Ciru RCS para Mac; no hay evidencia de funcionamiento en CUDA, ROCm u otros backends.
- Modelo con 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- Al ser un borrador especulativo, cualquier mejora de rendimiento depende de la tasa de aceptacion de tokens, que no se ha publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ciruai/M5-Max-CVQ-Muse-Glimmer-1.5-30B-DFlash2
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Modelo objetivo recomendado (Ciru RCS): `ciruai/M5-Max-36-CVQ-Muse-Glimmer-1.5-30B` (referenciado en la model card, sin URL directa en la informacion disponible)
- Politica de uso: `USAGE_POLICY.md` en el repositorio del modelo (contenido no disponible)
