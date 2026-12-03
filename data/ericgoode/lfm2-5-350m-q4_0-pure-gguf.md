# ericgoode/LFM2.5-350M-Q4_0-pure-GGUF

## Resumen

LFM2.5-350M-Q4_0-pure-GGUF es una cuantizacion Q4_0 del modelo LiquidAI/LFM2.5-350M, publicada por el usuario ericgoode. No se trata de un modelo nuevo ni de un ajuste fino: el autor aplica exclusivamente `llama-quantize --pure` sobre el GGUF F16 oficial de Liquid AI, sin modificar los pesos de ninguna otra forma. El resultado es un fichero de 202.008.288 bytes (unos 0,2 GB) que conserva la arquitectura y el comportamiento del modelo original, pero con pesos de 4 bits.

El modelo base pertenece a la familia LFM2.5 de Liquid AI, una linea de modelos compactos orientados a ejecucion en dispositivo (edge) y despliegue con recursos limitados. Con 354.483.968 parametros totales, esta variante de 350M es la mas pequena de la familia y esta pensada para tareas conversacionales basicas, generacion de texto y prototipado rapido en hardware modesto.

La relevancia de esta publicacion es practica: ofrece una version lista para usar con llama.cpp/Ollama que reduce el peso del F16 original (711 MB) a 202 MB, manteniendo el pipeline conversacional. Es util para desarrolladores que quieran probar LFM2.5-350M en CPU, moviles o GPUs de gama baja sin descargar el modelo completo en precision media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM2.5-350M; arquitectura exacta no detallada en la informacion proporcionada) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (con `--token-embedding-type q4_0` y `--output-tensor-type q4_0`) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Se sabe que LFM2.5-350M es un modelo de la familia LFM2.5 de Liquid AI con 354.483.968 parametros, pero no se especifica si emplea transformer denso, atencion lineal, arquitectura hibrida u otra variante, ni se detallan los datos de entrenamiento, el numero de tokens, la composicion del dataset o si hubo fases de RLHF/DPO.

Respecto a esta publicacion concreta, el proceso de creacion es transparente y reproducible: se parte del fichero F16 `LFM2.5-350M-F16.gguf` del repositorio oficial LiquidAI/LFM2.5-350M-GGUF (commit `657e078c94084481950a2d555a941481f715536b`, 711.485.152 bytes, sha256 `18e2f6b61045bed8c3e8575c01fa7898b2df5ae884964322dcf49e5d12f6eb79`) y se aplica el comando:

```
llama-quantize --pure --token-embedding-type q4_0 --output-tensor-type q4_0 LFM2.5-350M-F16.gguf LFM2.5-350M-Q4_0-pure.gguf q4_0
```

El autor declara explicitamente que los pesos no se modifican de ninguna otra forma: la cuantizacion es el unico cambio. El fichero resultante tiene sha256 `bdb3203fc8d57b531bc99a549ca24230c15afb409c013cb182cb6fca79479ce7`.

## Capacidades

- Generacion de texto y conversacion: el modelo esta etiquetado como `conversational` y es compatible con endpoints, por lo que puede usarse en pipelines de chat multi-turno.
- Inferencia en dispositivo: el tamano reducido (202 MB en Q4_0) permite ejecucion en CPU, moviles y sistemas embebidos mediante llama.cpp.
- Prototipado rapido: adecuado para validar flujos conversacionales antes de escalar a modelos mayores.
- Compatibilidad con llama.cpp/Ollama: al ser GGUF puro, se integra directamente en el ecosistema de inferencia local.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y agentes: no disponible en la informacion proporcionada.
- Vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado de chatbots en local: con 202 MB en Q4_0, el modelo se ejecuta en un portatil sin GPU dedicada mediante llama.cpp u Ollama, lo que permite iterar sobre prompts y flujos conversacionales sin coste de API.
- Aplicaciones moviles y edge: su tamano reducido lo hace apto para integrarse en apps Android/iOS o dispositivos con poca memoria, ofreciendo generacion de texto offline.
- Filtrado y clasificacion de texto ligera: para tareas de etiquetado, resumen corto o reescritura en las que un modelo de 350M es suficiente y se prioriza latencia y coste.
- Pruebas de integracion con llama.cpp: util como modelo de referencia para validar pipelines de inferencia, cuantizacion y servidores compatibles con endpoints antes de desplegar modelos mayores.
- Educacion e investigacion: el autor indica que se creo para un proyecto de curso universitario, por lo que sirve como ejemplo reproducible de cuantizacion GGUF y como material didactico.
- Generacion de texto asistida en herramientas de escritorio: autocompletado, sugerencias o borradores en editores y asistentes locales donde no se quiere enviar datos a la nube.
- Baseline para comparativas de cuantizacion: al ser una cuantizacion "pura" documentada paso a paso, permite medir el impacto de Q4_0 frente a F16 en calidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2-0,5 GB en Q4_0 (el fichero pesa 202 MB; el consumo real depende del contexto y del backend).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; tambien funciona en CPU. No se requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1050, RTX 3050, RTX 4060, etc.), e incluso en GPUs integradas.
- Opciones de despliegue: llama.cpp (nativo), Ollama, servidores compatibles con endpoints (el tag `endpoints_compatible` lo indica), y cualquier runtime que soporte GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera una latencia baja en CPU moderna, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| LFM2.5-350M-Q4_0-pure (este) | 354.483.968 | no disponible | Q4_0 | LFM Open License v1.0 | GGUF |
| LiquidAI/LFM2.5-350M (base F16) | 354.483.968 | no disponible | F16 | LFM Open License v1.0 | GGUF |
| Otros modelos ~350M de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de otros fabricantes en la documentacion proporcionada. La comparacion mas directa es con el propio modelo base en F16, del que esta publicacion es una cuantizacion directa.

## Limitaciones y advertencias

- Capacidad limitada por tamano: con 350M de parametros, el modelo tiene menos capacidad de razonamiento, conocimiento factual y coherencia en contextos largos que modelos de mayor escala; es previsible una mayor tasa de alucinacion en preguntas factuales.
- Sesgos: no se documentan sesgos especificos en la informacion proporcionada, pero al ser un modelo pequeno entrenado con datos no detallados, pueden aparecer sesgos inheritos al corpus.
- Contexto e idiomas: no se especifica la longitud de contexto ni los idiomas soportados, lo que impide garantizar un rendimiento multilingue o conversaciones largas.
- Licencia: LFM Open License v1.0. Es una licencia "other"; antes de uso comercial es imprescindible revisar el fichero LICENSE del repositorio, ya que puede imponer restricciones adicionales.
- Cuantizacion Q4_0: la reduccion a 4 bits puede degradar la calidad frente al F16 original, especialmente en tareas sensibles a la precision numerica o al razonamiento complejo. El autor no publica evaluaciones comparativas.
- Mantenimiento: es una publicacion de un tercero (ericgoode) para un proyecto de curso, con 0 likes y 170 descargas; no es un artefacto oficial de Liquid AI y podria no recibir actualizaciones.
- Reproducibilidad: el autor documenta el comando y los hashes, lo que permite verificar la integridad, pero no se incluyen evaluaciones de calidad.

## Enlaces

- Repositorio de esta cuantizacion: https://huggingface.co/ericgoode/LFM2.5-350M-Q4_0-pure-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- GGUF oficial F16: https://huggingface.co/LiquidAI/LFM2.5-350M-GGUF
- Licencia: fichero LICENSE dentro del repositorio de esta cuantizacion (LFM Open License v1.0)
- No se han encontrado papers, blogs, repos adicionales ni demos en la informacion proporcionada.
