# abdukuzi45/Kuzi-Qwen3.5-4B-Amharic-SFT-16K-Step6000-GGUF

## Resumen

Kuzi-Qwen3.5-4B-Amharic-SFT-16K-Step6000-GGUF es una conversión a formato GGUF del modelo ajustado por instrucciones (SFT) de abdukuzi45, construido sobre una base Qwen3.5 de 4B parámetros y especializado en amárico e inglés. El modelo es multimodal (pipeline `image-text-to-text`): el núcleo de texto se acompaña de un codificador/proyector de visión separado (`mmproj-...-F32.gguf`) que permite entrada de imagen junto con texto.

El autor indica explícitamente que el SFT quedó **inacabado**: el entrenamiento se interrumpió cuando se restringió el acceso a su entorno de GPU con 96 GB de VRAM en Molab tras un uso prolongado. Esta release contiene los pesos guardados en el paso 6000, no el estado posterior. Aun así, las pruebas de desarrollo del autor muestran mejoras en las respuestas en amárico, aunque la fluidez no es consistentemente nativa.

Su relevancia es acotada pero concreta: es una de las pocas opciones GGUF públicas orientadas a amárico con soporte multimodal y licencia Apache-2.0, lo que facilita su despliegue local con llama.cpp en entornos con recursos limitados y su uso en aplicaciones comunitarias o de investigación para lenguas etiópicas. No obstante, al tratarse de un checkpoint intermedio y no evaluado con benchmarks, debe tratarse como material experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5; codificador de visión + proyector separados en `mmproj`) |
| Parametros totales | 4.408.270.848 (aprox. 4,4B, según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (longitud de secuencia usada en SFT); ejemplo de servidor con `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (2,88 GB), Q5_K_M, Q6_K, Q8_0, BF16, F16, F32; visión solo en F32 (`mmproj`, 1,33 GB) |
| Idiomas soportados | am (amárico), en (inglés) |
| Licencia | Apache-2.0 (aplican también los términos del modelo y dataset upstream) |
| Formato de pesos | GGUF (conversión con llama.cpp `b13432`); `mmproj` en GGUF F32 |
| Tamano del repo | 4,2 GB |
| Pipeline | image-text-to-text |
| Runtime recomendado | llama.cpp compatible con Qwen3.5 |

## Arquitectura y entrenamiento

El modelo parte de una base Qwen3.5 de 4B parámetros con arquitectura transformer. Sobre ella se aplicó un ajuste supervisado (SFT) con secuencias de 16.384 tokens, orientado a mejorar las respuestas en amárico y mantener capacidad en inglés. El autor no documenta en la model card el número exacto de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; el dataset de SFT está referenciado como `abdukuzi45/qwen35-4b-advanced-sft-16k-v1`.

La parte multimodal no fue entrenada en esta SFT: los pesos de visión se heredan de la base y se distribuyen como un proyector `mmproj` en F32 sin reducción adicional de precisión. El entrenamiento se detuvo en el paso 6000 por pérdida de acceso a la GPU de 96 GB en Molab, de modo que el checkpoint es intermedio y el autor advierte que la autoidentificación del modelo puede ser incorrecta. La conversión a GGUF se realizó con llama.cpp `b13432`; el tokenizador requiere normalización Unicode NFC antes de tokenizar, tal como hace el tokenizer original de Hugging Face.

## Capacidades

- Generación de texto conversacional en amárico e inglés, con chat template embebido.
- Razonamiento y respuesta a instrucciones (SFT), aunque el ajuste está incompleto.
- Entrada de imagen junto con texto mediante el proyector `mmproj` en F32 (visión heredada, no ajustada en esta SFT).
- Soporte de conversaciones multi-turno dentro de la ventana de contexto (hasta 16.384 tokens en SFT; el ejemplo de servidor usa 8.192).
- Compatibilidad con runtimes llama.cpp que soporten Qwen3.5, incluyendo `llama-server` para despliegue local.
- No se documenta soporte de tool calling, function calling, modo agente ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Asistente conversacional en amárico para comunidades locales: el modelo puede mantener diálogos multi-turno en amárico e inglés con una ventana de hasta 16.384 tokens, útil en aplicaciones de mensajería o atención ciudadana donde el despliegue local evita depender de APIs externas.
- Traducción y adaptación amárico-inglés: dado su entrenamiento bilingüe, sirve para borradores de traducción y reescritura, siempre con revisión humana por la fluidez no nativa señalada por el autor.
- Procesamiento de documentos con imagen: con el `mmproj` F32 puede extraer texto o describir imágenes en contextos educativos o administrativos en amárico, por ejemplo digitalización de formularios o carteles.
- Despliegue en hardware de consumo: la cuantización Q4_K_M (2,88 GB) permite ejecutar el modelo en GPUs de gama media o incluso en CPU con llama.cpp, adecuado para prototipos y estaciones de trabajo sin aceleradores de datacenter.
- Investigación en lenguas de bajos recursos: como checkpoint abierto Apache-2.0 con dataset de SFT publicado, es un punto de partida para estudiar y continuar el ajuste en amárico.
- Educación y tutoría básica: generación de explicaciones y resúmenes en amárico para materiales didácticos, con verificación posterior por el riesgo de alucinación y el estado inacabado del SFT.
- Integración en pipelines de servidor local: mediante `llama-server` con `--mmproj` para texto e imagen, o sin él para solo texto, en aplicaciones internas con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo menciona pruebas de desarrollo cualitativas que muestran mejores respuestas en amárico, sin métricas numéricas, y advierte que la calidad de respuesta no se ha evaluado por separado para cada cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3 GB con Q4_K_M (2,88 GB de pesos) más overhead de contexto; con Q8_0 o F16 el requisito crece proporcionalmente (el repo completo ocupa 4,2 GB y los formatos flotantes son mayores).
- Para multimodal, añadir el `mmproj` F32 de 1,33 GB a la memoria en uso.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM para Q4_K_M (por ejemplo RTX 3060, RTX 4060, RTX 4090 con margen amplio); el entrenamiento original usó una GPU de 96 GB en Molab, pero la inferencia cuantizada es mucho más ligera.
- Cabe en GPU de consumo: sí, con Q4_K_M y contexto moderado; también es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (versión compatible con Qwen3.5, la conversión usó `b13432`), `llama-server` con `-m` y opcionalmente `--mmproj`; no se documentan otras opciones como vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Kuzi-Qwen3.5-4B-Amharic-SFT-16K-Step6000-GGUF | ~4,4B | 16.384 (SFT) | am, en | Apache-2.0 | SFT inacabado, multimodal con mmproj F32 |
| Qwen3.5-4B (base upstream) | ~4B | no disponible | multilingüe | según upstream | Base sin ajuste específico en amárico |
| Modelos GGUF de 4B para lenguas de bajos recursos | variable | variable | variable | variable | No disponible comparación concreta en la información proporcionada |

No se dispone de datos de benchmarks ni de otros modelos comparables documentados en la información proporcionada; la comparación se limita a la relación con su base Qwen3.5-4B.

## Limitaciones y advertencias

- SFT inacabado: el entrenamiento se interrumpió en el paso 6000 por pérdida de acceso a la GPU; la autoidentificación del modelo puede ser incorrecta y el comportamiento no está validado.
- Fluidez en amárico no consistentemente nativa, según el propio autor.
- Riesgo de alucinación: el autor recomienda verificar de forma independiente las respuestas importantes.
- Repetición: si aparece, reiniciar la conversación; se sugiere temperature 0,6-0,7, top-p 0,9-0,95, top-k 20-25 y repetition penalty 1,12.
- Normalización obligatoria: el texto debe normalizarse a Unicode NFC antes de tokenizar si se construye una aplicación propia.
- Visión heredada y no ajustada: los pesos de visión provienen de la base y solo se ofrecen en F32, lo que añade 1,33 GB de memoria.
- Cuantizaciones de muy bajo bit pueden degradar la calidad; no se ha medido la calidad por cuantización.
- Licencia Apache-2.0 para este repo, pero aplican también los términos del modelo y dataset upstream; conviene revisarlos antes de uso comercial.
- Cobertura lingüística limitada a amárico e inglés; no hay datos de rendimiento en otros idiomas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/abdukuzi45/Kuzi-Qwen3.5-4B-Amharic-SFT-16K-Step6000-GGUF
- Modelo original completo y resultados de validación: https://huggingface.co/abdukuzi45/Kuzi-Qwen3.5-4B-Amharic-SFT-16K-Step6000
- Dataset de SFT: https://huggingface.co/datasets/abdukuzi45/qwen35-4b-advanced-sft-16k-v1
- Manifiesto de conversión (hashes y cobertura de formatos): `./conversion_manifest.json` en el repo
- Comprobaciones de tokenización: `./tokenizer_validation.json` en el repo
- Utilidad de normalización NFC: `./normalize_nfc.py` en el repo
- Licencia: `./LICENSE` en el repo (Apache-2.0)
