# Ambarella/LFM2.5-VL

## Resumen

LFM2.5-VL es la familia de modelos de vision-lenguaje compactos de Liquid AI, distribuida en este repositorio por Ambarella con pesos adaptados para sus chips de borde (CV72, CV75, N1-655, X7 y CV7). Combina el backbone de lenguaje híbrido convolución-atención de la familia LFM2 con un codificador visual SigLIP2 NaFlex, y está pensada para inferencia multimodal en dispositivos con recursos muy limitados.

La familia incluye dos variantes: LFM2.5-VL-450M (backbone LFM2.5-350M de 350M de parámetros más un SigLIP2 NaFlex de 86M) y LFM2.5-VL-1.6B (LFM2.5-1.2B-Base más un SigLIP2 NaFlex de 400M). Ambas procesan imágenes de hasta 512×512 píxeles y emplean asignación dinámica de tokens de imagen, lo que permite ajustar el coste computacional según la complejidad visual de la entrada.

Su relevancia radica en que ofrece comprensión visual y flujos agénticos ligeros en un rango de tamaño que va de los 450M a los 1.6B de parámetros, con soporte multilingüe y una referencia técnica publicada (LFM2 Technical Report, arXiv:2511.23404). Este repositorio no contiene los pesos originales de Liquid AI, sino artefactos empaquetados para el runtime Cooper de Ambarella.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida convolución-atención (backbone LFM2) + codificador visual SigLIP2 NaFlex |
| Parametros totales | 450M (variante 450M: 350M LM + 86M vision) / 1.6B (variante 1.6B: 1.2B LM + 400M vision) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Multilingüe (lista de idiomas no disponible) |
| Licencia | No disponible |
| Formato de pesos | PyTorch; artefactos .tar.gz específicos por dispositivo (CV72, CV75, N1-655, X7, CV7) |
| Resolucion de imagen | 512×512 |
| Tamano del repositorio | 7.2 GB |

## Arquitectura y entrenamiento

La arquitectura combina un modelo de lenguaje LFM2 de Liquid AI —descrito en el informe técnico como híbrido de convolución y atención— con un codificador visual SigLIP2 NaFlex. La variante 450M empareja el backbone LFM2.5-350M con un codificador de 86M de parámetros; la variante 1.6B empareja LFM2.5-1.2B-Base con un codificador de 400M. Ambas trabajan a una resolución nativa de 512×512 e incorporan asignación dinámica de tokens de imagen, un mecanismo que ajusta el número de tokens visuales en función de la entrada para reducir el coste de inferencia.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La referencia técnica disponible es el LFM2 Technical Report (arXiv:2511.23404), que cubre la familia LFM2 pero no necesariamente los detalles específicos del entrenamiento multimodal de LFM2.5-VL. La implementación de referencia se encuentra en el repositorio de transformers de Hugging Face, bajo el modelo `lfm2`.

## Capacidades

- Comprensión de imágenes y respuesta a instrucciones multimodales (image understanding e instruction following).
- Procesamiento nativo de imágenes de hasta 512×512 píxeles.
- Asignación dinámica de tokens de imagen para controlar el coste computacional.
- Flujos agénticos ligeros (lightweight agentic workflows) según la model card.
- Soporte multilingüe.
- Diseño orientado a dispositivos de borde y embebidos.
- No se menciona soporte explícito de tool calling ni de modo de razonamiento extendido en la información disponible.

## Casos de uso

