# fesfes1/MiniCPM5-2B

## Resumen

MiniCPM5-2B es un modelo de lenguaje denso de 2.000 millones de parámetros desarrollado por el equipo OpenBMB, segundo miembro de la serie MiniCPM5 tras MiniCPM5-1B. Se trata de un transformer denso entrenado con la misma receta que su predecesor, orientado a despliegue local, en dispositivo y en entornos con recursos limitados, con el objetivo declarado de alcanzar el estado del arte en la categoría de 2B de código abierto.

El modelo se distribuye bajo licencia Apache 2.0 y está pensado para tareas de generación de texto, razonamiento de código y matemáticas, comprensión de contexto largo, uso de herramientas (tool calling) y flujos agénticos. La model card lo posiciona como competitivo frente a modelos de la clase 4B en su conjunto, con ventajas específicas en código, matemáticas, contexto largo, uso de herramientas y tareas agénticas.

La relevancia actual del modelo radica en su combinación de tamaño reducido (apto para GPUs de consumo y hardware edge) con capacidades habitualmente reservadas a modelos más grandes, como tool calling y contexto largo. La ficha se basa en la información pública disponible en Hugging Face; varios datos técnicos no están detallados en la model card y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Llama, según el tag `llama`) |
| Parametros totales | 2B (según la denominación del modelo; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el modelo está etiquetado como `long-context`, sin cifra publicada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) y chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

MiniCPM5-2B es un transformer denso de 2B parámetros, etiquetado en Hugging Face con la arquitectura `llama` y compatible con la librería `transformers` y con `text-generation-inference`. La model card indica que escala la misma receta de entrenamiento empleada en MiniCPM5-1B, sin detallar innovaciones arquitectónicas específicas (no se mencionan mecanismos de atención lineal, decodificación especulativa ni arquitecturas híbridas).

Los datos de entrenamiento se apoyan en el conjunto de datasets UltraData de OpenBMB, según las etiquetas de la model card: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La presencia de datasets de SFT y RL sugiere etapas de ajuste supervisado y aprendizaje por refuerzo, aunque la model card no detalla el número de tokens, la composición exacta del dataset ni el uso de técnicas concretas como RLHF o DPO. Tampoco se especifica la longitud de contexto durante el entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento de código y matemáticas, con ventajas declaradas frente a modelos de tamaño comparable.
- Comprensión de contexto largo (etiqueta `long-context`), sin cifra de ventana publicada.
- Tool calling / function calling, con ventajas declaradas en uso de herramientas.
- Tareas agénticas y razonamiento multi-paso (etiqueta `tool-calling` y datasets de agente).
- Despliegue en dispositivo y edge (`on-device`, `edge-ai`).
- Seguimiento de instrucciones (dimensión evaluada en el radar de capacidades de la model card).
- No se mencionan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Asistencia de código en local: el modelo puede integrarse en editores o pipelines de CI/CD para autocompletado, generación de tests y revisión de código, aprovechando su rendimiento declarado en razonamiento de código y su tamaño de 2B, que permite ejecución en portátiles y estaciones de trabajo sin GPU de datacenter.
- Agentes con uso de herramientas: gracias al soporte de tool calling y a los datasets de agente empleados en el entrenamiento, puede orquestar llamadas a APIs, consultas a bases de datos o ejecución de comandos en flujos multi-paso.
- Atención al cliente automatizada: su ventana de contexto largo (sin cifra publicada) y su naturaleza conversacional permiten gestionar diálogos multi-turno con historial extenso en inglés y chino.
- Análisis de documentos largos: la etiqueta `long-context` lo hace adecuado para resumen, extracción de información y preguntas sobre documentos extensos en despliegues con recursos limitados.
- Razonamiento matemático asistido: resolución de problemas paso a paso y verificación de cálculos en entornos educativos o de análisis, aprovechando su rendimiento declarado en matemáticas.
- Inferencia en edge y dispositivos: despliegue en hardware con poca memoria (Raspberry Pi, mini-PC, móviles con aceleración) para asistentes offline o procesamiento de texto en local sin conexión.
- Prototipado rápido de aplicaciones LLM: su licencia Apache 2.0 y su compatibilidad con `transformers` y `text-generation-inference` facilitan la integración en entornos de desarrollo y pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye un radar de capacidades comparativo (Code Reasoning, Math Reasoning, Instruction Following, General Knowledge, Long Context, Tool Use) frente a modelos de la clase 4B, pero los valores numéricos no están presentes en el texto extraído y no se reproducen aquí.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo denso de 2B, la inferencia en FP16 requiere aproximadamente 4-5 GB de VRAM, y en cuantización de 4 bits alrededor de 1,5-2 GB, pero estas cifras son estimaciones generales y no datos publicados del modelo.
- GPU recomendadas: no disponible. Por tamaño, el modelo es apto para GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 y para aceleradores edge; no se especifican recomendaciones oficiales.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 6 GB o más en FP16 y en GPUs de 4 GB con cuantización, aunque no hay datos oficiales confirmados.
- Opciones de despliegue: `transformers`, `text-generation-inference` (TGI) y endpoints compatibles, según las etiquetas de Hugging Face. No se mencionan explícitamente vLLM, llama.cpp ni Ollama, aunque el formato `llama` y los pesos safetensors son compatibles con conversiones habituales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM5-2B | 2B (denso) | No disponible | Apache 2.0 | Hugging Face (`fesfes1/MiniCPM5-2B`) |
| MiniCPM5-1B | 1B (denso) | No disponible | No disponible | Hugging Face (`openbmb/MiniCPM5-1B`) |
| Modelos de la clase 4B | ~4B | No disponible | Variable | No especificados en la model card |

La model card afirma que MiniCPM5-2B alcanza el estado del arte en la clase 2B de código abierto y que es competitivo con modelos de 4B en conjunto, con ventajas en código, matemáticas, contexto largo, uso de herramientas y tareas agénticas. No se proporcionan nombres concretos ni cifras de los modelos comparados en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card.
- Riesgo de alucinación: no se cuantifica; como todo LLM de 2B, el riesgo de alucinación es relevante en tareas de conocimiento general y debe mitigarse con verificación externa.
- Limitaciones de idioma: solo se declaran inglés y chino; el rendimiento en castellano u otros idiomas no está garantizado.
- Limitaciones de contexto: aunque el modelo está etiquetado como `long-context`, no se publica la longitud máxima de contexto, por lo que no se puede planificar su uso en producción sin verificación empírica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información disponible.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor del repositorio (`fesfes1`) no coincide con la organización OpenBMB, por lo que conviene verificar la procedencia de los pesos frente al repositorio oficial `openbmb/MiniCPM5-2B`. El recuento de parámetros no está verificado y el tamaño del repo (5,0 GB) es superior al esperado para pesos de 2B en FP16, lo que sugiere posibles pesos en mayor precisión o ficheros adicionales.
- No se documentan medidas de seguridad, filtros de contenido ni evaluaciones de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/fesfes1/MiniCPM5-2B
- Repositorio oficial de referencia: https://huggingface.co/openbmb/MiniCPM5-2B
- MiniCPM5-1B: https://huggingface.co/openbmb/MiniCPM5-1B
- MiniCPM Tech Report (arXiv): https://arxiv.org/pdf/2506.07900
- MiniCPM Wiki (chino): https://openbmb.cn/docs/
- GitHub Repo: https://github.com/OpenBMB/MiniCPM
- UltraData: https://ultradata.openbmb.cn/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-2B-Demo
