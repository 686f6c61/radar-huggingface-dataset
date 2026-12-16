# GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA-GGUF

## Resumen

GLM-5.3-Flash-Abliterated-LoRA-GGUF es un derivado comunitario no oficial del modelo zai-org/GLM-5.3-Flash, publicado por GCSA-AiLab. Se trata de un paquete de adaptadores LoRA de rango 1 en formato GGUF (dos variantes, V1 y V2) diseñados para modificar el comportamiento de rechazo del modelo base, una técnica conocida como abliteration. No contiene pesos completos: requiere descargar por separado el modelo base GLM-5.3-Flash.

El modelo base, desarrollado por Z.ai (Zhipu), es el primer GLM-5 entrenado de forma nativa en múltiples modalidades (texto, imagen y vídeo) y emplea una arquitectura MoE con 320.000 millones de parámetros totales y 18.000 millones activos por token, con una ventana de contexto de hasta 1.048.576 tokens. Este derivado es relevante para investigadores que quieran estudiar cómo la edición selectiva de capas afecta a las respuestas del modelo, comparando base, V1 y V2 con el mismo prompt y configuración de muestreo.

La licencia declarada es MIT, heredada del modelo base. El repositorio ocupa 0,6 GB y acumula 2.234 descargas y 4 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE sobre transformer con atención dispersa y lineal (modelo base); adaptadores LoRA de rango 1 |
| Parametros totales | 320B (modelo base); adaptador V1: 143.927.296; adaptador V2: 138.618.880 |
| Parametros activos | 18B por token (modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens (configuración original del modelo base) |
| Tipos de cuantizacion | GGUF (los archivos distribuidos son adaptadores GGUF); cuantizaciones del base no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (adaptadores LoRA); pesos del base no incluidos |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash tiene 45 capas y cada capa MoE selecciona 8 de 288 expertos enrutados más un experto compartido. Emplea atención dispersa y lineal para reducir el coste computacional en entradas largas. El preentrenamiento utilizó aproximadamente 30 billones (trillions) de tokens multimodales, y ofrece tres niveles de esfuerzo de razonamiento. La entrada admite texto, imágenes y vídeo, con salida en texto.

Este repositorio no reentrena el modelo: contiene dos adaptadores LoRA de rango 1 (PEFT LoRA) que ajustan el comportamiento de rechazo. La diferencia entre V1 y V2 reside en la distribución de las capas editadas. No se proporcionan detalles sobre el dataset, el procedimiento de abliteration ni si se aplicó RLHF o DPO en el base.

## Capacidades

- Generación de texto, razonamiento y planificación de secuencias de llamadas a herramientas (tool calling) sobre el modelo base.
- Comprensión multimodal de entrada: texto, imágenes y vídeo (capacidad del base, no del adaptador).
- Tres niveles de esfuerzo de razonamiento configurables en el base.
- Modificación experimental del comportamiento de rechazo mediante los adaptadores V1 y V2.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no se detalla explícitamente en la información disponible.

## Casos de uso

- Investigación sobre seguridad y alineamiento: comparar las respuestas del modelo base frente a V1 y V2 con prompts y parámetros de muestreo fijos para medir qué información se preserva y cómo cambia la tasa de rechazo.
- Evaluación de robustez de salvaguardas: usar los adaptadores en un entorno controlado para estudiar qué capas contribuyen al comportamiento de rechazo y diseñar mecanismos de mitigación.
- Análisis de derivas de comportamiento en modelos abliterated: documentar diferencias cualitativas y cuantitativas entre versiones del adaptador para publicaciones técnicas.
- Experimentación con LoRA de rango bajo: servir como caso práctico de cómo un adaptador de rango 1 (≈140M de parámetros) puede alterar un comportamiento específico en un modelo de 320B.
- Benchmarking de pipelines de inferencia GGUF: probar la carga y ejecución de adaptadores GGUF junto con el modelo base en herramientas compatibles.
- Docencia y formación en IA: ilustrar el concepto de abliteration y sus riesgos en un entorno de laboratorio con supervisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio solo contiene adaptadores (0,6 GB); la VRAM depende del modelo base de 320B con 18B activos y de la cuantización elegida, datos no proporcionados.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; un modelo base de 320B no es viable en GPU de consumo en precisión completa sin cuantización agresiva, pero no se aportan cifras.
- Opciones de despliegue: formato GGUF, compatible con herramientas que soporten GGUF y LoRA (por ejemplo llama.cpp u Ollama); no se confirman versiones ni soporte oficial.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| GLM-5.3-Flash (base) | 320B totales / 18B activos | 1.048.576 tokens | MIT | Modelo oficial multimodal de Z.ai; sin modificación de rechazo |
| GLM-5.3-Flash-Abliterated-LoRA-GGUF (V1/V2) | Adaptadores de ≈140M sobre el base | Heredado del base | MIT | Derivado comunitario no oficial; solo adaptadores |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No se dispone de datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Los adaptadores modifican experimentalmente el comportamiento de rechazo y pueden alterar las salvaguardas del modelo base; hay que validar las salidas y las medidas de seguridad antes de usarlo.
- Es un derivado comunitario no oficial: no está respaldado por Z.ai y puede introducir regresiones no documentadas.
- No incluye pesos del modelo base; es imprescindible disponer de zai-org/GLM-5.3-Flash compatible.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; deben evaluarse empíricamente.
- Idiomas soportados no especificados.
- La licencia MIT debe respetarse junto con los términos del modelo base.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Uso comercial: permitido por MIT, pero sujeto a los términos del base y a la legislación aplicable; el uso de variantes abliterated puede entrar en conflicto con políticas de proveedores o requisitos regulatorios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Configuración oficial del base: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/config.json
- Documentación de Z.ai: https://docs.z.ai/guides/vlm/glm-5.3-flash
- Guía en inglés: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA-GGUF/blob/main/docs/en.md
- Detalles técnicos (inglés): https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA-GGUF/blob/main/docs/technical-en.md
- Adaptador V1: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA-GGUF/blob/main/GLM-5.3-Flash-Ablitered-LoRA-v1.gguf
- Adaptador V2: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA-GGUF/blob/main/GLM-5.3-Flash-Ablitered2-LoRA-v2.gguf
- Licencia del base: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/LICENSE
