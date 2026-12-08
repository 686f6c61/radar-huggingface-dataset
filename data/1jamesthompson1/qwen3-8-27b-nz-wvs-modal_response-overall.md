# 1jamesthompson1/Qwen3.8-27B-nz-wvs-modal_response-overall

## Resumen

Qwen3.8-27B-nz-wvs-modal_response-overall es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base Qwen/Qwen3.8-27B. Lo desarrolla el usuario 1jamesthompson1 en el marco del proyecto AIML589, y su propósito es el ajuste fino supervisado (SFT) del modelo base para alinear sus respuestas con patrones de respuesta modal extraídos del dataset wvs-nz-value-alignment, en concreto de la configuración modal_response y la subpoblación overall. No se trata, por tanto, de un modelo autónomo, sino de un delta de pesos que debe combinarse con el modelo base para su uso.

El adaptador tiene 318.767.104 parámetros entrenables y ocupa aproximadamente 1,27 GB en disco, lo que lo hace ligero en comparación con el modelo base de 27B. Se entrenó durante 3 épocas con un tamaño de lote efectivo de 16 y una longitud máxima de secuencia de 1024 tokens, en una única GPU NVIDIA RTX PRO 6000 Blackwell Workstation Edition, con un tiempo total de entrenamiento de 24 minutos y 59 segundos.

Su relevancia es acotada y de nicho: sirve como artefacto de investigación para estudiar la alineación de valores y la reproducibilidad de ajustes LoRA sobre modelos Qwen de gran tamaño. La licencia CC BY-SA 4.0 impone condiciones de atribución y compartición bajo la misma licencia, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.8-27B |
| Parametros totales | 318.767.104 (parámetros entrenables del adaptador) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenado con max_seq_length de 1024) |
| Tipos de cuantizacion | no disponible (adaptador en bf16) |
| Idiomas soportados | no disponible |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador sigue el esquema estándar de LoRA sobre un transformer decoder-only de la familia Qwen3.8. Se configuró con rango 64, alpha 128, dropout 0,05 y sin DoRA, lo que da un factor de escala alpha/r de 2. El entrenamiento se realizó con la librería TRL sobre el framework Transformers, en precisión bf16, con learning rate 2e-4, batch size 4 y acumulación de gradientes de 4 (lote efectivo 16), durante 3 épocas y con longitud máxima de secuencia de 1024 tokens.

Los datos provienen del dataset 1jamesthompson1/wvs-nz-value-alignment, configuración modal_response y subpoblación overall. El registro de entrenamiento muestra una pérdida de entrenamiento que desciende desde 0,311 en el paso 10 hasta valores en torno a 0,086-0,21 en los pasos finales, con una eval_loss que oscila entre 0,158 y 0,286 y una precisión media por token de evaluación en torno a 0,89-0,95. El volumen total de tokens procesados en los pasos registrados ronda los 194.000, lo que indica un conjunto de datos pequeño y un ajuste de estilo o formato más que una adquisición amplia de conocimiento.

No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa. Tampoco se especifican los detalles del dataset más allá de su nombre y configuración.

## Capacidades

- Generación de texto conversacional: hereda las capacidades del modelo base Qwen3.8-27B, incluyendo diálogo multi-turno.
- Ajuste de estilo de respuesta: el adaptador está entrenado para reproducir el patrón de respuesta modal del subconjunto overall del dataset de alineación de valores de Nueva Zelanda.
- Razonamiento y conocimiento general: dependen íntegramente del modelo base; el adaptador no añade conocimiento factual nuevo.
- Soporte de tool calling y function calling: no disponible en la información proporcionada; dependería del modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este adaptador.
- Capacidades multilingües: no disponibles; no se especifican idiomas en la model card.
- Modo thinking: no documentado; si el modelo base emplea etiquetas think, el adaptador no las modifica explícitamente.
- Visión y audio: no disponibles.

## Casos de uso

- Investigación sobre alineación de valores: el adaptador permite reproducir y estudiar cómo un ajuste LoRA de bajo coste desplaza la distribución de respuestas de un modelo de 27B hacia un patrón modal concreto, útil en trabajos de sociología computacional y evaluación de sesgos.
- Reproducibilidad de experimentos: al incluir el comando exacto de entrenamiento y los hiperparámetros en la model card, sirve como referencia para replicar ajustes LoRA sobre Qwen3.8-27B en entornos con una sola GPU.
- Generación de respuestas sintéticas con estilo controlado: se puede emplear para producir respuestas con una distribución estilística concreta en encuestas o simulaciones de opinión, siempre que se valide la fidelidad respecto al fenómeno modelado.
- Prototipado rápido de asistentes conversacionales especializados: gracias a su tamaño reducido (1,27 GB) y a los 25 minutos de entrenamiento, es viable iterar variantes del adaptador para dominios acotados antes de invertir en ajustes completos.
- Docencia y formación técnica: como ejemplo práctico de pipeline PEFT + TRL + subida a Hugging Face, con configuración y logs completos.
- Evaluación comparativa de adaptadores: al formar parte de una colección con otras configuraciones y subpoblaciones, permite comparar el efecto de distintos subconjuntos de datos sobre el comportamiento del modelo base.
- Integración en pipelines de análisis de encuestas: para generar respuestas simuladas a ítems tipo World Values Survey y contrastarlas con respuestas humanas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son las métricas de entrenamiento y evaluación del propio ajuste:

