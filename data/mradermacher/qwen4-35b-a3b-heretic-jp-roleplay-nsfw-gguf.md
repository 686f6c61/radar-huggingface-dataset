# mradermacher/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-GGUF` es un repositorio de cuantizaciones estaticas en formato GGUF generadas por el usuario mradermacher a partir del modelo base `sss22213/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW`. Se trata, por tanto, de una ficha de distribucion de pesos cuantizados y no de un modelo entrenado desde cero: el autor original del modelo es `sss22213` y mradermacher solo produce las versiones GGUF para su uso en motores de inferencia locales como llama.cpp u Ollama.

El nombre sugiere un modelo derivado de la familia Qwen con arquitectura Mixture-of-Experts (el sufijo `A3B` apunta a 3.000 millones de parametros activos sobre un total de 35.000 millones), afinado para roleplay en japones y sin filtros de contenido (NSFW). No obstante, la model card disponible no confirma arquitectura, numero de parametros, longitud de contexto, idiomas ni licencia, por lo que esos datos deben tratarse como no disponibles hasta consultar el repositorio del modelo base.

La relevancia de este repositorio es practica: ofrece una bateria de cuantizaciones (desde Q2_K hasta Q8_0 e IQ4_XS) que permiten ejecutar el modelo en hardware de consumo con distintos compromisos de calidad y memoria. El tamano del repositorio es de 1,5 GB, lo que resulta llamativamente pequeno para un modelo etiquetado como 35B y sugiere que el recuento de parametros del nombre no esta verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el nombre indica 35B, sin verificar) |
| Parametros activos | no disponible (el nombre indica 3B, sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible (el nombre indica enfoque en japones) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas, quantize_version 2, output_tensor_quantised 1) |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura del modelo base, los datos de entrenamiento, el numero de tokens procesados ni si se aplicaron tecnicas de RLHF, DPO o fine-tuning supervisado. El nombre del repositorio sugiere una arquitectura Mixture-of-Experts derivada de Qwen con 35.000 millones de parametros totales y 3.000 millones activos, pero este dato no esta verificado en la informacion proporcionada.

En cuanto al proceso de cuantizacion, la model card indica que se trata de cuantizaciones estaticas generadas con `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, es decir, conversion desde pesos en formato Hugging Face a GGUF. El repositorio incluye tanto una version x-f16 (sin cuantizar) como once niveles de cuantizacion con perdida, lo que permite ajustar el equilibrio entre fidelidad y requisitos de memoria.

## Capacidades

- Generacion de texto y conversacion multi-turno, orientada segun el nombre del modelo a roleplay en japones.
- Fine-tuning tematico para contenido NSFW y roleplay, segun la denominacion del repositorio.
- Ejecucion local mediante motores compatibles con GGUF (llama.cpp, Ollama y derivados).
- Disponibilidad en multiples niveles de cuantizacion para adaptarse a distintos presupuestos de memoria.
- No se dispone de informacion verificada sobre soporte de tool calling, razonamiento multi-paso, agentes, vision, audio o modo thinking.

## Casos de uso

- Roleplay conversacional en japones en local: el modelo puede desplegarse con llama.cpp u Ollama usando una cuantizacion Q4_K_M o Q5_K_M para mantener calidad aceptable en GPU de consumo, aprovechando su ajuste tematico segun el nombre del repositorio.
- Personajes interactivos para proyectos de ficcion: la variante NSFW permite construir chatbots de personaje sin filtros de contenido, siempre que el uso cumpla la legislacion aplicable y las politicas de la plataforma de despliegue.
- Experimentacion con cuantizaciones: el repositorio ofrece doce niveles (de Q2_K a x-f16) utiles para medir el impacto de la cuantizacion en perplejidad y calidad generativa sobre un mismo modelo base.
- Inferencia en equipos sin GPU dedicada: las cuantizaciones Q2_K y Q3_K_S reducen el espacio en disco y memoria, permitiendo ejecucion en CPU con llama.cpp aunque con perdida de calidad.
- Evaluacion comparativa de fine-tunes: investigadores que estudien el efecto de fine-tunings tematicos (aqui roleplay japones NSFW) pueden comparar las salidas frente al modelo base Qwen original.
- Prototipado de aplicaciones de chat local: integracion en interfaces tipo Ollama WebUI o servidores compatibles con la API de OpenAI para pruebas de concepto sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El recuento de parametros del nombre (35B) no esta verificado y el tamano del repositorio (1,5 GB) no es coherente con un modelo de ese tamano en x-f16, por lo que no se puede estimar VRAM sin consultar los archivos reales del repositorio.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; depende del tamano real de los pesos.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF (por ejemplo, servidores derivados de llama.cpp). No consta soporte de vLLM o TGI para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de datos verificados de arquitectura, parametros ni rendimiento que permitan una comparativa rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Contenido NSFW: el modelo esta etiquetado como `not-for-all-audiences` y orientado a roleplay sin filtros; su uso en productos publicos puede incumplir politicas de plataforma y requiere controles de edad y moderacion.
- Datos incompletos: no hay licencia declarada en la informacion disponible, lo que impide confirmar si el uso comercial esta permitido; debe verificarse en el repositorio del modelo base (`sss22213/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW`).
- Recuento de parametros sin verificar: el nombre indica 35B/A3B pero el tamano del repositorio (1,5 GB) sugiere que el dato no es fiable; no deben hacerse estimaciones de VRAM a partir de el.
- Riesgo de alucinacion: no evaluado; los fine-tunes de roleplay suelen priorizar estilo conversacional sobre precision factual.
- Idiomas: el enfoque declarado es el japones; el rendimiento en castellano u otros idiomas no esta documentado.
- Procedencia del fine-tune: no se documenta el dataset ni el proceso de entrenamiento, por lo que no puede auditarse el origen de los datos ni posibles sesgos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-GGUF
- Modelo base: https://huggingface.co/sss22213/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW
