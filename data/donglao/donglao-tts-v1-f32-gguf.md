# DongLao/DongLao-TTS-v1-f32-gguf

## Resumen

DongLao-TTS-v1-f32-gguf es la version cuantizada en formato GGUF de precision f32 del modelo de sintesis de voz DongLao-TTS-v1, desarrollado por DongLao. Se trata de un sistema de text-to-speech con clonacion de voz zero-shot: a partir de una muestra de audio de aproximadamente 5 segundos de cualquier hablante, es capaz de generar voz nueva sin reentrenamiento. Soporta vietnamita, ingles y frases con code-switching entre ambos idiomas.

El modelo sigue un esquema de destilacion student/teacher: la variante student tiene unos 28,6 millones de parametros y esta optimizada para ejecucion en CPU mediante un runtime C++ sin dependencias de Python, con un tiempo hasta el primer audio (TTFA) inferior a 50 ms en modo streaming y una velocidad de 18 a 28 veces el tiempo real sobre 4 hilos de CPU. La variante teacher ofrece la mayor calidad. El repositorio completo pesa aproximadamente 0,2 GB y los metadatos del Hub registran 39.750.594 parametros de pesos completos.

Su relevancia actual radica en que demuestra que la clonacion de voz de calidad utilizable puede ejecutarse en hardware modesto (87-178 MiB de RAM en GGUF, sin GPU), lo que facilita el despliegue en entornos de produccion con restricciones de recursos y abre la puerta a aplicaciones de voz en tiempo real en dispositivos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS con encoder de voz y decoder; detalles de arquitectura no especificados en la informacion proporcionada) |
| Parametros totales | 39.750.594 (metadatos del Hub); variante student: 28,6M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | f32 (GGUF); existe variante ONNX en el repositorio base |
| Idiomas soportados | Vietnamita (vi), ingles (en), con soporte de code-switching vi-en |
| Licencia | MIT |
| Formato de pesos | GGUF (f32), ONNX (variante separada) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo mas alla de que se trata de un sistema TTS con dos variantes: student (28,6M parametros, orientada a velocidad y ejecucion en CPU) y teacher (mayor calidad). El modelo incorpora un encoder de voz separado (`VoiceEncoder`) que no esta incluido en el archivo GGUF y que se distribuye en formato ONNX (3 archivos, aproximadamente 312 MiB). Este encoder transforma una muestra de audio de referencia en una representacion numpy de dimensiones [numero de fotogramas, 64], procesable en aproximadamente 0,55 segundos.

El entrenamiento se realizo sobre dos datasets propios: DongLaoAudio-Vi-5000h (5000 horas de audio en vietnamita) y DongLaoAudio-Vi-En-2000h (2000 horas de audio vi-en). La model card referencia varios articulos de arXiv (2509.06926, 2306.06546, 2505.18825, 2406.11838, 2104.09864, 2505.16932, 2506.04152), aunque no se especifica en la informacion proporcionada cual corresponde a cada componente tecnico. No se mencionan detalles sobre RLHF, DPO ni la composicion exacta del dataset.

Una innovacion destacable es la opcion de salida a 48 kHz mediante el modulo DongLao-AudioSR (ejecutable en CPU), frente a la salida por defecto de 24 kHz. Tambien se menciona soporte de streaming y un modo de precision de referencia (f32) para la variante GGUF.

## Capacidades

- Sintesis de voz (text-to-speech) en vietnamita, ingles y frases mixtas vi-en (code-switching).
- Clonacion de voz zero-shot a partir de una muestra de audio de 3 a 10 segundos (se utilizan hasta 5 segundos, cortados en el ultimo punto de pausa).
- Streaming con tiempo hasta el primer audio inferior a 50 ms.
- Ejecucion en CPU mediante runtime C++ sin Python en tiempo de ejecucion.
- Ejecucion en GPU o CPU; soporte de ONNX sin PyTorch.
- 655 voces integradas de sintesis (no voces reales) incluidas en el paquete `donglaotts`, con filtrado por idioma y genero.
- Salida de audio a 24 kHz por defecto y opcion de 48 kHz con DongLao-AudioSR.
- API REST y interfaz web incluidas en el repositorio de codigo fuente.
- No se mencionan capacidades de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo TTS).

## Casos de uso

