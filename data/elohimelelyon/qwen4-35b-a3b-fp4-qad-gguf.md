# ElohimElElyon/Qwen4-35B-A3B-FP4-QAD-GGUF

## Resumen

Qwen4-35B-A3B-FP4-QAD-GGUF es un reempaquetado en formato GGUF de los pesos ya cuantizados de `nvidia/Qwen4-35B-A3B-FP4-Local`, un modelo de lenguaje multimodal tipo Mezcla de Expertos (MoE) de la familia Qwen4, publicado por el usuario ElohimElElyon. El trabajo no recuantiza: conserva bit a bit los pesos originales en NVFP4 (expertos MoE y tabla PLE de n-gramas con grupo de cuantizacion de 16), MXFP8 (capas densas, de atencion, GDN, expertos compartidos y lm_head con grupo de 32) y BF16/F32 (embeddings, routers, normas y cabezal MTP), incluyendo el codificador visual en un archivo `mmproj` separado.

Su interes practico radica en que permite ejecutar un modelo multimodal de 35.000 millones de parametros totales con unos 3.000 millones activos en hardware Pascal antiguo, concretamente NVIDIA Tesla P100 y Quadro GP100, gracias a una bifurcacion especifica de `llama.cpp` llamada `metanoia.cpp` que implementa el tipo de tensor `GGML_TYPE_MXFP8` con ejecucion optimizada en `half2`. La relevancia actual es doble: por un lado, ofrece una via de despliegue en GPU de datacenter con Fermi/Pascal sin soporte para los formatos de cuantizacion modernos de los backends convencionales; por otro, muestra un flujo de trabajo reproducible para transportar pesos FP4/MXFP8 de NVIDIA a un formato local sin perdida adicional de precision.

El repositorio ocupa 101,4 GB e incluye dos fragmentos principales (18,6 GB y 15,5 GB) mas el proyector visual de 903 MB. Los metadatos del Hub declaran 56.376.752.769 parametros en los pesos, cifra que no coincide con la nomenclatura comercial "35B-A3B" y que probablemente incluye el codificador visual y estructuras auxiliares; el dato se reproduce tal cual sin interpretacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mezcla de Expertos (MoE) multimodal, con cabezal MTP y capas GDN; cuantizacion integrada NVFP4/MXFP8/BF16/F32 |
| Parametros totales | 56.376.752.769 segun metadatos del Hub; la nomenclatura del modelo indica 35B |
| Parametros activos | 3B (segun la nomenclatura "A3B"; no se detalla en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (grupo 16) en expertos MoE y tabla PLE de n-gramas; MXFP8 (grupo 32) en capas densas, atencion, GDN, expertos compartidos y lm_head; BF16/F32 en embeddings, routers, normas y MTP; BF16 en el proyector visual |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos fragmentos principales y un `mmproj` GGUF de vision) |

## Arquitectura y entrenamiento

El modelo base procede de `nvidia/Qwen4-35B-A3B-FP4-Local`, del cual se heredan los pesos entrenados con entrenamiento consciente de cuantizacion (QAD, quantization-aware distillation). La arquitectura combina un tronco MoE con expertos dispersos, un cabezal nativo de prediccion multi-token (MTP), capas GDN (variante de atencion habitual en arquitecturas hibridas recientes) y un codificador visual acoplado mediante proyector. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion principal de este reempaquetado es la preservacion exacta de los formatos de cuantizacion originales de NVIDIA dentro de GGUF: NVFP4 con escala de grupo 16 para los expertos y la tabla PLE, MXFP8 con escala de grupo 32 para las capas densas y el lm_head, y BF16 o F32 sin cuantizar para embeddings, routers, normas y pesos MTP. Las capas densas, de atencion, GDN y de expertos compartidos se ejecutan en MXFP8, mientras que el codificador de vision permanece en BF16 puro. Para cargar estos pesos se necesita `metanoia.cpp`, una bifurcacion de `llama.cpp` que anade el tipo `GGML_TYPE_MXFP8`; el `llama.cpp` upstream no puede leer los tensores MXFP8.

## Capacidades

- Generacion de texto conversacional en un solo turno o multiturno, con la etiqueta de pipeline `image-text-to-text` del Hub.
- Comprension de imagenes mediante el codificador visual `mmproj` en BF16, habilitando tareas de imagen mas texto.
- Razonamiento y generacion de codigo, heredados de la familia Qwen4 (no se aportan evaluaciones especificas en la model card).
- Decodificacion multi-token nativa mediante el cabezal MTP incluido en los pesos, lo que permite generar varios tokens por paso sin un modelo borrador externo.
- Ejecucion de MoE dispersa: solo se activan los expertos seleccionados por token, con unos 3.000 millones de parametros activos nominales.
- Compatibilidad declarada con `endpoints_compatible`, es decir, pensado para servirse via APIs compatibles con los endpoints de Hugging Face.
- Capacidades multilingues: no disponible; los idiomas no se especifican en la informacion proporcionada.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible de forma explicita en la model card.

## Casos de uso

