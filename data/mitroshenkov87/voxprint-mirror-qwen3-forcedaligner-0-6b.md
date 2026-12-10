# Mitroshenkov87/voxprint-mirror-qwen3-forcedaligner-0.6b

## Resumen

voxprint-mirror-qwen3-forcedaligner-0.6b es un espejo (mirror) sin modificaciones del modelo Qwen/Qwen3-ForcedAligner-0.6B, publicado por el usuario Mitroshenkov87 como fuente de descarga alternativa para la aplicacion de clonacion de voz y audiolibros Voxprint. No se trata de un modelo nuevo ni de un fine-tuning: los pesos son identicos byte a byte al commit `c7cbfc2048c462b0d63a45797104fc9db3ad62b7` del repositorio original, y solo difiere la model card. El modelo subyacente pertenece a la familia Qwen3-ASR desarrollada por el equipo Qwen de Alibaba.

Qwen3-ForcedAligner-0.6B es un modelo especializado en alineamiento forzado (forced alignment), es decir, la prediccion de marcas temporales para unidades arbitrarias (fonemas, palabras, caracteres) dentro de un audio de hasta 5 minutos en 11 idiomas. Segun la model card original, su precision de timestamps supera a la de los modelos de alineamiento forzado de tipo end-to-end. Es un modelo de inferencia no autorregresiva (NAR), lo que lo diferencia de los modelos ASR generativos de la misma familia.

