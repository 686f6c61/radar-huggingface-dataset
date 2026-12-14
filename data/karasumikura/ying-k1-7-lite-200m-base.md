# Karasumikura/Ying-K1.7-Lite-200M-base

## Resumen

Ying-K1.7-Lite-200M-base es un modelo de lenguaje causal de tipo base desarrollado por Karasumikura (Wang Yingze) dentro de la familia Ying K1.x Lite. Se trata de los pesos base del modelo de 210,2 millones de parámetros, sin ningún tipo de ajuste por instrucciones ni DPO, entrenado principalmente sobre corpus en chino con soporte secundario de inglés. Su relevancia radica en ser un modelo compacto de código abierto (Apache-2.0) entrenado íntegramente sobre hardware no convencional: GPUs de fabricantes chinos y AMD, lo que lo convierte en un caso de estudio interesante para entrenamiento de bajo coste.

El modelo emplea una arquitectura transformer con atención híbrida: 16 capas, de las cuales 12 usan ventana deslizante de 1024 tokens y 4 son globales, con GQA de ratio 3:1 (12 cabezas de consulta, 4 de clave/valor), gated attention y QK-norm. El contexto total es de 8192 tokens. La normalización es RowNorm centrada en cero, materializada a `weight` estándar en la exportación.

Al ser un modelo base, no está pensado para conversación directa: genera continuación de texto. Su utilidad práctica está en servir como punto de partida para ajuste fino, experimentación con arquitecturas de atención híbrida y tareas de extracción de características o generación de texto en chino con requisitos de cómputo mínimos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atención híbrida (12 capas de ventana deslizante de 1024 + 4 capas globales), GQA 3:1, gated attention, QK-norm |
| Parametros totales | 210.210.560 (210,2 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (ventana deslizante de 1024 en 12 de las 16 capas) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Chino (zh) e inglés (en), con rendimiento claramente superior en chino |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 16 capas con dimensión oculta 768, `head_dim` de 64 y un vocabulario de 16.006 tokens. La innovación arquitectónica principal es la mezcla de atención: 12 capas aplican atención de ventana deslizante de 1024 tokens y 4 capas mantienen atención global, lo que reduce el coste computacional en secuencias largas manteniendo capacidad de modelar dependencias a distancia. Incorpora GQA con 12 cabezas de consulta y 4 de clave/valor, gated attention y QK-norm. La normalización RowNorm (centrada en cero) se exporta materializada como `weight` estándar para compatibilidad con transformers.

El entrenamiento se divide en tres fases que suman 28,30 mil millones de tokens. La preentrenamiento base usó un corpus mixto general (mm200_pt2) de 24,07 B tokens sobre 8 GPUs Moore Threads MTT S4000. La continuación en chino K1.6 usó Ultra-FineWeb-L3 `multi_style` (1,40 B tokens) sobre RTX PRO 6000 Blackwell. La fase K1.7 de este repositorio usó Ultra-FineWeb chino L2 (2,83 B tokens) sobre AMD Radeon PRO W7900D de 48 GB, partiendo del checkpoint de K1.6 en el paso 14.292 y llegando al paso 45.900 (28.800 pasos, batch efectivo de 98.304 tokens, longitud de secuencia 8192). Se usó learning rate constante sin decaimiento (muon 5e-3 / adam 1.5e-4 tras 200 pasos de calentamiento), bf16 autocast con pesos maestros y estados de optimizador en fp32. La pérdida bajó de 3,085 a aproximadamente 2,60 y el bpc de 2,75 a 2,55, con un throughput de unos 9.700 tok/s. El autor advierte que la meseta final es esperada por el learning rate constante y que un decaimiento adicional aprovecharía mejor el corpus.

## Capacidades

- Generación de texto por continuación (modelo base, no instruido).
- Modelado de lenguaje causal en chino, con soporte secundario de inglés.
- Extracción de características (tag `feature-extraction` en el Hub).
- Capacidad limitada de razonamiento de sentido común y generación de texto coherente a corto plazo.
- No soporta tool calling ni function calling (no entrenado para ello).
- No soporta razonamiento multi-paso ni modo de pensamiento (thinking); no hay versión SFT ni DPO.
- No dispone de capacidades de visión ni audio.
- El formato de diálogo (`<|user|>...<|assistant|>...<|im_end|>`) está documentado para la futura versión SFT, pero el modelo base no garantiza su seguimiento.

## Casos de uso

- Punto de partida para ajuste fino supervisado (SFT): al ser un base de 210 M con licencia Apache-2.0, es adecuado para experimentos de fine-tuning en chino con presupuesto de cómputo muy reducido, por ejemplo en una única GPU de consumo.
- Investigación en arquitecturas de atención híbrida: permite estudiar el comportamiento de la mezcla de ventana deslizante y atención global en un modelo pequeño, comparando con variantes densas de tamaño similar.
- Generación de texto creativo en chino: continuación de relatos, poemas o descripciones con parámetros de muestreo ajustados (temperatura 0,7, top_p 0,85, repetition_penalty 1,3), como demuestra el ejemplo de continuación incluido en la model card.
- Extracción de características y embeddings: el tag `feature-extraction` y su tamaño permiten usarlo como codificador ligero para clasificación o agrupamiento de texto en chino.
- Prototipado educativo y docencia: un modelo de 210 M entrenado con recetas documentadas (muon, bf16 autocast, hardware variado) sirve para ilustrar el pipeline completo de preentrenamiento y continuación.
- Evaluación de hardware no convencional: al haberse entrenado en MTT S4000, RTX PRO 6000 y Radeon PRO W7900D, es un caso práctico para medir compatibilidad de toolchains en GPUs AMD y chinas.
- Generación de datos sintéticos de bajo coste: puede producir grandes volúmenes de texto en chino para aumentar datasets de entrenamiento de modelos mayores, con filtrado posterior por calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento (loss de 3,085 a ~2,60; bpc de 2,75 a ~2,55; throughput de ~9.700 tok/s) y mediciones de repetitividad 4-gram con distintos valores de `frequency_penalty` (0,082 con f=0; 0,066 con f=0,4; 0,027 con f=0,6 en el modelo base a temperatura 0,7).

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 210,2 M de parámetros ocupan aproximadamente 0,42 GB; en fp32, unos 0,84 GB. Con overhead de activaciones y caché KV para 8192 tokens, el consumo real se mantiene por debajo de 2 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; el modelo se ha ejecutado en CPU fp32 según la model card. Para entrenamiento o fine-tuning, una RTX 3090/4090 o superior es más que suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 4 GB en adelante), e incluso en CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el código personalizado); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y la ausencia de pesos GGUF publicados limita el despliegue en llama.cpp sin conversión previa.
- Latencia y throughput estimados: el autor reporta ~9.700 tok/s durante el entrenamiento en AMD Radeon PRO W7900D; no se publican cifras de inferencia. En CPU fp32 con secuencia de 2048 y 55 tokens generados, la model card documenta una prueba funcional sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Ying-K1.7-Lite-200M-base | 210,2 M | 8192 (ventana 1024) | Apache-2.0 | zh, en | Base, sin SFT; atención híbrida; entrenado en GPUs AMD y chinas |
| Qwen2.5-0.5B | ~494 M | 32.768 | Apache-2.0 | multilingüe | Base e instruct; mayor tamaño y contexto; ecosistema amplio |
| SmolLM2-135M | ~135 M | 8192 | Apache-2.0 | principalmente inglés | Base e instruct; orientado a inglés; sin atención híbrida |
| Ying-K1.6-Lite-200M | ~210 M | 8192 | Apache-2.0 | zh, en | Generación anterior; el base está ahora en privado; existe versión SFT desplegada |

