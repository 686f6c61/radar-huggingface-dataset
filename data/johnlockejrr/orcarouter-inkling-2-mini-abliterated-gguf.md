# johnlockejrr/orcarouter-Inkling-2-Mini-abliterated-GGUF

## Resumen

orcarouter-Inkling-2-Mini-abliterated-GGUF es una cuantizacion GGUF del modelo orcarouter/Inkling-2-Mini-abliterated, a su vez derivado del modelo upstream thinkingmachines/Inkling-2-Mini. El paquete lo publica el usuario johnlockejrr y esta disenado especificamente para el runtime AMD Loom en GPUs Strix Halo (gfx1151), con un layout de tensores compatible con UD-Q4_K_XL.

Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 26.070.390.272 parametros totales segun los metadatos del Hub, exportado con metadatos de arquitectura `inkling2_loop`. La variante "abliterated" implica que se ha aplicado una tecnica de ablacion de direcciones de rechazo para eliminar los mecanismos de rechazo del modelo base, lo que lo hace util para escenarios donde se necesitan respuestas sin filtros editoriales, con las advertencias de seguridad correspondientes.

Su relevancia actual radica en que es una de las pocas cuantizaciones GGUF disponibles para la arquitectura `inkling2_loop`, que las builds estandar de llama.cpp y lemonade no cargan. El repo acumula 2.214 descargas y 3 likes, con un tamano total de 18,3 GB y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), metadatos `inkling2_loop` |
| Parametros totales | 26.070.390.272 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL compatible (Q8_0, NVFP4, F32, BF16 segun tensor) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (734 tensores) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con un mecanismo de bucle (`inkling2_loop`) que introduce controladores de loop en atencion y MLP (`loop_attn_*`, `loop_mlp_*`, `loop_res_query`). El checkpoint GGUF contiene 734 tensores y fue generado a partir del BF16 de Hugging Face mediante `convert_hf_to_gguf` de Strix y posteriormente cuantizado con `llama-quantize` usando un `--tensor-type-file` al estilo de Unsloth.

El layout de cuantizacion es mixto: atencion, embeddings y salida usan Q8_0; los expertos MoE de las capas 0-19 usan NVFP4 con escalas F32 (las escalas son unos, con la magnitud de bloque transferida desde BF16 a NVFP4); los expertos de las capas 20-23 usan Q8_0; normativas, routers, controladores de loop y queries se mantienen en F32/BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y generacion de codigo (capacidades inferidas del pipeline text-generation, no verificadas con benchmarks).
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a ingles segun el campo `language`.
- Modo thinking, vision o audio: no disponible.
- Variante abliterated: respuestas sin los mecanismos de rechazo del modelo base.

## Casos de uso

- Despliegue local en AMD Strix Halo: el modelo esta optimizado para `loom-serve` en GPUs gfx1151, aprovechando el layout de cuantizacion mixto (Q8_0 + NVFP4) para reducir el uso de VRAM manteniendo precision en capas criticas.
- Generacion de texto conversacional en ingles: el modelo soporta el pipeline `conversational` y puede integrarse en aplicaciones de chat multi-turno en entornos locales.
- Investigacion sobre tecnicas de abliteration: permite estudiar el efecto de la ablacion de direcciones de rechazo en modelos MoE comparando con el base no abliterated.
- Prototipado de pipelines con arquitectura `inkling2_loop`: util para desarrolladores que necesitan validar el runtime Loom o forks de llama.cpp que soporten esta arquitectura antes de desplegar modelos mayores.
- Decodificacion especulativa: puede combinarse con el drafter `dspark-Inkling-2-Mini-Q8_0.gguf` de unsloth/Inkling-2-Mini-GGUF para acelerar la inferencia en Loom.
- Evaluacion de cuantizaciones UD-Q4_K_XL en GPUs AMD: sirve como referencia para medir el impacto de NVFP4 en expertos MoE frente a Q8_0 en terminos de calidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,4 GiB para el checkpoint UD-Q4_K_XL (tamano del archivo GGUF); el repo completo ocupa 18,3 GB.
- GPU recomendadas: AMD Strix Halo (gfx1151) con el runtime AMD Loom (`loom-serve`). No se indica compatibilidad con A100, H100 ni RTX 4090; las builds estandar de llama.cpp y lemonade no cargan la arquitectura `inkling2_loop`.
- Cabe en consumer GPU: si, en GPUs integradas Strix Halo con memoria unificada suficiente (el checkpoint de 16,4 GiB requiere al menos 18-20 GB de memoria disponible).
- Opciones de despliegue: AMD Loom (`loom-fetch` + `loom-serve`), forks de llama.cpp que conozcan la arquitectura `inkling2_loop`. vLLM, Ollama y TGI no estan confirmados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| orcarouter-Inkling-2-Mini-abliterated-GGUF | 26.070.390.272 | no disponible | Apache 2.0 | GGUF para AMD Loom |
| orcarouter/Inkling-2-Mini-abliterated | no disponible | no disponible | Apache 2.0 | BF16 en HF |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | HF upstream |
| unsloth/Inkling-2-Mini-GGUF | no disponible | no disponible | no disponible | GGUF estandar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: los mecanismos de rechazo han sido eliminados, por lo que puede generar contenido que el modelo base rechazaria. Revisar la model card del base para notas de seguridad.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como todo modelo generativo, puede producir informacion incorrecta.
- Idiomas: solo ingles segun el campo `language`; no hay soporte multilingue confirmado.
- Compatibilidad limitada: las builds estandar de llama.cpp y lemonade no cargan `inkling2_loop`; es necesario usar Loom o un fork especifico.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la naturaleza abliterated puede implicar riesgos legales o de reputacion en aplicaciones de cara al publico.
- Contexto: no se ha publicado la longitud de contexto soportada, lo que dificulta planificar casos de uso con ventanas largas.
- Dependencia de hardware: el layout NVFP4 y los nombres de tensores de loop estan alineados con el IR de Loom; usarlo en otros runtimes puede requerir conversion adicional.

## Enlaces

- Repositorio GGUF: https://huggingface.co/johnlockejrr/orcarouter-Inkling-2-Mini-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/orcarouter/Inkling-2-Mini-abliterated
- Modelo upstream: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paquete Loom companion: https://huggingface.co/johnlockejrr/orcarouter-Inkling-2-Mini-abliterated-loom
- Referencia UD-Q4_K_XL: https://huggingface.co/loom-fun/unsloth-Inkling-2-Mini-loom
- Drafter especulativo: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Apoyo al autor: https://ko-fi.com/johnlockejrr
