# mradermacher/EuroLLM-9B-2512-i1-GGUF

## Resumen

EuroLLM-9B-2512 es un modelo de lenguaje de 9.152.319.488 parámetros (aproximadamente 9,15 mil millones) desarrollado por el proyecto utter-project, del que esta ficha describe la versión cuantizada en GGUF publicada por mradermacher. El modelo base es `utter-project/EuroLLM-9B-2512`, una iteración del proyecto EuroLLM orientada a cubrir las 24 lenguas oficiales de la Unión Europea además de otros idiomas de amplia difusión, con un total de 35 idiomas declarados en los metadatos (entre ellos español, catalán, gallego, inglés, alemán, francés, italiano, portugués, neerlandés, polaco, sueco, checo, griego, húngaro, rumano, finés, ucraniano, esloveno, eslovaco, danés, lituano, letón, estonio, búlgaro, noruego, croata, irlandés, maltés, además de chino, ruso, coreano, japonés, árabe e hindi).

La relevancia de esta publicación reside en que mradermacher ofrece cuantizaciones GGUF con calibración imatrix (etiquetadas como i1), lo que permite ejecutar un modelo de casi 9.200 millones de parámetros en hardware de consumo mediante llama.cpp y derivados, con ficheros que van desde 2,4 GB (i1-IQ1_S) hasta 7,6 GB (i1-Q6_K). El modelo está publicado bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en productos derivados sin restricciones adicionales de tipo copyleft.

El repositorio ocupa 106,3 GB en total y acumula 1.057 descargas en el momento de la consulta. Es una opción práctica para desarrolladores que necesiten un modelo multilingüe europeo de tamaño medio ejecutable en local, con especial interés para aplicaciones en español y en las lenguas cooficiales del Estado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible en la información proporcionada (modelo base de tipo transformer según la librería `transformers`; detalles internos no confirmados) |
| Parámetros totales | 9.152.319.488 (aproximadamente 9,15 mil millones) |
| Parámetros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF con calibración imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | 35: en, de, es, fr, it, pt, pl, nl, tr, sv, cs, el, hu, ro, fi, uk, sl, sk, da, lt, lv, et, bg, no, ca, hr, ga, mt, gl, zh, ru, ko, ja, ar, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (versión cuantizada); el modelo base se distribuye en formato Hugging Face para `transformers` (safetensors presumiblemente, no confirmado explícitamente) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base `utter-project/EuroLLM-9B-2512`: no se especifica si se trata de un transformer denso convencional, de un modelo con atención lineal, de una arquitectura híbrida o de cualquier otra variante, ni se documentan el número de capas, la dimensión de los estados ocultos, el número de cabezas de atención ni el mecanismo de atención empleado. Tampoco se indica el número de tokens de entrenamiento, la composición del corpus, la existencia de fases de ajuste fino supervisado, RLHF o DPO, ni innovaciones técnicas concretas como decodificación especulativa.

Lo único verificable en los metadatos es que el modelo base se publica con la librería `transformers`, que el repositorio cuantizado emplea el formato GGUF y que las cuantizaciones se han generado con calibración imatrix (marcadas como `i1`), un método que ajusta los factores de cuantización por tensor usando estadísticas de activaciones, lo que habitualmente reduce la pérdida de perplejidad en cuantizaciones de baja precisión frente a las cuantizaciones estáticas. El autor indica además que dispone de una variante de cuantizaciones estáticas en `mradermacher/EuroLLM-9B-2512-GGUF` para quienes prefieran ese formato.

## Capacidades

- Generación de texto en 35 idiomas, con cobertura explícita de las 24 lenguas oficiales de la Unión Europea, incluidas el español y las lenguas cooficiales del Estado (catalán y gallego), además de irlandés, maltés y croata.
- Capacidad multilingüe amplia que incluye idiomas de fuera de la UE como chino, ruso, coreano, japonés, árabe e hindi.
- Ejecución local mediante GGUF: al estar cuantizado, puede correr en CPU, GPU o configuraciones mixtas con llama.cpp y derivados.
- No se documenta en la información disponible soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso explícito.
- No se documenta modo "thinking" ni etiquetas think.
- No se documenta capacidad de visión, audio ni multimodalidad.
- No se documenta capacidad específica de generación de código o matemáticas más allá de lo que un modelo de lenguaje general de su tamaño pueda ofrecer.

## Casos de uso

