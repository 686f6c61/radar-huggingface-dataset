# bonsaiai/DA3MONO-LARGE

## Resumen

DA3MONO-LARGE es un modelo de estimación de profundidad monocular desarrollado originalmente por el equipo Depth Anything (depth-anything/DA3MONO-LARGE) y empaquetado por bonsaiai para su ejecución en unidades de procesamiento neuronal (NPU) locales. El repositorio bonsaiai/DA3MONO-LARGE no contiene los pesos originales en formato transformers, sino exportaciones cuantizadas y compiladas específicamente para la NPU AMD XDNA2 (presente en Ryzen AI Strix Point y posteriores) y para el Apple Neural Engine de los Mac con Core AI. El modelo resuelve la predicción de profundidad relativa y la segmentación del cielo a partir de una única imagen de entrada.

La relevancia de este paquete radica en que permite ejecutar un modelo de visión de gran tamano (el repositorio ocupa 12,3 GB, aunque la descarga efectiva por máquina es de entre 6 y 6,6 GB) directamente sobre aceleradores de bajo consumo integrados en portátiles y equipos de sobremesa, sin necesidad de GPU dedicada ni de conversión previa por parte del usuario. La librería bonsaiai localiza el repositorio, detecta la NPU disponible y descarga únicamente los artefactos compatibles con esa máquina.

El modelo base es DA3MONO-LARGE, la variante "mono" (monocular) de la familia Depth Anything 3, orientada a estimación de profundidad densa. La licencia es Apache 2.0, lo que permite uso comercial. No se dispone de información sobre la arquitectura interna, el número de parámetros ni la longitud de contexto en la documentación proporcionada, más allá de lo que indica la model card del repositorio base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de visión para estimación de profundidad monocular; arquitectura interna no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada de imagen) |
| Tipos de cuantizacion | pesos cuantizados para NPU (exportación IRON para AMD XDNA2; exportación Core AI para Apple Neural Engine); niveles de precisión no especificados |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | apache-2.0 |
| Formato de pesos | artefactos propietarios de bonsaiai (IRON para AMD XDNA2, Core AI para Apple); no es safetensors, GGUF ni ONNX |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base DA3MONO-LARGE en la documentación proporcionada. La model card del repositorio bonsaiai remite explícitamente a la ficha del modelo original (depth-anything/DA3MONO-LARGE) para conocer qué hace el modelo y con qué calidad, y aclara que este repositorio contiene únicamente lo necesario para ejecutarlo en NPU sin conversión previa. Se trata, por tanto, de una conversión de pesos (cuantización) y compilación para aceleradores concretos, no de un modelo entrenado desde cero.

Los artefactos incluidos se generaron entre el 15 de noviembre de 2026 (exportación AMD) y el 3 de diciembre de 2026 (exportaciones Core AI). La exportación para AMD XDNA2 usa el formato IRON y ocupa 6,59 GB; las exportaciones Core AI ocupan 0,67 GB por resolución y se ofrecen en nueve resoluciones de entrada (280x504, 322x504, 336x504, 378x504, 504x280, 504x322, 504x336, 504x378 y 504x504), todas con la misma version v4. No se detallan los datos de entrenamiento, el número de tokens ni si hubo ajuste fino por RLHF o DPO, ya que el modelo no es lingüístico.

## Capacidades

