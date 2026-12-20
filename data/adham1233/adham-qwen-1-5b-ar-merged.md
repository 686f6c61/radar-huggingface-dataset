# adham1233/adham-qwen-1.5b-ar-merged

## Resumen

`adham1233/adham-qwen-1.5b-ar-merged` es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct publicado por el usuario adham1233 en Hugging Face. Se trata de un modelo de lenguaje de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) con arquitectura Qwen2, entrenado durante 375 pasos y 1 época con una pérdida final de aproximadamente 0,6981, según indica la model card. Los pesos se distribuyen en formato safetensors de 16 bits ya fusionados (merged), es decir, listos para inferencia sin necesidad de aplicar adaptadores LoRA.

El modelo está orientado, según las etiquetas del repositorio, al árabe y a tareas de HTML, CSS y JavaScript. El repositorio ocupa 3,1 GB y no registra descargas ni "likes" en el momento de la consulta, lo que indica que es un experimento reciente y de bajo uso. La información pública disponible es muy limitada: no se especifican licencia, idiomas oficiales, longitud de contexto ni resultados de evaluación.

Su relevancia es acotada: sirve como ejemplo de ajuste fino ligero con Unsloth sobre un modelo base pequeño y como posible punto de partida para tareas de generación de código web en árabe, pero carece de documentación suficiente para justificar su uso en producción sin una evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only), segun el tag `qwen2` |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en 16 bits; el modelo base Qwen2.5-1.5B-Instruct admite cuantizacion GGUF/AWQ/GPTQ en el ecosistema, pero no se documenta para este ajuste) |
| Idiomas soportados | No disponibles oficialmente; las etiquetas indican arabe y html-css-js |
| Licencia | No disponible |
| Formato de pesos | safetensors (16 bits, pesos fusionados) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del modelo base Qwen/Qwen2.5-1.5B-Instruct: un transformer decoder-only con atención por grupos (GQA) y normalización RMSNorm, con 1.543.714.304 parámetros. No se trata de un modelo MoE ni híbrido. Los pesos publicados son el resultado de fusionar (merged) los adaptadores de un ajuste fino realizado con Unsloth, lo que permite cargar el modelo directamente con bibliotecas estándar como `transformers`.

El entrenamiento consistió en 375 pasos durante 1 época, con una pérdida final de aproximadamente 0,6981. No se detalla el número de tokens, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Las etiquetas sugieren que los datos de ajuste incluían contenido en árabe y código HTML/CSS/JS. No se documenta ninguna innovación técnica adicional como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en el modelo base Qwen2.5-1.5B-Instruct, con posible especialización hacia el árabe según las etiquetas.
- Generación de código HTML, CSS y JavaScript, presumiblemente el foco del ajuste fino.
- Razonamiento básico y matemáticas heredadas del modelo base, sin datos que confirmen mejoras.
- Soporte de tool calling y function calling: no documentado para este ajuste; el modelo base Qwen2.5-Instruct lo soporta, pero no hay evidencia de que se haya preservado tras el fine-tuning.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no documentadas; las etiquetas apuntan al árabe, pero no se especifica el conjunto de idiomas.
- Capacidades especiales (modo pensamiento, visión, audio): no disponibles.

## Casos de uso

- Generación de plantillas HTML/CSS/JS en árabe: el modelo puede producir fragmentos de código web con comentarios o textos en árabe, aprovechando el ajuste fino sobre el modelo base.
- Prototipado rápido de interfaces web: útil para generar bocetos de componentes HTML/CSS en entornos de desarrollo locales con recursos limitados.
- Asistencia en tareas de traducción o redacción en árabe: si el ajuste fino preserva la competencia lingüística del modelo base, podría emplearse para generar texto en árabe en contextos técnicos.
- Experimentación académica con fine-tuning ligero: sirve como referencia para reproducir pipelines de ajuste con Unsloth y fusión de pesos en GPUs de consumo.
- Generación de snippets de JavaScript para documentación técnica en árabe: el modelo puede completar ejemplos de código con explicaciones en árabe.
- Chatbot técnico de bajo coste: al ser un modelo de 1,5B, puede desplegarse en GPUs de consumo para respuestas básicas en árabe sobre desarrollo web, siempre con validación humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 4 y 6 GB para contextos cortos.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,6-2 GB de pesos, con 3-4 GB totales.
- VRAM estimada en cuantización de 4 bits: alrededor de 0,8-1 GB de pesos, con 2-3 GB totales.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para 16 bits (RTX 3060, RTX 4060, RTX 4070); A100/H100 no son necesarias y resultan sobredimensionadas.
- Cabe en GPU de consumo: sí, en RTX 3060 6 GB o superiores en 16 bits; en GPUs de 4 GB solo con cuantización.
- Opciones de despliegue: `transformers` (formato safetensors nativo), vLLM, llama.cpp tras conversión a GGUF, Ollama tras conversión, TGI. No se documenta compatibilidad específica con ninguno.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| adham1233/adham-qwen-1.5b-ar-merged | ~1,5B | No disponible | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-1.5B-Instruct | ~1,5B | 32.768 tokens (según documentación del modelo base) | Apache 2.0 (según documentación del modelo base) | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | ~1,5B | 32.768 tokens (según documentación del modelo base) | Apache 2.0 (según documentación del modelo base) | Hugging Face, orientado a código |
| SmolLM2-1.7B-Instruct | ~1,7B | 8.192 tokens (según documentación del modelo) | Apache 2.0 (según documentación del modelo) | Hugging Face |

El ajuste fino de adham1233 no aporta datos públicos de rendimiento que permitan compararlo con el modelo base ni con alternativas; su principal diferencia es la especialización declarada en árabe y HTML/CSS/JS, sin evidencia cuantitativa de mejora.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen2.5-1.5B-Instruct, hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinación: propio de modelos de 1,5B, especialmente en tareas de código y matemáticas; no hay evaluación que lo cuantifique.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; los idiomas soportados no están confirmados oficialmente.
- Restricciones de licencia: la licencia no está especificada en el repositorio, lo que impide confirmar si el uso comercial es permitido. Debe verificarse antes de cualquier despliegue.
- Caveat para producción: el modelo tiene 0 descargas y 0 "likes", sin benchmarks ni documentación de entrenamiento detallada (dataset, tokens, hiperparámetros). No se recomienda su uso en producción sin una evaluación exhaustiva propia.
- El ajuste fino con solo 375 pasos y 1 época puede haber degradado capacidades del modelo base (tool calling, multilingüismo general) no verificadas.

## Enlaces

- Hugging Face: https://huggingface.co/adham1233/adham-qwen-1.5b-ar-merged
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Unsloth (herramienta de ajuste mencionada en las etiquetas): https://github.com/unslothai/unsloth
