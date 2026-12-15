# jsjs424/Integral-DeltaNet

## Resumen

Integral DeltaNet es una familia de modelos de lenguaje de tipo causal entrenados desde cero por investigadores academicos (Junsoo Oh, Jihun Yun, Junhyuck Kim y Hanbaek Lyu) y publicados en el repositorio `jsjs424/Integral-DeltaNet`. El modelo implementa una innovacion sobre la atencion lineal: combina un estado rapido tipo delta-rule (KDA o GDN-2) con un estado integral lento que acumula una historia ponderada por canal de los estados delta, y fusiona ambos en la lectura mediante compuertas adaptativas. Esta arquitectura busca mitigar las colisiones de memoria que sufren los mecanismos de atencion lineal al comprimir el pasado en un estado de tamano fijo.

Se publican cuatro variantes de backbone (KDA, GDN-2, Integral KDA e Integral GDN-2) en dos escalas: 340M parametros entrenados con 15.000 millones de tokens y 1.3B parametros entrenados con 100.000 millones de tokens, todas con contexto de 4K y tokenizador de Llama 2. El modelo es relevante para la investigacion en mecanismos de atencion eficiente y para desarrolladores interesados en arquitecturas lineales alternativas a los transformers clasicos, aunque su publicacion es muy reciente y no cuenta con adopcion ni benchmarks publicos verificables en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Atencion lineal con estado delta-rule y estado integral (Integral DeltaNet; backbone KDA o GDN-2) |
| Parametros totales | 340M y 1.3B (dos escalas publicadas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (4K) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | `.pt` (checkpoints PyTorch en bf16, con `model_config` embebido) |

## Arquitectura y entrenamiento

Integral DeltaNet es un modelo causal de atencion lineal que mantiene dos estados por capa: un estado delta rapido \(S_t\), actualizado con una regla de atencion lineal expresiva (KDA o GDN-2), y un estado integral lento \(X_t\), que mantiene una historia ponderada por canal de los estados delta pasados segun \(X_t = S_t \cdot \mathrm{Diag}(\lambda_t) + X_{t-1} \cdot \mathrm{Diag}(1-\lambda_t)\). En la lectura, la salida se obtiene combinando ambos estados con una compuerta por canal \(\gamma_t\): \(o_t = S_t(\gamma_t \odot q_t) + X_t((1-\gamma_t) \odot q_t)\). Tanto \(\lambda_t\) como \(\gamma_t\) se calculan a partir de la entrada. La motivacion es reducir las colisiones de memoria de la atencion lineal sin descartar informacion que consultas posteriores puedan necesitar.

El entrenamiento se realizo desde cero sobre el dataset FineWeb-Edu con el tokenizador de Llama 2 y contexto de 4K. Las recetas publicadas usan AdamW, lotes de 0,5 millones de tokens, decaimiento coseno de 4e-4 a 4e-5 y 8 GPUs. Los modelos de 340M se entrenaron con 15.000 millones de tokens y los de 1.3B con 100.000 millones. Cada variante Integral iguala en parametros no-embedding a su backbone correspondiente. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Razonamiento y modelado de lenguaje general (entrenado sobre FineWeb-Edu, corpus educativo).
- Capacidad de procesar contexto de hasta 4096 tokens.
- Atencion lineal con estado recurrente, lo que permite inferencia con coste por token constante en lugar de creciente con la longitud.
- No se documenta soporte de tool calling, function calling ni modo agente.
- No se documenta capacidad multilingue (solo ingles).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en mecanismos de atencion eficiente: el modelo sirve como referencia reproducible para comparar Integral KDA/GDN-2 frente a KDA y GDN-2 base en tareas de modelado de lenguaje y analisis de colisiones de memoria.
- Fine-tuning para dominios en ingles: al ser un modelo pequeno (340M o 1.3B) con licencia MIT, es adecuado para ajuste fino en tareas especificas de clasificacion, resumen o generacion en ingles sobre hardware modesto.
- Prototipado de asistentes de texto en ingles: con 4K de contexto y pesos bf16, puede desplegarse en una GPU consumer para experimentos de generacion conversacional de un solo turno o multi-turno corto.
- Generacion de contenido educativo: al estar entrenado sobre FineWeb-Edu, es adecuado para experimentos de generacion de explicaciones y material didactico en ingles.
- Despliegue en entornos con restricciones de latencia: la atencion lineal con estado recurrente reduce el coste de inferencia a secuencias largas dentro del limite de 4K.
- Base para investigacion academica: los checkpoints y recetas de entrenamiento permiten reproducir y extender el trabajo en entornos academicos con 8 GPUs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (bf16): aproximadamente 2,5-3 GB para el modelo de 340M y 5-6 GB para el de 1.3B, segun pesos y overhead de activaciones.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para 1.3B en bf16 (RTX 3060, RTX 4060, RTX 4090); A100 o H100 para entrenamiento o fine-tuning.
- Cabe en GPU consumer: si, tanto el 340M como el 1.3B en bf16 caben en GPUs consumer de gama media-alta.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. La carga se realiza mediante codigo Python del repositorio de GitHub (`integral_deltanet.model.CausalLM`) y `huggingface_hub.hf_hub_download`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Integral DeltaNet (este) | 340M / 1.3B | 4K | Atencion lineal (delta + integral) | MIT | Checkpoints `.pt` en HF |
| KDA (backbone base) | 340M / 1.3B | 4K | Atencion lineal delta-rule | MIT (mismo repo) | Checkpoints `.pt` en HF |
| GDN-2 (backbone base) | 340M / 1.3B | 4K | Atencion lineal delta-rule | MIT (mismo repo) | Checkpoints `.pt` en HF |
| Transformers clasicos de ~1.3B (p. ej. Llama-2-1.3B no existe; GPT-2 1.5B) | ~1.5B | 1K-4K | Transformer denso | Variable | Amplia |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta capacidad multilingue.
- Contexto limitado a 4096 tokens, inferior a modelos actuales de 32K o mas.
- Riesgo de alucinacion no evaluado: no hay benchmarks publicados que cuantifiquen fiabilidad.
- Al ser un modelo de investigacion con 0 descargas y 0 likes, no hay validacion comunitaria ni reportes de produccion.
- Los pesos se distribuyen en formato `.pt` propietario con codigo de carga externo; no hay conversion a GGUF ni integracion con runtimes estandar, lo que anade friccion de despliegue.
- Licencia MIT permite uso comercial, pero el modelo no ha pasado procesos de alineacion (RLHF/DPO) documentados, por lo que puede producir contenido no deseado.
- No se documentan sesgos conocidos, pero el entrenamiento sobre FineWeb-Edu (corpus web filtrado) puede heredar sesgos del corpus.
- El paper asociado (arXiv:2611.32063) es muy reciente; conviene verificar su revision por pares antes de basar decisiones de produccion en el.

## Enlaces

- Hugging Face: https://huggingface.co/jsjs424/Integral-DeltaNet
- Paper: https://arxiv.org/abs/2611.32063
- Codigo: https://github.com/junsoo424/Integral-DeltaNet
- Pagina del autor: https://junsoo424.github.io/
