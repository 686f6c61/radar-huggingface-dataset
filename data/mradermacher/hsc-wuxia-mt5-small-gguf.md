# mradermacher/hsc-wuxia-mt5-small-GGUF

## Resumen

`mradermacher/hsc-wuxia-mt5-small-GGUF` es la version cuantizada en formato GGUF del modelo `hsilvosa/hsc-wuxia-mt5-small`, un ajuste fino de `google/mt5-small` especializado en traduccion de chino a ingles de contenido wuxia (novela de artes marciales china). Lo publica mradermacher, un conocido cuantizador de la comunidad open source que convierte modelos de Hugging Face a GGUF para su uso en llama.cpp y entornos de inferencia local.

El modelo base es un encoder-decoder Transformer tipo mT5 con 300.176.768 parametros (aproximadamente 300 millones), lo que lo situa en la categoria de modelos pequenos y ligeros. Su proposito es resolver la traduccion especializada de un dominio muy concreto: textos wuxia, con vocabulario y estructuras propias que los modelos de traduccion genericos suelen manejar con dificultad.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue local muy economica (los cuantizados Q4 ocupan apenas 0,3 GB) para un caso de uso de nicho, con licencia Apache 2.0 que permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5, variante small) |
| Parametros totales | 300.176.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (segun metadatos); el modelo base mT5 es multilingue, pero el ajuste fino esta orientado a chino-ingles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (derivado de safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5-small de Google: un Transformer encoder-decoder con mecanismo de atencion completo, disenado originalmente para tareas multilingues de secuencia a secuencia. mT5-small tiene 300 millones de parametros y fue preentrenado por Google sobre el corpus mC4 multilingue.

Sobre esa base, el autor original (`hsilvosa`) realizo un ajuste fino especifico para traduccion de chino a ingles en el dominio wuxia. No se dispone en la informacion proporcionada de detalles sobre el dataset de ajuste fino, el numero de tokens de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla del ajuste fino supervisado estandar.

La version GGUF ha sido generada por mradermacher mediante conversion desde el formato Hugging Face (safetensors) y cuantizacion estatica con llama.cpp. No se han generado cuantizaciones ponderadas con imatrix para este modelo, segun indica la propia model card.

## Capacidades

- Traduccion de texto de chino a ingles, especializada en el dominio wuxia (novela de artes marciales).
- Generacion de texto secuencia a secuencia (encoder-decoder).
- Capacidad multilingue limitada al par chino-ingles por el ajuste fino; el modelo base mT5 es multilingue pero el ajuste restringe su uso efectivo.
- No dispone de soporte documentado de tool calling, function calling ni modo agente.
- No dispone de capacidades de vision, audio ni modo de razonamiento explicito (thinking mode).
- No se documentan capacidades de razonamiento multi-paso ni de generacion de codigo.

## Casos de uso

- Traduccion de novelas wuxia al ingles: el modelo esta ajustado especificamente para este genero, por lo que puede traducir capitulos completos de novelas chinas de artes marciales con terminologia especializada (nombres de tecnicas, escuelas, rangos) mejor que un traductor generico.
- Localizacion de videojuegos de tematica wuxia: para traducir dialogos, descripciones de objetos y textos de interfaz de juegos ambientados en el genero, aprovechando el vocabulario especifico aprendido durante el ajuste fino.
- Subtitulado de series y peliculas de artes marciales: traduccion de guiones y dialogos de producciones chinas del genero para distribucion en mercados angloparlantes.
- Procesamiento de corpus literarios para investigacion: traduccion masiva de textos wuxia para estudios comparados, analisis de estilo o creacion de datasets paralelos chino-ingles en el dominio.
- Traduccion de fanfiction y contenido comunitario: traduccion de obras de fans del genero wuxia publicadas en plataformas chinas, con un modelo ligero que puede ejecutarse localmente sin coste de API.
- Integracion en pipelines de traduccion automatica de bajo coste: al ocupar apenas 0,3 GB en cuantizacion Q4, puede desplegarse en entornos con recursos muy limitados (CPU, Raspberry Pi, contenedores pequenos) para tareas de traduccion por lotes.
- Traduccion de documentacion de artes marciales tradicionales: manuales, tratados y textos historicos chinos relacionados con artes marciales, donde la terminologia especializada es critica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,3 GB (Q2_K, Q3_K) y 0,7 GB (f16) segun la cuantizacion elegida. En la practica, el modelo cabe en cualquier GPU consumer moderna e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; funciona en RTX 4090, RTX 3060, GTX 1650, e incluso en GPUs integradas. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer de los ultimos 10 anos.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF. No es compatible directamente con vLLM ni TGI en formato GGUF, aunque podria usarse el modelo base en safetensors con transformers.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. Dado el tamano (300M parametros), se espera una latencia muy baja en GPU y aceptable en CPU, pero no hay datos medidos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hsc-wuxia-mt5-small-GGUF | 300M | no disponible | Traduccion chino-ingles wuxia | Apache 2.0 | GGUF en HF |
| google/mt5-small | 300M | 512 tokens (tipico mT5) | Traduccion multilingue generica | Apache 2.0 | HF, safetensors |
| Helsinki-NLP/opus-mt-zh-en | ~77M | 512 tokens | Traduccion chino-ingles generica | CC-BY 4.0 | HF, safetensors |
| facebook/nllb-200-distilled-600M | 600M | 1024 tokens | Traduccion multilingue (200 idiomas) | CC-BY-NC 4.0 | HF, safetensors |

El modelo destaca frente a `google/mt5-small` por su especializacion en el dominio wuxia, aunque pierde versatilidad multilingue. Frente a `opus-mt-zh-en` es mas grande pero potencialmente mas preciso en el dominio especifico. Frente a `nllb-200-distilled-600M` tiene la ventaja de una licencia Apache 2.0 que permite uso comercial, mientras que NLLB usa CC-BY-NC.

## Limitaciones y advertencias

- El ajuste fino esta orientado exclusivamente a chino-ingles en dominio wuxia; su rendimiento fuera de ese dominio o en otros pares de idiomas sera previsiblemente pobre.
- Riesgo de alucinacion en traduccion de terminos especializados no vistos durante el entrenamiento; el modelo puede inventar traducciones plausibles pero incorrectas.
- La longitud de contexto no esta documentada en la informacion disponible; mT5-small tiene tipicamente 512 tokens, lo que limita la traduccion de textos largos sin fragmentacion.
- No se han publicado benchmarks que permitan evaluar objetivamente la calidad de la traduccion frente a alternativas.
- Las cuantizaciones de baja precision (Q2_K, Q3_K) pueden degradar notablemente la calidad de la traduccion; se recomienda Q4_K_M o superior para uso en produccion.
- No se han generado cuantizaciones ponderadas con imatrix, lo que podria mejorar la calidad de las cuantizaciones bajas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base mT5 tiene sus propios terminos que conviene verificar.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face (modelo GGUF): https://huggingface.co/mradermacher/hsc-wuxia-mt5-small-GGUF
- Modelo base original: https://huggingface.co/hsilvosa/hsc-wuxia-mt5-small
- Modelo mT5-small de Google: https://huggingface.co/google/mt5-small
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#hsc-wuxia-mt5-small-GGUF
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
