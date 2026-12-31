# aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Durian es una distribucion cuantizada en GGUF del modelo Qwen4-35B-A3B en su variante sin alineacion de seguridad (abliterated), publicada por aidevgen el 15 de diciembre de 2026 y actualizada el 30 de diciembre de 2026. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y 3.000 millones activos, pensado para inferencia local en CPU y GPU de consumo mediante llama.cpp, ik_llama.cpp y el motor propio de aidevgen.

El modelo se posiciona como el "finalista CPU" de aidevgen para casos de uso donde se requiere salida sin moderacion, y como alternativa con menor consumo de RAM frente a su hermano Mango. El repositorio ocupa 29,0 GB y acumula 13.089 descargas. Su relevancia actual radica en que permite ejecutar un MoE de gran tamano en hardware modesto gracias a la combinacion de cuantizacion agresiva y activacion dispersa de expertos.

La licencia es la aidevgen-community-license-1.0, una licencia propia del autor, por lo que las condiciones de uso comercial deben consultarse en el fichero LICENSE del repositorio. El modelo deriva de Abiray/Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun tags del repo (qwen4, moe) |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | Configurable via `--context`: 8k, 16k, 32k, 64k, 128k, hasta 1m |
| Tipos de cuantizacion | GGUF cuantizado (niveles concretos no disponibles); memoria de chat en 4 bits por defecto desde v1.2.5, configurable a 16 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | aidevgen-community-license-1.0 (license: other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura es Mixture of Experts con 35B parametros totales y 3B activos por token, lo que permite que solo una fraccion del modelo se compute en cada paso y reduce drasticamente los requisitos de memoria y computo frente a un modelo denso equivalente. El modelo base es un Qwen4-35B-A3B que ha sido sometido a un proceso de abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) y posteriormente cuantizado a GGUF.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El autor etiqueta el build como `dense_opt` en sus notas de investigacion. La cuantizacion GGUF es compatible con llama.cpp e ik_llama.cpp, y el motor aidevgen anade optimizaciones propias: decodificacion con memoria de chat en 4 bits por defecto (configurable a 16 bits con `--chat-bits 16` o `-ctk f16 -ctv f16`), accelerator para CPU-only desde v1.2.4 y mejoras de velocidad en NVIDIA desde v1.2.3.

## Capacidades

