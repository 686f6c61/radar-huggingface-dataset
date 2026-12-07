# Arshit1616/vultrix-multilabel-v2

## Resumen

Vultrix multilabel-v2 es un modelo de clasificación de texto especializado en la detección de vulnerabilidades en contratos inteligentes escritos en Solidity. Lo desarrolla Arshit1616 como parte de su proyecto personal Vultrix, un escáner local de contratos. Se trata de un fine-tuning de GraphCodeBERT, el modelo de Microsoft preentrenado sobre código con información de flujo de datos, y su tarea es estimar, para ocho tipos de vulnerabilidad, la probabilidad de que un contrato las contenga.

El modelo aborda un problema clásico en el ámbito de la seguridad blockchain: la revisión manual de contratos es costosa y los analizadores estáticos tradicionales generan muchos falsos positivos. Vultrix no intenta sustituir a un auditor, sino ofrecer una primera criba automática que señale los contratos sospechosos antes de una revisión humana. Cada etiqueta es una decisión binaria independiente (sigmoide), de modo que un contrato puede acumular varias vulnerabilidades o ninguna.

Técnicamente es un transformer encoder de 124,6 millones de parámetros con una ventana de 512 tokens, ampliada en la práctica mediante una estrategia de ventanas deslizantes de 510 tokens con agregación por máximo. Se entrenó sobre 35.533 contratos reales de Ethereum del dataset SmartBugs Wild y se publica bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (GraphCodeBERT, basado en RoBERTa) con atención de flujo de datos |
| Parametros totales | 124.651.784 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (ventana de 510 tokens + tokens especiales) |
| Tipos de cuantizacion | No disponible (pesos en fp32/fp16; compatible con cuantización estándar de PyTorch) |
| Idiomas soportados | Código (Solidity); no disponible para lenguaje natural |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de microsoft/graphcodebert-base, un transformer encoder de tipo RoBERTa que incorpora información de flujo de datos (data flow) además del texto del código y su estructura sintáctica. Sobre esa base se añade una cabeza de clasificación multi-etiqueta con activación sigmoide, de modo que cada una de las ocho etiquetas se predice de forma independiente. La ventana de contexto es de 512 tokens, insuficiente para muchos contratos, por lo que el autor define un procedimiento de inferencia por ventanas: se limpia el código (normalización de saltos de línea, eliminación de comentarios), se trocea en ventanas de 510 tokens, se puntúa cada ventana y se conserva la puntuación máxima por etiqueta.

El entrenamiento se realizó sobre el split de entrenamiento del dataset Arshit1616/vultrix-smartbugs-processed, excluyendo 138 contratos duplicados con validación y test. La función de pérdida es entropía cruzada binaria, con ponderación de las etiquetas raras (ratio negativos/positivos, acotado entre 1 y 10). Se usaron hasta 8 ventanas aleatorias por contrato y paso, AdamW con learning rate 2e-5, weight decay 0.01, warmup del 6 %, 3 épocas, tamaño de lote de 16 contratos, fp16 y checkpointing de gradientes, con semilla 42. La mejor época se seleccionó por macro-F1 de validación. El entrenamiento se ejecutó en 2 × NVIDIA T4 (Kaggle). Las etiquetas no provienen de auditoría humana, sino de la votación de al menos 2 de 9 herramientas automáticas de análisis, lo que introduce el sesgo y los falsos positivos de dichas herramientas en el propio modelo.

## Capacidades

- Clasificación multi-etiqueta de vulnerabilidades en contratos Solidity: ocho categorías (Other, access_control, arithmetic, denial_service, front_running, reentrancy, time_manipulation, unchecked_low_calls).
- Detección de reentrancy con F1 de 0,795 y de arithmetic con F1 de 0,846, las dos categorías con mejor rendimiento.
- Procesamiento de contratos de longitud arbitraria mediante ventanas de 510 tokens con agregación por máximo.
- Umbrales por etiqueta ajustados en validación para maximizar F1, incluidos en el repositorio (thresholds.json).
- Salida probabilística continua por etiqueta, lo que permite ajustar la sensibilidad del escáner según el caso de uso.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un clasificador.
- No tiene capacidades multimodales (visión, audio) ni modo de razonamiento explícito.

## Casos de uso

- Cribado previo en auditorías de smart contracts: el modelo puntúa un contrato y señala las categorías con probabilidad alta antes de que un auditor humano lo revise, reduciendo el tiempo dedicado a contratos limpios y priorizando los sospechosos.
- Integración en CI/CD para contratos Solidity: un pipeline puede ejecutar el modelo sobre cada commit y bloquear la fusión si alguna etiqueta supera su umbral, actuando como primera barrera automática de seguridad.
- Análisis de reentrancy en DeFi: es la categoría con mejor F1 (0,795) y la más crítica en protocolos con llamadas externas; el modelo puede marcar contratos con patrones de llamada externa antes de la actualización de estado.
- Detección de access control defectuoso: con un umbral de 0,75 y F1 de 0,667, sirve para señalar funciones sensibles sin restricciones de acceso en contratos heredados o de terceros.
- Monitorización de contratos desplegados en Ethereum: al ser un modelo pequeño (0,5 GB) y rápido en inferencia, puede ejecutarse sobre lotes de contratos descargados de la cadena para clasificar carteras o repositorios completos.
- Investigación y docencia en seguridad blockchain: permite estudiar la distribución de vulnerabilidades en el corpus SmartBugs y comparar patrones entre versiones de Solidity, con la salvedad de que las etiquetas reflejan herramientas automáticas, no auditoría humana.
- Filtrado de falsos positivos de analizadores estáticos: combinado con las 9 herramientas originales, el modelo puede priorizar las alertas que coinciden con sus predicciones de alta confianza.