El interes practico de esta ficha es doble: por un lado documenta un modelo de alineamiento temporal de 917 millones de parametros con licencia Apache-2.0; por otro, ilustra el patron de espejos comunitarios que garantizan disponibilidad de pesos cuando la descarga desde el repositorio original no es viable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (tag `qwen3_asr`); variante de alineamiento forzado no autorregresiva (NAR) |
| Parametros totales | 917.728.896 (segun safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible; el modelo procesa audio de hasta 5 minutos por segmento |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | chino, ingles, cantonés, frances, aleman, italiano, japones, coreano, portugues, ruso y espanol (11 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 1,8 GB |
| Modelo base | Qwen/Qwen3-ForcedAligner-0.6B |
| Modo de inferencia | NAR (no autorregresivo) |
| Tipo de audio | voz (speech) |

## Arquitectura y entrenamiento

La model card original describe Qwen3-ForcedAligner-0.6B como parte de la familia Qwen3-ASR, que se apoya en la capacidad de comprension de audio del modelo fundacional Qwen3-Omni y en datos de entrenamiento de voz a gran escala. El alineador emplea inferencia no autorregresiva (NAR), lo que implica que predice directamente las marcas temporales de las unidades solicitadas en lugar de generar la transcripcion token a token. Esta eleccion reduce la latencia frente a esquemas generativos y es coherente con la tarea de alineamiento, donde la secuencia de texto ya se conoce de antemano.

No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. La model card menciona que la familia Qwen3-ASR se entreno con datos de voz a gran escala y que el modelo 1.7B alcanza resultados de estado del arte entre modelos ASR open source, pero no se aportan cifras concretas para el alineador de 0.6B. La innovacion destacable es la prediccion de timestamps para unidades arbitrarias en audio de hasta 5 minutos, con una precision que, segun el autor original, supera a los modelos de alineamiento forzado E2E.

## Capacidades

- Alineamiento forzado: prediccion de marcas temporales para unidades arbitrarias (fonemas, palabras, caracteres) sobre audio de hasta 5 minutos.
- Soporte multilingue en 11 idiomas: chino, ingles, cantonés, frances, aleman, italiano, japones, coreano, portugues, ruso y espanol.
- Inferencia no autorregresiva (NAR), orientada a latencia baja en la tarea de alineamiento.
- Integracion con el ecosistema Qwen3-ASR: el paquete `qwen-asr` y el backend vLLM permiten carga y servicio del modelo.
- No se documentan en la informacion disponible capacidades de generacion de texto libre, razonamiento, codigo, vision, tool calling ni agentes; se trata de un modelo especializado en una unica tarea.
- No se documenta modo thinking ni etiquetas think para este modelo.

## Casos de uso

- Subtitulado y sincronizacion de subtitulos: dado un audio y su transcripcion, el modelo genera los timestamps de cada palabra o frase, lo que permite producir ficheros SRT o VTT alineados con precision en lugar de estimar duraciones.
- Audiolibros y clonacion de voz: es el caso de uso declarado del espejo, ya que Voxprint lo usa como fuente de descarga de respaldo para alinear el texto del libro con el audio generado o grabado.
- Karaoke y resaltado de letras: la alineacion por unidades permite resaltar la palabra o silaba que se esta pronunciando en tiempo real sobre una pista de voz.
- Analisis fonetico y linguistico: investigadores pueden obtener fronteras temporales a nivel de fonema para estudios de prosodia, duracion vocalica o ritmo en corpus multilingues.
- Entrenamiento de modelos TTS: los timestamps alineados sirven para construir datasets de texto-audio pareados a nivel de palabra, necesarios para entrenar sintetizadores de voz.
- Busqueda y recuperacion en archivos de audio: indexar transcripciones con marcas temporales permite saltar al instante exacto de una mencion dentro de horas de grabacion segmentada en bloques de hasta 5 minutos.
- Control de calidad de transcripciones ASR: comparar los timestamps del alineador con los de un sistema ASR permite detectar desalineaciones y errores de segmentacion en pipelines de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card original afirma que la precision de timestamps de Qwen3-ForcedAligner-0.6B supera a la de los modelos de alineamiento forzado E2E, pero no incluye cifras concretas en el extracto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: con 917,7 millones de parametros en safetensors (aproximadamente 1,8 GB en precision de origen), la inferencia en FP16 requiere del orden de 2 GB de VRAM mas el overhead de activaciones y del encoder de audio; en cuantizaciones de 8 bits o 4 bits el peso se reduce aproximadamente a 1 GB o 0,5 GB respectivamente, aunque no se confirman formatos GGUF en la informacion disponible.
- GPU recomendadas: cualquier GPU consumer moderna con 4 GB o mas de VRAM deberia poder ejecutar el modelo en FP16; para lotes grandes o servicio concurrente se recomiendan A100, H100 o L40S.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y equivalentes, dado el reducido tamano del modelo.
- Opciones de despliegue: paquete oficial `qwen-asr` con backends transformers y vLLM; la model card menciona soporte de inferencia por lotes con vLLM, servicio asincrono e inferencia en streaming para la familia ASR. No se confirma soporte de llama.cpp u Ollama para este modelo concreto.
- Latencia y throughput: no disponibles para el alineador; la model card solo aporta la cifra de 2000 veces de throughput a concurrencia 128 para el modelo Qwen3-ASR-0.6B, no para el alineador.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ForcedAligner-0.6B (este espejo) | 917,7 M | Alineamiento forzado NAR | 11 | Apache-2.0 | Hugging Face (original y espejo) |
| Qwen3-ASR-0.6B | no disponible en la informacion | ASR + identificacion de idioma | 30 idiomas y 22 dialectos chinos | no disponible en la informacion | Hugging Face |
| Qwen3-ASR-1.7B | no disponible en la informacion | ASR + identificacion de idioma | 30 idiomas y 22 dialectos chinos | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones completas de modelos de alineamiento forzado de otros proveedores en la informacion proporcionada, por lo que la comparativa se limita a los modelos de la propia familia Qwen3-ASR.

## Limitaciones y advertencias

- Es un espejo no oficial: el mantenimiento, las actualizaciones y el soporte dependen del autor del espejo, no del equipo Qwen; conviene verificar el commit original antes de usarlo en produccion.
- Modelo especializado: no es un modelo de proposito general; no genera texto libre ni razona, y su uso fuera del alineamiento forzado no esta soportado.
- Limite de duracion: el audio debe segmentarse en bloques de hasta 5 minutos; audios mas largos requieren troceado previo y gestion de fronteras.
- Cobertura linguistica limitada a 11 idiomas; no incluye dialectos chinos, a diferencia de los modelos ASR de la familia.
- Solo admite audio de voz; no se documenta soporte para canto, musica con fondo musical ni otros tipos de audio.
- Riesgo de desalineacion en audio con ruido, solapamiento de hablantes o transcripciones incorrectas; la calidad de los timestamps depende de que el texto de entrada coincida con el audio.
- No se han publicado en la informacion disponible datos sobre sesgos, tasas de alucinacion ni evaluaciones independientes del alineador.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion; aun asi, debe conservarse el aviso de licencia y la atribucion a los autores originales.
- El espejo declara pesos identicos byte a byte al commit original, verificado mediante un manifiesto SHA-256 en el repositorio Voxprint; se recomienda validar dicho manifiesto si la integridad es critica.

## Enlaces

- Espejo en Hugging Face: https://huggingface.co/Mitroshenkov87/voxprint-mirror-qwen3-forcedaligner-0.6b
- Modelo original: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B
- Repositorio Voxprint: https://github.com/Mitroshenkov87/voxprint
- Paper referenciado en los tags: arxiv:2601.21337 (https://arxiv.org/abs/2601.21337)
- Imagen de introduccion de Qwen3-ASR: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-ASR-Repo/qwen3_asr_introduction.png
- Diagrama de arquitectura de Qwen3-ASR: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-ASR-Repo/overview.jpg
