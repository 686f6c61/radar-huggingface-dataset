# aydndglr/aydn-Bilge-9B-Instruct-TR-GGUF

## Resumen

aydn-Bilge-9B-Instruct-TR-GGUF es la distribucion en formato GGUF del modelo aydn-Bilge-9B-Instruct-TR, un ajuste fino de tipo instructivo en turco desarrollado por el usuario aydndglr sobre el modelo base BILGEM-AI/Bilge-9B-base, publicado por TUBITAK BILGEM. El modelo resuelve el problema de disponer de un asistente conversacional en turco ejecutable localmente mediante llama.cpp, con un tamano de 9.031.693.312 parametros y arquitectura heredada de Qwen3.

La relevancia de esta ficha es doble: por un lado, ofrece una via practica de despliegue en GPU de consumo gracias a sus cuantizaciones Q5_K_M, Q4_K_M e IQ4_XS; por otro, es un ejemplo de ajuste fino comunitario con QLoRA de 4 bits (NF4) sobre un modelo institucional turco. El repositorio no incluye pesos en safetensors ni f16 GGUF, solo las tres variantes cuantizadas para llama.cpp.

Se trata de un modelo unicamente textual, sin vision ni audio, con plantilla de chat ChatML y entrenado exclusivamente para instrucciones en turco. No es una version oficial de Bilge y no cuenta con el respaldo de TUBITAK ni de TUBITAK BILGEM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3, segun la model card) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma oficial; los ejemplos de uso emplean -c 4096 |
| Tipos de cuantizacion | Q5_K_M, Q4_K_M, IQ4_XS (GGUF) |
| Idiomas soportados | Turco (tr) |
| Licencia | Bilge Community License 1.0 (bilge-community-1.0) |
| Formato de pesos | GGUF (llama.cpp); sin safetensors ni f16 en el repositorio |

## Arquitectura y entrenamiento

El modelo parte de BILGEM-AI/Bilge-9B-base, un transformer de 9.030 millones de parametros con arquitectura Qwen3. Sobre esa base se aplico un ajuste fino supervisado (SFT) mediante QLoRA de 4 bits en formato NF4, con plantilla ChatML y calculo de la perdida unicamente sobre los tokens del asistente. El entrenamiento se realizo en una NVIDIA GeForce RTX 5090 de 32 GB.

El conjunto de datos combina una mezcla de SFT en turco con una proporcion menor del dataset tr_wiki (CC-BY-SA-3.0). Las licencias de los datos de entrenamiento declaradas son MIT, Apache-2.0 y CC-BY-SA-3.0. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO. Tampoco se mencionan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en turco con plantilla ChatML.
- Seguimiento de instrucciones en turco, derivado del ajuste SFT.
- Conversacion multi-turno mediante el modo -cnv de llama.cpp o el endpoint compatible con OpenAI de llama-server.
- Generacion de texto general y respuesta a preguntas; no se documentan capacidades especificas de codigo o matematicas.
- Sin soporte de tool calling ni function calling: la model card indica explicitamente que esta version no ha sido entrenada para ello.
- Sin capacidades multimodales (ni vision ni audio).
- Sin modo de razonamiento explicito ni etiquetas think documentadas.
- Capacidad multilingue limitada al turco; no se declaran otros idiomas.

## Casos de uso

