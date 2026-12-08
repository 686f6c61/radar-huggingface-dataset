# bartowski/iapp_OpenThai2.2-Qwen4-35b-a3b-GGUF

## Resumen

OpenThai2.2-Qwen4-35b-a3b es un modelo de lenguaje y vision (image-text-to-text) desarrollado por iapp, obtenido mediante ajuste fino del modelo Qwen4-35B-A3B, un mixture-of-experts de la familia Qwen4. Su objetivo principal es responder de forma fiable en tailandes e ingles, evitando la aparicion de caracteres de otros sistemas de escritura, un problema habitual en modelos multilingues ajustados sobre bases no tailandesas. La ficha que nos ocupa corresponde a la cuantizacion GGUF realizada por bartowski a partir del checkpoint original.

El modelo combina capacidades de razonamiento (con un modo de pensamiento que puede desactivarse por peticion), soporte de tool calling y entrada multimodal de texto e imagen mediante un fichero mmproj separado. La arquitectura es de tipo MoE, con un total de 56.376.690.560 parametros segun los datos de safetensors del checkpoint, aunque la nomenclatura comercial del modelo lo etiqueta como 35b-a3b (aproximadamente 35.000 millones de parametros con unos 3.000 millones activos por token).

Esta publicacion es relevante porque pone a disposicion de la comunidad un conjunto amplio de cuantizaciones GGUF optimizadas con imatrix y compatibles con llama.cpp, lo que permite ejecutar un modelo MoE multimodal de gran tamano en hardware de consumo o en servidores modestos segun el nivel de cuantizacion elegido. La licencia Apache 2.0 facilita su adopcion tanto en investigacion como en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con capacidades vision-language |
| Parametros totales | 56.376.690.560 (segun safetensors del checkpoint; etiquetado comercial 35b-a3b) |
| Parametros activos | Aproximadamente 3.000 millones (denominacion a3b); no disponible el desglose exacto |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q4_K_L, Q4_K_M, Q4_1, IQ4_NL, IQ4_XS, Q4_0, Q3_K_L, IQ3_M, Q3_K_M, Q3_K_S, IQ3_XS (lista truncada en la informacion recibida) |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones para llama.cpp); fichero mmproj separado para vision |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de tipo mixture-of-experts de la familia Qwen4. La variante OpenThai2.2 ha sido ajustada por iapp para especializarse en respuestas en tailandes e ingles, con el objetivo explicito de eliminar caracteres de otros alfabetos que suelen colarse en las salidas de modelos multilingues. Incorpora un modo de razonamiento previo a la respuesta que puede desactivarse por peticion, lo que permite equilibrar latencia y calidad segun el caso de uso.

La cuantizacion de bartowski se ha realizado con llama.cpp release b13019 y emplea imatrix (matriz de importancia) para preservar la calidad de los pesos mas sensibles en cada nivel de compresion. El modelo soporta decodificacion especulativa mediante MTP (multi-token prediction), una tecnica que acelera la generacion al predecir varios tokens por paso. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el ajuste fino.

## Capacidades

- Generacion de texto conversacional en tailandes e ingles, con control para evitar caracteres de otros sistemas de escritura.
- Razonamiento previo a la respuesta (modo de pensamiento activable o desactivable por peticion).
- Entrada multimodal de imagen y texto mediante el fichero mmproj, con pipeline image-text-to-text.
- Soporte de tool calling y function calling, segun las etiquetas del modelo.
- Capacidades de razonamiento multi-paso orientadas a flujos de agente.
- Decodificacion especulativa MTP para acelerar la inferencia.
- Compatibilidad con endpoints de inferencia (etiqueta endpoints_compatible).

## Casos de uso

