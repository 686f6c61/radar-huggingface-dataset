# aangarita/GEMMA4-26b-mxfp4-IT-AB-QD.gguf

## Resumen

GEMMA4-26b-mxfp4-IT-AB-QD.gguf es un repositorio alojado en Hugging Face por el usuario aangarita bajo licencia Apache 2.0. El nombre del repositorio sugiere una variante del modelo Gemma de cuarta generacion, con 26 mil millones de parametros, cuantizacion MXFP4, ajuste de instrucciones (IT), y las siglas AB y QD, presumiblemente asociadas a tecnicas de cuantizacion o destilacion. Sin embargo, la model card publicada no contiene ninguna descripcion tecnica, documentacion de arquitectura, datos de entrenamiento ni informacion sobre el proceso de conversion.

El repositorio no presenta pipeline declarado, no especifica idiomas soportados y no incluye ningun tipo de documentacion mas alla de la etiqueta de licencia. Fue creado y actualizado en la misma fecha (7 de diciembre de 2026), sin descargas ni interacciones registradas. Esto lo convierte en un artefacto sin validacion comunitaria ni trazabilidad tecnica verificable.

Por tanto, esta ficha se limita a documentar lo que el repositorio declara explicitamente y marca como "no disponible" cualquier dato que no pueda confirmarse a partir de la informacion proporcionada. No se debe asumir que el modelo funciona, que corresponde realmente a una familia Gemma 4, ni que las tecnicas de cuantizacion indicadas en el nombre se hayan aplicado correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 26 mil millones (inferido del nombre del repositorio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (inferido del nombre del repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (inferido de la extension del repositorio) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la model card del repositorio. El nombre sugiere una base Gemma 4 de 26 mil millones de parametros con ajuste de instrucciones, pero no hay confirmacion documental de la arquitectura subyacente (transformer denso, MoE, hibrida u otra), ni del numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similares.

Tampoco se documenta el proceso de cuantizacion a MXFP4 ni el pipeline de conversion a GGUF. Las siglas AB y QD del nombre del repositorio no se explican en ningun lugar de la model card. No hay informacion sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- No se documentan capacidades especificas en la model card.
- No se confirma soporte de generacion de texto, razonamiento, codigo o matematicas.
- No se confirma soporte de tool calling ni function calling.
- No se confirma soporte de agentes ni razonamiento multi-paso.
- No se confirma capacidad multilingue.
- No se confirma ningun modo especial (thinking mode, vision, audio).

## Casos de uso

No es posible recomendar casos de uso concretos sin documentacion tecnica verificable. Un repositorio sin model card, sin benchmarks y sin validacion comunitaria no ofrece garantias suficientes para su adopcion en produccion. Cualquier uso requeriria una evaluacion empirica previa por parte del equipo adoptante, incluyendo pruebas de calidad, seguridad y comportamiento en los escenarios objetivo. Mientras no se publique documentacion adicional, no se pueden enumerar casos de uso realistas con fundamento tecnico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. Como referencia orientativa para un modelo denso de 26 mil millones de parametros en cuantizacion de 4 bits, se requeririan aproximadamente 14-16 GB solo para los pesos, mas overhead de contexto y cache KV. Esta estimacion es generica y no esta confirmada para este repositorio concreto.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada. Si la cuantizacion MXFP4 se ha aplicado correctamente, podria caber en GPU con 24 GB de VRAM (RTX 3090, RTX 4090) o incluso en configuraciones de 16 GB con contexto reducido, pero no hay validacion documentada.
- Opciones de despliegue: el formato GGUF es compatible con llama.cpp y Ollama, pero no se confirma que el archivo sea funcional ni que la cuantizacion MXFP4 sea soportada por las versiones actuales de dichos runners.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se ha identificado en la informacion proporcionada ningun modelo comparable validado, y el propio repositorio carece de datos que permitan establecer una comparacion fundamentada con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de model card: no hay documentacion de arquitectura, entrenamiento, datos ni evaluacion.
- Sin validacion comunitaria: cero descargas y cero likes en el momento de la consulta, lo que impide verificar que el artefacto sea funcional.
- Procedencia incierta: no se confirma que el modelo corresponda realmente a una familia Gemma 4 ni que el autor tenga relacion con el desarrollador original.
- Riesgo de artefacto defectuoso: sin pruebas publicadas, no se puede descartar que el archivo GGUF este corrupto, mal cuantizado o incompleto.
- Riesgo de alucinacion: no evaluado.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto o idioma: no documentadas.
- Licencia Apache 2.0 declarada, lo que en principio permitiria uso comercial, pero la ausencia de trazabilidad sobre el modelo base impide confirmar que los terminos de la licencia original se respeten en esta redistribucion.
- No apto para produccion sin evaluacion previa exhaustiva por parte del equipo adoptante.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aangarita/GEMMA4-26b-mxfp4-IT-AB-QD.gguf
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
