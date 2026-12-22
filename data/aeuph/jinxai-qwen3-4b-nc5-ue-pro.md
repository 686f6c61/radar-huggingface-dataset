# AEUPH/jinxai-qwen3-4b-nc5-ue-pro

## Resumen

JINXAI NC5-UE-Pro es una cuantizacion experimental del modelo Qwen/Qwen3-4B-Instruct-2507 publicada por el usuario AEUPH. Se presenta como un build con "Unclamped FP16 Super-Edges" (el 2 % de los pesos con mayor magnitud se conserva en FP16 sin recortar) combinado con un cuerpo empaquetado en 4 bits "outlier-free". El resultado declarado es una reduccion del peso en disco de 7,49 GB a 2,69 GB (factor 2,79x), con 4,644 bits por peso en las capas lineales y una similitud coseno media de 0,995275 respecto al modelo original.

El modelo hereda la arquitectura Qwen3 de 4.000 millones de parametros y la licencia Apache 2.0 del modelo base. Su relevancia es practica: propone un esquema de cuantizacion que preserva los pesos atipicos en precision completa mientras comprime el resto, un enfoque que busca reducir el impacto de la cuantizacion agresiva en modelos pequenos que deben caber en GPU de consumo. La ficha se publica con 27 descargas y sin likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.000 millones (heredados del modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NC5-UE-Pro: 2 % de pesos atipicos en FP16 sin recortar + cuerpo empaquetado en 4 bits (4,644 bpw en capas lineales) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 2,9 GB; el autor no detalla safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un fine-tune cuantizado de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros. No se ha realizado entrenamiento adicional: la intervencion del autor es exclusivamente de cuantizacion. El esquema NC5-UE-Pro separa los pesos en dos regimenes: un 2 % de "super-edges" (pesos de magnitud extrema, tipicamente responsables de picos de activacion y de degradacion al cuantizar) que se mantiene en FP16 sin recortar, y el resto del cuerpo, empaquetado en 4 bits con una tecnica que el autor denomina "outlier-free".

El autor reporta una retencion del 100 % de los super-pesos atipicos (valor 1,0), una similitud coseno media de 0,995275 frente al modelo original y un SHA-256 del artefacto (5f0c40300c67093f0833f03a234e2f4ca54989e33283817533c5a249b294fc26). No se detallan la composicion del dataset de entrenamiento del modelo base, ni si hubo RLHF o DPO, ni innovaciones de decodificacion. Los tags incluyen "mcp" y "quantization", lo que sugiere integracion con el gateway MCP 2.0 del autor, aunque no se describe el mecanismo.

## Capacidades

- Generacion de texto y razonamiento heredados de Qwen3-4B-Instruct-2507.
- Generacion de codigo y matematicas (capacidades del modelo base; sin benchmarks propios publicados).
- Soporte de tool calling y function calling segun las capacidades del modelo base.
- Razonamiento multi-paso y uso en agentes, con integracion declarada con MCP 2.0.
- Capacidades multilingues heredadas del modelo base (idiomas concretos no disponibles).
- Modo de razonamiento con etiquetas think, si el modelo base lo expone.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Despliegue en GPU de consumo: con 2,69 GB de pesos, el modelo cabe en tarjetas de 8 GB o menos, lo que permite ejecutar un Qwen3-4B cuantizado en equipos de sobremesa para prototipado de asistentes.
- Agentes con MCP: el autor publica un gateway MCP 2.0 y un Agent Studio; el modelo puede usarse como cerebro de agentes que invocan herramientas externas via ese protocolo.
- Generacion de codigo en local: para entornos sin conexion o con requisitos de privacidad, el modelo ofrece generacion de codigo con una huella de memoria reducida frente al FP16 original.
- Evaluacion de tecnicas de cuantizacion: investigadores pueden comparar la similitud coseno reportada (0,995275) y la retencion de outliers frente a otros esquemas (GPTQ, AWQ, GGUF Q4) sobre el mismo modelo base.
- Chat multi-turno en aplicaciones de escritorio: al ocupar menos de 3 GB, es viable empaquetarlo en aplicaciones locales con presupuesto de VRAM limitado.
- Servicio de inferencia de bajo coste: en despliegues con vLLM o llama.cpp, el menor tamano reduce el coste por instancia en comparacion con el modelo en FP16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de fidelidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| Reduccion de tamano | 7,49 GB a 2,69 GB (2,79x) |
| Bits por peso (capas lineales) | 4,644 bpw |
| Similitud coseno media vs. original | 0,995275 |
| Retencion de super-pesos atipicos | 1,0 (100 %) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB para los pesos en el esquema NC5-UE-Pro, mas overhead de KV cache y activaciones (no cuantificado por el autor).
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM o mas; el modelo cabe en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB y previsiblemente en algunas de 6 GB.
- Opciones de despliegue: no se especifican en la model card; el formato de pesos no esta declarado, por lo que la compatibilidad con vLLM, llama.cpp, Ollama o TGI no puede confirmarse.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / tamano | Notas |
|---|---|---|---|---|---|
| AEUPH/jinxai-qwen3-4b-nc5-ue-pro | 4.000 M | no disponible | Apache 2.0 | no disponible / 2,69 GB | Cuantizacion NC5-UE-Pro con 2 % en FP16 |
| Qwen/Qwen3-4B-Instruct-2507 | 4.000 M | no disponible | Apache 2.0 | safetensors / ~7,49 GB (segun el autor) | Modelo base en precision original |
| Cuantizaciones GGUF Q4 de Qwen3-4B | 4.000 M | no disponible | Apache 2.0 | GGUF / ~2,5-3 GB | Esquema estandar de llama.cpp; no comparado por el autor |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion no estandar y poco validada: 27 descargas y 0 likes; no hay evaluaciones independientes de calidad.
- El autor no declara el formato de pesos ni la compatibilidad con runtimes de inferencia, lo que dificulta su uso en produccion.
- La similitud coseno de 0,995275 mide fidelidad de pesos, no calidad de generacion; no sustituye a benchmarks de tarea.
- Riesgo de alucinacion y sesgos heredados del modelo base Qwen3-4B-Instruct-2507, no documentados en esta ficha.
- Idiomas soportados no disponibles; el comportamiento multilingue puede degradarse tras la cuantizacion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base impone sus propios terminos (tambien Apache 2.0).
- Los enlaces de benchmarks y gateway apuntan a dominios externos (mcp.dubwarz.live) sin verificacion independiente.
- No se especifica la longitud de contexto efectiva tras la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/AEUPH/jinxai-qwen3-4b-nc5-ue-pro
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Agent Studio (Space): https://huggingface.co/spaces/AEUPH/jinxai-nc5-ue-pro-agent-studio
- Benchmarks GPU: https://mcp.dubwarz.live/benchmarks
- Gateway MCP 2.0: https://mcp.dubwarz.live/MCP
