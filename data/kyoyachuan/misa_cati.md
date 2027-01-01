# kyoyachuan/MISA_CATI

## Resumen

MISA_CATI es un modelo de segmentación audio-visual referida (Ref-AVS) desarrollado por kyoyachuan (Jun-Chuan Chiew y colaboradores) que, dado un vídeo, una pista de audio y una instrucción textual, segmenta el objeto al que se refiere la instrucción teniendo en cuenta la información sonora. Se construye sobre el modelo multimodal `ByteDance/Sa2VA-1B` y añade un codificador de audio basado en `m-a-p/MERT-v1-330M`, una rama de rechazo y un mecanismo de entrenamiento denominado CATI (Counterfactual Audio-Text Intervention) que busca mejorar el anclaje entre audio y texto.

El repositorio no contiene un modelo autónomo, sino dos checkpoints (`.pth`) que se cargan sobre una revisión fijada del repositorio base: un checkpoint de preentrenamiento para alinear audio y texto y un checkpoint de ajuste fino para Ref-AVS con CATI, que es el que reproduce los resultados publicados. La licencia es Apache 2.0 y el tamaño total del repositorio es de 1,0 GB.

Su relevancia radica en el problema del «sesgo de modalidad» en Ref-AVS, donde los modelos tienden a ignorar el audio y basarse solo en el texto y la imagen; CATI introduce intervenciones contrafactuales sobre audio y texto para forzar al modelo a usar realmente la señal acústica. La información disponible no detalla el número de parámetros totales ni la longitud de contexto del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal audio-visual (base Sa2VA-1B: LLM + vision encoder con decodificador de segmentación) + audio encoder MERT-v1-330M + audio projector + rama de rechazo |
| Parametros totales | no disponible (repo de 1,0 GB con dos checkpoints; base Sa2VA-1B y MERT-v1-330M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones en texto; idioma del dataset no especificado) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pth` (`torch.save` con clave `state_dict`: `pretrain.pth`, `finetune.pth`) |

## Arquitectura y entrenamiento

MISA se apoya en `ByteDance/Sa2VA-1B`, un modelo de segmentación visual referida que combina un modelo de lenguaje con un codificador de imagen y una cabeza de segmentación, y le incorpora un codificador de audio `m-a-p/MERT-v1-330M` conectado mediante un projector de audio que traduce características de MERT al espacio de embeddings del LLM. Además incluye una rama de rechazo (rejection branch) y una cabeza de proyección de segmentación con un grounding encoder ajustado.

El entrenamiento se divide en dos etapas. La primera (`pretrain.pth`) alinea audio y texto entrenando el projector de audio para que los tokens acústicos sean semánticamente significativos para el LLM antes del Ref-AVS. La segunda (`finetune.pth`) aplica ajuste fino por instrucciones para Ref-AVS con CATI, actualizando el projector de audio, un adaptador LoRA sobre el lenguaje, el grounding encoder y la cabeza de segmentación. CATI (Counterfactual Audio-Text Intervention) introduce intervenciones contrafactuales en audio y texto durante el entrenamiento para contrarrestar el sesgo de modalidad y obligar al modelo a fundamentar la segmentación en la señal de audio. Los datasets citados son `kyoyachuan/CATI_audio` y `Gh0stAR/Ref-AVS-Bench`. No se dispone de datos sobre número de tokens de entrenamiento ni sobre uso de RLHF/DPO.

## Capacidades

- Segmentación audio-visual referida: genera máscaras de segmentación del objeto indicado por una instrucción textual en un vídeo, condicionadas por el audio.
- Anclaje audio-texto: el projector de audio alinea características de MERT con el espacio de embeddings del LLM.
- Rama de rechazo: capacidad de descartar o rechazar referencias no válidas o no presentes (según la descripción de la arquitectura).
- Razonamiento multimodal guiado por instrucciones (heredado de Sa2VA-1B).
- Procesamiento de vídeo con pista de audio e instrucción de texto.
- No se documentan capacidades de tool calling, agentes, thinking mode ni multilingüismo explícito.

## Casos de uso

- Segmentación de eventos sonoros en vídeo: localizar y segmentar la fuente de un sonido (por ejemplo, el instrumento que suena) usando audio e instrucción textual; adecuado porque el modelo integra MERT y CATI para evitar ignorar el audio.
- Edición y postproducción de vídeo: aislar objetos referidos por descripción y sonido para rotoscopia o efectos; el modelo devuelve máscaras de segmentación directamente.
- Análisis de escenas con múltiples objetos: distinguir entre objetos visualmente similares usando la pista de audio como desambiguador.
- Investigación en Ref-AVS: el checkpoint `finetune.pth` reproduce los resultados del paper sobre `Gh0stAR/Ref-AVS-Bench`, útil como línea base reproducible.
- Detección y filtrado de referencias inválidas: la rama de rechazo permite identificar instrucciones que no corresponden a ningún objeto presente.
- Sistemas de vigilancia o monitorización con audio: segmentar la fuente de sonidos anómalos (alarmas, cristales rotos) en grabaciones, condicionando la máscara al evento acústico.
- Robótica o conducción asistida con percepción audio-visual: localizar fuentes sonoras relevantes en el entorno combinando vídeo y audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 1,0 GB con dos checkpoints `.pth`, pero la inferencia requiere además cargar el modelo base `ByteDance/Sa2VA-1B` (≈1B parámetros) y el codificador `m-a-p/MERT-v1-330M` (≈330M parámetros).
- GPU recomendadas: no disponible; por el tamaño del modelo base (1B + 330M) es previsible que funcione en GPU de gama alta de consumo, pero no hay datos confirmados en la información proporcionada.
- ¿Cabe en GPU de consumo?: no disponible de forma confirmada.
- Opciones de despliegue: no disponible (los pesos son `.pth` y requieren el repositorio de código `kyoyachuan/CATI` y la revisión fijada de `ByteDance/Sa2VA-1B`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MISA_CATI | no disponible (base Sa2VA-1B + MERT-v1-330M) | no disponible | Ref-AVS (segmentación audio-visual referida) | Apache 2.0 | Hugging Face (checkpoints `.pth`) |
| ByteDance/Sa2VA-1B | ≈1B (no confirmado en la info) | no disponible | Segmentación visual referida | no disponible | Hugging Face (repo base citado) |
| m-a-p/MERT-v1-330M | ≈330M (no confirmado en la info) | no disponible | Codificador de audio (representaciones musicales/audio) | no disponible | Hugging Face (repo base citado) |

No se dispone de otros modelos comparables de Ref-AVS en la información proporcionada.

## Limitaciones y advertencias

- Los checkpoints no son un modelo autónomo: requieren cargarse sobre una revisión fijada de `ByteDance/Sa2VA-1B` y el código del repositorio `kyoyachuan/CATI`; sin ellos no son utilizables.
- El repositorio incluye dos checkpoints (`pretrain.pth` y `finetune.pth`); solo `finetune.pth` reproduce los resultados de Ref-AVS publicados, según la model card.
- No hay información sobre sesgos, idiomas soportados ni comportamiento fuera de dominio.
- Riesgo de alucinación de máscaras en escenarios sin fuente sonora correspondiente; la rama de rechazo mitiga pero no elimina este riesgo (no hay métricas publicadas en la información disponible).
- No se documentan límites de longitud de contexto ni de duración de vídeo.
- No se dispone de resultados de benchmarks verificados en la información proporcionada, por lo que las afirmaciones de rendimiento no se pueden contrastar.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos base (`ByteDance/Sa2VA-1B`, `m-a-p/MERT-v1-330M`), no indicadas aquí.
- Repositorio con 0 descargas y 1 like en el momento de la consulta; madurez y mantenimiento no garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/kyoyachuan/MISA_CATI
- Paper (arXiv): https://arxiv.org/abs/2612.44220
- Paper (Hugging Face): https://huggingface.co/papers/2612.44220
- Página del proyecto: https://kyoyachuan.github.io/CATI/
- Código: https://github.com/kyoyachuan/CATI
- Dataset de audio: https://huggingface.co/datasets/kyoyachuan/CATI_audio
- Benchmark Ref-AVS: https://huggingface.co/datasets/Gh0stAR/Ref-AVS-Bench
- Modelo base: https://huggingface.co/ByteDance/Sa2VA-1B
- Codificador de audio: https://huggingface.co/m-a-p/MERT-v1-330M
