# bartowski/nokeepai_Qwen4-35B-A3B-Unbound-GGUF

## Resumen

nokeepai_Qwen4-35B-A3B-Unbound es un modelo de lenguaje y vision (image-text-to-text) afinado a partir de Qwen4-35B-A3B por el colectivo nokeepai, y cuantizado a GGUF por bartowski. Está orientado a roleplay, escritura creativa y conversación general, con las negativas (refusals) eliminadas y un modo de razonamiento (thinking) opcional. La model card lo describe explícitamente como un modelo para uso creativo y conversacional sin censura.

El modelo es un Mixture-of-Experts (MoE) de unas 57B de parámetros totales según la ficha del checkpoint original, aunque el dato real de safetensors del repositorio cuantizado registra 56.376.690.560 parámetros. La nomenclatura "35B-A3B" sugiere aproximadamente 35B de parámetros efectivos con unos 3B activos por token, lo que reduce el coste computacional en inferencia frente a un modelo denso del mismo tamaño.

Esta ficha corresponde a la versión cuantizada en GGUF publicada por bartowski, pensada para ejecución local con llama.cpp y herramientas compatibles (Ollama, LM Studio, etc.). El repositorio ocupa 880,3 GB e incluye múltiples niveles de cuantización, desde bf16 completo hasta IQ3_XS, además de soporte multimodal mediante archivo mmproj y decodificación especulativa MTP. Es relevante para quienes necesitan un modelo conversacional grande, con visión y sin filtros de contenido, ejecutable en hardware de consumo o servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), multimodal (texto e imagen); detalles completos no disponibles |
| Parametros totales | 56.376.690.560 (dato real de safetensors); la ficha del autor indica 57B |
| Parametros activos | No disponible con cifra exacta; la nomenclatura "35B-A3B" sugiere ~3B activos por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q4_K_L, Q4_K_M, Q4_1, IQ4_NL, IQ4_XS, Q4_0, Q3_K_L, IQ3_M, Q3_K_M, Q3_K_S, IQ3_XS |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un modelo basado en una arquitectura Mixture-of-Experts (tag "moe") derivado de Qwen4-35B-A3B, con capacidad multimodal image-text-to-text. El pipeline declarado es image-text-to-text, y el soporte de imagen requiere un archivo mmproj adicional para el proyector visual. Incorpora decodificacion especulativa mediante MTP (Multi-Token Prediction), segun la model card del cuantizador, lo que permite acelerar la generacion.

El modelo base es nokeepai/Qwen4-35B-A3B-Unbound, un fine-tune de Qwen4-35B-A3B orientado a roleplay, escritura creativa y chat general, con las negativas eliminadas y modo thinking opcional. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Las cuantizaciones se generaron con llama.cpp (release b13019) usando imatrix, lo que mejora la calidad de las cuantizaciones de baja precision.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a roleplay y escritura creativa.
- Razonamiento con modo thinking opcional (etiquetas think).
- Procesamiento de imagenes (image-text-to-text) mediante archivo mmproj.
- Capacidades multilingues: ingles, chino y otros idiomas.
- Conversacion sin censura: negativas eliminadas segun la model card.
- Decodificacion especulativa (MTP) para acelerar la inferencia.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo esta afinado especificamente para roleplay y escritura creativa, con negativas eliminadas, lo que permite mantener personajes y tramas sin interrupciones moralizantes en conversaciones multi-turno.
- Escritura creativa asistida: generacion de ficcion, dialogos y borradores literarios donde se requiere libertad de tono y contenido, aprovechando el fine-tune orientado a creative writing.
- Chat general sin filtros: despliegue local como asistente conversacional para usuarios que necesitan respuestas sin rechazos, ejecutable con llama.cpp u Ollama sobre los GGUF publicados.
- Analisis de imagenes con descripcion conversacional: usando el archivo mmproj, el modelo puede recibir imagenes junto con texto, util para descripcion de escenas, discusion creativa sobre imagenes o generacion de narrativa a partir de una foto.
- Prototipado de personajes y bots: integracion en aplicaciones de chat con personalidad definida, donde el modo thinking opcional permite alternar entre respuestas rapidas y razonamiento extendido.
- Experimentacion en investigacion sobre alineacion y censura: al ser un modelo con negativas eliminadas y licencia Apache 2.0, sirve para estudiar comportamiento conversacional sin restricciones en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion (tamanos de archivo de la model card): Q4_K_M 36,13 GB; Q4_K_L 36,83 GB; IQ4_XS 32,23 GB; Q5_K_M 41,46 GB; Q6_K 53,34 GB; Q8_0 60,00 GB; bf16 112,81 GB.
- Para el nivel Q4_K_M (recomendado por defecto) se necesitan aproximadamente 36 GB, lo que excede la VRAM de una RTX 4090 (24 GB) en su totalidad; es viable con descarga a RAM del sistema o en GPU de 40-48 GB (A100 40GB, L40S, RTX A6000).
- En GPUs de consumo: una RTX 4090 (24 GB) puede ejecutar cuantizaciones IQ3_XS o Q3_K_S (~28,6 GB) solo con offload parcial a RAM; para caber completamente se requiere IQ3 o inferior combinado con memoria del sistema.
- Configuraciones multi-GPU (2x RTX 3090/4090 con 48 GB agregados) permiten Q4_K_M o Q5_K_M completos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el soporte multimodal requiere cargar el archivo mmproj.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion especulativa MTP deberia mejorar el throughput respecto a generacion estandar.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la informacion proporcionada. Como referencia estructural, se puede contrastar con el modelo base y con alternativas MoE de tamano similar, pero sin cifras verificadas:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| nokeepai_Qwen4-35B-A3B-Unbound (GGUF) | ~56,4B totales (MoE) | No disponible | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (base) | ~35B efectivos (MoE) | No disponible | No disponible | safetensors |
| Alternativas MoE de tamano similar | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo sin censura: las negativas han sido eliminadas, por lo que puede generar contenido sensible, ofensivo o inapropiado; no es adecuado para aplicaciones orientadas al publico general sin moderacion adicional.
- Riesgo de alucinacion: como todo modelo generativo, puede producir informacion falsa o inventada, especialmente en modo creativo.
- No hay datos publicados de benchmarks, por lo que su calidad real frente a alternativas no esta verificada de forma objetiva.
- Longitud de contexto no disponible; no se debe asumir una ventana concreta sin consultar la model card del modelo base.
- Idiomas: el soporte declarado se centra en ingles y chino; el rendimiento en castellano no esta garantizado.
- Requisitos de hardware elevados: incluso la cuantizacion mas pequena ronda los 28 GB, lo que limita su uso en equipos de consumo.
- El soporte de imagen requiere el archivo mmproj y un runtime que lo soporte; no todos los frontends GGUF lo gestionan.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede implicar responsabilidades legales o eticas para el desplegador.
- El repositorio es muy grande (880,3 GB); conviene descargar solo el archivo de cuantizacion necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/nokeepai_Qwen4-35B-A3B-Unbound-GGUF
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- llama.cpp (release b13019): https://github.com/ggml-org/llama.cpp/releases/tag/b13019
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
