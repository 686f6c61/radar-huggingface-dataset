# mradermacher/ting-9b-i1-GGUF

## Resumen

Ting-9b-i1-GGUF es una recopilación de cuantizaciones GGUF del modelo Ting-9b, publicada por el usuario mradermacher. El modelo original, desarrollado por birgermoell, es un transformer denso de 9.094.607.872 parámetros (aproximadamente 9,1 mil millones) orientado a razonamiento, uso de herramientas (tool use) y function calling, con etiquetas que lo identifican como parte del ecosistema OpenEuroLLM y con un enfoque especial en sueco. Esta versión GGUF permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

La relevancia de esta ficha radica en que las cuantizaciones GGUF son la vía práctica para desplegar modelos de 9B en GPUs de consumo y en CPU, algo crítico para desarrolladores que quieren evaluar el modelo sin infraestructura de datacenter. El repositorio incluye cuantizaciones con imatrix (importancia matrix) generadas por mradermacher, lo que mejora la calidad respecto a cuantizaciones estáticas equivalentes en tamaño.

No se dispone de información detallada sobre la arquitectura interna, los datos de entrenamiento ni los benchmarks del modelo base en la información proporcionada; esta ficha se limita a los datos verificables del repositorio y de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (detalles no disponibles) |
| Parametros totales | 9.094.607.872 (~9,1B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (con imatrix) |
| Idiomas soportados | sv, en, de, fr, es, it, pt, nl, da, fi, pl, cs, el, uk, ro |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Ting-9b más allá de su naturaleza transformer densa con 9.094.607.872 parámetros. Las etiquetas de la model card indican que el modelo está orientado a razonamiento, tool use y function calling, y que forma parte del proyecto OpenEuroLLM, una iniciativa europea de modelos de lenguaje abiertos. El modelo base es birgermoell/ting-9b y esta versión es una cuantización del mismo, no un modelo entrenado de nuevo.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card del cuantizador no incluye información sobre innovaciones técnicas como decodificación especulativa o atención lineal. Las cuantizaciones se generaron con imatrix, un método que calcula la importancia de cada tensor para preservar mejor la calidad en tamaños reducidos.

## Capacidades

- Generación de texto conversacional en 15 idiomas europeos (sueco, inglés, alemán, francés, español, italiano, portugués, neerlandés, danés, finés, polaco, checo, griego, ucraniano y rumano).
- Razonamiento (etiqueta "reasoning" en la model card).
- Uso de herramientas y function calling (etiquetas "tool-use" y "function-calling").
- Capacidad de agentes y razonamiento multi-paso, derivada de las etiquetas de tool use.
- Enfoque especial en sueco (etiqueta "swedish" y "openeurollm").
- Modo de investigación/preview (etiqueta "research-preview"), lo que sugiere que no es una versión final de producción.

## Casos de uso

- Asistencia conversacional en sueco: el modelo está etiquetado específicamente para sueco y forma parte de OpenEuroLLM, por lo que es adecuado para atención al cliente y chatbots en ese idioma, con la ventaja de que las cuantizaciones Q4_K_M (5,8 GB) caben en GPUs de consumo.
- Function calling en pipelines de automatización: la etiqueta "function-calling" indica que el modelo puede invocar herramientas, lo que permite integrarlo en flujos de trabajo que consultan APIs o bases de datos, ejecutando la inferencia localmente con llama.cpp.
- Razonamiento multi-paso en entornos con recursos limitados: al ser un modelo de 9B cuantizado a IQ4_XS (5,3 GB), se puede desplegar en una RTX 3060 de 12 GB o incluso en CPU con 8-16 GB de RAM, lo que lo hace viable para prototipos de agentes en local.
- Procesamiento multilingüe europeo: con 15 idiomas soportados, se puede usar para traducción, resumen o clasificación de documentos en entornos multilingües europeos, especialmente en combinación con el resto de modelos de OpenEuroLLM.
- Evaluación e investigación de modelos abiertos: al ser una cuantización con licencia Apache 2.0, investigadores pueden reproducir experimentos y comparar la degradación de calidad entre cuantizaciones (de IQ1_S a Q6_K) sin restricciones de licencia.
- Despliegue en edge o en servidores sin GPU: las cuantizaciones de menor tamaño (IQ2_XXS, 3,0 GB; IQ3_XXS, 4,0 GB) permiten ejecutar el modelo en dispositivos con poca memoria, útil para demos y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de cuantización): desde ~2,7 GB (IQ1_S) hasta ~7,6 GB (Q6_K) solo para los pesos; hay que añadir memoria para el contexto KV, que depende de la longitud de contexto no disponible.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para las cuantizaciones mayores; A100/H100 no son necesarias para un modelo de 9B.
- Cabe en GPU de consumo: sí, las cuantizaciones Q4_K_M (5,8 GB) e IQ4_XS (5,3 GB) caben en GPUs de 8 GB o más; las de Q6_K (7,6 GB) requieren 10-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el repositorio incluye archivos multi-parte que requieren concatenación según las instrucciones de TheBloke referenciadas en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se puede indicar que, por tamaño (9B) y licencia Apache 2.0, es comparable en categoría a otros modelos abiertos de ~7-9B, pero no hay datos de rendimiento para establecer una comparación rigurosa.

## Limitaciones y advertencias

- La model card etiqueta el modelo como "research-preview", lo que indica que no está pensado para producción sin validación adicional.
- Las cuantizaciones de muy baja precisión (IQ1_S, IQ1_M, IQ2_XXS) degradan la calidad de forma notable; la propia model card las describe como "for the desperate" o "mostly desperate".
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones de contexto del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero al ser una cuantización de un modelo de investigación, conviene verificar la licencia y condiciones del modelo base birgermoell/ting-9b antes de desplegarlo en producción.
- El repositorio tiene 110 GB de tamaño total, lo que requiere descargar solo los archivos de la cuantización deseada, no el repositorio completo.
- La información sobre idiomas proviene de las etiquetas de la model card; no se ha verificado el rendimiento real por idioma.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/ting-9b-i1-GGUF
- Modelo base: https://huggingface.co/birgermoell/ting-9b
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/ting-9b-GGUF
- Página de resumen del modelo: https://hf.tst.eu/model#ting-9b-i1-GGUF
- README de referencia para GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