- Generacion de texto conversacional en ingles, con pipeline text-generation y modo conversacional.
- Razonamiento y generacion de codigo (capacidades heredadas de Qwen4, no verificadas en benchmarks publicados para esta variante).
- Salida sin alineacion de seguridad (uncensored/abliterated): el modelo no aplica filtros de rechazo aprendidos.
- Ejecucion en CPU pura, en modo hibrido (GPU + memoria) o en GPU pura mediante el lanzador aidevgen.
- Contexto configurable hasta 1M tokens (segun la documentacion del lanzador).
- Compatible con llama.cpp e ik_llama.cpp como backends de inferencia.
- Soporte de cuantizacion de cache KV en 4 bits u 8/16 bits segun configuracion.
- Capacidades multilingues: solo ingles declarado.
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Inferencia local en CPU sin GPU: el modelo puede ejecutarse en cualquier PC con el perfil `--where cpu`, ya que el autor indica que el modelo no necesita caber completamente en memoria para funcionar; el tamano de RAM solo determina la velocidad. Adecuado para entornos sin acelerador dedicado.
- Chat conversacional de uso personal sin filtros: para casos donde se requiere salida sin moderacion (ficcion, roleplay, analisis de contenido sensible) y el usuario asume la responsabilidad del contenido generado.
- Procesamiento de documentos largos en local: con `--context 128k` o superior se pueden analizar documentos extensos manteniendo el contenido en la maquina, util en entornos con requisitos de privacidad.
- Prototipado de aplicaciones de IA en estaciones de trabajo: gracias al formato GGUF y a los backends llama.cpp/ik_llama.cpp, se integra en pipelines de desarrollo locales sin depender de APIs externas.
- Evaluacion comparativa de cuantizaciones: el lanzador incluye `aidevgen --model durian --benchmark` para medir velocidad real en el hardware del usuario y comparar perfiles (`exact`, `balanced`, `fast`, `turbo`, etc.).
- Despliegue hibrido en portatiles con GPU integrada: el modo `--where hybrid` usa la GPU y deja el resto en memoria del sistema, permitiendo ejecutar un MoE de 35B en equipos con VRAM limitada.
- Investigacion sobre abliteration y alineacion: util para estudiar el efecto de la eliminacion de direcciones de rechazo en modelos MoE comparando con la version alineada Mango.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona pruebas de velocidad con `aidevgen --model durian --benchmark` y perfiles con "coste de calidad medido" para `balanced`, pero no se proporcionan cifras numericas (MMLU, HumanEval, GSM8K ni throughput en tokens/s).

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio GGUF ocupa 29,0 GB; la descarga inicial del lanzador es de aproximadamente 27 GB. El modelo no requiere caber completamente en memoria (el autor indica que el tamano de memoria decide la velocidad, no si funciona). No se dispone de cifras de VRAM por cuantizacion concreta.
- GPU recomendadas: el motor aidevgen usa NVIDIA mediante CUDA y otras GPU con memoria propia mediante Vulkan de forma automatica. ROCm, SYCL, Intel OpenVINO, OpenCL y Apple Metal estan disponibles desde v1.2.7 pero el autor advierte explicitamente de que no se han probado en dispositivos reales.
- GPU de consumo: el modo `--where cpu` funciona en cualquier PC; el modo `hybrid` requiere una GPU con memoria propia; el modo `gpu` requiere que el modelo quepa en la GPU. No se especifican modelos concretos (RTX 4090, A100, H100).
- Opciones de despliegue: aidevgen engine v1.2.7 (Windows x64 y Linux x64), llama.cpp, ik_llama.cpp; el repo declara endpoints_compatible.
- Latencia y throughput: no disponibles. El lanzador ofrece `--dothemath` (estimaciones) y `--benchmark` (medicion real) para obtenerlos en hardware concreto.
- Nota de version: las cifras de la model card se midieron antes de v1.2.5; desde esa version la memoria de chat es de 4 bits por defecto, lo que puede alterar la redaccion de las respuestas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Durian-Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | Hasta 1M (configurable) | MoE abliterated, GGUF, optimizado para CPU | aidevgen-community-license-1.0 | Hugging Face, 13.089 descargas |
| Mango-Qwen4-35B-A3B-GGUF | 35B / 3B activos (misma base) | No disponible | MoE alineado (safety-aligned), GGUF | No disponible | Hugging Face (aidevgen) |
| Abiray/Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF | 35B / 3B activos | No disponible | Modelo base abliterated del que deriva Durian | No disponible | Hugging Face |

Mango es el hermano alineado de Durian y, segun el autor, consume mas RAM que este. Abiray es el modelo base del que Durian es una cuantizacion. No se dispone de datos de rendimiento comparativo entre los tres.

## Limitaciones y advertencias

- Modelo uncensored/abliterated: no aplica filtros de rechazo, por lo que puede generar contenido sensible, ofensivo o inapropiado. El usuario asume la responsabilidad del uso y de la supervision de la salida.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como todo LLM generativo, puede producir informacion incorrecta con apariencia de certeza.
- Cobertura de idiomas limitada al ingles; no se declara soporte de castellano ni otros idiomas.
- La licencia aidevgen-community-license-1.0 es una licencia propia no estandar; deben revisarse las condiciones de uso comercial en el fichero LICENSE antes de desplegar en produccion.
- Las cifras de rendimiento de la model card se midieron antes de v1.2.5; la memoria de chat en 4 bits por defecto desde esa version puede modificar la redaccion de las respuestas (usar `--chat-bits 16` o `-ctk f16 -ctv f16` para volver a 16 bits).
- Los tipos de tarjeta ROCm, SYCL, OpenVINO, OpenCL y Metal estan declarados como no probados en dispositivo real; si el arranque en GPU falla, el lanzador continua en CPU.
- El recuento de parametros del repositorio esta sin verificar; no deben inferirse requisitos de VRAM a partir de el.
- Dependencia de un lanzador propietario (aidevgen engine) para las optimizaciones descritas; con llama.cpp o ik_llama.cpp las prestaciones pueden diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Abiray/Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF
- Modelo hermano Mango: https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Repositorio del motor aidevgen: https://github.com/aiddevgen-dev/aidevgen-engine
- Ultima release del motor: https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Documentacion de perfiles: https://github.com/aiddevgen-dev/aidevgen-engine/blob/main/docs/usage.md#pick-a-profile
- Documentacion de tipos de tarjeta: https://github.com/aiddevgen-dev/aidevgen-engine/blob/main/doc
- Web del autor: https://aidevgen.org
