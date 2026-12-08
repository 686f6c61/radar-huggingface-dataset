# bonsaiai/plamo-3-translate-8b

## Resumen

plamo-3-translate-8b for NPUs es una conversión del modelo de traducción PLaMo 3 Translate 8B de Preferred Networks (PFN), empaquetada por bonsaiai para ejecutarse directamente sobre unidades de procesamiento neuronal (NPU) de AMD, Apple y Qualcomm. No se trata de un modelo nuevo ni de un ajuste fino: es una cuantización a 4 bits de los pesos originales, exportada a formatos específicos de cada acelerador (IRON para XDNA2, Core AI para el Neural Engine de Apple, QNN para Hexagon), de modo que el usuario no tenga que convertir el checkpoint antes de usarlo.

El modelo base resuelve traducción automática multilingüe con un transformer de 8 mil millones de parámetros, y esta versión lo hace viable en portátiles y equipos de sobremesa sin GPU dedicada, delegando el cómputo al NPU. Según la model card, alcanza entre 10 y 11 tokens por segundo en un Apple M3 y requiere unos 8,2 GB de memoria en ejecución, con una descarga de entre 4,94 GB (Core AI) y 7,45 GB (AMD XDNA2 y Qualcomm).

La relevancia actual está en la inferencia local de traducción sobre hardware de consumo con aceleradores de IA integrados, un nicho que hasta ahora dependía de llama.cpp sobre CPU o GPU. La licencia es la plamo-community-license, que exige registro previo de PFN para uso comercial. El repositorio ocupa 29,6 GB e incluye exportaciones para varias arquitecturas de NPU, aunque solo se ha verificado el funcionamiento en Linux con AMD XDNA2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base PLaMo 3 Translate 8B); exportado a formatos NPU (IRON, Core AI, QNN) |
| Parametros totales | 8 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (tablas int4); el autor indica que rinde como 8 bits en este modelo |
| Idiomas soportados | no disponible (modelo de traduccion multilingue; lista concreta no publicada en la informacion) |
| Licencia | plamo-community-license (uso comercial tras registro en PFN; atribucion "Built with PLaMo") |
| Formato de pesos | safetensors (tablas) + exportaciones propietarias por NPU: IRON (.amd-npu2-q4), Core AI (.coreai), QNN (qnn-v73, qnn-v81) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 8 mil millones de parámetros de Preferred Networks orientado a traducción. La versión publicada por bonsaiai no reentrena ni modifica la arquitectura: parte del commit `cc265d585980c39436db5b9c136cd6644f446807` de `pfnet/plamo-3-translate-8b` y cuantiza los pesos a 4 bits en forma de tablas (lookup tables), que el autor describe como equivalentes en calidad a las tablas de 8 bits para este modelo concreto. Los detalles de entrenamiento del modelo original (número de tokens, composición del corpus, si hubo RLHF o DPO) no se incluyen en la información disponible.

La innovación técnica de este repositorio es el empaquetado para NPU: cada carpeta contiene los contextos precompilados por el driver del acelerador correspondiente, junto con las tablas, el tokenizer y un `config.json` propio de bonsaiai (no un config de transformers). Esto evita que la máquina descargue el checkpoint completo o compile en tiempo de ejecución. La carpeta `any` contiene lo común a todas las NPU (tablas de embeddings y tokenizer) para no duplicar descargas. En Apple, la exportación `coreai` se compila la primera vez en el Mac, salvo que exista una carpeta `coreai-<chip>` precompilada para ese Neural Engine (h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y variantes c/s/d).

## Capacidades

