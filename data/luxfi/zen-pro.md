# luxfi/zen-pro

## Resumen

Zen Pro es un checkpoint de 8.190.735.360 parametros (~8,19 B) para generacion de texto en ingles y multilingue, publicado en el Hub bajo el ID `luxfi/zen-pro` como edicion especifica para Lux Network de un modelo derivado (`finetune`) del repositorio canonico `zenlm/zen-pro`. Lo desarrollan las organizaciones que firman Zen LM: Hanzo AI, Inc. y Zoo Labs Foundation (entidad 501(c)(3)). El objetivo declarado es servir como modelo generalista de 8B con siete perfiles de dominio seleccionables mediante prompt de sistema (Pro, Finance, Legal, Medical, Multilingual, SQL y Translate) sin duplicar pesos.

El modelo se distribuye en formato safetensors en cuatro shards (16,38 GB de pesos bf16, repositorio de 16,4 GB) y se carga con la libreria `transformers` (tag `qwen3`, sin detalle de arquitectura en la documentacion disponible). Es relevante para evaluaciones rapidas de despliegue porque su licencia Apache-2.0 permite uso comercial y porque la adicion de la etiqueta `lux-edition` apunta a integracion en nodos L0/L1 de Lux Network con atestacion post-cuantica e inferencia verificable on-chain, lo que lo situa en la categoria de modelos abiertos orientados a verificabilidad.

La ficha de Hugging Face no incluye informacion sobre ventana de contexto, esquema de cuantizacion, volumen de datos de entrenamiento ni resultados de benchmarks, por lo que esos datos figuran como "no disponible" en las secciones correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tag `qwen3`; detalles de capas y atencion no disponibles) |
| Parametros totales | 8.190.735.360 (~8,19 B) |
| Parametros activos | no disponible (no se declara ser MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos publicados son safetensors; el repo ocupa 16,4 GB, coherente con bf16) |
| Idiomas soportados | Ingles (`en`) y multilingue (lista de idiomas no detallada) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards), `transformers` |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un modelo de la familia `qwen3`, con 8,19 G parametros totales y pesos publicados en safetensors (cuatro fragmentos, 16,38 GB). El modelo base declarado es `zenlm/zen-pro` con relacion `finetune`, por lo que `luxfi/zen-pro` es un ajuste fino derivado del checkpoint canonico de Zen Pro; la model card describe el checkpoint canonico como una unica copia de pesos compartida por siete presets de dominio distintos que se diferencian solo por el prompt de sistema, no por pesos distintos. No se documenta el tipo de adaptacion (SFT completo, LoRA fusionada u otra), ni el numero de tokens de entrenamiento, la composicion del dataset o el uso de RLHF, DPO u otras tecnicas de alineacion.

La innovacion diferencial descrita es de empaquetado e integracion, no de arquitectura: la variante Lux Network anade atestacion post-cuantica e inferencia verificable on-chain para nodos L0/L1 de Lux Network, lo que sugiere un diseno orientado a verificar en cadena que los pesos y la ejecucion corresponden al modelo declarado. El resto de capacidades especificas (p. ej. modo de razonamiento extendido o decodificacion especulativa) no figuran en la informacion proporcionada.

## Capacidades

- Generacion de texto general en ingles y soporte multilingue (perfiles Pro y Multilingual).
- Razonamiento y redaccion: el preset Pro cubre razonamiento, escritura y analisis generalista.
- Analisis de documentos financieros, terminologia y divulgaciones (preset Finance), sin asesoramiento de inversion personalizado.
- Extraccion de clausulas, resumen de documentos legales y notas de cumplimiento (preset Legal), sin asesoramiento legal formal.
- Sintesis de literatura biomedica y terminologia clinica (preset Medical), sin diagnosticos ni recomendaciones terapeuticas.
- Generacion de SQL a partir de esquemas relacionales, con consultas estandar y de solo lectura (preset SQL).
- Traduccion de pasajes preservando tono y formato (preset Translate).
- Conversacion multi-turno mediante plantilla de chat (`apply_chat_template`), con roles system/user.
- Compatibilidad declarada con Text Generation Inference (`text-generation-inference`) y con `endpoints_compatible`.
- No se documentan en la informacion disponible: tool calling/function calling, vision, audio, soporte de agentes o razonamiento multi-paso.

## Casos de uso

