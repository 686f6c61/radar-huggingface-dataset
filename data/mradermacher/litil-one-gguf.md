# mradermacher/LiTiL-One-GGUF

## Resumen

LiTiL-One es un modelo de lenguaje de 27.320 millones de parametros desarrollado por LiTiL Labs, orientado especificamente al dominio legal: contratos, redlining, flujos agenticos y razonamiento sobre documentos largos. La ficha que nos ocupa es la cuantizacion estatica en formato GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados.

El modelo base se etiqueta internamente como `qwen3_5`, lo que sugiere que LiTiL Labs parte de la familia Qwen 3.5 y aplica un ajuste fino orientado a tareas juridicas. Incorpora capacidades declaradas de tool calling, razonamiento multi-paso y contexto largo, ademas de un componente multimodal (los ficheros `mmproj` incluidos en el repo indican soporte de vision, presumiblemente para procesar documentos escaneados).

La relevancia actual radica en que es una de las pocas alternativas abiertas especializadas en legal con licencia Apache 2.0, lo que permite uso comercial sin restricciones y despliegue local. El repo GGUF ocupa 192,3 GB e incluye 12 cuantizaciones distintas, desde Q2_K (11,3 GB) hasta Q8_0 (29,1 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, segun tag `qwen3_5`); detalles no disponibles |
| Parametros totales | 27.320.697.856 (27,3 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (etiquetado como `long-context`) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla del tag `qwen3_5`, que apunta a un transformer decoder-only de la familia Qwen 3.5. El modelo incorpora un proyector multimodal (`mmproj`) que sugiere un encoder de vision acoplado, aunque no se especifica si es un ViT independiente o una variante integrada. El tamano de 27,3 mil millones de parametros encaja con una variante densa de la familia Qwen, no con una configuracion MoE.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.). Las etiquetas del modelo (`legal`, `contracts`, `redlining`, `agentic`, `tool-calling`, `reasoning`, `long-context`) indican que el ajuste fino se ha orientado a tareas juridicas y a flujos de agente con llamadas a herramientas.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con etiquetas think para modos de pensamiento extendido.
- Analisis de contratos y redlining: identificacion de clausulas, comparacion de versiones y propuesta de modificaciones.
- Tool calling / function calling, orientado a flujos agenticos.
- Razonamiento agentico multi-paso (etiqueta `agentic`).
- Procesamiento de contexto largo (etiqueta `long-context`), aunque la longitud exacta no esta publicada.
- Capacidades multimodales: los ficheros `mmproj` indican soporte de entrada visual, presumiblemente para documentos escaneados.
- Multilingue: limitado a ingles segun la model card.

## Casos de uso

- Revision de contratos en bufetes y departamentos juridicos: el modelo puede leer un contrato completo, identificar clausulas de riesgo y proponer redlines con justificacion, aprovechando su contexto largo y su ajuste especifico en `contracts` y `redlining`.
- Due diligence documental: procesar lotes de contratos y extraer obligaciones, plazos y partes implicadas mediante tool calling hacia un motor de busqueda o base de datos.
- Asistente agentico para equipos legales: encadenar pasos (leer documento, consultar plantilla, redactar propuesta) usando el modo agentico y las capacidades de function calling.
- Extraccion estructurada de metadatos contractuales: convertir contratos en JSON con campos normalizados (fechas, importes, jurisdiccion) para alimentar un CLM (contract lifecycle management).
- Generacion de resumenes ejecutivos de expedientes: sintetizar contratos y anexos extensos en un briefing para abogados senior, apoyandose en el contexto largo.
- Despliegue on-premise en entornos con requisitos de confidencialidad: al ser Apache 2.0 y estar disponible en GGUF, puede ejecutarse en servidores propios sin enviar documentos a la nube.
- Procesamiento de documentos escaneados: la variante multimodal (`mmproj`) permite extraer texto y estructura de PDFs e imagenes de contratos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de KV cache):
  - Q2_K: ~11,3 GB
  - Q3_K_M: ~13,8 GB
  - IQ4_XS: ~15,8 GB
  - Q4_K_M: ~17,1 GB (recomendado por el autor)
  - Q5_K_M: ~19,7 GB
  - Q6_K: ~22,5 GB
  - Q8_0: ~29,1 GB
  - Anadir ~0,7-1,0 GB si se usa el proyector multimodal (`mmproj`).
- GPU recomendadas:
  - Consumer: RTX 4090 (24 GB) permite Q4_K_M y Q5_K_M; RTX 3090 (24 GB) similar; GPUs de 16 GB (RTX 4080, 4070 Ti Super) solo admiten Q2_K o Q3_K_S.
  - Profesional: A100 40/80 GB, H100 80 GB para Q8_0 y contextos largos con KV cache amplia.
  - Multi-GPU: configuraciones de 2x RTX 4090 o 2x A6000 para Q6_K/Q8_0 con contexto extendido.
- Despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para el modelo base en safetensors: vLLM, TGI o transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia orientativa para 27B en Q4_K_M sobre RTX 4090, se esperan decenas de tokens por segundo, pero no se confirma con datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| LiTiL-One (esta ficha) | 27,3 B | no disponible (long-context) | Apache 2.0 | Legal, agentico, multimodal | GGUF + safetensors |
| Qwen 3.5 (base presumible) | variable | no disponible | Apache 2.0 | Generalista | safetensors, GGUF de terceros |
| Modelos legales abiertos tipo Legal-Llama | 8-70 B | variable | variable (a menudo no comercial) | Legal | GGUF, safetensors |
| Modelos generalistas 27-32 B (p. ej. familia Mistral/Qwen) | 24-32 B | 32k-128k | Apache 2.0 | Generalista | amplia |

La comparativa concreta con benchmarks no esta disponible. La ventaja diferencial de LiTiL-One es su especializacion legal con licencia Apache 2.0 y soporte multimodal, frente a modelos legales abiertos que suelen usar licencias mas restrictivas.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades en castellano ni en otros idiomas.
- Riesgo de alucinacion en materia legal: no debe usarse como sustituto del criterio de un abogado; cualquier salida debe ser revisada por profesional cualificado.
- No se han publicado benchmarks, por lo que el rendimiento real frente a modelos generalistas del mismo tamano es desconocido.
- La longitud exacta de contexto no esta documentada; el tag `long-context` no especifica el numero de tokens.
- La cuantizacion Q2_K y Q3_K_M degradan la calidad de forma notable; para produccion se recomienda Q4_K_M o superior.
- El modelo base es de LiTiL Labs; esta ficha corresponde a una cuantizacion de terceros (mradermacher), sin garantias del autor original.
- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado principalmente en ingles y en dominio legal, puede reflejar sesgos de jurisdicciones anglosajonas.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar la licencia y condiciones del modelo base `litillabs/LiTiL-One`.

## Enlaces

- Repo GGUF (esta ficha): https://huggingface.co/mradermacher/LiTiL-One-GGUF
- Modelo base: https://huggingface.co/litillabs/LiTiL-One
- Cuantizaciones weighted/imatrix: https://huggingface.co/mradermacher/LiTiL-One-i1-GGUF
- Pagina de conveniencia del autor: https://hf.tst.eu/model#LiTiL-One-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