- Traducción automática multilingüe: es la tarea principal del modelo (pipeline `translation`).
- Generación de texto en el idioma de destino a partir de una entrada en otro idioma.
- Ejecución local sobre NPU sin GPU dedicada, con consumo de memoria contenido (8,2 GB en ejecución).
- Despliegue en tres familias de aceleradores: AMD Ryzen AI (XDNA2, Strix Point y posteriores), Apple Neural Engine (macOS 27 o superior) y Qualcomm Hexagon (qnn-v73 para Snapdragon X, qnn-v81 para Snapdragon X2).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Traducción de documentos en local: el modelo puede traducir textos largos por fragmentos en un portátil con NPU, sin enviar contenido a servicios en la nube, lo que resulta adecuado para material confidencial o sujeto a cumplimiento normativo.
- Traducción en tiempo real de correo y mensajería: integrado como servicio local, permite traducir hilos de conversación con baja latencia (10-11 tokens/s en un M3) sin depender de conectividad.
- Preprocesado multilingüe en pipelines de datos: para normalizar corpus a un idioma común antes de indexar o entrenar, aprovechando que el modelo cabe en máquinas de 16 GB y se ejecuta sobre el NPU mientras la CPU queda libre.
- Subtitulado y localización de contenido: traducción de guiones o subtítulos en equipos de edición con Apple Silicon, donde el Neural Engine procesa el modelo en paralelo al trabajo gráfico.
- Asistentes de traducción para atención al cliente: despliegue en estaciones de trabajo con Snapdragon X o Ryzen AI para traducir consultas entrantes antes de pasarlas a un agente humano.
- Investigación en eficiencia de inferencia: banco de pruebas para comparar el rendimiento de un mismo modelo cuantizado en NPU de AMD, Apple y Qualcomm, útil para estudiar el impacto del hardware en la calidad de traducción.
- Cumplimiento de soberanía de datos: organizaciones que no pueden usar APIs externas pueden ejecutar la traducción íntegramente en hardware propio con NPU integrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta datos de rendimiento de inferencia:

| Metrica | Valor | Condiciones |
|---|---|---|
| Velocidad de generacion | 10-11 tokens/s | Apple M3 |
| Memoria en ejecucion | 8,2 GB | Apple Neural Engine y Qualcomm Hexagon |
| Memoria en ejecucion | 6,5 GB | AMD XDNA2 |
| Descarga | 4,94 GB | Apple Core AI |
| Descarga | 7,45 GB | AMD XDNA2 y Qualcomm Hexagon |
| Memoria minima de maquina | 16 GB | Todas las plataformas |

En un Apple M1 el modelo no se selecciona por defecto: sus 3,8 GiB superan lo que el Neural Engine del M1 ejecuta a plena velocidad, y bonsaiai recurre a la variante de 2B. La precisión en la NPU de Intel en int4 no ha sido verificada según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue NPU | Notas |
|---|---|---|---|---|---|
| plamo-3-translate-8b (bonsaiai) | 8B | no disponible | plamo-community-license | AMD XDNA2, Apple ANE, Qualcomm Hexagon | Cuantizado int4, verificado en Linux/AMD |
| pfnet/plamo-3-translate-8b (original) | 8B | no disponible | plamo-community-license | Requiere GPU/CPU | Checkpoint original en safetensors |
| PLaMo 3 Translate 2B (mencionado en la card) | 2B | no disponible | plamo-community-license | Apple ANE (M1) | Alternativa para hardware limitado |

No se dispone de datos de benchmarks que permitan comparar la calidad de traducción con otras familias (NLLB, M2M-100, Seamless) en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona con la librería bonsaiai; no es compatible con transformers, llama.cpp ni ONNX, y el `config.json` incluido no es un config de transformers.
- La cuantización a 4 bits puede degradar la calidad de traducción frente al modelo original de 8B; el autor no publica métricas de calidad (BLEU, COMET) para esta versión.
- El soporte está verificado únicamente en Linux con AMD XDNA2; Windows mediante XRT y las rutas de Qualcomm y Apple no aparecen como comprobadas en la model card.
- En Apple M1 el modelo no se selecciona por defecto por limitaciones del Neural Engine (3,8 GiB frente a la capacidad a plena velocidad).
- La precisión en la NPU de Intel en int4 no ha sido verificada.
- Licencia restrictiva: el uso comercial exige registro previo en Preferred Networks y está limitado a grupos con ingresos anuales de hasta 1.000 millones de yenes; además debe mostrarse la atribución "Built with PLaMo".
- Riesgo de alucinación y sesgos del modelo base no documentados en la información disponible.
- La lista de idiomas soportados no se detalla, lo que dificulta evaluar la cobertura para pares lingüísticos concretos.
- El repositorio ocupa 29,6 GB aunque cada máquina descarga solo la fracción correspondiente a su NPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/plamo-3-translate-8b
- Modelo base: https://huggingface.co/pfnet/plamo-3-translate-8b
- Licencia del modelo base: https://huggingface.co/pfnet/plamo-3-translate-8b/blob/main/LICENSE/en
- Repositorio de la librería bonsaiai: https://github.com/shibukawa/bonsaiai
