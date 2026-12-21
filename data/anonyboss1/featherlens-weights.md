# AnonyBOSS1/featherlens-weights

## Resumen

FeatherLens es un conjunto de checkpoints de visión por computador publicados por el usuario AnonyBOSS1 bajo el identificador `AnonyBOSS1/featherlens-weights`. No es un modelo único, sino un paquete de pesos que cubre tres tareas diferenciadas: clasificación de imágenes (ensemble de ConvNeXt-Tiny y ConvNeXt-V2 Base, más una CNN entrenada desde cero), colorización de imágenes (ConvNeXtColorizer con encoder congelado y pérdida L1) y generación de subtítulos o captioning (dos decodificadores alternativos: un LSTM ancho con atención de Bahdanau y un Transformer ancho).

El paquete está pensado para respaldar una demo de Gradio alojada en Hugging Face Spaces y se construyó a partir del repositorio `AnonyBOSS/featherlens-pixels-to-language` en el commit `4ec0867`. Los checkpoints están etiquetados con el dataset CUB-200-2011, lo que sugiere que las tareas de clasificación y captioning se orientan a reconocimiento de aves, aunque la model card no detalla la composición exacta de los datos de entrenamiento.

Su relevancia es limitada en el ecosistema actual: se trata de un proyecto personal con cero descargas y cero likes en el momento de la consulta, sin resultados de benchmarks publicados y con documentación mínima. Resulta útil como referencia de implementación de un pipeline multimodal ligero (clasificación, colorización y captioning) en PyTorch, pero no como alternativa a modelos de visión de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble ConvNeXt-Tiny + ConvNeXt-V2 Base (clasificación); ConvNeXtColorizer con encoder ConvNeXt-Tiny congelado (colorización); LSTM ancho con atención de Bahdanau y Transformer ancho (captioning) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelos de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt`, sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) y manifiesto JSON (`bundle.json`) |
| Tamano del repositorio | 0,7 GB |
| Resolucion de entrada | 224 px (encoder ConvNeXt-Tiny compartido) |
| Pipeline declarado | image-classification |

## Arquitectura y entrenamiento

El paquete agrupa varios componentes independientes. Para clasificación, el manifiesto `classifier/bundle.json` describe un ensemble formado por un encoder ConvNeXt-Tiny compartido (`classifier/tiny.pt`, a 224 px) y un miembro ConvNeXt-V2 Base (`classifier/base.pt`). Adicionalmente se incluye una CNN entrenada desde cero con regularización (`outputs/scratch_m2/model.pt`), denominada M2 en la documentación. La colorización se resuelve con `ConvNeXtColorizer` (`outputs/color_run/best.pt`), que reutiliza el encoder `tiny.pt` congelado y se entrena con pérdida L1. Para captioning se publican dos decodificadores: un LSTM ancho con atención de Bahdanau (`outputs/cap_lstm_tuned/best.pt`) y un Transformer ancho (`outputs/caption_transformer_wide/best.pt`).

La model card no proporciona información sobre el número de tokens o imágenes de entrenamiento, la composición del dataset más allá de la etiqueta `cub-200-2011`, ni si se aplicaron técnicas de ajuste fino supervisado o preferencias. Tampoco se documentan innovaciones técnicas específicas más allá del uso de un encoder congelado para la tarea de colorización y la comparación entre dos arquitecturas de decodificador para captioning. Los hashes SHA-256 de cada archivo sí están publicados, lo que permite verificar la integridad de los pesos.

## Capacidades

- Clasificación de imágenes mediante ensemble de dos modelos ConvNeXt (Tiny y V2 Base) y una CNN propia entrenada desde cero.
- Colorización de imágenes en escala de grises usando un encoder ConvNeXt-Tiny congelado y un cabezal entrenado con pérdida L1.
- Generación de subtítulos (captioning) con dos alternativas: decodificador LSTM con atención de Bahdanau y decodificador Transformer.
- Verificación de integridad de pesos mediante digests SHA-256 publicados en la model card.
- Integración con una demo Gradio alojada en Hugging Face Spaces.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No se documenta modo de pensamiento (thinking), audio ni otras modalidades distintas de imagen.

## Casos de uso

- Clasificación de especies de aves en fotografías de campo: el ensemble ConvNeXt-Tiny + ConvNeXt-V2 Base está etiquetado con CUB-200-2011, un dataset de 200 especies de aves, por lo que es adecuado para prototipos de identificación ornitológica en aplicaciones educativas o de ciencia ciudadana.
- Colorización de fotografías históricas o en blanco y negro: el componente `ConvNeXtColorizer` con pérdida L1 permite convertir imágenes en escala de grises a color en pipelines de restauración de archivo, siempre que se acepte la ausencia de métricas publicadas de fidelidad cromática.
- Generación automática de descripciones para catálogos de imágenes: los decodificadores de captioning (LSTM con atención o Transformer) pueden producir subtítulos para indexación y búsqueda semántica en bases de imágenes pequeñas o específicas de dominio.
- Demo interactiva en Gradio: el paquete está diseñado para alimentar el Space `AnonyBOSS1/featherlens`, de modo que puede desplegarse como vitrina de un pipeline multimodal completo (clasificar, colorear y describir) en un único interfaz.
- Comparación de arquitecturas de decodificador en investigación docente: al publicarse simultáneamente un LSTM con atención de Bahdanau y un Transformer ancho, el paquete sirve para estudiar diferencias de calidad y coste computacional entre ambos enfoques en tareas de captioning.
- Punto de partida para ajuste fino en dominios específicos: al liberarse bajo licencia MIT y con pesos en PyTorch, el encoder ConvNeXt-Tiny compartido puede reutilizarse como backbone congelado o ajustable en tareas de visión de dominio restringido.
- Verificación de reproducibilidad en entornos de integración continua: los digests SHA-256 publicados permiten comprobar que los pesos descargados coinciden con los verificados antes de ejecutar inferencia en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 0,7 GB, por lo que la inferencia de cada componente individual (ConvNeXt-Tiny, ConvNeXt-V2 Base, colorizador y decodificadores) cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponible en la documentación; por el tamaño de los modelos (ConvNeXt-Tiny y ConvNeXt-V2 Base), cualquier GPU con al menos 4-6 GB de VRAM debería ser suficiente para inferencia individual.
- Compatibilidad con GPU de consumo: previsiblemente sí en tarjetas tipo RTX 3060, RTX 4060 o superiores, aunque el autor no publica requisitos mínimos.
- Opciones de despliegue: los pesos están en formato PyTorch (`.pt`), por lo que el despliegue natural es mediante PyTorch o TorchScript; no se publican versiones GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI, que además no aplican a modelos de visión de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. Como referencia cualitativa, el paquete se apoya en arquitecturas ConvNeXt (Tiny y V2 Base), que cuentan con implementaciones públicas en torchvision y en el repositorio oficial de ConvNeXt, pero el autor no ofrece métricas que permitan comparar el rendimiento de sus checkpoints con esos modelos base ni con alternativas de captioning o colorización.

## Limitaciones y advertencias

- Documentación mínima: la model card no detalla el dataset de entrenamiento, el número de ejemplos, la composición de las clases ni las métricas obtenidas, lo que impide evaluar su calidad de forma objetiva.
- Sin benchmarks publicados: no hay resultados de precisión, BLEU, CIDEr, FID ni métricas similares que respalden el rendimiento de ninguno de los componentes.
- Sesgos conocidos: no disponibles; al estar etiquetado con CUB-200-2011, es probable que la clasificación esté sesgada hacia especies de aves norteamericanas y no generalice a otras categorías.
- Riesgo de alucinación en captioning: los decodificadores LSTM y Transformer pueden generar descripciones plausibles pero incorrectas, especialmente fuera del dominio de entrenamiento; no se documenta ningún mecanismo de calibración o abstención.
- Limitaciones de idioma: no se especifican los idiomas de los subtítulos generados; es probable que el captioning esté entrenado en inglés si se basa en CUB-200-2011.
- Restricciones de licencia: la licencia MIT permite uso comercial y modificación, pero no exime de la ausencia de garantías ni de la necesidad de verificar el origen de los datos de entrenamiento.
- Caveat para producción: el proyecto tiene cero descargas y cero likes en el momento de la consulta y procede de un autor individual; se recomienda tratar los pesos como material experimental y validar su comportamiento en el dominio objetivo antes de cualquier uso en producción.
- Dependencia de la demo: los checkpoints están verificados para el Space `AnonyBOSS1/featherlens` en el commit `4ec0867` del repositorio; cambios posteriores en el código podrían no ser compatibles con estos pesos.

## Enlaces

- Hugging Face: https://huggingface.co/AnonyBOSS1/featherlens-weights
- Demo Gradio: https://huggingface.co/spaces/AnonyBOSS1/featherlens
- Repositorio GitHub: https://github.com/AnonyBOSS/featherlens-pixels-to-language
- Commit de referencia: `4ec0867`
