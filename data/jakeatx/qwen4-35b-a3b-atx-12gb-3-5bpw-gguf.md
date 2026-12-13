# jakeatx/Qwen4-35B-A3B-ATX-12GB-3.5bpw-GGUF

## Resumen

Qwen4-35B-A3B-ATX-12GB-3.5bpw-GGUF es una cuantizacion del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario jakeatx bajo licencia Apache 2.0. Se trata de una version GGUF de 3,5 bits por peso disenada especificamente para ejecutar un modelo MoE de 35.900 millones de parametros totales en tarjetas graficas Ampere (RTX 30-series) con solo 12 GB de VRAM, manteniendo una ventana de contexto de 262.144 tokens (256K). El modelo base es multimodal (image-text-to-text) y emplea una arquitectura de mezcla de expertos con expertos enrutados que, en esta cuantizacion, permanecen en RAM del sistema mientras el resto de pesos residen en la GPU.

La relevancia de esta ficha radica en que demuestra la viabilidad de servir un modelo grande con contexto muy largo en hardware de consumo, algo historicamente reservado a GPUs de datacenter. Para lograrlo, el autor emplea formatos de cuantizacion propios (AI6.5NL, AmpInt+, SJ-KVaRN) que requieren un runtime modificado llamado llamAmpere, incompatible con llama.cpp estandar. Ademas, incorpora una cabeza MTP (multi-token prediction) integrada para decodificacion especulativa sin fichero drafter separado, y externaliza la tabla de embeddings N-gram en un fichero companion que se comparte entre tiers.

El resultado es un artefacto muy especializado: no es un modelo nuevo, sino un empaquetado de inferencia optimizado para un perfil de hardware concreto. Su utilidad practica depende de aceptar el ecosistema llamAmpere y de disponer de SSD NVMe para el streaming de la tabla N-gram.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion y expertos compartidos; cabeza MTP integrada; tabla de embeddings N-gram externalizada |
| Parametros totales | 35.896.231.808 (35,9B) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, dato no confirmado en la informacion) |
| Longitud de contexto | 262.144 tokens (256K) en 12 GB; hasta 1M en tarjetas de 24 GB |
| Tipos de cuantizacion | 3,5 bpw global: AI6.5NL y AmpInt+ 5-bit en atencion/expertos compartidos/cabeza de salida; AmpInt+ 3-bit con ponderacion Hessiana en los 120 tensores de expertos enrutados; Q8_0 en embeddings e hyper-connections; BF16 en normas y gates |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere llamAmpere v0.8.1+, recomendado v0.8.2.2+) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35,9B de parametros totales. La cuantizacion ATX preserva la estructura del modelo original: los 120 tensores de expertos enrutados se comprimen a 3 bits con ponderacion Hessiana (AmpInt+), mientras que los componentes sensibles (atencion, expertos compartidos, cabeza de salida) se mantienen en 6,5 y 5 bits para limitar la perdida de calidad. Las normas y gates quedan en BF16 y los embeddings en Q8_0. La cabeza MTP integrada ocupa la capa `blk.40.*` y se actualizo in-place al head MTP de Qwen del 7 de diciembre, sin cambiar el tamano del fichero ni tocar las 40 capas principales.

Una innovacion destacable es la separacion de la tabla de embeddings N-gram por capa (20B de parametros) en un fichero companion externo, que llamAmpere transmite bajo demanda desde SSD NVMe sin consumir VRAM. El autor ofrece tres variantes de esa tabla (8-bit por defecto, 5-bit y 4-bit) con impactos de calidad medidos en KLD respecto a la tabla BF16. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno con ventana de 256K tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text), segun la model card.
- Razonamiento y codigo, heredados del modelo base Qwen4-35B-A3B.
- Decodificacion especulativa mediante cabeza MTP integrada, sin fichero drafter adicional.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Analisis de documentos largos en local: con 256K tokens de contexto, el modelo puede ingerir contratos, informes o bases de codigo completas en una sola pasada sobre una RTX 3060 de 12 GB, usando la cache KV SJ-KVaRN de 4 bits.
- Asistencia conversacional con historial extenso: la ventana de 256K permite mantener conversaciones multi-turno muy largas sin truncar, adecuado para soporte tecnico o tutoria.
- Procesamiento de imagenes y texto combinados: al ser image-text-to-text, sirve para describir capturas, extraer datos de documentos escaneados o responder preguntas sobre imagenes en un equipo de consumo.
- Prototipado de agentes con contexto de repositorio: la decodificacion MTP acelera la generacion en tareas de codigo donde se necesita mas throughput, aunque el soporte de tool calling no esta confirmado.
- Inferencia offline en estaciones de trabajo con RTX 3080/3080 Ti de 12 GB: el modelo cabe con expertos en RAM y permite desplegar un asistente privado sin depender de la nube.
- Evaluacion de tecnicas de cuantizacion: util para investigadores que quieran medir el impacto de 3,5 bpw frente a BF16 usando las tablas N-gram de 8, 5 y 4 bits como variable controlada.
- Servicio local con llama-server: el binario de llamAmpere expone una API compatible con endpoints, lo que facilita integrarlo en herramientas que hablan el protocolo de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de calidad de la tabla N-gram en forma de KLD respecto a BF16 (8-bit dentro de 0,0003 KLD; 5-bit dentro de 0,0002 KLD; 4-bit entre +0,0004 y +0,0008 KLD), asi como comparativas de velocidad relativas entre configuraciones de 12 y 16 GB (prefill de 4K aproximadamente el doble de rapido y ~15% mas rapido a 24K tokens en 16 GB con todos los expertos en GPU).

