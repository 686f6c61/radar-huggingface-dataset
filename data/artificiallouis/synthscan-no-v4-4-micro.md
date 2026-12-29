# artificiallouis/SYNTHSCAN-NO-v4.4-Micro

## Resumen

SYNTHSCAN-NO-v4.4-Micro es un clasificador de texto en noruego (bokmål y nynorsk) afinado a partir de XLM-RoBERTa-large y orientado a la detección de texto generado por IA en contexto de investigación. Lo publica el usuario artificiallouis el 26 de diciembre de 2026 y se distribuye con acceso restringido (gated) bajo la licencia personalizada synthscan-research.

El modelo parte de los pesos preentrenados de FacebookAI/xlm-roberta-large (la arquitectura transformer encoder de ~560 M de parámetros) y se ajusta sobre datos derivados de HuggingFaceFW/fineweb-2, según las etiquetas de la model card. La etiqueta "flagship" y el sufijo "Micro" indican una familia de variantes de distinto tamaño dentro del mismo proyecto SYNTHSCAN, aunque no se especifican detalles adicionales de la línea.

Su relevancia radica en cubrir un nicho poco atendido: la detección de texto sintético en lenguas escandinavias minoritarias (nb y nn), donde la mayoría de los detectores disponibles solo cubren inglés. El repositorio ocupa 0,5 GB, se publica en formato safetensors y declara compatibilidad con PyTorch y MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-large afinado) |
| Parametros totales | No disponible en la ficha; el modelo base XLM-RoBERTa-large tiene ~560 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors; librería MLX) |
| Idiomas soportados | Noruego bokmål (nb) y nynorsk (nn) |
| Licencia | synthscan-research (licencia personalizada, acceso restringido) |
| Formato de pesos | safetensors (repo de 0,5 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado de FacebookAI/xlm-roberta-large, un transformer encoder multilingüe basado en RoBERTa, para la tarea de clasificación de texto (pipeline `text-classification`). La tarea declarada en las etiquetas es `ai-text-detection`, es decir, distinguir texto humano de texto generado por IA en noruego.

Las etiquetas del repositorio apuntan a HuggingFaceFW/fineweb-2 como fuente de datos y a una librería de ejecución MLX, lo que sugiere que el desarrollador validó la inferencia en hardware Apple Silicon. No se han publicado el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco consta información sobre técnicas de mitigación de sesgos o calibración de probabilidades.

## Capacidades

- Clasificación binaria (humano vs. IA) de texto en noruego bokmål y nynorsk.
- Detección de texto sintético en contenido generado por modelos de lenguaje.
- Inferencia en dos entornos declarados: PyTorch y MLX (Apple Silicon).
- Procesamiento de textos largos sujeto a la ventana de contexto de XLM-RoBERTa-large (no especificada en la ficha).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni modo de pensamiento.

## Casos de uso

- Moderación de contenidos en plataformas noruegas: filtrar respuestas de usuarios generadas con chatbots antes de publicarse, usando un clasificador ligero y de baja latencia frente a soluciones generativas.
- Verificación de trabajos académicos: señalar posibles fragmentos generados por IA en ensayos en bokmål o nynorsk, como paso previo a la revisión humana.
- Auditoría editorial en medios: etiquetar automáticamente artículos o comentarios sospechosos de ser sintéticos en un flujo editorial noruego.
- Detección de spam y astroturfing en foros: clasificar grandes volúmenes de publicaciones para identificar bots de contenido.
- Investigación en lingüística computacional: generar estadísticas de prevalencia de texto sintético en corpus noruegos (por ejemplo, fineweb-2) para estudios de distribución.
- Validación de generadores propios: evaluar, con un detector externo, la calidad de datasets sintéticos en noruego generados por el equipo antes de usarlos para entrenar otros modelos.
- Cumplimiento normativo europeo: documentar medidas de detección de contenido sintético en plataformas sujetas al reglamento de IA de la UE, en un idioma que los detectores multilingües genéricos cubren mal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un encoder de ~560 M de parámetros (base XLM-RoBERTa-large), la inferencia en FP16 requiere aproximadamente 1,2-1,5 GB de VRAM; en cuantización INT8, en torno a 0,6-0,8 GB. Estas cifras son estimaciones a partir del modelo base, no datos declarados por el autor.
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 sobran para esta carga. También es viable en CPU.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU de consumo con ≥4 GB de VRAM.
- Opciones de despliegue: la ficha declara librería MLX (Apple Silicon); por su formato safetensors y su pipeline de text-classification, también puede cargarse con PyTorch y, presumiblemente, con servidores de inferencia estándar (TGI, vLLM) o convertirse a ONNX/llama.cpp; estos extremos no están documentados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SYNTHSCAN-NO-v4.4-Micro | ~560 M (base) | No disponible | Detección IA en nb/nn | synthscan-research (gated) | HF, acceso restringido |
| XLM-RoBERTa-large | ~560 M | 512 tokens | Clasificación multilingüe general | MIT (en la práctica, según ficha de FacebookAI) | Pública |
| Detectores tipo RoBERTa-base de detección de IA (uso común) | ~125 M | 512 tokens | Detección IA (generalmente inglés) | Varía | Pública |

La ventaja específica de SYNTHSCAN-NO-v4.4-Micro es el cubrimiento del noruego (nb/nn), idioma escasamente representado en detectores de texto sintético. La contrapartida es la licencia de investigación y el acceso restringido, que penalizan la adopción en productos comerciales.

## Limitaciones y advertencias

- Licencia synthscan-research: restringe el uso comercial; no se especifican en la ficha las condiciones exactas para investigación ni redistribución.
- Acceso restringido (gated): requiere solicitar y aceptar condiciones en Hugging Face; no es un modelo "descárgalo y usa".
- Cobertura idiomática limitada: solo nb y nn; su rendimiento fuera del noruego no está garantizado.
- Sin benchmarks publicados: no hay métricas de precisión, FPR/FNR ni calibración; no es recomendable desplegarlo en producción sin evaluación propia.
- Riesgo de alucinación / falsos positivos: en un clasificador, se traduce en etiquetar texto humano como sintético; en producción esto puede penalizar injustamente a usuarios.
- Sesgos desconocidos: no hay información sobre composición del dataset de entrenamiento ni sobre sesgos demográficos o de estilo.
- Desactualización: los detectores de texto IA se degradan frente a modelos generativos más nuevos; no consta estrategia de actualización.
- Repositorio reciente y sin tracción: 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de calidad.
- La longitud de contexto no se documenta; textos largos pueden truncarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artificiallouis/SYNTHSCAN-NO-v4.4-Micro
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Dataset de referencia: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
