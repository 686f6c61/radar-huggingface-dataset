# alireza-fallah/gemma3-4b-adapter-bourse-assistant

## Resumen

Bourse Assistant es un ajuste fino (adapter LoRA) del modelo Gemma 3 4B Instruct de Google, desarrollado por Alireza Fallah y publicado en Hugging Face. Su propósito es estimar la dirección del precio (positivo o negativo) de un símbolo bursátil iraní a partir de noticias y datos de mercado asociados a una fecha concreta, devolviendo además una justificación breve en persa basada en esas noticias. El modelo está entrenado específicamente para el mercado de valores de Irán y responde únicamente en farsi.

Técnicamente, se trata de un adapter sobre `unsloth/gemma-3-4b-it` (4.000 millones de parámetros, familia Gemma 3 de Google) afinado con LoRA, SFT y simPO usando Unsloth y TRL sobre 20.000 filas de datos propios. El repositorio ocupa 0,5 GB (solo los pesos del adapter, no el modelo base completo) y se publica bajo licencia Apache 2.0. Es relevante ahora porque demuestra un caso de uso muy vertical —análisis de sentimiento financiero aplicado a un mercado local— con un modelo pequeño que puede ejecutarse en una GPU de consumo.

La ficha se basa exclusivamente en la información pública del repositorio de Hugging Face y su model card; no se han encontrado benchmarks ni documentación técnica adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 4B Instruct) con adapter LoRA |
| Parametros totales | 4.000 millones (modelo base Gemma 3 4B); tamaño del adapter no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 3.072 tokens (configurado en el ejemplo de uso con `max_seq_length=3072`) |
| Tipos de cuantizacion | No disponible (el ejemplo usa carga en 16 bits; el base soporta cuantización estándar de Gemma 3) |
| Idiomas soportados | Persa (fa) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter LoRA) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gemma-3-4b-it`, un transformer decoder-only de 4.000 millones de parámetros de la familia Gemma 3 de Google. Sobre esa base se aplica un adapter LoRA entrenado con la librería Unsloth y TRL. El proceso consta de dos fases: una primera de SFT (supervised fine-tuning) con 1 epoch y learning rate 1e-6, seguida de una fase de optimización de preferencias con simPO (1 epoch, learning rate 1e-7). En total se utilizaron 20.000 filas de entrenamiento procedentes de dos datasets propios del autor: `alireza-fallah/bourse-assistant-sft` y `alireza-fallah/bourse-assistant-rl`.

La tarea entrenada es de clasificación/generación estructurada: dado un conjunto de noticias y datos de mercado (precio de cierre, apertura, máximo, mínimo, variación del dólar frente al rial, variación de índices) con fechas del calendario persa, el modelo debe emitir una etiqueta de tendencia («مثبت» o «منفی», es decir, positiva o negativa) acompañada de un párrafo de justificación. No se dispone de información sobre la composición interna del dataset, el número total de tokens de entrenamiento ni si se aplicaron técnicas adicionales como decodificación especulativa.

## Capacidades

- Generación de texto en persa orientada a análisis financiero.
- Clasificación de tendencia de precio de acciones (positiva/negativa) a partir de noticias.
- Generación de explicaciones justificativas en un párrafo breve basadas en las noticias proporcionadas.
- Procesamiento de entradas estructuradas con fechas del calendario persa y métricas de mercado.
- Formato de salida controlado mediante instrucciones en el prompt (dos secciones numeradas: tendencia y explicación).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al persa según la model card.

## Casos de uso

- Análisis de sentimiento bursátil automatizado: el modelo recibe un lote de noticias y datos de mercado de un símbolo concreto y devuelve una etiqueta de tendencia con justificación, útil para generar señales preliminares en un pipeline de análisis diario del mercado iraní.
- Monitorización de carteras: integrado en un sistema que consulta noticias de cada símbolo en cartera y produce un resumen diario de tendencias positivas o negativas para el analista.
- Investigación académica sobre mercados emergentes: permite estudiar la relación entre cobertura mediática y movimientos de precio en la bolsa de Teherán con un modelo reproducible y de código abierto.
- Filtrado previo en sistemas de alertas: el modelo actúa como primera capa de clasificación para descartar noticias sin impacto direccional antes de un análisis más profundo.
- Generación de informes breves en persa: a partir de las noticias del día, produce párrafos explicativos listos para revisión humana en boletines financieros.
- Prototipado educativo: sirve como ejemplo de ajuste fino con LoRA + simPO sobre un modelo pequeño, replicable para otros dominios verticales.
- Asistente conversacional de apoyo (no decisorio): puede integrarse en una interfaz de chat para responder consultas sobre la tendencia de un símbolo, siempre con supervisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el ejemplo de la model card carga el modelo en 16 bits (`load_in_16bit=True`), lo que requiere aproximadamente 8-10 GB de VRAM para el base de 4B más overhead de contexto de 3.072 tokens. En 4 bits podría reducirse a unos 3-4 GB, aunque el autor no documenta esta configuración.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para 16 bits; una RTX 4090, A100 o H100 ofrecen margen amplio. Una RTX 3060 de 12 GB o similar sería suficiente en 16 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en 16 bits, y previsiblemente en 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers con Unsloth (`FastModel`), text-generation-inference (el tag `text-generation-inference` está presente), y previsiblemente llama.cpp u Ollama si se convierte a GGUF, aunque no está documentado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bourse Assistant (este) | 4B (base Gemma 3) | 3.072 tokens | Clasificación de tendencia bursátil en persa | Apache 2.0 | Hugging Face |
| Gemma 3 4B Instruct (base) | 4B | Hasta 128K en el base | Generación general multilingüe | Gemma Terms | Hugging Face |
| Modelos financieros en persa | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada modelos comparables específicos para análisis bursátil en persa. La comparación más directa es con el propio Gemma 3 4B Instruct, del que este modelo hereda arquitectura y capacidades generales pero al que especializa en una tarea concreta y en un único idioma.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo no constituye una recomendación de inversión y se ofrece solo con fines educativos o de investigación.
- Las etiquetas de entrenamiento reflejan el comportamiento del mercado en el periodo de recogida de datos y pueden no generalizar en condiciones de alta volatilidad, cambios estructurales o eventos inesperados.
- El modelo aprende correlaciones entre noticias y precio, no causalidad; puede haber aprendido correlaciones espurias de los datos de origen (Telegram).
- La calidad de las noticias de entrada no está controlada ni verificada, lo que afecta directamente a la fiabilidad de la salida.
- La salida no debe usarse como única fuente para decisiones financieras.
- El soporte lingüístico se limita al persa; no hay evidencia de buen rendimiento en otros idiomas.
- La ventana de contexto está configurada en 3.072 tokens en el ejemplo de uso, menor que la del modelo base.
- No se han publicado benchmarks que permitan evaluar la precisión de la clasificación.
- Aunque la licencia es Apache 2.0, el modelo base Gemma 3 tiene sus propios términos de uso que conviene revisar antes de un despliegue comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alireza-fallah/gemma3-4b-adapter-bourse-assistant
- Dataset SFT: https://huggingface.co/datasets/alireza-fallah/bourse-assistant-sft
- Dataset RL: https://huggingface.co/datasets/alireza-fallah/bourse-assistant-rl
- Proyecto en GitHub: https://github.com/alireza-fallah/bourse-assistant
- Modelo base: https://huggingface.co/unsloth/gemma-3-4b-it
- Unsloth: https://github.com/unslothai/unsloth
