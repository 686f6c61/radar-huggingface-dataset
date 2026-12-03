# mradermacher/alder-1.6b-base-i1-GGUF

## Resumen

Alder 1.6b base i1 GGUF es una recopilación de cuantizaciones en formato GGUF del modelo base udgamlabs/alder-1.6b-base, publicada por el usuario mradermacher. El modelo original, desarrollado por Udgam Labs, es un transformer decoder-only de tipo base (pretrained) entrenado desde cero y etiquetado por el autor con la familia qwen3, lo que sugiere una arquitectura inspirada en Qwen3. Cuenta con 1.590.731.520 parámetros reales (aproximadamente 1,6 mil millones) y está publicado bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que el repositorio de mradermacher ofrece cuantizaciones con importancia matrix (imatrix) en una amplia gama de tipos, desde IQ1_S hasta Q6_K, lo que permite ejecutar el modelo en hardware muy modesto, incluidas GPU de consumo con poca VRAM o incluso CPU. El repositorio ocupa 18,7 GB en total, pero cada archivo individual pesa entre 0,5 y 1,4 GB, lo que facilita su despliegue en entornos locales.

Al tratarse de un modelo base (no instruido ni ajustado por alineación), su propósito principal es servir como punto de partida para fine-tuning o como motor de generación de texto sin formato conversacional. La información pública disponible es escasa: no se detallan datos de entrenamiento, contexto, benchmarks ni composición del dataset, por lo que esta ficha marca explícitamente como "no disponible" todo aquello que no consta en la documentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (etiquetado como qwen3 por el autor; detalles no disponibles) |
| Parametros totales | 1.590.731.520 |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones imatrix); pesos originales en safetensors en el repo base |

## Arquitectura y entrenamiento

El modelo base udgamlabs/alder-1.6b-base se presenta como un modelo entrenado desde cero ("from-scratch") y de tipo pretrained, es decir, sin ajuste supervisado ni RLHF/DPO documentado. El tag qwen3 sugiere que su arquitectura sigue el diseño de la familia Qwen3 (transformer decoder-only con atención causal estándar), aunque no se especifican detalles sobre número de capas, dimensión oculta, cabezas de atención ni mecanismos adicionales como atención lineal o decodificación especulativa. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación.

Las cuantizaciones de mradermacher se generan con importancia matrix (imatrix), un método que pondera los pesos según su relevancia para la perplejidad, mejorando la calidad de las cuantizaciones de baja precisión respecto a las estáticas. El repositorio incluye además el propio archivo imatrix (0,1 GB) para que otros usuarios puedan generar sus propias cuantizaciones. Existe una colección paralela de cuantizaciones estáticas en mradermacher/alder-1.6b-base-GGUF.

## Capacidades

- Generación de texto autoregresiva en inglés, al ser un modelo base sin ajuste conversacional.
- Razonamiento y continuación de texto genérico, limitado por su tamaño de 1,6 mil millones de parámetros.
- Capacidad de servir como base para fine-tuning (SFT, LoRA, DPO) en tareas específicas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documenta modo thinking, visión, audio ni otras capacidades especiales.
- Compatible con endpoints (tag endpoints_compatible) para despliegue como API.

## Casos de uso

- Fine-tuning para dominios verticales: al ser un modelo base de 1,6B, puede ajustarse con SFT o LoRA para tareas como clasificación de textos, extracción de entidades o generación de respuestas en un dominio concreto, con coste de entrenamiento muy bajo.
- Generación de texto en local con recursos limitados: las cuantizaciones IQ2/IQ3 (0,6-0,9 GB) permiten ejecutar el modelo en CPU o en GPU de gama baja, útil para prototipos y demos offline.
- Autocompletado y continuación de texto: el modelo base puede emplearse para completar fragmentos en editores o herramientas de escritura, sin necesidad de instrucciones explícitas.
- Experimentación educativa: sirve para estudiar el comportamiento de un modelo entrenado desde cero y comparar el efecto de distintas cuantizaciones (IQ vs K-quants) sobre la perplejidad.
- Generación de datos sintéticos: puede utilizarse para producir texto de entrenamiento o aumentación de datasets en inglés, con revisión posterior.
- Despliegue en entornos con restricciones de memoria: la cuantización Q4_K_M (1,1 GB) permite servir el modelo en contenedores pequeños o dispositivos edge con 2-4 GB de RAM.
- Base para investigación en eficiencia: el archivo imatrix incluido facilita estudiar técnicas de cuantización con importancia matrix y reproducir experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,6 GB (IQ2) y 1,6 GB (Q6_K) para los pesos, más overhead de contexto y KV cache (típicamente 0,5-2 GB adicionales según longitud de contexto).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090 o A100/H100 para mayor throughput y contexto.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3050, RTX 4060 y superiores; también en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con APIs de inferencia.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Alder 1.6b base (i1 GGUF) | 1,59B | no disponible | Apache 2.0 | GGUF | Base from-scratch, solo inglés, cuantizaciones imatrix |
| Qwen2.5-1.5B | 1,54B | 32K (versión base) | Apache 2.0 | safetensors, GGUF | Modelo consolidado con benchmarks públicos y multilingüe |
| Llama 3.2 1B | 1,24B | 128K | Llama 3.2 Community License | safetensors, GGUF | Multilingüe, con versiones instruct |
| SmolLM2-1.7B | 1,71B | 8K | Apache 2.0 | safetensors, GGUF | Entrenado con dataset público documentado |

La comparativa se basa en características públicas de modelos de tamaño similar; no se dispone de benchmarks del modelo Alder para comparar rendimiento real.

## Limitaciones y advertencias

- Modelo base sin alineación: no está instruido ni ajustado con RLHF/DPO, por lo que puede generar contenido sesgado, tóxico o incoherente sin filtros.
- Riesgo de alucinación elevado, especialmente en cuantizaciones de baja precisión (IQ1, IQ2) donde la calidad se degrada notablemente.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto no documentada: no se puede asumir una ventana larga sin verificación empírica.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se distribuye "tal cual".
- Las cuantizaciones IQ1 e IQ2 están marcadas por el propio cuantizador como "for the desperate" o "very low quality"; no recomendadas para producción.
- Falta de benchmarks y de documentación sobre entrenamiento: difícil evaluar su calidad frente a alternativas consolidadas.
- El repositorio no incluye tokenizador ni configuración de generación en la información disponible; debe tomarse del repo base udgamlabs/alder-1.6b-base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/alder-1.6b-base-i1-GGUF
- Modelo base: https://huggingface.co/udgamlabs/alder-1.6b-base
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/alder-1.6b-base-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#alder-1.6b-base-i1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