## Requisitos de hardware

- VRAM: 12 GB para el perfil principal (cap de 11.264 MiB con display conectado, ~1 GB reservado al escritorio). Los pesos no-expertos ocupan ~1,9 GiB, la cache KV de 256K en 4 bits ~1,3 GiB y quedan ~6,7 GB para la cache de expertos en VRAM.
- RAM del sistema: al menos 15,51 GB libres (tamano del fichero) ademas de lo que use el SO, ya que los expertos enrutados residen en RAM.
- Almacenamiento: SSD NVMe recomendado para el streaming de la tabla N-gram (21,76 GB en 8-bit, 15,36 GB en 5-bit o 11,52 GB en 4-bit).
- GPUs objetivo: RTX 3060 12 GB, RTX 3080 12 GB, RTX 3080 Ti 12 GB. En tarjetas de 16 GB (RTX 3080 Laptop 16 GB, RTX 3080 Ti Laptop, RTX A4000) el fichero completo cabe en VRAM y se puede omitir `--cpu-moe`. En tarjetas de 24 GB se soporta contexto completo hasta 1M.
- Despliegue: exclusivamente mediante llamAmpere (llama-server) v0.8.1+, recomendado v0.8.2.2+; no carga en llama.cpp estandar.
- Throughput y latencia: no disponibles de forma absoluta; solo se documentan mejoras relativas (~2x en prefill de 4K y ~15% a 24K en 16 GB frente al modo con expertos en RAM).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ATX-12GB-3.5bpw (este) | 35,9B totales | 256K (12 GB), hasta 1M en 24 GB | Apache 2.0 | GGUF via llamAmpere | Requiere runtime no estandar |
| Qwen4-35B-A3B (base) | 35,9B totales | no disponible | Apache 2.0 | Pesos originales en HF | Referencia de calidad sin cuantizar |
| Cuantizaciones GGUF estandar de Qwen4-35B-A3B | 35,9B totales | limitado por VRAM | Apache 2.0 | llama.cpp estandar | Compatibles con Ollama/llama.cpp, pero sin cache de expertos ni MTP integrado |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de runtime propietario: los ficheros no cargan en llama.cpp estandar; es obligatorio usar llamAmpere, lo que limita la portabilidad y el soporte de la comunidad.
- Calidad degradada por cuantizacion agresiva: los expertos enrutados estan a 3 bits, con impacto no cuantificado en tareas de razonamiento o codigo.
- La decodificacion MTP usa una distribucion de muestreo ligeramente distinta al muestreo exacto (mode-biased drafting), lo que puede introducir sesgos en la generacion.
- Requiere descargar un fichero companion N-gram aparte; sin el, el modelo no funciona correctamente.
- Necesita al menos 15,51 GB de RAM libre y un SSD NVMe para un rendimiento aceptable del streaming de la tabla N-gram.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- Sesgos del modelo base no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el runtime llamAmpere tiene su propia licencia que debe verificarse por separado.
- El contexto efectivo puede reducirse automaticamente con `--fit on` si otros programas consumen VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-12GB-3.5bpw-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla N-gram companion: https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF
- Runtime llamAmpere: https://github.com/JakeATX/llamAmpere
- Releases de llamAmpere: https://github.com/JakeATX/llamAmpere/releases
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
