# agostino-code/Qwen4-35B-A3B-DFlash2-IncoAI-Infernix

## Resumen

Qwen4-35B-A3B-DFlash2-IncoAI-Infernix es un artefacto de decodificacion especulativa (speculative decoding) para el modelo objetivo Qwen4-35B-A3B, empaquetado en el formato propietario Infernix v3 (`.infernix`) por el usuario agostino-code. No se trata de un modelo de lenguaje completo, sino de un "drafter" o modelo borrador de contexto largo, derivado de DFlash2-IncoAI, que se acopla al modelo Qwen4-35B-A3B (arquitectura Qwen4ExpForCausalLM, presumiblemente un transformer con mezcla de expertos dado el sufijo A3B) para acelerar la generacion mediante propuestas de tokens verificadas por el modelo grande.

El artefacto esta especificamente ajustado y verificado para la GPU NVIDIA DGX Spark GB10 (arquitectura `sm_121a`), lo que lo vincula a un ecosistema de hardware muy concreto y a la herramienta de inferencia Infernix. Su relevancia actual reside en que permite incrementar el throughput de generacion del modelo Qwen4-35B-A3B en esa plataforma, con ganancias medidas de entre el 9,6 % y el 25 % en cargas de prosa, codigo C++20 y matematicas, y picos de hasta 347 tok/s en configuraciones multi-lane.