## Benchmarks y rendimiento

Resultados sobre 4.459 contratos de test no vistos durante el entrenamiento. La línea base siempre predice la etiqueta más común (arithmetic).

| Etiqueta | Contratos con ella | Precision | Recall | F1 | F1 baseline |
|---|---|---|---|---|---|
| Other | 628 | 0,537 | 0,635 | 0,582 | 0,000 |
| access_control | 72 | 0,619 | 0,722 | 0,667 | 0,000 |
| arithmetic | 2.680 | 0,815 | 0,879 | 0,846 | 0,751 |
| denial_service | 282 | 0,710 | 0,780 | 0,743 | 0,000 |
| front_running | 117 | 0,518 | 0,487 | 0,502 | 0,000 |
| reentrancy | 545 | 0,841 | 0,754 | 0,795 | 0,000 |
| time_manipulation | 100 | 0,635 | 0,660 | 0,647 | 0,000 |
| unchecked_low_calls | 116 | 0,707 | 0,560 | 0,625 | 0,000 |
| Macro-F1 | | | | 0,676 | 0,094 |
| Micro-F1 | | 0,752 | 0,799 | 0,775 | 0,596 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 para los pesos (124,6 M de parámetros), con un pico de 1-2 GB al procesar ventanas en lote; en fp16 baja a unos 0,25 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una NVIDIA T4 es suficiente y fue la usada en entrenamiento. Una RTX 3060 o superior ofrece margen de sobra.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (PyTorch) con AutoModelForSequenceClassification, exportación a ONNX Runtime, TorchScript o integración en un backend Python (FastAPI). No es un modelo generativo, por lo que vLLM, llama.cpp u Ollama no son aplicables directamente; se puede servir con Text Embeddings Inference o un servidor propio.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño del modelo y la ventana de 512 tokens, la inferencia por ventana es del orden de milisegundos en GPU, pero el coste total depende del número de ventanas por contrato.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vultrix multilabel-v2 | 124,6 M | 512 tokens (ventanas) | Detección multi-etiqueta de vulnerabilidades Solidity | Apache-2.0 | Hugging Face |
| microsoft/graphcodebert-base | 124,6 M | 512 tokens | Representación de código (preentrenamiento) | MIT | Hugging Face |
| SmartBugs (herramientas estáticas) | No aplica | No aplica | Análisis estático de vulnerabilidades | Varía por herramienta | GitHub |
| CodeBERT base | 124,6 M | 512 tokens | Representación de código | MIT | Hugging Face |

La comparación directa con otros clasificadores de vulnerabilidades publicados no está disponible en la información proporcionada. Frente a las herramientas estáticas clásicas de SmartBugs, la ventaja de Vultrix es que aprende de la combinación de sus salidas y ofrece una puntuación probabilística única; la desventaja es que hereda sus sesgos y no localiza la línea del fallo.

## Limitaciones y advertencias

- Las etiquetas significan "al menos 2 de 9 herramientas automáticas marcaron esto", no una auditoría humana; el modelo aprende también los puntos ciegos y falsos positivos de esas herramientas.
- Los contratos de entrenamiento son mayoritariamente de 2019 y Solidity 0.4.x; el código moderno 0.8 es menos familiar, y el modelo puede seguir prediciendo "arithmetic" aunque Solidity 0.8 comprueba el desbordamiento por defecto.
- Las etiquetas más débiles son front_running (F1 0,502) y unchecked_low_calls (F1 0,625); sus predicciones deben tratarse con cautela.
- No indica la ubicación del problema: dice qué sospecha, no en qué línea.
- No es una auditoría de seguridad: un resultado limpio no prueba que un contrato sea seguro.
- La ventana de 512 tokens obliga a trocear y agregar por máximo, lo que puede perder relaciones entre fragmentos alejados del contrato.
- El modelo no genera explicaciones ni texto; solo devuelve probabilidades por etiqueta.
- Licencia Apache-2.0 para el modelo; el modelo base GraphCodeBERT es MIT y el dataset deriva de SmartBugs Wild, cuyas condiciones deben respetarse.
- No se han publicado datos de sesgo lingüístico ni de robustez frente a código ofuscado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arshit1616/vultrix-multilabel-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/Arshit1616/vultrix-smartbugs-processed
- Modelo base GraphCodeBERT: https://huggingface.co/microsoft/graphcodebert-base
- Repositorio CodeBERT de Microsoft: https://github.com/microsoft/CodeBERT
- Paper GraphCodeBERT (ICLR 2021): Guo et al., GraphCodeBERT: Pre-training Code Representations with Data Flow
- Dataset SmartBugs Wild: https://github.com/smartbugs/smartbugs-wild
- Proyecto Vultrix (web app, backend, entrenamiento): https://github.com/Arshit-Verma/Vultrix