No se dispone de benchmarks comparativos publicados para Ying-K1.7-Lite-200M-base, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Modelo base sin instrucción: no sigue instrucciones ni mantiene formato de diálogo; genera continuación de texto. Para uso conversacional se requiere la futura versión SFT.
- Tamaño reducido: con 210 M de parámetros, la factualidad y el razonamiento de cadena larga son muy limitados; es propenso a alucinaciones en preguntas factuales.
- Alta repetitividad: la model card documenta una tasa de repetición 4-gram de 0,082 en el base a temperatura 0,7, muy superior a la del SFT (0,009); requiere `frequency_penalty` y `no_repeat_ngram_size` ajustados.
- Sensibilidad a parámetros de muestreo: con temperatura 0,7 empieza a inventar identidad y hechos; con temperatura 0 entra en bucles de repetición.
- Desequilibrio lingüístico: el chino es claramente superior al inglés; el rendimiento en otros idiomas no está documentado.
- Contexto efectivo limitado: aunque la ventana total es de 8192 tokens, 12 de las 16 capas usan ventana deslizante de 1024, lo que puede degradar la coherencia en dependencias muy largas.
- Licencia Apache-2.0: permite uso comercial, pero al ser un base sin SFT no es directamente apto para producción conversacional sin ajuste previo.
- Dependencia de `trust_remote_code=True`: el modelo requiere código personalizado en el Hub, lo que implica revisar el código antes de ejecutarlo en entornos de producción.
- Meseta de entrenamiento: el autor indica que el learning rate constante sin decaimiento deja el modelo en una meseta; el rendimiento podría mejorar con una fase de annealing adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Karasumikura/Ying-K1.7-Lite-200M-base
- Sitio del autor: https://yingze.wang
- Modelo anterior (K1.5 base): https://huggingface.co/Karasumikura/Ying-K1.5-Lite-200M-base
- Versión SFT desplegada (K1.6): https://huggingface.co/Karasumikura/Ying-K1.6-Lite-200M
- Base K1.6 (actualmente privado): https://huggingface.co/Karasumikura/Ying-K1.6-Lite-200M-base
