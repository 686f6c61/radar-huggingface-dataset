# ITLL/MiniCPM5-2B

## Resumen
MiniCPM5-2B es un modelo de lenguaje denso de 2.000 millones de parámetros desarrollado por OpenBMB (la ficha de Hugging Face está publicada bajo la cuenta ITLL). Se trata del segundo miembro de la familia MiniCPM5, tras MiniCPM5-1B, y reutiliza la misma receta de entrenamiento escalada a un tamaño mayor. Su objetivo declarado es el despliegue local, en dispositivo y en entornos con recursos limitados, manteniendo un rendimiento competitivo con modelos de la clase 4B.

El modelo se distribuye con licencia Apache 2.0, en formato safetensors y compatible con la librería transformers. Soporta inglés y chino, e incluye etiquetas específicas para contexto largo, tool calling y agentes. La model card lo presenta como estado del arte open source en la clase 2B dentro de su conjunto de comparación, con ventajas en código, matemáticas, comprensión de contexto largo, uso de herramientas y tareas agénticas.

Su relevancia actual radica en la combinación de tamaño reducido (2B), licencia permisiva y capacidades habitualmente reservadas a modelos más grandes, lo que lo hace candidato para inferencia en hardware de consumo, dispositivos edge y pipelines con restricciones de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia MiniCPM5, compatible con arquitectura llama) |
| Parametros totales | 2B (según denominación del modelo; recuento no verificado en la información disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (etiquetado como long-context, sin cifra concreta) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
MiniCPM5-2B es un transformer denso de 2B parámetros. La model card indica que escala la misma receta de entrenamiento empleada en MiniCPM5-1B, sin introducir cambios arquitectónicos destacados respecto a la serie. El tag "llama" sugiere compatibilidad con la arquitectura y las herramientas del ecosistema Llama, aunque la información disponible no detalla la configuración exacta de capas, cabezas de atención ni mecanismos de atención.

Los datos de entrenamiento provienen del conjunto UltraData de OpenBMB. La model card lista los siguientes datasets: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La presencia de datasets de SFT y RL sugiere fases de ajuste supervisado y refuerzo, incluyendo una fase específica para agentes (SFT-Agent) y otra de RL. No se especifica el número total de tokens de entrenamiento ni la composición porcentual del dataset. Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades
- Generación de texto conversacional en inglés y chino.
- Razonamiento de código, según la dimensión "Code Reasoning" de la comparativa de capacidades de la model card.
- Razonamiento matemático, respaldado por el dataset UltraData-Math.
- Seguimiento de instrucciones (instruction following).
- Conocimiento general.
- Comprensión de contexto largo (etiqueta long-context; longitud exacta no disponible).
- Uso de herramientas (tool calling / function calling), según la etiqueta tool-calling.
- Tareas agénticas y razonamiento multi-paso, respaldado por el dataset UltraData-SFT-Agent-2609.
- Despliegue en dispositivo y entornos edge (etiquetas on-device y edge-ai).
- Compatibilidad con text-generation-inference y endpoints compatibles.

## Casos de uso
- Asistente conversacional en dispositivo: el modelo, con 2B parámetros y licencia Apache 2.0, puede ejecutarse localmente en portátiles o dispositivos edge para conversaciones multi-turno en inglés y chino sin depender de la nube.
- Agente con tool calling en flujos automatizados: la etiqueta tool-calling y el dataset UltraData-SFT-Agent-2609 lo orientan a invocar funciones externas (APIs, consultas a bases de datos) en pipelines de automatización.
- Generación y asistencia de código en entornos con recursos limitados: su dimensión de razonamiento de código permite integrarlo en editores o asistentes locales donde no cabe un modelo de mayor tamaño.
- Resolución de problemas matemáticos en aplicaciones educativas: el entrenamiento con UltraData-Math lo hace adecuado para tutores o correctores automáticos de ejercicios.
- Procesamiento de documentos largos: la capacidad de contexto largo permite resumir o extraer información de documentos extensos, aunque la longitud exacta de ventana no está publicada.
- Despliegue en endpoints compatibles con TGI: al ser compatible con text-generation-inference y endpoints estándar, puede servirse en infraestructura propia con APIs compatibles con OpenAI.
- Prototipado rápido de aplicaciones de IA: su tamaño reducido y su licencia permisiva facilitan pruebas y desarrollo sin costes de licencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks numéricos en la información disponible. La model card incluye un gráfico radar comparativo de capacidades (Code Reasoning, Math Reasoning, Instruction Following, General Knowledge, Long Context, Tool Use) frente a modelos de la clase 4B, pero no se proporcionan valores concretos ni nombres de los modelos comparados en el texto disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa no verificada, un modelo denso de 2B en precisión completa (fp16/bf16) requiere aproximadamente 4-5 GB de VRAM solo para pesos, más memoria para el contexto; las cifras exactas dependen de la cuantización y no están publicadas.
- GPU recomendadas: no disponible. Por su tamaño, cabría esperar compatibilidad con GPUs de consumo, pero la información no especifica modelos concretos.
- Cabe en GPU de consumo: no confirmado explícitamente en la información disponible; el etiquetado on-device y edge-ai sugiere que sí, pero sin datos de VRAM verificados.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta), endpoints compatibles con OpenAI. No se mencionan llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM5-2B | 2B (denso) | No disponible | Apache 2.0 | Hugging Face (ITLL/MiniCPM5-2B) |
| MiniCPM5-1B | 1B (denso) | No disponible | No disponible en la información | Hugging Face (openbmb/MiniCPM5-1B) |
| Modelos de la clase 4B | 4B | No disponible | No disponible | No disponible |

La model card afirma que MiniCPM5-2B es estado del arte open source en la clase 2B dentro de su conjunto de comparación y competitivo con modelos de 4B, pero no se detallan los modelos concretos ni los valores de los benchmarks. No se dispone de datos suficientes para una comparativa numérica con alternativas específicas.

## Limitaciones y advertencias
- Idiomas: solo se declaran inglés y chino; el rendimiento en castellano u otros idiomas no está garantizado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no documentado en la model card; como todo modelo generativo, existe riesgo, pero no hay datos específicos.
- Longitud de contexto: se etiqueta como long-context, pero no se publica la cifra exacta, lo que dificulta planificar despliegues con documentos extensos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar los términos de los datasets de entrenamiento (UltraData) si se requiere trazabilidad completa.
- Recuento de parámetros no verificado: la información de Hugging Face advierte que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Datos de benchmarks ausentes: no hay resultados numéricos publicados en la información disponible, por lo que las afirmaciones de SOTA no pueden verificarse con cifras.
- Fecha de creación de la ficha: 2026-12-20, con 0 descargas y 0 likes en el momento de la consulta, lo que indica una publicación reciente o poco difundida bajo la cuenta ITLL.

## Enlaces
- Hugging Face: https://huggingface.co/ITLL/MiniCPM5-2B
- MiniCPM5-1B: https://huggingface.co/openbmb/MiniCPM5-1B
- MiniCPM Tech Report (arXiv): https://arxiv.org/pdf/2506.07900
- MiniCPM Wiki (chino): https://openbmb.cn/docs/
- GitHub Repo: https://github.com/OpenBMB/MiniCPM
- UltraData: https://ultradata.openbmb.cn/
- Online Demo: https://huggingface.co/spaces/openbmb/MiniCPM5-2B-Demo
- README en chino: https://huggingface.co/openbmb/MiniCPM5-2B/blob/main/README-cn.md