- Atencion al cliente automatizada: generar respuestas de voz personalizadas con la voz de un agente o locutor concreto a partir de una muestra de 5 segundos, util para IVR y asistentes telefonicos en vietnamita e ingles.
- Audiolibros y narracion de contenidos: sintetizar textos largos con una voz consistente gracias a las 655 voces integradas o a una voz clonada, con salida a 24 kHz o 48 kHz segun la calidad requerida.
- Accesibilidad y lectura de pantalla: integrar el modelo en aplicaciones que lean contenido en voz alta en dispositivos sin GPU, aprovechando el consumo de 87-178 MiB de RAM en GGUF.
- Contenido educativo con code-switching: generar material de aprendizaje de idiomas donde las frases mezclan vietnamita e ingles, un caso frecuente en el sudeste asiatico.
- Prototipado rapido de interfaces de voz: el TTFA inferior a 50 ms y la ejecucion en CPU permiten iterar en entornos de desarrollo sin infraestructura GPU.
- Doctado y generacion de avisos en produccion: crear mensajes de voz dinamicos (notificaciones, recordatorios) en pipelines backend con la API REST incluida en el repositorio.
- Investigacion en clonacion de voz: el modelo y el codigo de entrenamiento completos bajo licencia MIT permiten reproducir y extender el trabajo en entornos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MOS, MMLU, etc.) en la informacion disponible. La model card proporciona datos de rendimiento de inferencia:

| Metrica | Valor |
|---|---|
| Parametros variante student | 28,6M |
| TTFA en streaming | < 50 ms |
| Velocidad en CPU (4 hilos) | 18-28x tiempo real |
| RAM en GGUF | 87-178 MiB |
| RAM en ONNX | ~430 MiB |
| Tamano del repositorio | 0,2 GB (152 MiB el archivo GGUF) |
| Salida de audio | 24 kHz por defecto; 48 kHz opcional |

Las condiciones exactas de medida se remiten a la seccion de velocidad de la model card, no incluida en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en CPU consume 87-178 MiB de RAM (GGUF) o aproximadamente 430 MiB (ONNX).
- GPU recomendadas: no se especifican; el modelo esta disenado para CPU y puede ejecutarse en GPU si se dispone de ella.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU dedicada.
- Opciones de despliegue: runtime C++ propio (`libdtts_c.so`), paquete Python `donglaotts` con extra ONNX, API REST y interfaz web del repositorio `donglao-tts`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFA inferior a 50 ms en streaming; 18-28x tiempo real en 4 hilos de CPU. El encoder de voz tarda aproximadamente 0,55 segundos por muestra.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia cualitativa, los sistemas TTS zero-shot habituales (por ejemplo, variantes de XTTS o modelos de clonacion de voz basados en difusion) suelen requerir GPU para inferencia en tiempo real y tienen tamanos de parametros mayores, pero no se dispone de cifras verificadas en esta ficha para establecer una comparacion numerica.

## Limitaciones y advertencias

- Solo soporta vietnamita e ingles; no hay soporte declarado para castellano ni otros idiomas.
- La calidad de la voz clonada depende de la calidad de la muestra: ruido, reverberacion o musica de fondo en la grabacion se transfieren a la voz generada.
- La muestra de referencia debe ser de un unico hablante, de 3 a 10 segundos, sin silencio prolongado al inicio.
- Riesgo de uso indebido en suplantacion de voz: la model card exige usar solo voces de personas que hayan dado su consentimiento; no se mencionan mecanismos tecnicos de marca de agua o deteccion.
- Las 655 voces integradas son sinteticas, no de personas reales.
- El encoder de voz no esta incluido en el GGUF y requiere descargar archivos ONNX adicionales (aproximadamente 312 MiB) para clonar voces nuevas.
- No se dispone de datos sobre sesgos, tasas de alucinacion o comportamiento en textos fuera de dominio.
- La licencia MIT permite uso comercial sin restricciones declaradas, pero la responsabilidad sobre el consentimiento de las voces clonadas recae en el usuario.
- El proyecto es reciente (repositorio creado en diciembre de 2026) y con pocas descargas (468) y ningun like, por lo que la madurez y el soporte comunitario son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/DongLao/DongLao-TTS-v1-f32-gguf
- Modelo base: https://huggingface.co/DongLao/DongLao-TTS-v1
- Variante ONNX: https://huggingface.co/DongLao/DongLao-TTS-v1-onnx
- Codigo fuente: https://github.com/DongLaoAI/donglao-tts
- Dataset vietnamita: https://huggingface.co/datasets/DongLao/DongLaoAudio-Vi-5000h
- Dataset vi-en: https://huggingface.co/datasets/DongLao/DongLaoAudio-Vi-En-2000h
- Articulos referenciados: arxiv:2509.06926, arxiv:2306.06546, arxiv:2505.18825, arxiv:2406.11838, arxiv:2104.09864, arxiv:2505.16932, arxiv:2506.04152
