# diarizeapp/efficienttam

## Resumen

EfficientTAM-Mobile (Ti 512×512) es un conjunto de pesos empaquetados en FP16 para computación mediante compute shaders, derivado del modelo Efficient Track Anything (EfficientTAM) de Yunyang Xu y colaboradores, y publicado por diarizeapp. El modelo resuelve la segmentación de vídeo promptable, es decir, la generación de máscaras de objetos a lo largo de fotogramas de vídeo guiadas por indicaciones (puntos, cajas o máscaras), sin necesidad de recalcular el modelo completo en cada frame.

La relevancia de esta publicación no está en la arquitectura original (que hereda de EfficientTAM), sino en el formato de empaquetado: un único fichero `efficienttam_ti_512x512_fp16.etamw` con cabecera `ETAMW001`, pensado para ser cargado por una implementación pura en Rust sobre `wgpu`, sin dependencias de ONNX Runtime ni de PyTorch en tiempo de inferencia. Esto lo hace adecuado para despliegues nativos, multiplataforma y de baja fricción en aplicaciones de escritorio o móviles que necesiten segmentación de vídeo en el dispositivo.

El repositorio tiene un tamaño declarado de 0.0 GB y no registra descargas ni likes en el momento de la consulta, lo que sugiere una publicación muy reciente o de nicho. La información disponible sobre parámetros totales, contexto y datos de entrenamiento es limitada; se detalla a continuación lo que puede confirmarse.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EfficientTAM (tracker de vídeo promptable basado en el diseño de Segment Anything 2, con variante Tiny) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; opera sobre fotogramas y memoria de seguimiento) |
| Tipos de cuantización | FP16 (formato empaquetado propietario `ETAMW001`) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.etamw` (FP16, compute shaders para `wgpu`); no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

EfficientTAM es un modelo de segmentación de vídeo promptable que sigue la estela de SAM 2, pero con un diseño orientado a eficiencia: reduce el coste computacional del codificador de imagen y del módulo de memoria de seguimiento para permitir inferencia en tiempo real o casi real. La variante publicada aquí es la "Ti" (Tiny) con resolución de entrada de 512×512, lo que la sitúa en el extremo de menor coste de la familia EfficientTAM.

Los detalles concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. El modelo base, `yunyangx/efficient-track-anything`, es un finetune/derivado del trabajo original de EfficientTAM; esta publicación de diarizeapp no documenta un reentrenamiento propio, sino un empaquetado de pesos para un runtime distinto. La innovación técnica destacable es el formato `ETAMW001`: pesos FP16 empaquetados para ser consumidos por compute shaders de `wgpu`, eliminando la dependencia de ONNX y permitiendo ejecución nativa en Rust sobre Vulkan, Metal, DX12 o WebGPU.

## Capacidades

- Segmentación de vídeo promptable: genera máscaras de objetos a partir de indicaciones como puntos, cajas o máscaras iniciales.
- Seguimiento temporal: mantiene la identidad de los objetos a lo largo de los fotogramas mediante un módulo de memoria.
- Generación de máscaras (pipeline `mask-generation`): produce máscaras densas por objeto.
- Inferencia en dispositivo mediante `wgpu`: ejecución nativa en Rust sin ONNX Runtime ni PyTorch.
- Multiplataforma por diseño: al usar `wgpu`, puede ejecutarse sobre Vulkan, Metal, DX12 y WebGPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo puramente visual.

## Casos de uso

- Segmentación de objetos en vídeo en aplicaciones de escritorio: integrar el modelo en una app Rust que cargue el fichero `.etamw` y ejecute los compute shaders sobre la GPU del usuario, sin instalar dependencias de Python.
- Edición de vídeo asistida: permitir al usuario seleccionar un objeto con un clic y propagar la máscara a lo largo de la secuencia para rotoscopia o sustitución de fondo.
- Videoconferencia y efectos en tiempo real: segmentar al hablante para desenfoque o sustitución de fondo en el dispositivo, aprovechando la variante Tiny y la resolución 512×512 para mantener latencia baja.
- Análisis deportivo o de vigilancia: seguir jugadores o vehículos entre fotogramas para extraer trayectorias y métricas de movimiento.
- Anotación automática de datasets: generar máscaras preliminares sobre vídeo que luego se revisan manualmente, reduciendo el coste de etiquetado.
- Aplicaciones móviles o web con WebGPU: desplegar segmentación de vídeo en el navegador o en dispositivos sin GPU dedicada, gracias a la portabilidad de `wgpu`.
- Procesamiento de vídeo por lotes en servidores sin stack de Python: usar el runtime Rust para pipelines de segmentación en producción con menor superficie de dependencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de J&F, IoU, latencia ni throughput para esta variante empaquetada.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; al ser una variante Tiny en FP16 a 512×512, el consumo debería ser moderado, pero no se confirma cifra alguna.
- GPU recomendadas: no disponible. Al ejecutarse sobre `wgpu`, es compatible con GPUs que soporten Vulkan, Metal o DX12; se espera que funcione en GPUs integradas y dedicadas de gama media, pero no hay datos de rendimiento.
- ¿Cabe en GPU de consumo? Previsiblemente sí, dada la variante Tiny y el formato FP16, pero no se dispone de confirmación oficial.
- Opciones de despliegue: runtime Rust propio basado en `wgpu`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diarizeapp/efficienttam (esta ficha) | no disponible (variante Tiny) | 512×512 | `.etamw` FP16 para `wgpu` | Apache 2.0 | Hugging Face |
| yunyangx/efficient-track-anything | no disponible | múltiples variantes | pesos originales (PyTorch) | no disponible en la información | Hugging Face |
| SAM 2 (Meta) | no disponible en la información | múltiples | PyTorch | no disponible en la información | no disponible en la información |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Información muy escasa: la model card es mínima y no documenta parámetros, entrenamiento ni métricas; evaluar su calidad en producción requiere pruebas propias.
- Formato propietario: el fichero `.etamw` solo es utilizable por el runtime de `diarize`; no es directamente cargable por PyTorch, ONNX ni otras herramientas estándar.
- Dependencia del ecosistema `wgpu`: el rendimiento y la compatibilidad dependen de los drivers y del soporte de compute shaders del dispositivo.
- Riesgo de sesgos y alucinaciones visuales: como todo modelo de segmentación, puede fallar en objetos ocluidos, bordes ambiguos o escenas con poco contraste; no se documentan sesgos específicos.
- Sin capacidades lingüísticas ni de razonamiento: no es adecuado para tareas de texto, código o agentes.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las obligaciones de atribución y el estado de la licencia del modelo base.
- Repositorio sin descargas ni validación comunitaria: no hay evidencia pública de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/diarizeapp/efficienttam
- Modelo base: https://huggingface.co/yunyangx/efficient-track-anything