- Atención al cliente multilingüe en el sector público europeo: el modelo cubre las 24 lenguas oficiales de la UE, por lo que puede atender consultas de ciudadanos en su idioma sin depender de una API externa, con coste marginal cero una vez desplegado en local.
- Procesamiento de documentación administrativa en español y lenguas cooficiales: traducción, resumen y extracción de información de expedientes en catalán, gallego y español en un mismo despliegue, algo útil para administraciones autonómicas y locales.
- Traducción automática de bajo recurso entre lenguas europeas: la inclusión de irlandés, maltés, croata, esloveno, estonio o letón lo hace adecuado para tareas de traducción donde los modelos comerciales suelen tener menor cobertura.
- Despliegue en entornos con requisitos de soberanía de datos: al poder ejecutarse en GGUF sobre hardware propio, permite procesar información sensible sin enviarla a terceros, cumpliendo con requisitos de protección de datos europeos.
- Prototipado rápido de asistentes conversacionales en portátiles y estaciones de trabajo: las cuantizaciones Q4_K_M (5,7 GB) o IQ4_XS (5,1 GB) permiten ejecutar el modelo en GPUs de consumo con 8-12 GB de VRAM mediante llama.cpp u Ollama.
- Generación y reescritura de contenidos editoriales en varios idiomas desde una única instancia: útil para medios digitales o agencias que publiquen en varias lenguas europeas y quieran reducir el número de modelos desplegados.
- Investigación académica en procesamiento multilingüe: la licencia Apache 2.0 y el formato abierto facilitan su uso como línea base en experimentos de evaluación lingüística comparada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según la cuantización (el tamaño del fichero GGUF es aproximadamente el peso de los pesos; hay que sumar el espacio del contexto KV):
  - i1-Q4_K_M: 5,7 GB de pesos, aproximadamente 7-8 GB de VRAM con contexto moderado.
  - i1-Q5_K_M: 6,6 GB de pesos, aproximadamente 8-9 GB de VRAM.
  - i1-Q6_K: 7,6 GB de pesos, aproximadamente 9-10 GB de VRAM.
  - i1-IQ4_XS: 5,1 GB de pesos, aproximadamente 6-7 GB de VRAM.
  - i1-Q8_0 o cuantizaciones superiores: no disponibles en este repositorio; el máximo ofrecido es i1-Q6_K.
- GPU recomendadas: no hay datos oficiales del autor; por tamaño, el modelo se ejecuta cómodamente en GPUs de consumo con 12-16 GB (RTX 3060 12 GB, RTX 4070, RTX 4060 Ti 16 GB) en cuantizaciones Q4_K_M o IQ4_XS. Para cuantizaciones mayores o contextos largos se recomienda RTX 4090 (24 GB), A100 o H100, aunque el modelo es pequeño para estas últimas.
- Cabe en GPU de consumo: sí, en configuraciones de 8-12 GB de VRAM con cuantizaciones Q4_K_S, Q4_K_M o IQ4_XS, y en 6-8 GB con cuantizaciones IQ3_XXS a IQ3_M si se acepta mayor pérdida de calidad. También puede ejecutarse íntegramente en CPU con llama.cpp, con velocidades dependientes del número de núcleos y del ancho de banda de memoria.
- Opciones de despliegue: llama.cpp (incluidos los binarios `llama-cli`, `llama-server`), Ollama (importando el GGUF), LM Studio, KoboldCpp y cualquier frente compatible con GGUF. También puede cargarse con vLLM o TGI si se dispone del modelo base en safetensors, aunque no hay confirmación en la información de que estén soportados.
- Latencia y throughput estimados: no disponibles. El autor no publica mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Formato GGUF | Disponibilidad |
|---|---|---|---|---|---|---|
| EuroLLM-9B-2512 (esta ficha, versión GGUF de mradermacher) | 9,15 mil millones | no disponible | Apache 2.0 | 35 (24 UE + otros) | Sí, amplio conjunto de cuantizaciones i1 | Público en Hugging Face |
| Modelos comparables | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada. La comparación cualitativa natural sería con otros modelos de tamaño 7-9B multilingües, pero por rigor no se incluyen datos que no estén confirmados en las fuentes consultadas.

## Limitaciones y advertencias

- No se dispone de benchmarks publicados en la información proporcionada, por lo que no es posible verificar el rendimiento frente a modelos competidores.
- La arquitectura, el contexto máximo y el procedimiento de entrenamiento no están documentados en la información disponible, lo que complica evaluar sus límites reales.
- Es un modelo base altamente comprimido: las cuantizaciones de menor tamaño (IQ1_S, IQ1_M, IQ2_XXS, Q2_K_S) tienen pérdidas de calidad importantes y el propio autor advierte de ello en las notas ("for the desperate", "very low quality", "lower quality"). Para producción se recomienda IQ4_XS, Q4_K_S o superiores.
- Riesgo de alucinación: como cualquier modelo de lenguaje de tipo transformer, puede generar información falsa con apariencia plausible, especialmente en idiomas de menor presencia en el corpus o en temas de nicho.
- Sesgos conocidos: no se documentan análisis de sesgo en la información disponible. Al entrenarse presumiblemente con datos multilingües, puede heredar sesgos culturales y lingüísticos de las fuentes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no se identifican cláusulas de "ethical use" adicionales en los metadatos, aunque el modelo base tenía un prompt de acceso restringido (gated) para contacto de feedback, lo que no afecta a la licencia.
- El tamaño del repositorio (106,3 GB) puede complicar la descarga; conviene bajar solo el fichero de cuantización que se necesite en lugar de clonar el repositorio completo.
- No hay garantía de soporte de tool calling, agentes o razonamiento estructurado; si estos requisitos son críticos, conviene evaluar el modelo antes de integrarlo.
- La ventana de contexto efectiva no se conoce; se recomienda probar empíricamente con la versión base antes de asumir contextos largos.

## Enlaces

- Repositorio Hugging Face (esta versión cuantizada): https://huggingface.co/mradermacher/EuroLLM-9B-2512-i1-GGUF
- Modelo base: https://huggingface.co/utter-project/EuroLLM-9B-2512
- Variante de cuantizaciones estáticas del mismo autor: https://huggingface.co/mradermacher/EuroLLM-9B-2512-GGUF
- Página de resumen de cuantizaciones del autor: https://hf.tst.eu/model#EuroLLM-9B-2512-i1-GGUF
- Guía de uso de GGUF (mencionado en la model card): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de perplejidad frente a cuantización de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Página de peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
