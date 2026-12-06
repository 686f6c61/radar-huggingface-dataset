# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2

## Resumen

semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2 es un modelo de lenguaje de investigación desarrollado por el autor independiente dimitarpg13 dentro del proyecto SemSimula. No es un transformer: se trata de un modelo de lenguaje conservativo basado en mecánica lagrangiana, con un potencial escalar y dinámica de integración de gradientes en vivo (integrador BAOAB sobre flujo de modos rígidos amortiguados). El modelo es la variante de ocho capas del núcleo conservador SR2-NP, entrenada desde cero sobre OpenWebText con el mismo presupuesto de tokens que sus hermanos de la serie (532.480.000 tokens).

La relevancia del modelo es metodológica más que práctica: forma parte de un estudio en escalera (ladder study) que ablaciona mecanismos —fuerza de pares, canales de contexto, profundidad— manteniendo constante el presupuesto de cómputo y datos. En esta entrega, el autor duplica la profundidad de dos a ocho capas sin alterar el tiempo total de integración (T = L·Δt = 8), y compara el resultado contra un GPT-2 de igual profundidad y anchura (384) y contra un GPT-2 de parámetros equiparables.

Con 76.594.057 parámetros y una perplejidad de validación asentada de 49,27 en OpenWebText (bloque 512), el modelo queda un 15,8% por debajo de su gemelo de dos capas y un 1,9% por encima del GPT-2 W2 de profundidad y anchura equivalentes. El repo pesa 0,9 GB y la licencia es CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer, sin atención, con potencial escalar lagrangiano, multi-canal xi, integrador BAOAB y flujo de modos rígidos amortiguados (cfc) |
| Parametros totales | 76.594.057 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | pytorch (checkpoint nativo; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo sustituye la pila de atención por una dinámica conservativa: un potencial escalar compartido a lo largo de la profundidad, canales de contexto multi-canal xi y un integrador BAOAB (variante de dinámica molecular tipo Langevin) que actualiza el estado token a token. La variante "none" indica ausencia de fuerza de pares enrutada (no-pair-force) y "nophi" la omisión de la componente phi del potencial. La innovación central de esta entrega es la profundidad: se pasa de 2 a 8 capas manteniendo el tiempo total de integración T = 8, de modo que cada capa aplica un paso de Δt = 1 en lugar de Δt = 4. Los pesos por capa se limitan a los códigos de profundidad del potencial (11.520 en total para las seis capas añadidas) y a seis puertas de destrucción de registro adicionales (148.230), sin camino directo a los tokens con el canal inverso desactivado; el potencial, los canales de contexto y los embeddings se comparten entre capas.

El entrenamiento se realizó desde cero sobre OpenWebText con 32.500 pasos, batch de 32 y bloques de 512 tokens, lo que suma 532.480.000 tokens vistos. Se empleó el mismo corpus, tokenizador, semilla, schedule y learning rate que el resto de la escalera. El autor reporta una salud de ejecución limpia: sin pasos saltados ni disparadores de watchdog o spike, con norma de gradiente global por debajo de 1,0 en los 661 pasos registrados, y un único reinicio desde el paso 23.365 con el muestreador de batches restaurado. No se menciona RLHF ni DPO; el entrenamiento es de modelado de lenguaje autorregresivo puro.

## Capacidades

- Generación de texto autorregresiva en inglés sobre dominio abierto (OpenWebText).
- Modelado de lenguaje a nivel de token con perplejidad de validación medida (49,27 en bloque 512).
- Razonamiento de tipo físico-informado: la dinámica interna es diferenciable y conservativa, lo que permite inspeccionar el potencial escalar y los gradientes en vivo.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso estructurado.
- Capacidad multilingüe limitada al inglés (etiqueta `en`).
- Sin modo thinking, visión ni audio.
- No utiliza etiquetas think en la generación.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de comparación controlado frente a GPT-2 de igual profundidad y anchura para estudiar el efecto de la profundidad en dinámicas conservativas.
- Ablación de mecanismos: al compartir presupuesto de tokens, corpus y batches de validación con el resto de la escalera, permite aislar el efecto de la profundidad (2 vs 8 capas) sobre la perplejidad sin confundir variables.
- Estudio de modelos basados en energía: el potencial escalar y los canales xi son inspeccionables, lo que facilita analizar cómo se distribuye la representación a lo largo de la profundidad.
- Reproducción de experimentos de física estadística aplicada al lenguaje: el integrador BAOAB y el flujo de modos rígidos amortiguados permiten reproducir trayectorias de integración y medir estabilidad numérica.
- Docencia e ilustración de mecánica lagrangiana en NLP: el modelo ejemplifica cómo sustituir la atención por una dinámica conservativa con parámetros acotados.
- Benchmarking de eficiencia de parámetros: con 76,6M de parámetros y 0,9 GB de checkpoint, es adecuado para experimentos en una sola GPU consumer comparando curvas de perplejidad frente a GPT-2 equiparable.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados de forma independiente):

