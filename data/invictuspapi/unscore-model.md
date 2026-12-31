# invictuspapi/unscore-model

## Resumen

`unscore-model` es una conversión a ONNX con cuantización INT8 del modelo MVSEP-CDX23 de separación de fuentes para audio cinematográfico, desarrollado originalmente por Roman Solovyev (ZFTurbo). La tarea que resuelve es el "demixing" de bandas sonoras: separar una mezcla de audio en tres pistas independientes —diálogo, efectos de sonido y música—, un problema clásico en postproducción audiovisual y en pipelines de doblaje o accesibilidad.

El modelo publicado por el usuario `invictuspapi` no aporta entrenamiento propio: es un artefacto derivado del MVSEP-CDX23 original, basado a su vez en el diseño Demucs v4 de Meta. La aportación de esta versión es técnica y de despliegue: formato ONNX y pesos reducidos a INT8 para poder ejecutar la inferencia en un navegador web, lo que baja la barrera de uso frente a las implementaciones en PyTorch con precisión completa.

Es relevante ahora porque demuestra un patrón habitual en el ecosistema open source: modelos de audio de nicho que se portan a ONNX e INT8 para ejecutarse en el cliente (WebAssembly/WebGPU, ONNX Runtime Web) sin depender de GPU dedicada ni de servicios en la nube. La ficha describe el artefacto tal como está publicado; la información disponible es muy escasa (repositorio de 0,1 GB, sin descargas ni documentación adicional).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Demucs v4 (diseño de Meta) aplicado en MVSEP-CDX23; red neuronal para separación de fuentes de audio |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; depende de la ventana de procesamiento, no especificada) |
| Tipos de cuantizacion | INT8 (única versión publicada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; procesa señal de audio) |
| Licencia | MIT |
| Formato de pesos | ONNX (cuantizado a INT8) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Demucs v4, el diseño de separación de fuentes de Meta, adaptado por ZFTurbo en el proyecto MVSEP-CDX23-Cinematic-Sound-Demixing. Se trata de un modelo de dominio de audio que opera sobre la señal para descomponerla en tres stems (diálogo, efectos y música), no de un transformer de texto. La versión publicada aquí es una conversión a ONNX con reducción de pesos a INT8, orientada a inferencia en navegador.

No se dispone de datos sobre el volumen de entrenamiento, la composición del dataset, el uso de técnicas de ajuste fino supervisado o preferencias, ni sobre innovaciones de inferencia (decodificación especulativa, atención lineal, etc.). Tampoco se detalla el esquema exacto de cuantización (por tensor, por canal, calibración) ni la pérdida de calidad asociada al paso a INT8. Toda la información de entrenamiento reside en los repositorios originales de MVSEP-CDX23 y Demucs, no en la model card de este artefacto.

## Capacidades

- Separación de audio en tres pistas: diálogo, efectos de sonido y música a partir de una mezcla.
- Procesamiento de audio cinematográfico (bandas sonoras de películas y vídeo), que es el dominio para el que se diseñó CDX23.
- Ejecución en navegador mediante ONNX Runtime Web, gracias al formato ONNX y a la cuantización INT8.
- Portabilidad a entornos sin PyTorch ni GPU dedicada (CPU, WebAssembly, WebGPU).
- No se documentan capacidades de tool calling, agentes, visión, generación de texto ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Postproducción de audio en el navegador: un editor web puede cargar el ONNX en el cliente y separar diálogo, efectos y música de un clip sin subir el material a un servidor, usando los pesos INT8 para mantener el tamaño manejable.
- Doblaje y localización: extraer la pista de diálogo limpia para sustituirla por la versión doblada manteniendo efectos y música intactos, un flujo estándar en estudios de doblaje.
- Accesibilidad y subtitulado: aislar el diálogo para alimentar un sistema de transcripción o reconocimiento de voz con menos ruido de fondo y música.
- Creación de contenido y remezclas: separar stems para reutilizar efectos o música en nuevos montajes, con la ventaja de poder hacerlo localmente.
- Investigación y docencia con Demucs/MVSEP: disponer de una versión ONNX ligera para prototipos reproducibles y comparativas de cuantización INT8 frente a FP32.
- Aplicaciones web offline o de privacidad: procesar audio sensible (entrevistas, material confidencial) íntegramente en el dispositivo del usuario, sin envío a la nube.
- Automatización de pipelines de vídeo: integrar la separación de stems como paso previo en flujos de generación de pistas de accesibilidad o audiodescripción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas (SDR, SI-SDR u otras habituales en separación de fuentes) ni comparativas con el modelo original en FP32 o con otras variantes de MVSEP-CDX23.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,1 GB, lo que da una cota superior aproximada del tamaño de los pesos INT8; conviene validar el consumo real con el runtime elegido.
- GPU recomendadas: no disponibles. Al ser un artefacto ONNX INT8 orientado a navegador, se espera que funcione en CPU y en GPUs de consumo a través de ONNX Runtime Web (WebGPU) o de un runtime ONNX local.
- Cabe en GPU de consumo: previsiblemente sí, al estar cuantizado a INT8 y ser un modelo de audio de tamaño modesto; no se especifican requisitos mínimos.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web para navegador); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de separación de audio.
- Latencia y throughput: no disponibles. Dependerán de la duración del audio, del backend (CPU/WebGPU) y del esquema de procesamiento por ventanas.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Formato | Separación | Disponibilidad |
|---|---|---|---|---|---|
| unscore-model (este artefacto) | Demucs v4 / MVSEP-CDX23, INT8 | MIT | ONNX | Diálogo / efectos / música | Hugging Face, 0 descargas |
| MVSEP-CDX23 original (ZFTurbo) | Demucs v4 adaptado | MIT | Pesos originales (no ONNX) | Diálogo / efectos / música | GitHub de ZFTurbo |
| Demucs v4 (Meta) | Demucs | MIT | PyTorch | Stems musicales (batería, bajo, voz, otros) | Repositorio de Meta |

El valor diferencial de este artefacto frente a los dos originales es la cuantización INT8 y el formato ONNX para ejecución en navegador; en calidad y datos de entrenamiento depende íntegramente del MVSEP-CDX23 original, cuyas métricas no aparecen en esta model card.

## Limitaciones y advertencias

- Información muy escasa: la model card apenas describe los pesos, el esquema de cuantización ni los resultados; no hay métricas que permitan estimar la pérdida de calidad del paso a INT8.
- Artefacto derivado: el mérito del modelo corresponde a Roman Solovyev (ZFTurbo) y a Demucs de Meta; conviene citar y verificar las licencias originales (`mvsep-cdx23.txt`, `demucs.txt`) antes de redistribuir.
- Sin descargas ni validación de la comunidad: 0 descargas y 0 likes en el momento de crear la ficha; el uso en producción exige pruebas propias de calidad de separación.
- Licencia MIT: permite uso comercial y modificación, siempre que se conserve el aviso de copyright y las atribuciones de los modelos originales.
- No es un modelo de lenguaje: no debe esperarse generación de texto, razonamiento, tool calling ni capacidades multilingües.
- Riesgo de artefactos y sangrado entre stems inherente a la separación de fuentes, exacerbado por la cuantización INT8; se recomienda evaluar con material representativo antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/invictuspapi/unscore-model
- MVSEP-CDX23 original (ZFTurbo): https://github.com/ZFTurbo/MVSEP-CDX23-Cinematic-Sound-Demixing
- Demucs v4 (Meta): https://github.com/facebookresearch/demucs