| Metrica | Valor |
|---|---|
| Loss de entrenamiento (paso 10) | 0,3114 |
| Loss de entrenamiento (paso 80) | 0,1868 |
| Eval loss mínima registrada | 0,1586 (paso 20) |
| Eval loss máxima registrada | 0,2863 (paso 60) |
| Precisión media por token en evaluación | 0,899-0,952 |
| Tiempo de entrenamiento | 24 min 59 s |
| Tokens procesados (último paso registrado) | 193.998 |

No se dispone de comparaciones con MMLU, HumanEval, GSM8K ni otras pruebas estandarizadas.

## Requisitos de hardware

- VRAM para el adaptador: aproximadamente 1,27 GB en disco; en memoria, los 318,8 M de parámetros en bf16 requieren en torno a 0,64 GB adicionales sobre el modelo base.
- VRAM para el modelo base: un modelo de 27B en bf16 requiere del orden de 54 GB solo para pesos, por lo que no cabe en GPU de consumo de 24 GB sin cuantización.
- GPU recomendadas: A100 80 GB, H100 80 GB o RTX PRO 6000 Blackwell (la empleada en el entrenamiento). Con cuantización de 4 bits, el modelo base podría caber en una RTX 4090 de 24 GB o en una RTX 3090, aunque con degradación potencial y sin datos publicados que lo confirmen para este adaptador.
- Despliegue: al ser un adaptador PEFT, requiere cargar el modelo base con Transformers y PEFT, o fusionar los pesos y exportar a GGUF para llama.cpp u Ollama. vLLM y TGI soportan adaptadores LoRA en algunos casos, pero no se documenta compatibilidad específica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Tipo |
|---|---|---|---|---|
| Qwen3.8-27B-nz-wvs-modal_response-overall | 318,8 M (adaptador) sobre 27B | no disponible | CC BY-SA 4.0 | LoRA SFT |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | no disponible | Modelo completo |
| Otros adaptadores de la colección wvs-nz-value-alignment | similares (adaptadores LoRA) | no disponible | CC BY-SA 4.0 | LoRA SFT |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría. La comparación más directa es con el modelo base sin ajustar y con las demás variantes de la misma colección (otras configuraciones de dataset y subpoblaciones), pero no se publican métricas comparativas.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base Qwen/Qwen3.8-27B para funcionar; cargarlo solo produciría errores.
- Dataset pequeño: el volumen de tokens registrado (en torno a 194.000) sugiere un ajuste de estilo y formato, no una especialización profunda; el riesgo de sobreajuste a patrones concretos del conjunto es real.
- Sesgos: al entrenarse sobre datos de alineación de valores de una población concreta (Nueva Zelanda, subpoblación overall), puede reproducir y amplificar los sesgos de esa muestra, incluyendo sesgos culturales y demográficos.
- Alucinación: el adaptador no mejora la veracidad del modelo base y podría incrementar respuestas plausibles pero incorrectas si el ajuste prima el estilo sobre el contenido.
- Idiomas: no se especifican idiomas soportados; el comportamiento multilingüe no está garantizado y depende del modelo base.
- Contexto: la longitud máxima de entrenamiento fue de 1024 tokens, por lo que el adaptador no fue entrenado para secuencias largas, aunque el modelo base pueda soportarlas.
- Licencia: CC BY-SA 4.0 obliga a atribución y a compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos comerciales cerrados. Además, deben respetarse las condiciones del modelo base Qwen.
- Falta de documentación: no hay información sobre evaluación cualitativa, idiomas, cuantizaciones ni benchmarks, lo que limita su uso en producción sin validación previa.
- Uso responsable: al tratar valores y opiniones, no debe emplearse para suplantar respuestas humanas reales en contextos donde ello induzca a error.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1jamesthompson1/Qwen3.8-27B-nz-wvs-modal_response-overall
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset: https://huggingface.co/datasets/1jamesthompson1/wvs-nz-value-alignment
- Proyecto AIML589: https://github.com/1jamesthompson1/AIML589
- Colección wvs-nz-value-alignment: https://huggingface.co/collections/wvs-nz-value-alignment
