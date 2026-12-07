# joangordo/game-chat-toxicity-xlmr

## Resumen

Game chat toxicity classifier (XLM-RoBERTa base) es un modelo de clasificación de texto desarrollado por joangordo y publicado en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo base XLM-RoBERTa base de Facebook AI sobre el conjunto de datos GameTox, compuesto por mensajes de chat del videojuego World of Tanks. El modelo resuelve una tarea de clasificación multiclase de toxicidad en seis categorías: no tóxico, insultos y flaming, otra ofensa, odio y acoso, amenazas y extremismo.

El modelo cuenta con 278.048.262 parámetros y un tamaño de repositorio de 1,1 GB, en formato safetensors y compatible con la librería transformers. Su relevancia actual radica en la moderación de contenido en entornos de juego en línea multilingües, un ámbito donde los sistemas de moderación automática necesitan distinguir entre distintos tipos de toxicidad y no solo entre contenido tóxico y no tóxico.

La licencia es de solo investigación (research-only), derivada de las restricciones del conjunto de datos GameTox, por lo que no está permitido su uso comercial. El modelo reporta un macro-F1 de validación de 0,633 y un AUROC binario de prueba de 0,950, aunque con limitaciones importantes en la detección de toxicidad implícita y en idiomas distintos del inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) |
| Parametros totales | 278.048.262 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingue (entrenado principalmente en ingles; rendimiento inferior en ruso) |
| Licencia | research-only (solo investigacion) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en XLM-RoBERTa base, un transformer encoder multilingüe preentrenado con enmascaramiento de lenguaje sobre datos multilingües. Sobre esta base se realizó un ajuste fino supervisado para clasificación de texto en seis clases, utilizando el conjunto de datos GameTox (Naseem et al., NAACL 2025), compuesto por mensajes de chat del videojuego World of Tanks. El modelo base XLM-RoBERTa se distribuye bajo licencia MIT, pero el ajuste fino hereda las restricciones de solo investigación del dataset GameTox.

No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona un archivo `demo_config.json` que contiene una temperatura de calibración de 0,79 y umbrales de moderación elegidos sobre el conjunto de validación, lo que indica que se realizó un proceso de calibración posterior al entrenamiento para ajustar las probabilidades de salida.

## Capacidades

- Clasificación de texto multilingüe en seis categorías de toxicidad: no tóxico, insultos y flaming, otra ofensa, odio y acoso, amenazas y extremismo.
- Detección binaria de toxicidad (tóxico vs no tóxico) con AUROC de 0,950 en el conjunto de prueba.
- Soporte multilingüe heredado de XLM-RoBERTa, aunque el rendimiento es notablemente inferior en ruso.
- Capacidad de calibración de probabilidades mediante temperatura (0,79) y umbrales ajustados.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; es un clasificador puro.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.

## Casos de uso

- Moderación de chat en videojuegos en línea: el modelo puede clasificar mensajes de chat en las seis categorías de toxicidad para priorizar la revisión humana, especialmente en títulos con comunidades multilingües. Es adecuado porque distingue entre tipos de toxicidad, no solo entre tóxico y no tóxico.
- Filtrado previo en pipelines de moderación: se puede integrar como primera etapa para reducir el volumen de mensajes que llegan a revisores humanos, usando el AUROC binario de 0,950 para la detección de toxicidad frente a no toxicidad.
- Análisis de comunidades de juego: investigadores pueden usar el modelo para estudiar la prevalencia y evolución de distintos tipos de toxicidad en chats de World of Tanks y otros juegos con precaución sobre la transferencia.
- Investigación académica sobre toxicidad en videojuegos: dado que la licencia es solo para investigación, encaja en estudios que analicen el fenómeno de la toxicidad en entornos de juego.
- Sistemas de alerta temprana para amenazas y extremismo: aunque el conjunto de prueba contiene solo 8 mensajes de amenazas y 3 de extremismo (lo que hace el macro-F1 muy ruidoso), el modelo puede usarse como señal complementaria en flujos con revisión humana obligatoria.
- Evaluación comparativa de modelos de moderación: sirve como referencia para comparar el rendimiento de clasificadores de toxicidad en dominios específicos de videojuegos frente a modelos genéricos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 en validación | 0,633 |
| Macro-F1 en prueba | 0,455 |
| AUROC binario en prueba (tóxico vs no tóxico) | 0,950 |
| Desviación estándar bootstrap del macro-F1 | ≈ 0,035 |

El conjunto de prueba contiene solo 8 mensajes de amenazas y 3 de extremismo, por lo que el macro-F1 es muy ruidoso. La transferencia a Dota 2 reduce el AUROC de aproximadamente 0,95 a 0,83.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 278 millones de parámetros, la inferencia en fp32 requeriría aproximadamente 1,1 GB de VRAM, y en fp16 alrededor de 0,6 GB, aunque estos cálculos no están confirmados por el autor.
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (278M parámetros), aunque no hay confirmación oficial.
- Opciones de despliegue: transformers, text-embeddings-inference, endpoints compatibles (según los tags del repositorio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se puede mencionar que el modelo base XLM-RoBERTa base (278M parámetros, licencia MIT) es el punto de partida, pero no se han publicado comparativas con otros clasificadores de toxicidad en la información disponible.

## Limitaciones y advertencias

- El modelo pasa por alto la mayor parte de la toxicidad implícita, según la model card.
- Rendimiento inferior en ruso en comparación con otros idiomas.
- Entrenado en un solo juego (World of Tanks); la transferencia a Dota 2 reduce el AUROC de aproximadamente 0,95 a 0,83.
- No es adecuado para decisiones automáticas de moderación sin revisión humana.
- Licencia research-only: no permite uso comercial, derivada de las restricciones del dataset GameTox.
- El macro-F1 en prueba es bajo (0,455) y muy ruidoso debido al escaso número de ejemplos de amenazas y extremismo.
- Riesgo de sesgos y alucinaciones inherente a los modelos de clasificación entrenados con datos limitados de un solo dominio.
- No se dispone de información sobre sesgos específicos más allá de las limitaciones mencionadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joangordo/game-chat-toxicity-xlmr
- Repositorio de código y evaluación: https://github.com/joangordo/game-chat-toxicity
- Licencia y datos: https://github.com/joangordo/game-chat-toxicity/blob/main/data/README.md
- Modelo base XLM-RoBERTa: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper GameTox (Naseem et al., NAACL 2025): no disponible enlace directo en la información proporcionada.
