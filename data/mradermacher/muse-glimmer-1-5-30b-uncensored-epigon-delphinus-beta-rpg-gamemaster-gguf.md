# mradermacher/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-GGUF

## Resumen

Repositorio de cuantizaciones GGUF estáticas del modelo Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster, publicado por el usuario mradermacher el 24 de diciembre de 2026. Se trata de una conversión a formato GGUF del checkpoint original alojado en la organización Provider, orientada a su uso con motores de inferencia locales como llama.cpp, Ollama o similares. La nomenclatura del nombre sugiere un modelo de aproximadamente 30B de parámetros afinado para juegos de rol y como "GameMaster", con un ajuste de tipo "uncensored", aunque la model card no aporta confirmación técnica al respecto.

El valor de este repositorio es puramente de distribución: ofrece los mismos pesos que el modelo base en múltiples niveles de cuantización (desde Q2_K hasta f16) para facilitar el despliegue en hardware de consumo o en servidores con VRAM limitada. El tamaño del repositorio (5,9 GB) es coherente con cuantizaciones de modelos de decenas de miles de millones de parámetros, pero la model card indica explícitamente que el alcance del recuento de parámetros no está verificado, por lo que no se deben inferir de él ni el tamaño exacto de los pesos ni los requisitos de VRAM.

No se dispone de información sobre arquitectura, idiomas, licencia ni benchmark en la documentación publicada. Esta ficha recoge únicamente los datos verificables del repositorio y marca como "no disponible" todo lo que la model card no documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el nombre sugiere ~30B, sin verificar) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas) |

Otros metadatos disponibles: `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf` (la conversión se realizó desde pesos en formato Hugging Face). El repo ocupa 5,9 GB.

## Arquitectura y entrenamiento

No se han publicado datos sobre la arquitectura del modelo original (tipo de transformer, número de capas, mecanismo de atención, posible mezcla de expertos o técnicas híbridas) en la información disponible. La model card del repositorio de cuantizaciones no incluye datos de entrenamiento, número de tokens, composición del dataset ni si se aplicaron técnicas de ajuste como RLHF, DPO o SFT.

Lo único técnicamente verificable es el proceso de conversión: los pesos se convirtieron desde el formato original de Hugging Face a GGUF con `quantize_version: 2`, generando un tensor cuantizado de salida y un conjunto de cuantizaciones estáticas. No se indica si se omitió el tensor `mmproj` (proyector multimodal), lo que deja abierta la posibilidad de que el modelo original tenga capacidad de visión, aunque no se confirma.

## Capacidades

- Generación de texto: capacidad básica esperable en cualquier modelo de lenguaje, aunque no documentada en la model card.
- Juego de rol y rol narrativo: el nombre del modelo incluye "RPG-GameMaster", lo que sugiere un ajuste específico para dirigir partidas de rol o narrativa interactiva. No hay documentación que lo confirme.
- Modo "uncensored": el nombre indica un ajuste orientado a reducir rechazos o censura en las respuestas, sujeto a las restricciones legales aplicables.
- Tool calling y function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo de pensamiento, visión, audio): no disponible. No se mencionan etiquetas think en la model card.

## Casos de uso

- Narración interactiva de partidas de rol: el sufijo "GameMaster" del nombre sugiere que el modelo está ajustado para dirigir escenarios de rol de mesa, describir tramas y gestionar PNJ. Sería el caso de uso principal si el ajuste cumple lo que indica el nombre.
- Generación de contenido creativo sin restricciones de estilo: los modelos etiquetados como "uncensored" se usan habitualmente para escritura creativa (ficción, guiones, worldbuilding) donde se desea menor tasa de rechazos. Conviene evaluar si el ajuste mantiene la calidad factual.
- Despliegue local en estación de trabajo: la disponibilidad de cuantizaciones desde Q2_K hasta f16 permite ejecutar el modelo en máquinas con diferentes presupuestos de VRAM usando llama.cpp o Ollama.
- Prototipado de aplicaciones conversacionales en local: si se confirma que el modelo mantiene instrucciones, podría servir como base para asistentes privados sin envío de datos a la nube.
- Evaluación comparativa de cuantizaciones: el repositorio sirve para estudiar la degradación de calidad entre Q2_K y f16 en un modelo de este tamaño, útil para investigadores de cuantización.
- Integración en pipelines de generación de texto offline: al ser GGUF, se puede incrustar en herramientas de línea de comandos o scripts de generación batch sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión. El repositorio ocupa 5,9 GB en total, lo que corresponde al conjunto de cuantizaciones y no al tamaño de una única variante. Sin conocer el número exacto de parámetros no se puede calcular la VRAM por cuantización.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada. El tamaño del repositorio sugiere que las cuantizaciones más bajas (Q2_K, Q3_K_S) podrían caber en GPUs de consumo con 16-24 GB, pero la model card advierte de no inferir el tamaño a partir del recuento de parámetros sin verificar.
- Opciones de despliegue: GGUF es compatible con llama.cpp, Ollama, LM Studio y servidores basados en llama.cpp. vLLM y TGI no consumen GGUF de forma nativa, por lo que requieren los pesos originales en formato safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: la información proporcionada no permite identificar modelos comparables con datos verificables (arquitectura, parámetros, contexto ni rendimiento).

## Limitaciones y advertencias

- Datos técnicos ausentes: no se documentan arquitectura, parámetros, contexto, idiomas ni licencia. Antes de usar en producción hay que consultar el repositorio original del modelo en la organización Provider.
- Licencia no disponible: no se puede confirmar si se permite uso comercial. Riesgo legal relevante para producción.
- Recuento de parámetros no verificado: la propia model card advierte explícitamente de que el alcance del recuento de parámetros no está verificado y que no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- Ajuste "uncensored": los modelos con este ajuste pueden producir contenido inapropiado, sesgado o problemático con mayor frecuencia. En producción se requiere moderación externa.
- Riesgo de alucinación: no evaluado; no hay benchmark ni evaluación de calidad publicada.
- Cuantizaciones agresivas: las variantes Q2_K y Q3_K_S pueden degradar sustancialmente la coherencia y la calidad del modelo. Para producción se recomienda Q4_K_M o superior.
- Contexto desconocido: no se ha documentado la ventana de contexto, por lo que no se puede garantizar el manejo de conversaciones largas.
- Repositorio sin adopción: 0 descargas y 0 likes en el momento de la consulta; sin validación de la comunidad.
- Creado y actualizado el 24 de diciembre de 2026: repositorio muy reciente, sin historial de mantenimiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-GGUF
- Modelo original: https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster
- Perfil del autor: https://huggingface.co/mradermacher
