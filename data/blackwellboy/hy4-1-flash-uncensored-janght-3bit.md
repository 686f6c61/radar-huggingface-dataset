# BlackwellBoy/Hy4.1-flash-UNCENSORED-JANGHT-3bit

## Resumen

Hy4.1-flash-UNCENSORED-JANGHT-3bit es una cuantizacion a 3 bits del modelo Hy4.1-flash-UNCENSORED-NVFP4, publicada en Hugging Face por el usuario BlackwellBoy. Se trata de una variante MOE (mixture of experts) de la familia Hy4 de Tencent, derivada de un checkpoint intermedio cuantizado en NVFP4 y liberada con cuantizacion JANGHT de 3 bits, orientada a despliegue en hardware DGX Spark. El repo ocupa 73,7 GB y esta pensado para inferencia de texto conversacional.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el autor del checkpoint es un usuario individual, el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la model card apenas aporta informacion tecnica. Los datos que siguen proceden exclusivamente de los metadatos y las etiquetas de Hugging Face; todo lo que no aparece alli se marca explicitamente como "no disponible".

La licencia declarada es la Tencent HY License, lo que condiciona su uso comercial y exige revisar los terminos originales del modelo base antes de cualquier despliegue en produccion. El acceso al repositorio esta restringido y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE), segun la etiqueta `moe`; detalles de capas y configuracion no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits (JANGHT); el modelo base esta cuantizado en NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | tencent-hy-license |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Las etiquetas del repositorio identifican el modelo como MoE y perteneciente a la familia `hy_v4_flash` / `hy4.1-flash`, pero no se publican detalles sobre numero de expertos, dimensiones, mecanismo de enrutamiento ni atencion. El modelo deriva de un checkpoint cuantizado en NVFP4 (`lyber-ai/Hy4.1-flash-UNCENSORED-NVFP4`), sobre el que se aplica una cuantizacion adicional a 3 bits mediante el metodo etiquetado como JANGHT, con el objetivo declarado por las etiquetas de ejecutarse en DGX Spark.

No hay informacion disponible sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo etapas de RLHF, DPO o ajuste de alineamiento. La etiqueta `uncensored` sugiere que el ajuste de seguridad fue reducido o eliminado respecto al modelo original, pero no se documenta el proceso. Tampoco hay innovaciones tecnicas documentadas (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto y conversacion multirroundo (pipeline `text-generation`, tag `conversational`).
- Razonamiento y codigo: no disponible de forma explicita en los metadatos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extenso (thinking mode): no disponible.
- Capacidades de vision o audio: no disponibles; el pipeline declarado es solo texto.
- El modelo se presenta como "uncensored", lo que implica respuestas sin filtros de seguridad del proveedor, sin documentacion adicional.

## Casos de uso

- Investigacion de alineamiento y seguridad en LLM: al tratarse de un checkpoint sin censura, puede usarse como referencia para evaluar comportamientos sin filtros frente a versiones alineadas. Debe aplicarse con supervision y politicas de uso claras.
- Evaluacion de tecnicas de cuantizacion: comparar la calidad de una cuantizacion a 3 bits (JANGHT) frente al checkpoint NVFP4 original permite medir la degradacion en tareas de generacion conversacional.
- Pruebas de despliegue en hardware DGX Spark: las etiquetas indican claramente que el modelo esta orientado a este equipo, por lo que sirve para validar pipelines de inferencia de un modelo MoE cuantizado en un entorno de escritorio de IA.
- Generacion de texto conversacional en local para experimentacion: puede integrarse en scripts de prueba con la libreria `transformers` o `vllm` si el formato safetensors es compatible con estos motores.
- Benchmarking de infraestructura: permite comparar throughput y latencia de decodificacion en 3 bits frente a 4 bits (NVFP4) sobre la misma arquitectura.
- Analisis de licencias y compliance: las etiquetas indican una licencia Tencent HY, por lo que puede incorporarse a un analisis de condiciones para uso en produccion. No es recomendable usarlo en produccion sin revisar antes la licencia original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repo ocupa 73,7 GB en formato safetensors a 3 bits, por lo que el peso de los pesos ocupa aproximadamente esa cifra o algo menos en memoria.
- GPU recomendadas: DGX Spark (mencionado explicitamente en las etiquetas). No se documentan otras GPU recomendadas.
- Cabida en GPU de consumo: no disponible; 73,7 GB supera la VRAM de una RTX 4090 (24 GB), por lo que no cabe en una GPU de consumo de un solo dispositivo sin algun esquema de offload no documentado.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI no estan confirmados; el formato safetensors sugiere compatibilidad con `transformers` y `vllm`, pero no hay documentacion. No hay formato GGUF en el repo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-UNCENSORED-JANGHT-3bit | No disponible | No disponible | Sin datos | Tencent HY | Gated, 0 descargas |
| Hy4.1-flash-UNCENSORED-NVFP4 | No disponible | No disponible | Sin datos | No disponible | Modelo base |
| Otros MoE de 3 bits cuantizados | No disponible | No disponible | Sin datos | Variable | Variable |

No se dispone de informacion suficiente para una comparativa cuantitativa con modelos similares de la misma categoria. El principal comparable es el checkpoint NVFP4 del que deriva, pero tampoco se publican datos de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la etiqueta `uncensored` implica ausencia de filtros de seguridad, lo que aumenta el riesgo de contenido sensible, ofensivo o ilegal.
- Riesgo de alucinacion: no disponible; las cuantizaciones a muy baja precision (3 bits) tienden a aumentar la degradacion de la calidad y la probabilidad de errores, pero no hay mediciones publicadas.
- Limitaciones de contexto e idioma: no disponible.
- Restricciones de licencia: la licencia `tencent-hy-license` (Tencent HY License) es propia y no es una licencia OSI estandar, por lo que no debe asumirse permisividad para uso comercial sin revisar los terminos originales del modelo base.
- Trazabilidad del checkpoint: publicado por un usuario individual (BlackwellBoy) con 0 descargas y 0 likes; no hay indicios de validacion independiente ni de calidad contrastada.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face.
- Aviso de despliegue: no hay documentacion de requisitos de memoria, motores compatibles ni formatos alternativos (GGUF). Cualquier uso en produccion deberia precederse de una evaluacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BlackwellBoy/Hy4.1-flash-UNCENSORED-JANGHT-3bit
- Modelo base: https://huggingface.co/lyber-ai/Hy4.1-flash-UNCENSORED-NVFP4
- Licencia Tencent HY: no se ha proporcionado enlace especifico en la informacion disponible