El repositorio es de muy reducido tamano (0,5 GB) y cuenta con cero descargas y cero likes en el momento de la consulta, lo que sugiere un artefacto reciente, experimental y de nicho, publicado bajo licencia Apache 2.0. La informacion publica disponible es escasa y se limita practicamente a la model card y a los datos de la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificacion especulativa (drafter) para Qwen4-35B-A3B; el modelo objetivo usa Qwen4ExpForCausalLM (transformer, presumiblemente MoE por el sufijo A3B) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo objetivo Qwen4-35B-A3B sugiere 35B totales y 3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | contexto largo segun la model card ("long-context speculative drafter"); valor exacto no disponible |
| Tipos de cuantizacion | int8 para KV cache; nvfp4 para KV en configuracion multi-lane; LM-Head con cuantizacion por niveles de 3+1 bits (Tiered 3+1-bit LM-Head); modelo objetivo en NVFP4 FastQ-RHT16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` (Infernix v3); requiere el artefacto objetivo Qwen4-35B-A3B NVFP4 FastQ-RHT16 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del drafter mas alla de su funcion: es un modelo borrador de decodificacion especulativa de contexto largo, derivado de DFlash2-IncoAI, que propone tokens candidatos para que el modelo objetivo Qwen4-35B-A3B los verifique en paralelo. El modelo objetivo emplea la clase Qwen4ExpForCausalLM, lo que sugiere una variante de la familia Qwen4 con atencion y posiblemente mezcla de expertos (el sufijo A3B apunta a parametros activos reducidos). No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La innovacion tecnica destacable es el empaquetado en Infernix v3 y las optimizaciones "GB10 Quick-Wins" aplicadas: GammaDownshift, una tecnica de ajuste del factor gamma de la decodificacion especulativa, y una LM-Head por niveles de 3+1 bits (Tiered 3+1-bit LM-Head) que reduce el coste de la proyeccion de salida durante el borrador. El artefacto se ha verificado en la GPU GB10 (`sm_121a`) con KV en int8 y chunk de 4096, y en modo multi-lane con KV en nvfp4.

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa sobre el modelo objetivo Qwen4-35B-A3B.
- Generacion de prosa con un throughput medido de 122,9 tok/s en GB10 con las optimizaciones activas (frente a 98,3 tok/s de la linea base exacta).
- Generacion de codigo C++20 con soporte de `--lm-head-draft`, alcanzando 125,4 tok/s y hasta 160,0 tok/s a 8K de contexto.
- Razonamiento matematico con etiquetas think, alcanzando 288,6 tok/s.
- Modo multi-lane (`c=8`) con KV en nvfp4, con rendimiento de 317,6 a 325,7 tok/s y pico de 347,0 tok/s.
- Soporte de contexto largo (el drafter esta disenado para cargas de contexto largo).
- No se documentan capacidades de tool calling, agentes, vision ni audio para este artefacto; dependen del modelo objetivo.

## Casos de uso

- Aceleracion de despliegues de Qwen4-35B-A3B en DGX Spark GB10: el artefacto se integra con el preset `qwen4-35b-a3b-dflash2-incoai-1m.sh` para servir el modelo con decodificacion especulativa, obteniendo ganancias de hasta el 25 % en prosa.
- Generacion de codigo en produccion: con `--lm-head-draft` y contexto de 8K, el drafter permite alcanzar 160 tok/s en C++20, adecuado para asistentes de codigo y autocompletado en IDE sobre hardware GB10.
- Razonamiento matematico interactivo: el modo con etiquetas think alcanza 288,6 tok/s, util para aplicaciones de resolucion de problemas paso a paso donde la latencia percibida es critica.
- Servicio de chat multi-turno con contexto largo: el diseno de contexto largo del drafter y el chunk de 4096 permiten mantener conversaciones extensas con buena velocidad de generacion.
- Procesamiento por lotes de alta concurrencia: el modo multi-lane (`c=8`) con KV en nvfp4 ofrece hasta 347 tok/s de pico, apropiado para pipelines de generacion masiva en un unico nodo GB10.
- Evaluacion y benchmarking de tecnicas de decodificacion especulativa: el artefacto sirve como referencia reproducible para medir el impacto de GammaDownshift y de la LM-Head por niveles en hardware Blackwell.
- Investigacion en optimizacion de inferencia: al ser un drafter aislado y de pequeno tamano (0,5 GB), facilita experimentos controlados sobre el factor gamma y la cuantizacion del cabezal de salida.

## Benchmarks y rendimiento

Resultados medidos en GB10 (`sm_121a`), KV int8, chunk 4096, temperatura 0.0, 256 tokens nuevos:

| Carga de trabajo | Linea base exacta | Con GB10 Quick-Wins | Mejora |
|---|---:|---:|---:|
| Prosa | 98,3 tok/s | 122,9 tok/s | +25,0 % |
| Codigo C++20 (`--lm-head-draft`) | 114,4 tok/s | 125,4 tok/s (160,0 tok/s a 8K) | +9,6 % |
| Matematicas con etiquetas think (`--lm-head-draft`) | 260,8 tok/s | 288,6 tok/s | +10,7 % |
| Multi-lane `c=8` (KV nvfp4, llama-benchy) | no disponible | 317,6-325,7 tok/s (pico 347,0 tok/s) | no disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: NVIDIA DGX Spark GB10 (arquitectura `sm_121a`); el artefacto esta ajustado y verificado exclusivamente en esta plataforma.
- Requiere el artefacto objetivo Qwen4-35B-A3B en formato NVFP4 FastQ-RHT16, descargable mediante `./tools/download_models.sh --qwen4`.
- VRAM estimada para el drafter: no disponible; el repositorio ocupa 0,5 GB, pero el modelo objetivo de 35B en NVFP4 requiere memoria adicional no especificada.
- No se documenta compatibilidad con GPU de consumo (RTX 4090, etc.); el soporte declarado es para GB10.
- Opciones de despliegue: herramienta Infernix con el preset `qwen4-35b-a3b-dflash2-incoai-1m.sh`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 122,9 tok/s en prosa, 125,4-160,0 tok/s en codigo, 288,6 tok/s en matematicas y hasta 347,0 tok/s en multi-lane `c=8`.
- Latencia: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros drafters de decodificacion especulativa ni artefactos Infernix comparables con los que establecer una comparacion de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje autonomo: requiere el modelo objetivo Qwen4-35B-A3B en formato NVFP4 FastQ-RHT16 para funcionar.
- Dependencia de hardware muy especifica: verificado solo en NVIDIA DGX Spark GB10 (`sm_121a`); su comportamiento en otras GPU no esta documentado.
- Dependencia de la herramienta Infernix y de su formato propietario `.infernix`; no se ofrece conversion a safetensors ni GGUF.
- Idiomas soportados no documentados; las capacidades multilingues dependen del modelo objetivo.
- Sin datos publicados de benchmarks de calidad ni de tasas de aceptacion del drafter, lo que impide evaluar el impacto en la fidelidad de las respuestas.
- Cero descargas y cero likes en el momento de la consulta: artefacto experimental sin validacion comunitaria.
- Riesgo de alucinacion y sesgos: no documentados para este artefacto; heredados en su caso del modelo objetivo.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantias y de documentacion sobre el modelo objetivo debe considerarse antes de un despliegue en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/agostino-code/Qwen4-35B-A3B-DFlash2-IncoAI-Infernix
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este artefacto.
