# mradermacher/ThoxQwen3-0.6B-i1-GGUF

## Resumen

ThoxQwen3-0.6B-i1-GGUF es la coleccion de cuantizaciones GGUF con imatrix del modelo ThoxQwen3-0.6B, un ajuste fino (SFT) sobre Qwen3 de 0,6 B de parametros, publicado por el usuario mradermacher a partir del modelo base Thox-ai/ThoxQwen3-0.6B. El modelo esta orientado a inferencia local y en dispositivo (tags como on-device, edge, local-first y ollama), con licencia Apache 2.0 y soporte exclusivo para ingles segun los metadatos.

El modelo base es un transformer denso de aproximadamente 596 millones de parametros, afinado con el dataset Thox-ai/thox-factory-sft-v5, lo que lo situa en la categoria de modelos pequenos para ejecucion en CPU, GPU de consumo o dispositivos con recursos limitados. Esta ficha describe la version cuantizada GGUF distribuida por mradermacher, que incluye 27 variantes de cuantizacion desde IQ1_S (0,3 GB) hasta Q6_K (0,6 GB), generadas con tecnicas de imatrix ponderada.

Su relevancia radica en que permite desplegar un modelo conversacional de 0,6 B en hardware muy modesto mediante llama.cpp u Ollama, a costa de una calidad inferior a la del modelo original en cuantizaciones muy agresivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3) |
| Parametros totales | 596.049.920 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K_S, Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, IQ4_XS, Q3_K_L, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (imatrix ponderada) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (imatrix) |

## Arquitectura y entrenamiento

El modelo base ThoxQwen3-0.6B parte de la familia Qwen3, un transformer denso de 596 millones de parametros. Segun los metadatos, ha sido ajustado mediante SFT (supervised fine-tuning) sobre el dataset Thox-ai/thox-factory-sft-v5, con etiquetas que apuntan a un pipeline de ajuste orientado a uso local y en dispositivo (thoxos, meshstack, thoxclip). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La version distribuida en este repositorio es una cuantizacion GGUF generada por mradermacher con imatrix ponderada (variantes i1), lo que permite reducir el tamano de 0,3 GB a 0,6 GB segun el nivel de cuantizacion. La model card indica que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamano similar, y que Q4_K_M es la opcion recomendada por velocidad y calidad.

## Capacidades

- Generacion de texto conversacional en ingles (tag conversational).
- Ajuste fino especifico (SFT) orientado a casos de uso local-first y on-device.
- Compatibilidad con endpoints y despliegue via Ollama (tag ollama).
- Ejecucion en entornos edge y dispositivos con recursos limitados.
- Capacidades de razonamiento, codigo o tool calling: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en portatil: con cuantizaciones Q4_K_M (0,5 GB) el modelo puede ejecutarse en CPU o GPU integrada mediante llama.cpp u Ollama, gestionando conversaciones en ingles sin depender de la nube.
- Prototipado rapido de chatbots en edge: al caber en menos de 1 GB de RAM, es adecuado para pruebas de concepto en Raspberry Pi o dispositivos moviles con Ollama.
- Clasificacion y etiquetado de texto en ingles en pipelines offline: el modelo puede integrarse en scripts locales para tareas de resumen o extraccion simple sin coste de API.
- Educacion y experimentacion con cuantizacion: el repositorio ofrece 27 variantes GGUF que permiten estudiar el compromiso entre tamano, velocidad y calidad (por ejemplo, comparando IQ3_S frente a Q3_K_M).
- Generacion de texto en entornos air-gapped: al ser un modelo Apache 2.0 y ejecutable localmente, encaja en escenarios con requisitos de privacidad donde no se permite salida a internet.
- Evaluacion de modelos SFT pequenos: util como referencia para comparar el efecto del ajuste fino Thox-ai/thox-factory-sft-v5 frente al Qwen3-0.6B original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,3 GB (IQ1_S) y 0,6 GB (Q6_K) solo para pesos; anadir margen para contexto y overhead del runtime (tipicamente 0,2-0,5 GB adicionales).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o GPU integrada; tambien CPU con AVX2.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 1 GB de VRAM, y en CPU.
- Opciones de despliegue: llama.cpp, Ollama (tag ollama), y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ThoxQwen3-0.6B-i1-GGUF | 596 M | no disponible | Apache 2.0 | GGUF (imatrix) |
| Qwen3-0.6B (base original) | ~600 M | no disponible | Apache 2.0 | safetensors, GGUF |
| ThoxQwen3-0.6B-GGUF (static quants) | 596 M | no disponible | Apache 2.0 | GGUF estatico |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos; no se garantiza calidad en castellano u otros idiomas.
- Las cuantizaciones muy agresivas (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad; la propia model card las etiqueta como "for the desperate" o "mostly desperate".
- Riesgo de alucinacion elevado por el tamano reducido del modelo (0,6 B) y por el ajuste fino SFT sin datos de RLHF/DPO documentados.
- No se dispone de informacion sobre longitud de contexto, tool calling ni capacidades de agentes; no asumir su soporte en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Thox-ai/ThoxQwen3-0.6B.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ThoxQwen3-0.6B-i1-GGUF
- Modelo base: https://huggingface.co/Thox-ai/ThoxQwen3-0.6B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/ThoxQwen3-0.6B-GGUF
- Pagina de overview: https://hf.tst.eu/model#ThoxQwen3-0.6B-i1-GGUF
- FAQ de solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Dataset de SFT: Thox-ai/thox-factory-sft-v5 (referenciado en metadatos)