- Estimación de profundidad relativa a partir de una única imagen (monocular depth estimation).
- Predicción de la máscara o región del cielo junto con el mapa de profundidad.
- Ejecución sobre NPU AMD XDNA2 (Ryzen AI Strix Point y posteriores) mediante el formato IRON.
- Ejecución sobre Apple Neural Engine en macOS 27 y posteriores mediante Core AI.
- Soporte de múltiples resoluciones de entrada en la exportación Core AI (nueve resoluciones precompiladas).
- Compilación en el primer uso para Macs cuyo chip no dispone de carpeta precompilada `coreai-<chip>`.
- No soporta tool calling, agentes, generación de texto, código ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Reconstrucción 3D en tiempo real en portátiles: el modelo genera mapas de profundidad densos a partir de vídeo o imágenes individuales directamente en la NPU, lo que permite alimentar pipelines de fotogrametría o SLAM sin GPU dedicada.
- Realidad aumentada y mixta en dispositivos de consumo: la estimación de profundidad y la detección del cielo permiten colocar objetos virtuales con oclusión correcta en aplicaciones de AR ejecutadas en equipos con Ryzen AI o Apple Silicon.
- Edición fotográfica con desenfoque selectivo: el mapa de profundidad permite aplicar efectos de bokeh sintético o separación de primer plano y fondo en herramientas de retoque que corren localmente.
- Segmentación de cielo para composición fotográfica: la predicción específica del cielo facilita reemplazos de cielo en flujos de edición automática, con la ventaja de ejecutarse en el propio dispositivo.
- Robótica y drones de bajo consumo: la inferencia en NPU integrada reduce el consumo energético y permite estimación de profundidad a bordo en plataformas con presupuesto térmico limitado.
- Preprocesado para modelos de difusión o generación 3D: el mapa de profundidad sirve como condicionamiento (ControlNet, depth-to-image) en pipelines de generación de imágenes ejecutados en el mismo equipo.
- Análisis de escenas en aplicaciones de accesibilidad: descripción de la estructura espacial de una imagen (qué está más cerca y qué más lejos) para asistencia a personas con discapacidad visual, ejecutándose localmente por privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio bonsaiai remite a la ficha del modelo original (depth-anything/DA3MONO-LARGE) para conocer el rendimiento del modelo base, pero no reproduce métricas en este repositorio.

## Requisitos de hardware

- Memoria de máquina mínima: 24 GB (tanto para la ruta AMD XDNA2 como para Apple Neural Engine).
- Memoria en ejecución: 1,4 GB en AMD XDNA2; 0,9 GB en Apple Neural Engine.
- Descarga y almacenamiento: 6,59 GB para la exportación AMD XDNA2; 6,01 GB para la ruta Core AI.
- NPU AMD compatible: XDNA2 (Strix Point y posteriores); sistema operativo Linux verificado, Windows a través de XRT aún no verificado.
- Apple Neural Engine: cualquier Mac con Core AI, macOS 27 o posterior; chips identificados por carpeta `coreai-<chip>`: h13g (M1), h14g (M2), h15g (M3), h16g (M4), h17g (M5) y sus variantes c/s/d.
- No requiere GPU dedicada; el diseño está orientado a NPU integrada.
- Despliegue mediante la herramienta de línea de comandos `bonsaiai-image depth -m DA3MONO-LARGE`; no es compatible con vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime.
- Descarga selectiva por carpeta: `hf download bonsaiai/DA3MONO-LARGE --include "amd-xdna2/*"`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de estimación de profundidad que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Los archivos solo funcionan con la librería bonsaiai; no son compatibles con transformers, llama.cpp ni ONNX, y el `config.json` incluido es la lista de contenidos de bonsaiai, no una configuración de transformers.
- El modelo estima profundidad relativa, no profundidad métrica absoluta; no debe usarse para mediciones de distancia calibradas sin postprocesado.
- Requiere hardware específico (NPU AMD XDNA2 o Apple Neural Engine con Core AI); no se ejecuta en GPU convencionales ni en CPU a través de este paquete.
- La ruta Windows sobre AMD XRT no está verificada según la model card.
- La compilación en el primer uso para chips Apple sin carpeta precompilada puede introducir latencia inicial.
- Al ser una conversión cuantizada, puede existir una pérdida de precisión respecto a los pesos originales; no se documenta el nivel de degradación.
- No se detallan sesgos del modelo base ni riesgos de alucinación específicos; al ser un modelo de visión, el riesgo principal es la predicción incorrecta de profundidad en escenas ambiguas o con materiales reflectantes.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/DA3MONO-LARGE
- Modelo base: https://huggingface.co/depth-anything/DA3MONO-LARGE
- Librería bonsaiai: https://github.com/shibukawa/bonsaiai
