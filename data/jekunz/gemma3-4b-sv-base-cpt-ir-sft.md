# jekunz/Gemma3-4B-sv-Base-CPT-IR-SFT

## Resumen

Gemma3-4B-sv-Base-CPT-IR-SFT es un ajuste en sueco del modelo Gemma 3 de 4B parámetros de Google, desarrollado por el usuario jekunz. La ficha documenta una de las configuraciones de un estudio comparativo sobre cómo recuperar la capacidad de seguir instrucciones después de un preentrenamiento continuado (CPT) en un idioma distinto del original. El modelo parte de `google/gemma-3-4b-pt`, se somete a CPT sobre 3 millones de contextos de texto en sueco extraídos de FineWeb2, y posteriormente se le aplica una "residual de instrucción" (la diferencia de pesos entre `gemma-3-4b-it` y `gemma-3-4b-pt`) seguida de un ajuste supervisado (SFT) de una época sobre Smol-SmolTalk traducido al sueco.

El interés de esta ficha radica en que ejemplifica una técnica concreta para adaptar modelos multilingües a un idioma de recursos medios sin perder las capacidades de instrucción del modelo original. Con 4.299.923.312 parámetros totales, licencia Gemma y pesos en safetensors, el modelo está pensado para generación de texto conversacional en sueco, aunque hereda de Gemma 3 la arquitectura multimodal image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3), multimodal image-text-to-text |
| Parametros totales | 4.299.923.312 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Sueco (sv); el modelo base soporta multiples idiomas |
| Licencia | gemma |
| Formato de pesos | safetensors |
| Tamano del repo | 8.6 GB |
| Modelo base | google/gemma-3-4b-pt, google/gemma-3-4b-it |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Gemma 3 de Google, un transformer multimodal con capacidad de procesamiento de imagen y texto (pipeline tag `image-text-to-text` en los metadatos del Hub). El proceso de entrenamiento consta de tres fases documentadas en la model card:

1. **Preentrenamiento continuado (CPT)**: se parte de `google/gemma-3-4b-pt` y se entrena sobre 3 millones de contextos de texto en sueco procedentes del dataset FineWeb2 (`HuggingFaceFW/fineweb-2`).
2. **Residual de instrucción**: se suma a los pesos del modelo la diferencia `θ(gemma-3-4b-it) − θ(gemma-3-4b-pt)` con α = 1, es decir, se incorpora el desplazamiento de pesos que separa al modelo base del modelo instruido, transfiriendo así la capacidad de seguir instrucciones.
3. **SFT**: ajuste supervisado durante una época sobre Smol-SmolTalk traducido automáticamente al sueco (`liu-nlp/smol-smoltalk-swedish`).

Esta configuración se denomina "Base+CPT+IR+SFT" dentro del estudio del autor, que compara distintas formas de recuperar el seguimiento de instrucciones tras CPT: residuales de instrucción, ajuste fino con datos traducidos automáticamente y CPT del modelo instruido. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generacion de texto en sueco, con capacidad conversacional (tag `conversational`).
- Seguimiento de instrucciones recuperado mediante la residual de instrucción y el SFT posterior.
- Capacidad multimodal heredada del modelo base Gemma 3 (image-text-to-text), aunque el pipeline declarado es text-generation.
- Soporte multilingue limitado: el tag de idioma declarado es únicamente `sv`, si bien el modelo base es multilingue.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, modo de razonamiento extendido (etiquetas think), audio ni decodificacion especulativa.
- Compatible con text-generation-inference y endpoints del Hub (`endpoints_compatible`).

## Casos de uso

- **Generacion de texto en sueco**: el modelo puede producir texto coherente en sueco tras el CPT sobre FineWeb2, adecuado para tareas de redaccion y resumen en ese idioma.
- **Asistentes conversacionales en sueco**: gracias al SFT sobre Smol-SmolTalk traducido, puede gestionar conversaciones multi-turno basicas en sueco, aunque el contexto maximo no esta documentado.
- **Investigacion sobre adaptacion linguistica**: sirve como referencia reproducible para estudiar la tecnica de residuales de instruccion tras CPT, comparandola con otras estrategias del mismo estudio.
- **Evaluacion de CPT multilingue**: util como punto de partida para experimentos que midan la degradacion y recuperacion de capacidades de instruccion al adaptar modelos a idiomas de recursos medios.
- **Prototipado con transformers**: al estar en formato safetensors y libreria transformers, se puede cargar directamente en pipelines de Python para pruebas rapidas.
- **Fine-tuning posterior**: al ser un modelo base+CPT+SFT, puede servir de punto de partida para ajustes especificos de dominio en sueco.
- **Integracion via TGI**: el tag `text-generation-inference` permite desplegarlo en infraestructura de inferencia estandar del ecosistema Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8.6 GB de pesos, por lo que se necesitan del orden de 10-12 GB de VRAM considerando overhead de activaciones y KV cache.
- En cuantizacion de 8 bits: aproximadamente 4.3 GB de pesos, viable en GPUs consumer de 8 GB con margen limitado.
- En cuantizacion de 4 bits: aproximadamente 2.2 GB de pesos, cabe en GPUs consumer de 6-8 GB (RTX 3060, RTX 4060, RTX 4070).
- GPU recomendadas para produccion: A100, H100 o L40S para mayor throughput; RTX 4090 para inferencia de baja latencia en un solo dispositivo.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag presente) y endpoints del Hub. No se confirma soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma3-4B-sv-Base-CPT-IR-SFT | 4.299.923.312 | No disponible | Sueco (sv) | gemma | Ajuste en sueco con CPT + residual de instruccion + SFT |
| google/gemma-3-4b-pt | ~4.3B | No disponible | Multilingue | gemma | Modelo base original de Google |
| google/gemma-3-4b-it | ~4.3B | No disponible | Multilingue | gemma | Version instruida original de Google |
| Otras configuraciones del estudio del autor | ~4.3B | No disponible | Sueco | gemma | Variantes de la coleccion "Instruction Residuals" |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en sueco; su rendimiento en otros idiomas no esta documentado y puede degradarse respecto al modelo base.
- Al derivar de un CPT sobre 3 millones de contextos de FineWeb2, puede heredar sesgos del corpus web y del propio Gemma 3.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 4B parametros; no se han publicado evaluaciones de fidelidad.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos completos antes de uso en produccion.
- No se documenta la longitud de contexto efectiva tras el CPT; el contexto del modelo base Gemma 3 no se detalla en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes en el Hub, lo que indica ausencia de validacion comunitaria.
- La traduccion automatica del dataset de SFT puede introducir artefactos linguisticos en sueco.
- No se confirman capacidades de tool calling ni de agentes; no asumir su disponibilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/Gemma3-4B-sv-Base-CPT-IR-SFT
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Modelo instruido base: https://huggingface.co/google/gemma-3-4b-it
- Dataset FineWeb2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Smol-SmolTalk en sueco: https://huggingface.co/datasets/liu-nlp/smol-smoltalk-swedish
- Coleccion "Instruction Residuals": https://huggingface.co/collections/jekunz/instruction-residuals-69eb2d44e03a017140b1cecf
