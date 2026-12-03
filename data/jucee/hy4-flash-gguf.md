# jucee/Hy4-flash-GGUF

## Resumen

Hy4-flash es un modelo de lenguaje de gran escala desarrollado por Tencent, distribuido originalmente en formato safetensors y aquí reempaquetado en GGUF por el usuario jucee para su uso con la aplicación Jucee en hardware Apple Silicon. Con 222.679 millones de parámetros totales, se posiciona en la categoría de modelos densos de gran tamaño, aunque la model card del reempaquetado no especifica si emplea una arquitectura MoE ni el número de parámetros activos. El contexto máximo documentado en los benchmarks alcanza los 32K tokens.

La relevancia de esta ficha concreta reside en su enfoque de despliegue: no es una conversión GGUF genérica, sino un paquete optimizado para ejecutarse en un solo Mac de gama alta o en un clúster de dos máquinas mediante Thunderbolt 5 RDMA, con decodificación especulativa DFly2 y una técnica de streaming desde disco denominada Engram que permite mantener residentes solo 98 GiB de los 157 GiB del cuantizado Q4_K_M. Esto rebaja el umbral de hardware necesario para un modelo de este tamaño.

El modelo incluye capacidades de visión mediante un sidecar `mmproj` en bf16, y se distribuye bajo la Tencent Hy License, versión 1.0, lo que condiciona el uso comercial. La información pública disponible se limita a la model card del reempaquetado; los detalles de entrenamiento, composición del dataset y métricas de calidad no están documentados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer denso de gran escala; no se confirma MoE ni híbrida) |
| Parametros totales | 222.679.844.717 |
| Parametros activos | no disponible |
| Longitud de contexto | 32K tokens documentados en benchmarks (máximo real no disponible) |
| Tipos de cuantizacion | Q4_K_M (157 GiB en disco), Q8_0 (213 GiB en disco), mmproj bf16 (1,0 GiB) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (Tencent Hy License, Version 1.0) |
| Formato de pesos | GGUF (dos shards por cuantización) y safetensors en el modelo base |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base más allá de su tamaño (222.679 millones de parámetros) y de la existencia de un componente de visión servido como sidecar `mmproj` en bf16. No se especifica si se trata de un transformer denso convencional, un MoE o una arquitectura híbrida, ni se documentan el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF, DPO u otras).

Lo que sí está documentado es la capa de optimización para inferencia añadida por el reempaquetado: decodificación especulativa con un modelo borrador DFly2 (publicado en `jucee/Hy4-flash-DFly2`, derivado del último shard de `tencent/Hy4-flash`) y una técnica de gestión de memoria llamada Engram, que mantiene 59 GiB de pesos en disco y los transmite bajo demanda, dejando 98 GiB residentes en el caso de Q4_K_M. Esta combinación es la que permite ejecutar el modelo en una máquina de 128 GB de RAM unificada.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta `conversational` del repositorio.
- Procesamiento de imágenes mediante el sidecar de visión `mmproj-Hy4-flash-bf16.gguf`, que debe cargarse junto con los pesos principales.
- Contexto largo de hasta 32K tokens, verificado en los benchmarks de prefill y decode.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que sugiere exposición mediante una API compatible con OpenAI.
- Ejecución distribuida entre dos máquinas Apple Silicon con co-prefill, manteniendo salidas bit a bit idénticas respecto a la ejecución en una sola máquina.
- No se documentan en la información disponible capacidades específicas de tool calling, razonamiento multi-paso, modo thinking, audio ni matemáticas avanzadas.

## Casos de uso

- Asistentes conversacionales de contexto largo en estación de trabajo: con 32K tokens de ventana y 73-88 tok/s de decodificación en un Mac Studio M5 Ultra, el modelo puede mantener hilos de conversación extensos con documentos adjuntos sin truncar el historial.
- Análisis de documentación técnica con imágenes: el sidecar de visión permite procesar capturas de pantalla, diagramas o páginas escaneadas junto con texto, útil para revisión de especificaciones o extracción de datos de informes.
- Prototipado local de agentes sobre API compatible: la etiqueta `endpoints_compatible` facilita integrar el modelo en aplicaciones que ya consumen una API estilo OpenAI, sustituyendo el backend remoto por una instancia local.
- Investigación en privacidad de datos: al ejecutarse íntegramente en hardware local (un Mac o un clúster de dos), permite procesar corpus sensibles sin enviar información a servicios externos.
- Evaluación de técnicas de decodificación especulativa: el par modelo principal + DFly2 sirve como banco de pruebas reproducible para medir aceleraciones de decodificación en Apple Silicon.
- Despliegue en clúster de dos máquinas para mayor throughput: el modo co-prefill entre un Mac Studio y un MacBook Pro eleva el prefill a 2.605 tok/s (+24 % frente a una sola máquina), adecuado para cargas con prompts largos y muchas peticiones concurrentes.
- Generación de texto de calidad alta en local para redacción técnica: el cuantizado Q8_0 (213 GiB) preserva mayor fidelidad numérica cuando se dispone de 192-256 GB de memoria unificada.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a rendimiento de inferencia medidos por el autor del reempaquetado con Jucee v0.1.0, cuantización Q4_K_M y decodificación especulativa DFly2, con caché KV fría y 128 tokens de salida.