- Analisis de informes financieros: con el preset Finance, el modelo resume y estructura metricas y divulgaciones de 10-K/10-Q, util como borrador previo revisado por analistas; su licencia Apache-2.0 permite integrarlo en servicios internos sin coste de licencia.
- Generacion asistida de SQL sobre esquemas de BI: con el preset SQL se generan consultas de solo lectura a partir de un DDL dado, encajando en asistentes internos de analitica donde el esquema se inyecta en el prompt.
- Extraccion de clausulas y organizacion de cumplimiento: el preset Legal permite resumir contratos y clasificar clausulas para revision posterior por un abogado, con la advertencia explicita de no ofrecer asesoramiento legal formal.
- Resumen de literatura biomedica: el preset Medical sirve para condensar articulos y notas clinicas en procesos de revision documental, sin emitir diagnosticos ni recomendaciones de tratamiento.
- Traduccion de documentacion tecnica: el preset Translate traduce manuales y notas de version preservando formato, util en repositorios con documentacion en varios idiomas.
- Atencion al cliente multilingue: con el preset Multilingual el modelo responde en el idioma del usuario manteniendo matices; la ausencia de datos de contexto documentados obliga a validar empiricamente la longitud efectiva antes de produccion.
- Inferencia verificable en nodos Lux Network: la variante `lux-edition` esta pensada para ejecucion en nodos L0/L1 con atestacion post-cuantica, util en pipelines que requieren demostrar que la inferencia se ejecuto con pesos aprobados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en bf16 (16,38 GB de pesos) se necesitan aproximadamente 17-18 GB solo para pesos, mas cache KV y activaciones; con cuantizacion a 4 bits (8-bit/4-bit segun herramientas tipo bitsandbytes) el modelo baja a unos 5-6 GB, aunque el autor no publica cuantizaciones GGUF/AWQ/GPTQ.
- GPU recomendadas: para bf16 sin cuantizar, A100 40 GB, H100 80 GB o L40S 48 GB; en consumer, RTX 4090 (24 GB) es el minimo comodo para bf16 con contexto moderado.
- Cabe en consumer GPU: si en RTX 4090 (24 GB) en bf16 con contexto acotado, y previsiblemente en GPUs de 16 GB con cuantizacion 8-bit, aunque no hay cuantizaciones oficiales publicadas.
- Opciones de despliegue: `transformers` con `device_map="auto"` (flujo documentado en la model card) y Text Generation Inference (tag `text-generation-inference`, `endpoints_compatible`). La disponibilidad de GGUF para llama.cpp/Ollama no esta confirmada en la informacion proporcionada.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| luxfi/zen-pro (edicion Lux Network) | 8,19 B | no disponible | Apache-2.0 | safetensors (transformers) | Finetune de `zenlm/zen-pro`, con atestacion post-cuantica para Lux Network |
| zenlm/zen-pro (canonico) | 8,19 B | no disponible | Apache-2.0 | safetensors | Mismo punto de partida; presets de dominio por prompt de sistema |
| zenlm/zen6 | no disponible | no disponible | no disponible | no disponible | Modelo insignia citado como alternativo en la model card |
| zenlm/zen7-35b-a3b | ~35 B totales (etiqueta de nombre, no confirmado) | no disponible | no disponible | no disponible | MoE insignia citado en la model card |

No se dispone de datos de rendimiento comparados con estos modelos ni con alternativas de terceros de 8B, por lo que la comparativa se limita a los datos de empaquetado y licencia.

## Limitaciones y advertencias

- La model card no documenta longitud de contexto, composicion de entrenamiento ni sesgos; no hay evidencia publicada sobre comportamiento en dominios sensibles.
- Riesgo de alucinacion: es un modelo generativo de 8B sin benchmarks publicados; los presets Finance, Legal y Medical advierten explicitamente de que no deben usarse para asesoramiento profesional.
- Cobertura de idiomas limitada a la etiqueta generica "multilingual"; no se enumeran idiomas, por lo que la calidad fuera de ingles es desconocida.
- El checkpoint es un finetune de terceros derivado de `zenlm/zen-pro`; la trazabilidad de los datos de ajuste no esta detallada en el repositorio.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar los archivos `LICENSE` y `NOTICE` del repositorio por atribuciones adicionales.
- `lux-edition` incluye afirmaciones sobre atestacion post-cuantica e inferencia verificable on-chain que no vienen acompanadas de documentacion tecnica ni de pruebas publicadas en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado el mismo dia: no hay evidencia de uso en comunidad ni de validacion independiente.
- La diferencia entre los siete presets de dominio es solo el prompt de sistema: el comportamiento de cada preset no esta respaldado por evaluaciones publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luxfi/zen-pro
- Repositorio canonico: https://huggingface.co/zenlm/zen-pro
- Coleccion Zen Pro: https://huggingface.co/collections/zenlm/zen-pro-8b-language-model
- Modelo insignia Zen 7: https://huggingface.co/zenlm/zen7-35b-a3b
- Modelo insignia Zen 6: https://huggingface.co/zenlm/zen6
- Sitio de Zen LM: https://zenlm.io
- Documentacion: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Lux Network: https://lux.network
- CEO: https://www.linkedin.com/in/antje-worring/
- CTO fundador: https://www.linkedin.com/in/zeekay/
