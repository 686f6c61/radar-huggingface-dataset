# hara1226/kanana-1.5-8b-instruct-2505-Safe-DPO

## Resumen

`hara1226/kanana-1.5-8b-instruct-2505-Safe-DPO` es un modelo de generacion de texto de 8.030.285.824 parametros (aproximadamente 8,03 mil millones) derivado de la familia Kanana 1.5 (8B instruct, version 2505) y ajustado mediante DPO (Direct Preference Optimization) por el usuario `hara1226`. La model card indica que el ajuste se realizo con Unsloth y la libreria TRL de Hugging Face, lo que permite un entrenamiento aproximadamente 2 veces mas rapido que el flujo estandar.

El modelo se distribuye en formato `safetensors` con arquitectura tipo Llama, licencia Apache 2.0 y etiquetado para generacion de texto conversacional en ingles (`en`). Su relevancia actual radica en que representa una variante afinada por la comunidad sobre un modelo instructivo coreano-ingles de la familia Kanana, aplicando una capa adicional de alineacion de seguridad mediante DPO, lo que lo hace candidato para despliegues conversacionales que requieren respuestas mas seguras sin reentrenar desde cero.

No obstante, la informacion publicada es escasa: no se detallan hiperparametros del DPO, composicion del dataset de preferencias, ni resultados de evaluacion. La ficha refleja fielmente lo disponible y marca como "no disponible" todo dato no documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (familia Kanana 1.5) |
| Parametros totales | 8.030.285.824 (~8,03B) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 16,1 GB |
| Modelo base | hara1226/kanana-1.5-8b-instruct-2505-Safe-DPO (referencia circular en metadatos) |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la familia Kanana 1.5 en su variante de 8B, que corresponde a un transformer decoder-only con atencion causal estandar, etiquetado como `llama` en los metadatos de Hugging Face. El ajuste se realizo sobre el checkpoint `hara1226/kanana-1.5-8b-instruct-2505-Safe-DPO` mediante DPO (Direct Preference Optimization), una tecnica de alineacion que optimiza el modelo frente a pares de respuestas preferidas/rechazadas sin necesidad de un modelo de recompensa separado.

El entrenamiento se llevo a cabo con Unsloth y TRL, segun la model card, lo que indica uso de tecnicas de eficiencia de memoria (posiblemente LoRA/QLoRA o kernels optimizados de Unsloth). No se especifican el numero de tokens de entrenamiento, la composicion del dataset de preferencias, la tasa de aprendizaje, el numero de pasos ni si se aplico RLHF adicional. Tampoco se documenta ninguna innovacion tecnica especifica (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Ajuste de seguridad mediante DPO, pensado para reducir respuestas daninas o no deseadas respecto al modelo base.
- Razonamiento basico y respuesta a instrucciones (herencia del modelo instructivo Kanana 1.5 8B).
- Generacion de codigo y matematicas: capacidad esperable por herencia del modelo base, aunque no documentada en la model card.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun el campo `language`; el modelo base Kanana es coreano-ingles, pero esta variante solo declara `en`.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Atencion al cliente automatizada en ingles: el modelo puede gestionar conversaciones multi-turno con instrucciones y respuestas seguras gracias al ajuste DPO, adecuado para entornos donde se prioriza evitar contenido danino.
- Moderacion y generacion de respuestas seguras: util como generador de respuestas alternativas en pipelines de moderacion donde se necesita un modelo alineado con preferencias de seguridad.
- Asistentes conversacionales en aplicaciones web: integrable via `text-generation-inference` (tag `endpoints_compatible`) para servir endpoints de chat en ingles.
- Generacion de codigo asistida en entornos controlados: aunque no esta documentado, el modelo base Kanana 1.5 8B tiene capacidades de codigo; esta variante puede usarse para autocompletado o explicacion de fragmentos en ingles.
- Prototipado de investigacion en alineacion: sirve como punto de partida para estudiar el efecto del DPO sobre un modelo instructivo de 8B, comparando con el checkpoint base.
- Fine-tuning adicional con Unsloth: al estar entrenado con Unsloth y TRL, es facilmente reajustable con LoRA en GPUs de consumo para dominios especificos en ingles.
- Evaluacion comparativa de seguridad: util como referencia en estudios que miden la eficacia de DPO frente a otros metodos de alineacion en modelos de ~8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB de pesos mas overhead de activaciones y KV cache, por lo que se recomienda al menos 24 GB de VRAM para contexto moderado.
- VRAM estimada con cuantizacion 8-bit: ~8-9 GB; con 4-bit (GPTQ/AWQ/GGUF Q4): ~4-5 GB, aunque estas cuantizaciones no estan publicadas en el repositorio.
- GPUs recomendadas: A100 40GB, H100 80GB o L40S para produccion en FP16; RTX 4090 (24 GB) para FP16 con contexto limitado o para cuantizacion 8-bit.
- Compatibilidad con GPU de consumo: si cabe en RTX 4090 (24 GB) en FP16 con contexto reducido, y en GPUs de 8-12 GB si se cuantiza a 4-bit (requiere generar la cuantizacion, no incluida en el repo).
- Opciones de despliegue: `transformers`, `text-generation-inference` (tag `endpoints_compatible`), vLLM y llama.cpp/Ollama tras conversion a GGUF (no incluida en el repositorio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hara1226/kanana-1.5-8b-instruct-2505-Safe-DPO | ~8,03B | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) | Variante DPO de Kanana 1.5 8B instruct |
| Kanana 1.5 8B instruct (modelo base de la familia) | ~8B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (familia Kanana de Kakao) | Modelo instructivo original coreano-ingles |
| Llama 3.1 8B Instruct | ~8,03B | 128K tokens | Llama 3.1 Community License | Hugging Face, ampliamente adoptado | Referencia de la categoria 8B; licencia no Apache |
| Qwen2.5 7B Instruct | ~7,6B | 128K tokens | Apache 2.0 | Hugging Face | Alternativa Apache 2.0 con soporte multilingue amplio |

La comparativa se basa en conocimiento general de la categoria; los datos de Kanana 1.5 y del modelo base no estan disponibles en la informacion proporcionada y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un ajuste DPO sobre un modelo base, puede heredar sesgos del modelo original y del dataset de preferencias, cuya composicion se desconoce.
- Riesgo de alucinacion: no evaluado; como todo modelo de 8B sin benchmarks publicados, el riesgo existe y no puede cuantificarse.
- Limitaciones de contexto e idioma: solo se declara ingles (`en`); la longitud de contexto no esta documentada, lo que impide planificar despliegues con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Kanana 1.5, ya que la model card referencia un `base_model` circular (`hara1226/kanana-1.5-8b-instruct-2505-Safe-DPO`) que no aclara la cadena de derivacion.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, sin benchmarks ni evaluaciones de seguridad publicadas; no se recomienda su uso en produccion sin una evaluacion propia. El campo `base_model` autorreferencial sugiere un posible error de configuracion en la model card.
- No se documentan hiperparametros del DPO ni el dataset de preferencias, lo que limita la reproducibilidad y la auditoria del ajuste de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/hara1226/kanana-1.5-8b-instruct-2505-Safe-DPO
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://huggingface.co/docs/trl
- Modelo base declarado (referencia circular en metadatos): https://huggingface.co/hara1226/kanana-1.5-8b-instruct-2505-Safe-DPO