- Inspección visual en cámaras de borde: el modelo puede ejecutarse en chips Ambarella (CV72, CV75, N1-655, X7, CV7) para describir escenas o detectar condiciones relevantes en imágenes de 512×512 sin salir del dispositivo, lo que es adecuado por su tamaño de 450M o 1.6B parámetros y su bajo consumo.
- Asistentes de accesibilidad en dispositivos portátiles: la variante 450M puede describir imágenes capturadas por una cámara y responder preguntas en varios idiomas, aprovechando su huella reducida para ejecutarse en hardware embebido.
- Automatización de tareas de inventario o control de calidad: con instrucciones en lenguaje natural, el modelo puede clasificar o describir productos en imágenes fijas, integrándose en pipelines de visión por computador existentes en el borde.
- Análisis documental ligero: extracción de información de capturas o documentos escaneados a 512×512 en entornos sin conectividad, usando la variante 1.6B para mayor capacidad de razonamiento visual.
- Flujos agénticos de borde: la model card menciona soporte para flujos agénticos ligeros, aplicables a asistentes que alternan percepción visual y acciones simples en dispositivos con restricciones de memoria.
- Prototipado de aplicaciones multimodales en el runtime Cooper: los artefactos .tar.gz permiten desplegar directamente en el SDK de Ambarella (Cooper SDK 3.0.0 con Shepherd 1.6.14) para validar casos de uso antes de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa por tamaño, un modelo de 450M en precisión FP16 ocuparía del orden de 1 GB de pesos, y uno de 1.6B del orden de 3-4 GB, pero la model card no confirma precisiones ni cuantizaciones soportadas.
- GPU recomendadas: no disponible. El repositorio está orientado a chips de borde de Ambarella (CV72, CV75, N1-655, X7, CV7) mediante el runtime Cooper, no a GPUs de centro de datos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: implementación de referencia en transformers (`lfm2`); artefactos específicos para Cooper SDK 3.0.0 + Shepherd 1.6.14 y Cooper Foundry 3.0 + Shepherd 1.6.14. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM2.5-VL-450M (este repo) | 450M (350M LM + 86M vision) | No disponible | No disponible | Pesos para chips Ambarella en este repo; pesos originales en LiquidAI/LFM2.5-VL-450M |
| LFM2.5-VL-1.6B (este repo) | 1.6B (1.2B LM + 400M vision) | No disponible | No disponible | Pesos para chips Ambarella en este repo; pesos originales en LiquidAI/LFM2.5-VL-1.6B |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de licencia que permitan una comparación cuantitativa fiable con otros modelos de visión-lenguaje compactos.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia en el repositorio original de Liquid AI antes de desplegar en producción.
- Resolución limitada a 512×512: las imágenes de mayor tamaño requerirán redimensionado, lo que puede degradar la precisión en tareas que dependan de detalles finos.
- Longitud de contexto no disponible: no se puede planificar el uso en conversaciones multi-turno largas sin consultar la documentación del modelo base.
- Este repositorio contiene artefactos empaquetados para chips Ambarella y el runtime Cooper; no es un repositorio de pesos genéricos para GPU. Para uso en transformers conviene acudir a los pesos originales de LiquidAI.
- Riesgo de alucinación inherente a modelos de lenguaje compactos: la variante 450M tiene una capacidad de razonamiento limitada y puede producir descripciones imprecisas en escenas complejas.
- No se documentan sesgos conocidos ni datos de evaluación de seguridad en la información disponible.
- El repositorio tiene muy pocas descargas (25) y ningún like en el momento de la consulta, lo que sugiere un uso limitado y poca validación comunitaria.
- No se especifican cuantizaciones soportadas ni precisión numérica de los artefactos, lo que dificulta estimar requisitos de memoria reales.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/Ambarella/LFM2.5-VL
- Pesos originales LFM2.5-VL-450M: https://huggingface.co/LiquidAI/LFM2.5-VL-450M
- Pesos originales LFM2.5-VL-1.6B: https://huggingface.co/LiquidAI/LFM2.5-VL-1.6B
- Informe técnico LFM2 (arXiv:2511.23404): https://arxiv.org/abs/2511.23404
- Implementación de referencia en transformers: https://github.com/huggingface/transformers/tree/main/src/transformers/models/lfm2
- Cooper Shepherd: https://github.com/Ambarella-Inc/cooper-shepherd
- Artefactos por dispositivo: cv72_lfm_2.5_vl_450M.tar.gz, cv75_lfm_2.5_vl_450M.tar.gz, n1-655_lfm_2.5_vl_1.6B.tar.gz, x7_lfm_2.5_vl_1.6B.tar.gz y cv7_lfm_2.5_vl_1.6B.tar.gz, disponibles en la raíz del repositorio de Hugging Face.
