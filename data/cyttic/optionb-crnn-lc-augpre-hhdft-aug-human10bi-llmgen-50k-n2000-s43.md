# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n2000-s43

## Resumen

El modelo `cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n2000-s43` es un reconocedor de líneas de texto manuscrito (line reader) basado en una red neuronal recurrente convolucional (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` en el contexto de sus experimentos sobre el conjunto de datos HHD (Hugging Face Handwriting Dataset). Se enmarca en una curva de aprendizaje ("learning curve") con 2000 líneas de entrenamiento procedentes de 177 escritores, y parte de un modelo preentrenado previo del mismo autor (`cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`).

El modelo resuelve la tarea de transcripción automática de líneas de texto manuscrito (HTR, Handwritten Text Recognition), un problema clásico en digitalización de archivos y documentos históricos. Su relevancia radica en que documenta un punto concreto de una curva de aprendizaje (efecto del tamaño del conjunto de entrenamiento) sobre un split reproducible (`cyttic/hhd-optionb-split`), con métricas publicadas en test: CER 0,0710 y WER 0,3085 sobre 955 líneas.

La arquitectura es una CRNN al estilo PyLaia con 5 bloques convolucionales y una BiLSTM de 3 capas, con 5.329.926 parámetros totales. El contexto es limitado por diseño: no es un modelo generativo de texto libre, sino un transcriber secuencia a secuencia de imágenes de líneas manuscritas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de transcripcion de lineas, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre HHD, presumiblemente ingles manuscrito) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema CRNN de PyLaia: cinco bloques convolucionales que extraen características de la imagen de la línea manuscrita, seguidos de una BiLSTM de 3 capas que modela la secuencia y una capa de salida CTC para la decodificación greedy. El modelo cuenta con 5.329.926 parámetros.

El entrenamiento se realizó sobre el split `cyttic/hhd-optionb-split`, con la configuración `lc_wgsaug_n2000_s43` y semilla 43. Se usaron 2000 líneas de entrenamiento procedentes de 177 escritores, seleccionadas mediante subconjuntos anidados de escritores con `SUBSET_SEED 42`. El mejor checkpoint se alcanzó en la época 71 sobre el 20 % fijo de escritores de desarrollo, sin fase 2. Se aplicó aumento de datos en tiempo de entrenamiento (script `exp42_pinkas/pinkas_augment.py`) y se partió del preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. El test se evaluó con decodificación greedy y entrada con contraste estirado.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de línea completa mediante CTC.
- Transcripción de imágenes de líneas manuscritas a texto plano con decodificación greedy.
- Robustez parcial a variaciones de escritura gracias al aumento de datos en entrenamiento (`pinkas_augment.py`).
- No soporta generación de texto libre, tool calling, function calling ni comportamiento de agente.
- No dispone de modo "thinking", visión general ni audio: la entrada es la imagen de la línea manuscrita.
- Capacidades multilingües: no disponibles (presumiblemente entrenado sobre el dataset HHD).

## Casos de uso

- Digitalización de archivos históricos: transcripción automática de líneas manuscritas escaneadas en proyectos de preservación documental, con métricas publicadas de CER 0,071 para estimar la tasa de error esperable en cada línea.
- Evaluación de curvas de aprendizaje en HTR: el modelo sirve como punto de referencia reproducible (2000 líneas, 177 escritores, semilla 43) para medir cómo escala el rendimiento con el tamaño del conjunto de entrenamiento.
- Investigación en reconocimiento de manuscritos: base para experimentos comparativos sobre CRNN con CTC frente a enfoques transformer o SSM en tareas de transcripción.
- Integración en pipelines de OCR con revisión humana: al tener un WER de 0,3085, el modelo puede usarse como primera pasada y delegar la corrección al revisor, priorizando líneas con mayor confianza CTC.
- Reproducibilidad de experimentos: al publicarse `results.json`, `test_predictions.tsv` y los logs de entrenamiento, sirve como referencia para replicar el setup en otros splits.
- Prototipado de sistemas de búsqueda sobre manuscritos: transcripción previa para indexar documentos y búsqueda por palabras clave, aceptando el nivel de error actual como limitación conocida.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,0710 | Test HHD Option-B (955 lineas, greedy, contraste estirado) |
| WER | 0,3085 | Test HHD Option-B (955 lineas, greedy, contraste estirado) |
| Mejor epoca | 71 | Dev (20 % escritores fijos) |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 5,33 M de parámetros, el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer actual.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM es suficiente dado el tamaño; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU consumer: previsiblemente sí (RTX 3060, RTX 4090, etc.), aunque no se documenta explícitamente.
- Opciones de despliegue: el repo contiene `model.safetensors`, aunque no se especifica el framework de inferencia (presumiblemente PyLaia/PyTorch con CTC). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. Como referencias del mismo autor se pueden citar el preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y el split `cyttic/hhd-optionb-split`, pero no se dispone de sus métricas en esta ficha.

## Limitaciones y advertencias

- Licencia `cc-by-nc-sa-4.0`: uso no comercial y compartir-igual, lo que restringe su integración en productos comerciales sin permiso adicional del autor.
- Riesgo de error en transcripción: WER de 0,3085 en test implica una tasa alta de palabras erróneas; no apto para transcripción automática sin revisión humana.
- Modelo especializado en líneas manuscritas del dataset HHD; no generaliza a otros dominios sin validación adicional.
- Sesgos: no se documentan análisis de sesgo, pero el entrenamiento sobre 177 escritores introduce sesgo hacia estilos de escritura representados en ese subconjunto.
- Idiomas soportados no disponibles en la información; no se garantiza cobertura multilingüe.
- No es un modelo conversacional ni generativo: no usar como sustituto de un LLM.
- Repo con 0 descargas y 0 likes, actualizado en diciembre de 2026: es un artefacto experimental, sin garantías de mantenimiento ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n2000-s43
- Split de datos referenciado: `cyttic/hhd-optionb-split`
- Modelo preentrenado base: `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`
- Script de aumento de datos referenciado: `exp42_pinkas/pinkas_augment.py` (no se proporciona URL en la información disponible)