| Modelo | Capas | Parámetros | PPL asentada (OpenWebText, bloque 512) | Diferencia vs este modelo |
|---|---:|---:|---:|---:|
| Este modelo (SR2-NP-L8) | 8 | 76.594.057 | 49,27 | — |
| SR2-NP (2 capas) | 2 | 76.434.307 | 58,51 | −15,8% |
| SR2 (con fuerza de pares, 2 capas) | 2 | 76.572.110 | 58,32 | −15,5% |
| GPT-2 FF14 equiparado | 8 | 76.614.144 | 44,07 | +11,8% |
| GPT-2 W2 equiparado | 8 | 33.691.776 | 48,37 | +1,9% |
| GPT-2 con schedule propio (gpt2-matched) | 8 | 33.691.776 | 49,81 | −1,1% |

La perplejidad asentada es la media de las tres últimas evaluaciones cada 500 pasos en bloque 512 (49,25, 49,36 y 49,19). El mejor valor puntual fue 47,43 en el paso 31.000, que el autor atribuye a la facilidad del batch de evaluación en ese paso y no a una mejora del modelo. La comparación paso a paso frente a SR2-NP muestra que el modelo de 8 capas va por delante en la fase estable (ratio 0,817 en el paso 10.000, 0,835 en el 20.000) y pierde terreno durante el decaimiento del learning rate.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 76,6M de parámetros en fp32 el checkpoint ocupa aproximadamente 0,3 GB, y el repo completo 0,9 GB, por lo que la inferencia en fp32 o fp16 cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para entrenamiento o evaluación por lotes conviene una A100 o H100 por throughput, aunque no es imprescindible.
- Cabe en GPU consumer: sí, en todas las de gama media y alta actuales.
- Opciones de despliegue: al ser un modelo PyTorch no-transformer, no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma nativa; requiere cargar el checkpoint con PyTorch y el código del proyecto SemSimula.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL (OWT, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (SR2-NP-L8) | 76,6M | no disponible (bloques de 512) | 49,27 | CC-BY-4.0 | Hugging Face |
| GPT-2 W2 equiparado (dimitarpg13) | 33,7M | no disponible | 48,37 | no disponible | Hugging Face |
| GPT-2 FF14 equiparado (dimitarpg13) | 76,6M | no disponible | 44,07 | no disponible | Hugging Face |
| SR2-NP (2 capas, dimitarpg13) | 76,4M | no disponible | 58,51 | CC-BY-4.0 | Hugging Face |

La comparativa se limita a los modelos de la propia escalera del autor, que comparten corpus, tokenizador y batches de validación. No se dispone de comparación con GPT-2 original de OpenAI ni con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para producción ni para uso comercial directo, pese a que la licencia CC-BY-4.0 lo permitiría con atribución.
- Solo inglés; no se documenta soporte multilingüe.
- Perplejidad de 49,27 en OpenWebText, muy por encima de modelos transformer modernos de tamaño similar; la calidad de generación será limitada.
- No soporta tool calling, agentes ni razonamiento multi-paso estructurado.
- No es compatible con los runners estándar (vLLM, llama.cpp, Ollama, TGI); requiere el código específico del proyecto.
- Riesgo de alucinación no evaluado en la información disponible.
- Sesgos conocidos: no documentados, pero el corpus OpenWebText introduce los sesgos habituales de web en inglés.
- La comparación con GPT-2 se hace sobre batches de evaluación distintos en algunos casos, por lo que solo son comparables los valores asentados.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false`).
- El reinicio desde el paso 23.365, aunque documentado como limpio, introduce una discontinuidad en la reproducibilidad exacta del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- Modelo gemelo de 2 capas (SR2-NP): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- Variante SR2 con fuerza de pares: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- GPT-2 FF14 equiparado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- GPT-2 W2 equiparado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-w2
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 (live-gradient ladder): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección semantic-templates: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-semantic-templates-6b09ef3b455cc520d1d3be78
- Nota técnica FF14 vs modelo equiparado: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/FF14_Parameter_Matched_GPT2.md
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