| Modo / prompt | Decode (tok/s) | Prefill (tok/s) | Notas |
|---|---|---|---|
| Studio + MBP co-prefill, 32K | 75,1 | 2.605 | +24 % prefill frente a 1× Studio, salida bit a bit idéntica |
| 1× Mac Studio (256 GB), 4K | 76,2 | 2.190 | 98 GiB residentes, 59 GiB Engram en disco |
| 1× Mac Studio (256 GB), 16K | 87,8 | 2.127 | ídem |
| 1× Mac Studio (256 GB), 32K | 73,3 | 2.101 | ídem |
| 1× MacBook Pro (128 GB), 4K | 43,0 | 787 | Cabe en RAM de 128 GB |
| 1× MacBook Pro (128 GB), 16K | 47,6 | 796 | ídem |
| 1× MacBook Pro (128 GB), 32K | 39,5 | 776 | ídem |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 98 GiB residentes con Q4_K_M (más 59 GiB transmitidos desde disco) y 154 GiB residentes con Q8_0 (más los mismos 59 GiB de Engram).
- Espacio en disco: 157 GiB para Q4_K_M y 213 GiB para Q8_0, en ambos casos como dos shards unidos automáticamente tras la descarga; 1,0 GiB adicionales para el sidecar de visión.
- Hardware validado: Mac Studio M5 Ultra con 256 GB y MacBook Pro M5 Max con 128 GB. El cuantizado Q4_K_M cabe en RAM en un MacBook Pro de 128 GB.
- Configuración Q8_0: requiere un Mac de 192 o 256 GB, o bien repartir la carga entre dos máquinas.
- Clúster: dos equipos Apple Silicon conectados por Thunderbolt 5 RDMA, con co-prefill bit a bit idéntico.
- Opciones de despliegue: la aplicación Jucee (macOS, Apache 2.0) es el entorno documentado; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible, aunque el formato GGUF es compatible con el ecosistema llama.cpp en principio.
- Throughput medido: 39,5-87,8 tok/s de decodificación y 776-2.605 tok/s de prefill según configuración y longitud de contexto.

## Comparativa con modelos similares

La información proporcionada no incluye datos de otros modelos de la misma categoría (tamaño, contexto o tarea), por lo que no es posible establecer una comparativa con cifras verificables. Como referencia estructural, el propio ecosistema del reempaquetado ofrece dos alternativas de cuantización del mismo modelo base:

| Alternativa | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tencent/Hy4-flash (original) | 222,7 B | no disponible | Tencent Hy License 1.0 | Hugging Face, safetensors |
| jucee/Hy4-flash-GGUF (esta ficha) | 222,7 B | 32K documentados | Tencent Hy License 1.0 | GGUF Q4_K_M y Q8_0, optimizado para Jucee |
| AngelSlim/Hy4-flash-GGUF | 222,7 B | no disponible | Tencent Hy License 1.0 | GGUF Q4_K_M y visión |
| Xylolabs/Hy4-flash-GGUF | 222,7 B | no disponible | Tencent Hy License 1.0 | GGUF Q8_0 |

Comparativa con modelos de otros desarrolladores: no disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad; deben asumirse los riesgos habituales de un modelo de este tamaño sin verificación independiente.
- No se especifican los idiomas soportados, por lo que el rendimiento en castellano no está garantizado ni medido.
- El contexto máximo real no está confirmado: 32K es el mayor valor probado en benchmarks, no necesariamente el límite arquitectónico.
- La licencia Tencent Hy License 1.0 no es de código abierto y establece condiciones específicas para uso comercial; es imprescindible revisar `LICENSE` y `NOTICE` antes de cualquier despliegue en producción.
- El reempaquetado es una conversión de terceros: los cuantizados proceden de AngelSlim y Xylolabs, y la calidad de la cuantización no ha sido validada con benchmarks de calidad en la información disponible.
- El rendimiento medido depende de la aplicación Jucee v0.1.0 y de su implementación de Engram y DFly2; otros runners GGUF no reproducirán necesariamente esas cifras y podrían no soportar el streaming desde disco.
- El requisito de memoria es extremo (98-154 GiB residentes); fuera de Apple Silicon de gama alta o de configuraciones multigpu con suficiente VRAM agregada, el despliegue no es viable.
- La decodificación especulativa DFly2 requiere descargar un modelo borrador adicional; sin él, el throughput de decodificación será inferior al publicado.
- El repositorio tiene 0 likes y 2.534 descargas en el momento de la consulta, lo que indica una validación comunitaria todavía limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jucee/Hy4-flash-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Modelo borrador DFly2: https://huggingface.co/jucee/Hy4-flash-DFly2
- Conversión GGUF original (Q4_K_M y visión): https://huggingface.co/AngelSlim/Hy4-flash-GGUF
- Conversión GGUF original (Q8_0): https://huggingface.co/Xylolabs/Hy4-flash-GGUF
- Aplicación Jucee: https://jucee.ai
- Descargas de Jucee (DMG): https://github.com/bitnautlabs/jucee/releases/latest
- Código fuente de Jucee: https://github.com/bitnautlabs/jucee
- Receta de decodificación especulativa: https://github.com/bitnautlabs/jucee/blob/main/recipes/hy4-dfly2/hy4-dfly2.sh
