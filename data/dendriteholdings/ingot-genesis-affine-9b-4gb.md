# dendriteholdings/Ingot-genesis-Affine-9B-4GB

## Resumen

Ingot genesis, Affine 9B (4GB) es un fichero GGUF de 4.016.231.392 bytes (aproximadamente 4,0 GB) publicado por el usuario dendriteholdings en Hugging Face. No es un modelo entrenado ni afinado por su autor: se trata de la cuantizacion `Qwen3.5-9B-UD-IQ3_XXS.gguf` de Unsloth, derivada del modelo base Qwen3.5-9B de Alibaba Cloud (licencia Apache 2.0), reempaquetada con la cabecera de metadatos de la competicion Affine de Ingot (Bittensor subnet 97).

Su proposito es servir como modelo de referencia inicial ("genesis") que el primer aspirante de la competicion debe superar. La competicion cuantiza la cabeza de Affine (subnet 120), que es un Qwen3.5-9B con entrenamiento adicional; sin embargo, este fichero concreto no cuantiza esa cabeza de Affine, sino el Qwen3.5-9B base. Los 427 tensores son identicos byte a byte a los de Unsloth; solo cambia la metadata, generada con `scripts/conform_gguf.py --plain`.

Es relevante porque establece la linea base de tamano (limite de 4.050.000.000 bytes en memoria) y de formato (GGUF) para la competicion, y porque permite ejecutar un modelo de 8.953.803.264 parametros en un presupuesto de memoria de 4 GB mediante cuantizacion IQ3_XXS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-9B; arquitectura concreta no detallada en la informacion proporcionada) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS (GGUF, cuantizacion UD de Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (fichero `Ingot-genesis-Affine-9B-4GB.gguf`, 4.016.231.392 bytes) |
| Tamano en memoria | 4.005.267.456 bytes (limite de la competicion: 4.050.000.000 bytes) |
| sha256 | `e5c6ab9396fdbc66433b607237307f3e2ba4c4416d4cb3cd67398d3d45bbe44c` |
| Modelo base | Qwen/Qwen3.5-9B |
| Revision de origen (Unsloth) | `3885219b` en unsloth/Qwen3.5-9B-GGUF |
| Numero de tensores | 427 (identicos byte a byte a los de Unsloth) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Qwen3.5-9B en la documentacion proporcionada: no se detallan tipo de transformer, mecanismos de atencion, datos de entrenamiento, numero de tokens ni si hubo RLHF o DPO. Lo unico documentado es que el modelo base es Qwen3.5-9B de Alibaba Cloud, distribuido bajo Apache 2.0.

El proceso aplicado a este fichero es exclusivamente de cuantizacion y reempaquetado. Unsloth genero la cuantizacion IQ3_XXS del Qwen3.5-9B base; el autor de este repositorio tomo ese GGUF y reescribio la cabecera de metadatos con la herramienta `scripts/conform_gguf.py --plain` para ajustarla a las reglas de la competicion Affine de Ingot (Bittensor subnet 97). No hay entrenamiento adicional, destilacion ni modificacion de pesos: los 427 tensores son identicos byte a byte a los del fichero de Unsloth. La innovacion tecnica es, por tanto, el propio formato de cuantizacion IQ3_XXS, que comprime 8,95 mil millones de parametros en aproximadamente 4,0 GB de peso en disco y 4.005.267.456 bytes en memoria.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Funcionamiento en formato GGUF, apto para motores de inferencia locales.
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes, multilingue, vision o audio: no disponibles en la informacion proporcionada. No se documentan en la model card.

## Casos de uso

- Linea base de competicion: sirve como referencia inicial que cualquier aspirante de la competicion Affine de Ingot debe superar en calidad bajo el limite de 4.050.000.000 bytes en memoria. Es el uso principal declarado por el autor.
- Evaluacion comparativa de cuantizaciones: permite medir la perdida de calidad de IQ3_XXS frente a cuantizaciones de mayor precision del mismo Qwen3.5-9B, al disponer de un fichero con tensores identicos a los de Unsloth y metadatos conformes.
- Inferencia local en equipos con poca memoria: con 4,0 GB de peso, el modelo puede cargarse en GPUs de consumo con 8 GB de VRAM o en CPU con RAM suficiente, mediante llama.cpp u Ollama.
- Pruebas de integracion de endpoints: la etiqueta `endpoints_compatible` permite usarlo como modelo de prueba en infraestructura compatible con endpoints del Hub antes de desplegar modelos mayores.
- Prototipado de asistentes conversacionales: la etiqueta `conversational` lo hace apto para experimentar con dialogos multi-turno en entornos de desarrollo, siempre que se valide la calidad real del modelo base.
- Reproducibilidad de competiciones: el sha256 y el numero de bytes documentados permiten verificar la integridad del fichero en pipelines de evaluacion automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,0 GB para los pesos (4.005.267.456 bytes en memoria segun la model card); hay que anadir el espacio de la cache KV, que depende de la longitud de contexto, no disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del fichero, cabe en GPUs de consumo con 8 GB o mas de VRAM; no se especifican modelos concretos.
- Cabe en GPU de consumo: si, por el presupuesto de 4,0 GB de pesos; no se detallan modelos concretos.
- Opciones de despliegue: formato GGUF, compatible con llama.cpp y motores que consumen GGUF; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints del Hub. No se documentan vLLM, TGI ni Ollama de forma explicita.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ingot genesis, Affine 9B (4GB) | 8.953.803.264 | no disponible | apache-2.0 | GGUF (IQ3_XXS) | Cuantizacion de Qwen3.5-9B base con metadatos de competicion; 4.016.231.392 bytes |
| Qwen/Qwen3.5-9B | no disponible | no disponible | apache-2.0 | no disponible | Modelo base original de Alibaba Cloud |
| unsloth/Qwen3.5-9B-GGUF (UD-IQ3_XXS, rev. `3885219b`) | 8.953.803.264 | no disponible | apache-2.0 | GGUF | Mismos 427 tensores byte a byte que Ingot genesis; sin metadatos de competicion |
| Affine's head (subnet 120) | no disponible | no disponible | no disponible | no disponible | Qwen3.5-9B con entrenamiento adicional; es lo que la competicion cuantiza, no este fichero |

## Limitaciones y advertencias

- Este fichero no es una cuantizacion de la cabeza de Affine (subnet 120) pese a formar parte de la competicion Affine: es el Qwen3.5-9B base cuantizado. No debe asumirse que tenga el rendimiento del modelo afinado de Affine.
- La cuantizacion IQ3_XXS es agresiva (aproximadamente 3 bits por peso efectivos); cabe esperar perdida de calidad frente al modelo en precision completa, aunque no se documentan mediciones.
- No se documentan sesgos conocidos, riesgo de alucinacion, limitaciones de contexto ni idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la cuantizacion provienen de terceros (Alibaba Cloud y Unsloth); conviene revisar sus terminos y atribuciones.
- Los metadatos del Hub no indican pipeline ni idiomas; la integracion en produccion requiere validacion propia.
- El modelo esta pensado como referencia de competicion; su uso en produccion no esta documentado por el autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-genesis-Affine-9B-4GB
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Cuantizacion de origen (Unsloth): https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Reglas y herramientas de la competicion: https://theingot.ai/llms.txt
