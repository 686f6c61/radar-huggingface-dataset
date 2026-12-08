# nanxfu/ltx-2.5-gemma4-12b-bnb-4bit

## Resumen

LTX-2.5 Gemma4-12B Text Encoder (bitsandbytes NF4 4-bit) es una version pre-cuantizada del componente `text_encoder` del modelo de generacion de video LTX-2.5 de Lightricks. El autor del repositorio, nanxfu, ha empaquetado los pesos del codificador de texto Gemma4-12B en formato bitsandbytes NF4 de 4 bits con doble cuantizacion y computo en `bfloat16`, reduciendo el peso en disco de 22,28 GiB (BF16) a 7,151 GiB.

No se trata de un modelo de lenguaje autonomo, sino de un subcomponente de un pipeline de difusion: el codificador de texto que transforma las instrucciones en embeddings que alimentan el modelo generativo de video. Su relevancia practica esta en que permite ejecutar el pipeline LTX-2.5 completo en hardware de consumo, con un pico de VRAM de 7547 MiB durante la codificacion en una RTX 4090 y sin necesidad de descarga a CPU.

La cuantizacion mantiene una similitud coseno de 0,99995 frente a la version BF16 en la ultima capa, lo que indica una degradacion practicamente despreciable en la representacion de los embeddings. El repositorio tiene licencia Apache-2.0 y se distribuye en formato safetensors para la libreria diffusers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (codificador de texto Gemma4-12B, componente de pipeline de difusion) |
| Parametros totales | 11.959.730.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bitsandbytes NF4 4-bit con doble cuantizacion, computo en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El modelo es un codificador de texto basado en la familia Gemma4 de 12B parametros (11.959.730.176 parametros reales), integrado como componente `text_encoder` del pipeline LTX-2.5 de generacion de video. La arquitectura subyacente es un transformer, aunque la informacion disponible no detalla la configuracion exacta de capas, cabezas de atencion ni la longitud de contexto.

Los pesos originales proceden de `unsloth/LTX-2.5-FP8` y `Lightricks/LTX-2.5-Diffusers`. Esta version concreta no ha sido reentrenada: es una conversion de los pesos BF16 a NF4 de 4 bits mediante bitsandbytes, con doble cuantizacion para reducir el consumo de memoria. La innovacion tecnica destacable es la propia cuantizacion: la similitud coseno de los embeddings reales frente a BF16 alcanza 0,99995 en la ultima capa, y el pico de VRAM durante la codificacion se situa en 7547 MiB en una RTX 4090 sin offload a CPU. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Codificacion de texto para generacion de video: convierte instrucciones en lenguaje natural en embeddings que alimentan el pipeline de difusion LTX-2.5.
- Representacion semantica fiel a la version BF16: similitud coseno de 0,99995 en la ultima capa, lo que preserva la calidad de la condicion textual.
- Ejecucion en hardware de consumo: pico de 7547 MiB de VRAM en RTX 4090, sin necesidad de descarga a CPU.
- Integracion con diffusers: los pesos se cargan como componente del pipeline, no como modelo de lenguaje independiente.
- No se dispone de informacion sobre tool calling, capacidades de agente, modo thinking, vision o audio en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de video texto-a-video en local: el codificador transforma el prompt en embeddings para el pipeline LTX-2.5, permitiendo ejecutar la generacion completa en una RTX 4090 con menos de 8 GiB de VRAM dedicados al text encoder.
- Prototipado de pipelines de video generativo: al reducir el peso en disco de 22,28 a 7,151 GiB, facilita el despliegue en entornos con almacenamiento limitado y acelera la carga del componente.
- Investigacion sobre cuantizacion en pipelines multimodales: sirve como caso de estudio de cuantizacion NF4 de un codificador de texto de 12B con degradacion medida de 0,99995 en similitud coseno.
- Despliegue en estaciones de trabajo con una sola GPU consumer: el pico de 7547 MiB deja margen de VRAM para el resto de componentes del pipeline de difusion en tarjetas de 16-24 GiB.
- Evaluacion comparativa de fidelidad de embeddings: util para medir el impacto de la cuantizacion 4-bit en la calidad final del video generado frente a la version BF16 o FP8.
- Integracion en flujos de trabajo con diffusers: carga directa como submodelo del pipeline, sin necesidad de conversion manual de pesos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Similitud coseno vs BF16 (ultima capa, tokens reales) | 0,99995 |
| Pico de VRAM en codificacion (RTX 4090) | 7547 MiB |
| Tamano en disco | 7,151 GiB (frente a 22,28 GiB en BF16) |
| Ahorro de disco | 15,1 GiB |

No se han publicado resultados de benchmarks de generacion (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que se trata de un codificador de texto y no de un modelo de lenguaje evaluado de forma autonoma.

## Requisitos de hardware

- VRAM estimada para inferencia: 7547 MiB de pico durante la codificacion en RTX 4090, sin offload a CPU.
- GPU recomendadas: RTX 4090 (medida oficial del autor); tarjetas consumer con al menos 8-10 GiB de VRAM libre para el codificador, dejando margen para el resto del pipeline de difusion.
- Cabe en GPU consumer: si, segun la medicion del autor en RTX 4090; en tarjetas de 16 GiB o mas el codificador deja espacio suficiente para los demas componentes.
- Opciones de despliegue: libreria diffusers (formato nativo del repositorio); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un codificador de texto de pipeline de difusion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano en disco | VRAM pico (encode) | Licencia |
|---|---|---|---|---|---|
| nanxfu/ltx-2.5-gemma4-12b-bnb-4bit | 11,96B | NF4 4-bit (bnb) | 7,151 GiB | 7547 MiB (RTX 4090) | apache-2.0 |
| LTX-2.5-FP8 (unsloth) | no disponible | FP8 | no disponible | no disponible | no disponible |
| Lightricks/LTX-2.5-Diffusers (BF16) | no disponible | BF16 | 22,28 GiB (text encoder) | no disponible | no disponible |

La comparativa se limita a las variantes del mismo codificador citadas en la model card; no se dispone de datos de otros codificadores de texto comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje autonomo: solo funciona como componente `text_encoder` dentro del pipeline LTX-2.5; no genera texto de forma independiente.
- La informacion sobre sesgos, alucinacion y comportamiento multilingue del Gemma4 subyacente no esta disponible en la model card.
- La cuantizacion 4-bit introduce una degradacion minima pero no nula (similitud coseno 0,99995, no 1,0); en produccion conviene validar la calidad del video generado frente a BF16.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso en produccion por terceros.
- Aunque la licencia declarada es Apache-2.0, conviene verificar las condiciones de los pesos originales de Gemma4 y de LTX-2.5 antes de un uso comercial.
- No se dispone de informacion sobre longitud de contexto, idiomas soportados ni requisitos de version de diffusers o bitsandbytes.

## Enlaces

- Hugging Face: https://huggingface.co/nanxfu/ltx-2.5-gemma4-12b-bnb-4bit
- Repositorio de pesos FP8 de referencia: https://huggingface.co/unsloth/LTX-2.5-FP8
- Pipeline original de Lightricks: https://huggingface.co/Lightricks/LTX-2.5-Diffusers
