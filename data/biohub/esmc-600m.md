# biohub/ESMC-600M

## Resumen

ESMC-600M es un modelo de lenguaje de proteinas (protein language model, pLM) basado en la arquitectura transformer, desarrollado por Biohub (Chan Zuckerberg Biohub). Forma parte de la familia ESMC, que incluye variantes de 300M, 600M y 6B parametros, y se entrena sobre miles de millones de secuencias proteicas para aprender las reglas de la biologia de proteinas. El modelo genera representaciones densas de secuencias de aminoacidos que sirven como base para tareas downstream como prediccion de efectos de variantes, ingenieria de proteinas y prediccion de estructura.

La variante de 600M que nos ocupa tiene 575.036.992 parametros reales, 36 capas y fue entrenada con 2,17e22 FLOPs. Es una version "overtrained" pensada para inferencia local y fine-tuning, lo que la hace especialmente atractiva para investigadores con recursos de GPU limitados que no pueden desplegar el modelo de 6B. El modelo emplea un objetivo de modelado de lenguaje enmascarado (masked language modeling, MLM) sobre el vocabulario de aminoacidos, lo que permite tanto extraer embeddings como predecir residuos enmascarados.

La relevancia actual de ESMC radica en que el modelo de 6B sirve de base congelada para ESMFold2.1, un predictor de estructura proteica de ultima generacion, y para autoencoders dispersos (SAE) que permiten interpretar las representaciones internas del modelo. La variante de 600M permite reproducir y adaptar parte de ese ecosistema a escala reducida, con licencia MIT y pesos en safetensors compatibles con la libreria `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Pre-LN, rotary embeddings, SwiGLU, sin biases en lineales ni layer norms) |
| Parametros totales | 575.036.992 (nominal 600M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (fase 2 de entrenamiento); 512 en fase 1 |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | en (la "lengua" real es el alfabeto de aminoacidos) |
| Licencia | MIT (con aviso adicional en THIRD_PARTY_NOTICE.md) |
| Formato de pesos | safetensors |
| Capas | 36 |
| FLOPs de entrenamiento | 2,17e22 |
| Tamano del repositorio | 4,6 GB |
| Libreria | transformers |
| Pipeline | fill-mask |

## Arquitectura y entrenamiento

ESMC-600M es un transformer encoder-only entrenado con objetivo de masked language modeling sobre secuencias de proteinas. La arquitectura usa Pre-LayerNorm, rotary positional embeddings (RoPE) y activaciones SwiGLU, y elimina los terminos de bias en capas lineales y normalizaciones, lo que reduce parametros y estabiliza el entrenamiento. El vocabulario no es linguistico sino biologico: tokens que representan aminoacidos y tokens especiales de enmascarado y separacion.

El entrenamiento se realizo en dos fases. En la primera, de 1 millon de pasos, se uso una longitud de contexto de 512 y los datos metagenomicos constituyeron el 64% del corpus. En la segunda, de 500.000 pasos, el contexto se amplio a 2048 y la proporcion de metagenomica se redujo al 37,5%. Los datos provienen de UniRef, MGnify y el Joint Genome Institute (JGI), agrupados al 70% de identidad de secuencia, con 83M, 372M y 2B clusters respectivamente. No se menciona en la model card el uso de RLHF o DPO, algo esperable en un modelo encoder-only de este tipo.

## Capacidades

- Generacion de representaciones (embeddings) de proteinas por secuencia y por residuo, utiles como features para modelos downstream.
- Prediccion de residuos enmascarados (fill-mask) sobre secuencias de aminoacidos.
- Extraccion de estados ocultos de todas las capas del transformer mediante `output_hidden_states=True`.
- Base para fine-tuning en tareas de prediccion de efectos de variantes (variant effect prediction).
- Base para ingenieria de proteinas y diseno de secuencias.
- Soporte de la familia ESMFold2.1 para prediccion de estructura (el 6B es la base congelada; el 600M puede usarse para experimentos a menor escala).
- Capacidades multilingues: no aplica en el sentido linguistico; el modelo opera sobre el alfabeto de aminoacidos.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible de forma nativa.
- Modo "thinking": no disponible.

## Casos de uso

- Prediccion de efectos de variantes: dado un gen y una mutacion puntual, se calcula la log-verosimilitud del residuo mutado frente al nativo usando el modelo en modo fill-mask; la diferencia de scores sirve como proxy de patogenicidad. El 600M ofrece un equilibrio razonable entre coste y senal para cribados a gran escala.
- Ingenieria de proteinas: se enmascaran posiciones candidatas y se muestrean aminoacidos con alta probabilidad para proponer mutaciones que preserven el plegamiento; util en optimizacion de enzimas o anticuerpos.
- Extraccion de embeddings para modelos downstream: se congelan las representaciones del 600M y se entrena una cabeza ligera (regresion o clasificacion) para predecir estabilidad termica, solubilidad o afinidad de union.
- Anotacion funcional de proteinas: clustering de secuencias metagenomicas no caracterizadas mediante embeddings del modelo para agrupar familias funcionales y priorizar candidatos experimentales.
- Busqueda y deduplicacion de secuencias: los embeddings permiten construir indices vectoriales para recuperar proteinas similares mas alla de la identidad de secuencia clasica (BLAST), capturando relaciones estructurales.
- Interpretabilidad: combinado con los SAE publicados por Biohub (entrenados sobre el 6B), el 600M permite experimentos de interpretabilidad a menor escala para identificar direcciones latentes asociadas a propiedades biologicas.
- Preentrenamiento para dominios especificos: fine-tuning sobre familias proteicas concretas (por ejemplo, kinasas o GPCRs) cuando el 6B no cabe en la GPU disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a los resultados detallados en el preprint de bioRxiv "Language Modeling Materializes a World Model of Protein Biology" (Candido et al., 2026), pero no se incluyen cifras numericas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,3 GB solo para pesos (575M x 4 bytes), mas activaciones y cache; en la practica, 4-6 GB para secuencias de hasta 2048 tokens.
- VRAM estimada en fp16/bf16: unos 1,2 GB para pesos; 3-4 GB con activaciones.
- VRAM estimada en int8: unos 0,6 GB para pesos; 2-3 GB en total.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente; para lotes grandes o fine-tuning, A100 o H100 aportan margen.
- Cabe holgadamente en GPU consumer: si, incluso en tarjetas de 8 GB con cuantizacion.
- Opciones de despliegue: `transformers` (via `AutoModelForMaskedLM`), paquete `esm` de PyPI, y opcionalmente `transformer_engine` y `xformers` para acelerar. No se documenta soporte nativo de vLLM, llama.cpp u Ollama (el modelo es encoder-only y no genera texto autoregresivamente).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESMC-600M | 575M | 2048 | MLM de proteinas | MIT | Hugging Face |
| ESMC-300M | 300M | 2048 | MLM de proteinas | MIT | Hugging Face |
| ESMC-6B | 6B | 2048 | MLM de proteinas | MIT | Hugging Face |
| ESM-2 (650M, Meta) | 650M | 1024 | MLM de proteinas | MIT | Hugging Face |

La comparacion con ESM-2 se ofrece como referencia de categoria (pLM encoder-only de tamano similar); no se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una jerarquia cuantitativa.

## Limitaciones y advertencias

- Sesgos de datos: el corpus esta dominado por UniRef, MGnify y JGI, con posible sobrerrepresentacion de organismos bien estudiados y sesgo hacia proteinas de bacterias y arqueas frente a eucariotas complejos.
- Riesgo de alucinacion biologica: al ser un modelo probabilistico, las secuencias propuestas pueden ser plausibles segun el modelo pero no plegarse ni ser funcionales in vivo; toda prediccion requiere validacion experimental.
- Limitacion de contexto: 2048 tokens, insuficiente para proteinas muy largas (por encima de ~2000 residuos) sin truncamiento o fragmentacion.
- Idioma: el modelo no procesa lenguaje natural; la etiqueta "en" es heredada del pipeline de `transformers` y no refleja una capacidad linguistica real.
- Licencia: MIT, pero el repositorio incluye un `THIRD_PARTY_NOTICE.md` con condiciones adicionales que conviene revisar antes de uso comercial.
- Produccion: no es un modelo generativo de texto; no debe emplearse para tareas de NLP. Su uso esta restringido a representaciones y prediccion sobre secuencias proteicas.
- No se documentan tasas de error, calibracion ni robustez frente a proteinas disenadas de novo, por lo que su comportamiento fuera de distribucion es incierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/biohub/ESMC-600M
- Variante 300M: https://huggingface.co/biohub/ESMC-300M
- Variante 6B: https://huggingface.co/biohub/ESMC-6B
- ESMFold2.1: https://huggingface.co/biohub/ESMFold2.1
- Autoencoder disperso ESMC (6B, capa 60): https://huggingface.co/biohub/ESMC-6B-sae-layer60-k64-codebook16384
- Vision general de SAE de ESMC: https://huggingface.co/biohub/ESMC-SAE-Overview
- Preprint (bioRxiv): https://www.biorxiv.org/content/10.64898/2026.06.03.729735
- Repositorio de codigo ESM (Biohub): https://github.com/Biohub/esm
- Aviso de terceros (licencia): https://github.com/Biohub/esm/blob/main/THIRD_PARTY_NOTICE.md
- Plataforma Biohub: https://biohub.ai/