- Asistente conversacional local en turco: desplegado con llama-server y el endpoint compatible con OpenAI, puede atender peticiones de chat en una aplicacion propia sin depender de servicios en la nube, usando la cuantizacion Q4_K_M en GPU de 6-8 GB.
- Prototipado rapido de aplicaciones en turco: con llama-cli y el flag -cnv se puede validar el comportamiento del modelo en conversaciones antes de integrarlo en un backend.
- Generacion de borradores de texto en turco: redaccion de parrafos, resumenes o respuestas a partir de un system prompt en turco, aprovechando el ajuste SFT sobre ChatML.
- Evaluacion de ajustes finos comunitarios: sirve como referencia para comparar el efecto del QLoRA sobre Bilge-9B-base frente al modelo base sin ajustar.
- Despliegue en entornos con GPU de consumo: las variantes IQ4_XS (~4,9 GB) y Q4_K_M (~5,6 GB) permiten ejecucion en tarjetas de 6 GB de VRAM, con offload parcial a CPU mediante -ngl si es necesario.
- Experimentacion academica con modelos institucionales turcos: permite estudiar el comportamiento de la familia Bilge en tareas de instruccion sin necesidad de infraestructura de gran escala.
- Integracion en pipelines de generacion de texto por lotes: mediante llama.cpp en modo servidor para tareas de generacion no interactivas en turco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que aun no se han publicado resultados de evaluaciones comparativas independientes.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: IQ4_XS ~4,9 GB; Q4_K_M ~5,6 GB; Q5_K_M ~6,4 GB.
- GPU recomendadas: RTX 5090 (usada en el entrenamiento), RTX 4090, A100 o H100 para maxima velocidad; tarjetas de 6-8 GB para las cuantizaciones bajas.
- Cabe en GPU de consumo: si, con Q4_K_M o IQ4_XS en tarjetas de 6 GB o mas. La model card advierte que Q4_K_M puede quedar al limite para offload completo de capas en 6 GB de VRAM y que IQ4_XS es mas seguro con contexto largo.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por extension cualquier runtime compatible con GGUF como Ollama o LM Studio, aunque no se mencionan explicitamente en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada. El offload de capas a CPU mediante -ngl reduce la velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| aydn-Bilge-9B-Instruct-TR-GGUF | 9,03B | no disponible (ejemplos con 4096) | tr | Bilge Community 1.0 | GGUF |
| BILGEM-AI/Bilge-9B-base | 9,03B | no disponible | no disponible | Bilge Community 1.0 | no disponible |
| aydndglr/aydn-Bilge-9B-Instruct-TR | 9,03B | no disponible | tr | Bilge Community 1.0 | no disponible |

Las alternativas comparables de la misma familia (el modelo base y el ajuste fino original) comparten tamano y licencia; las diferencias se limitan al ajuste instructivo y al formato de pesos. No se dispone de datos de rendimiento para establecer una comparacion cuantitativa, y no se han identificado en la informacion disponible otros modelos turcos de tamano similar con los que contrastar.

## Limitaciones y advertencias

- Puede generar alucinaciones; la model card recomienda verificar la informacion producida.
- No tiene conocimiento de eventos actuales ni de datos privados.
- No soporta tool calling ni function calling estructurado en esta version.
- La alineacion de seguridad es limitada; se requiere evaluacion antes de usar en produccion.
- El modelo solo esta entrenado en turco; no se garantiza un comportamiento correcto en otros idiomas.
- La licencia Bilge Community 1.0 impone condiciones: el nombre de los modelos derivados debe comenzar por un nombre propio del usuario, con "Bilge" en posicion secundaria; debe mostrarse el aviso "Built with Bilge — https://bilge.gov.tr/license"; y no debe implicarse vinculacion, aprobacion o patrocinio de TUBITAK o TUBITAK BILGEM.
- No es una version oficial de Bilge y no ha sido aprobada ni probada por TUBITAK.
- El repositorio no incluye pesos f16 ni safetensors; solo las tres cuantizaciones GGUF.
- La longitud de contexto oficial no esta documentada; los ejemplos de la model card usan 4096 tokens.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aydndglr/aydn-Bilge-9B-Instruct-TR-GGUF
- Modelo base del ajuste: https://huggingface.co/aydndglr/aydn-Bilge-9B-Instruct-TR
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge Community 1.0: https://bilge.gov.tr/license
- Dataset tr_wiki: https://huggingface.co/datasets/aydndglr/tr_wiki
- llama.cpp: https://github.com/ggml-org/llama.cpp