- Despliegue de inferencia multimodal en GPU Pascal: el modelo ejecuta en Tesla P100 (16 GB) o Quadro GP100 con `metanoia.cpp`, aprovechando las instrucciones `half2`; es adecuado para equipos de investigacion con hardware de datacenter antiguo que no admite FP8 o FP4 nativo.
- Servicio de vision-lenguaje en entornos con restricciones de red: con los dos fragmentos principales y el `mmproj`, se puede montar un endpoint compatible con la API de Hugging Face que acepte imagen y texto, util para clasificacion de imagenes con justificacion textual en un solo paso.
- Prototipado rapido de asistentes conversacionales con presupuesto de VRAM limitado: al mantener unos 3.000 millones de parametros activos, la latencia por token es menor que la de un modelo denso de 35.000 millones; resulta practico para demos de chat con contexto moderado.
- Investigacion en cuantizacion consciente de la cuantizacion (QAD): al conservar sin recuantizar los pesos NVFP4 y MXFP8 de NVIDIA, sirve como referencia bit a bit para comparar pipelines de cuantizacion y medir el impacto de MXFP8 frente a NVFP4 en cada tipo de capa.
- Estudio de decodificacion especulativa basada en MTP: el cabezal MTP nativo permite experimentar con generacion multi-token en un modelo abierto sin entrenar un borrador aparte, evaluando tasas de aceptacion por dominio.
- Evaluacion comparativa de bifurcaciones de `llama.cpp`: el repositorio es un banco de pruebas reproducible para validar el soporte de `GGML_TYPE_MXFP8` en `metanoia.cpp` frente a los backends CUDA estándar, midiendo throughput y calidad numerica en P100.
- Uso en pipelines de vision por computador con requisitos de licencia permisiva: la licencia Apache 2.0 del base model facilita la integracion en productos propietarios, siempre que se cumplan los avisos de redistribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan aproximadamente 34,1 GB entre los dos fragmentos GGUF (18,6 GB + 15,5 GB) y 903 MB adicionales para el codificador visual en BF16. Considerando la cache KV y los buffers de ejecucion, se requiere un minimo orientativo de 36-40 GB de VRAM, por encima de lo que ofrece una sola Tesla P100 de 16 GB. El despliegue viable apunta a configuraciones de varias P100 o GP100, o a GPU con 40-80 GB.
- GPU recomendadas: NVIDIA Tesla P100 de 16 GB y Quadro GP100 parecen configuraciones objetivo explicitas del fork, segun la model card. No se mencionan A100, H100 ni RTX 4090, aunque los expertos MoE en NVFP4 podrian beneficiarse de arquitecturas que soporten FP4 de forma nativa; no hay confirmacion en la fuente.
- Cabe en GPU de consumo: no hay datos que lo confirmen. Una RTX 4090 (24 GB) no dispone de VRAM suficiente para los 35 GB de pesos. No se documenta una cuantizacion mas agresiva para hacerlo entrar en tarjetas de consumo.
- Opciones de despliegue: `metanoia.cpp` (bifurcacion de `llama.cpp`) para la ejecucion principal; el `llama.cpp` upstream no puede cargar los tensores MXFP8. El Hub marca el modelo como `endpoints_compatible`, lo que sugiere respuesta a APIs compatibles con Hugging Face, aunque la model card no da detalles sobre vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponible.
- Almacenamiento: 101,4 GB de espacio en el repositorio completo; los archivos necesarios para inferir suman unos 35 GB.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados con la misma combinacion de cuantizacion nativa FP4/MXFP8 en GGUF. Se ofrece a continuacion una comparativa con modelos de perfil similar (MoE multimodal u orientados a servidores) usando solo los datos verificables en la informacion proporcionada.

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP4-QAD-GGUF | 56.376.752.769 (metadatos Hub); nomenclatura 35B | no disponible | Apache 2.0 | Repositorio en Hugging Face; requiere `metanoia.cpp` | Pesos NVFP4/MXFP8 bit-exactos; foco en P100/GP100 |
| nvidia/Qwen4-35B-A3B-FP4-Local | no disponible | no disponible | no disponible en esta fuente | Hugging Face (base model) | Base original del reempaquetado, con pesos QAD |
| Otros modelos MoE de ~35B | no disponible | no disponible | no disponible | no disponible | No se aportan referencias en la fuente |

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan sesgos en la model card. Un modelo multimodal hereda sesgos del corpus de entrenamiento de Qwen4, no documentados aqui.
- Riesgo de alucinacion: no se aporta informacion sobre evaluaciones de veracidad o alucinacion.
- Limitaciones de contexto e idioma: la longitud de contexto no esta disponible y los idiomas soportados no se especifican; conviene validar el comportamiento multilingue antes de produccion.
- Dependencia de un fork no oficial: los pesos principales solo se cargan con `metanoia.cpp`, un fork personal de `llama.cpp`; el soporte upstream de `GGML_TYPE_MXFP8` no esta confirmado, lo que introduce riesgo de mantenimiento y de compatibilidad futura.
- Restricciones de licencia: la licencia declarada es Apache 2.0, permisiva para uso comercial, pero procede del base model de NVIDIA y no se detallan terminos adicionales.
- Consumo de memoria: unos 35 GB de pesos mas cache KV exigen hardware de gama alta o multiples GPU; no hay una version de baja cuantizacion para tarjetas de consumo.
- Discrepancia en parametros: los metadatos declaran 56.376.752.769 parametros frente a la nomenclatura "35B" del nombre; debe tenerse en cuenta al planificar despliegue.
- Descargabilidad: 1319 descargas y 0 likes en el momento de los datos, con actualizacion reciente (2026-12-29); el proyecto es muy nuevo y con poca validacion de la comunidad.
- No se documentan procesadores de tool calling ni modos de razonamiento, por lo que las integraciones de agentes deberian probarse de forma explicita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ElohimElElyon/Qwen4-35B-A3B-FP4-QAD-GGUF
- Modelo base: https://huggingface.co/nvidia/Qwen4-35B-A3B-FP4-Local
- Fork de ejecucion: https://github.com/ElohimElElyon/metanoia.cpp