- Atencion al cliente en tailandes: el modelo puede gestionar conversaciones multi-turno en tailandes con salidas limpias, sin caracteres de otros alfabetos, lo que reduce errores de presentacion en interfaces de usuario.
- Procesamiento de documentos con imagenes: gracias a la entrada image-text-to-text, puede extraer y resumir informacion de capturas, formularios escaneados o diagramas, combinando vision y generacion de texto en un solo paso.
- Asistentes con tool calling: la integracion de function calling permite conectarlo a APIs externas para consultas de datos, reservas o automatizacion de tareas administrativas.
- Razonamiento desactivable en produccion: en tareas simples se puede desactivar el modo de pensamiento para reducir latencia, y activarlo en consultas complejas que requieran varios pasos.
- Despliegue local en hardware de consumo: las cuantizaciones Q3 y Q4 (entre 28 y 36 GB) permiten ejecutar el modelo en estaciones de trabajo con GPU de gama alta o en configuraciones con RAM abundante mediante llama.cpp.
- Flujos de agente multi-paso: la combinacion de razonamiento, tool calling y contexto conversacional lo hace adecuado para pipelines que encadenan varias llamadas a herramientas antes de dar una respuesta final.
- Investigacion en modelos tailandeses: al estar bajo Apache 2.0 y en formato GGUF, sirve como base para experimentos de cuantizacion, evaluacion multilingue y comparativas con otros modelos de la region.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: bf16 requiere unos 113 GB; Q8_0 unos 60 GB; Q6_K unos 53 GB; Q5_K_M unos 41 GB; Q4_K_M unos 36 GB; IQ4_XS unos 32 GB; Q3_K_M unos 29 GB; IQ3_XS unos 28,6 GB. A estas cifras hay que sumar la memoria del fichero mmproj para vision y el espacio de contexto.
- GPU recomendadas: para bf16 y Q8_0, multiples A100 o H100; para Q6_K y Q5_K_M, A100 80 GB o H100; para Q4_K_M e inferiores, una RTX 4090 (24 GB) no basta para el modelo completo, por lo que se requiere reparto entre GPU y RAM o configuraciones multi-GPU.
- Cabe en GPU de consumo solo con reparto parcial (offloading) entre VRAM y RAM del sistema; las cuantizaciones Q3 e IQ3 (28-30 GB) son las mas viables en equipos con 32 GB de RAM o mas.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, y servidores compatibles con endpoints de inferencia; el soporte de vision requiere cargar el fichero mmproj junto al modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa MTP puede mejorar el throughput respecto a la generacion estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OpenThai2.2-Qwen4-35b-a3b (esta ficha) | 56,4 B totales, ~3 B activos | No disponible | Apache 2.0 | GGUF, safetensors | Multimodal, tailandes e ingles, tool calling, razonamiento desactivable |
| Qwen4-35B-A3B (base) | ~35 B, ~3 B activos | No disponible | No disponible en la informacion | safetensors | Modelo base sin ajuste tailandes; sin cuantizaciones GGUF de bartowski en la informacion |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de otros modelos tailandeses MoE en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; al derivar de Qwen4 y ajustarse sobre datos tailandeses e ingleses, puede heredar sesgos de la base y del corpus de ajuste.
- Riesgo de alucinacion: inherente a los modelos generativos; el modo de razonamiento no elimina la posibilidad de respuestas incorrectas, especialmente en dominios especializados.
- Limitaciones de idioma: el modelo esta orientado a tailandes e ingles; su rendimiento en castellano u otros idiomas no esta documentado y probablemente sea limitado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4 y de los datos de ajuste antes de desplegarlo en produccion.
- Caveats de produccion: la vision requiere cargar el fichero mmproj por separado; el prompt format no esta documentado en la model card de la cuantizacion (remite a la pagina del modelo original); las cuantizaciones Q3_K_S e inferiores no se recomiendan por perdida de calidad; el tamano del repo (880,3 GB) implica descargas parciales de ficheros concretos.
- El modo de pensamiento consume tokens adicionales; en produccion conviene desactivarlo para tareas simples y medir el impacto en latencia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/iapp_OpenThai2.2-Qwen4-35b-a3b-GGUF
- Modelo base: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp usada para la cuantizacion: https://github.com/ggml-org/llama.cpp/releases/tag/b13019
- Cuantizacion recomendada Q4_K_M: https://huggingface.co/bartowski/iapp_OpenThai2.2-Qwen4-35b-a3b-GGUF/blob/main/iapp_OpenThai2.2-Qwen4-35b-a3b-Q4_K_M.gguf
