# divinetribe/Llama-3.3-70B-Instruct-abliterated-8bit-mlx

## Resumen

Llama-3.3-70B-Instruct-abliterated-8bit-mlx es una cuantizacion en 8 bits, en formato MLX, del modelo huihui-ai/Llama-3.3-70B-Instruct-abliterated, que a su vez deriva del Llama-3.3-70B-Instruct de Meta. El autor de esta version es el usuario divinetribe, y su proposito es ofrecer una variante "abliterated" (con las direcciones de rechazo suprimidas) del modelo de 70.000 millones de parametros, optimizada para ejecutarse en Apple Silicon mediante la libreria MLX y mlx-lm.

El modelo conserva la arquitectura transformer decoder-only densa de Llama 3.3, con 70.553.706.496 parametros totales y una ventana de contexto de 128.000 tokens heredada del modelo original. La cuantizacion a 8 bits reduce el peso del repositorio a unos 75 GB, lo que permite su despliegue en equipos Mac con memoria unificada abundante (Mac Studio, MacBook Pro de gama alta) sin necesidad de GPUs dedicadas.

Su relevancia actual radica en dos factores: por un lado, la posibilidad de ejecutar localmente un modelo de 70B en hardware de consumo Apple con calidad cercana al original gracias a la cuantizacion de 8 bits; por otro, la naturaleza "abliterated" del modelo, que elimina los mecanismos de rechazo del entrenamiento alineado, algo que interesa a investigadores que estudian el comportamiento de modelos sin censura, pero que conlleva riesgos importantes de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.3) |
| Parametros totales | 70.553.706.496 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.3) |
| Tipos de cuantizacion | 8 bits (MLX); el modelo base abliterated admite otras cuantizaciones no incluidas en este repo |
| Idiomas soportados | en, fr, it, pt, hi, es, th, de |
| Licencia | llama3.3 (Llama 3.3 Community License Agreement) |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.3 70B Instruct de Meta: un transformer decoder-only denso con atencion por grupos (GQA), normalizacion RMSNorm y activacion SwiGLU, entrenado originalmente sobre un corpus multilingue de billones de tokens y posteriormente alineado mediante instruccion y preferencias (SFT y optimizacion de preferencias). Sobre esa base, huihui-ai aplico la tecnica de "abliteration", que consiste en identificar y suprimir las direcciones de activacion asociadas al rechazo en el espacio latente, de modo que el modelo deja de negarse a responder a ciertas peticiones. Esta version de divinetribe no reentrena el modelo: unicamente lo cuantiza a 8 bits con las herramientas de MLX para su ejecucion en Apple Silicon.

No se dispone en la informacion proporcionada de detalles sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni los metodos de alineacion empleados mas alla de lo que corresponde al modelo original de Meta. Tampoco se documenta en esta ficha el procedimiento exacto de abliteration aplicado por huihui-ai. La innovacion tecnica destacable de este repositorio concreto es la cuantizacion en 8 bits compatible con mlx-lm, que permite cargar un modelo de 70B en memoria unificada de Apple Silicon con una perdida de calidad reducida respecto al modelo en bfloat16.

## Capacidades

- Generacion de texto conversacional multi-turno en ocho idiomas (ingles, frances, italiano, portugues, hindi, espanol, tailandes y aleman).
- Razonamiento general, respuesta a instrucciones y tareas de conocimiento enciclopedico.
- Generacion de codigo y asistencia en tareas de programacion.
- Razonamiento matematico y resolucion de problemas de varios pasos.
- Capacidad de seguir instrucciones complejas y mantener coherencia en contextos largos de hasta 128.000 tokens.
- Al estar "abliterated", tiende a no rechazar peticiones que el modelo alineado original rechazaria, lo que incluye contenido sensible o restringido.
- No se documenta en la informacion disponible soporte explicito de tool calling nativo, vision ni audio en esta variante.
- No se documenta un modo de razonamiento extendido (etiquetas think) especifico para esta version.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como se comporta un LLM de 70B cuando se eliminan sus mecanismos de rechazo, comparando respuestas con el modelo original de Meta en experimentos controlados.
- Procesamiento de documentos largos en local: gracias a los 128.000 tokens de contexto, se puede usar para resumir o analizar contratos, informes o expedientes extensos directamente en un Mac, sin enviar datos a la nube.
- Asistencia de programacion en el escritorio: con mlx-lm se integra en flujos de trabajo locales para autocompletar, explicar y refactorizar codigo, manteniendo el codigo fuente dentro del equipo del desarrollador.
- Generacion de contenido creativo sin filtros: util para guionistas e investigadores que necesitan explorar narrativas o dialogos que un modelo censurado rechazaria, asumiendo la responsabilidad legal y etica del uso.
- Traduccion y redaccion multilingue: cubre ocho idiomas, lo que permite tareas de traduccion o adaptacion de textos entre ellos con un solo modelo desplegado localmente.
- Prototipado de agentes conversacionales: su ventana de contexto y su capacidad de seguir instrucciones permiten construir asistentes de varios pasos en entornos de desarrollo antes de migrar a infraestructura de produccion.
- Analisis de datos y extraccion de informacion: se puede emplear para clasificar, etiquetar o extraer entidades de grandes volumenes de texto en local, preservando la confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: al estar cuantizado a 8 bits, el modelo ocupa aproximadamente 75 GB en disco y requiere del orden de 70-80 GB de memoria unificada para cargarse, mas el espacio adicional para el contexto KV.
- Hardware recomendado: Mac Studio con chip M2 Ultra o M3 Ultra y 96-192 GB de memoria unificada, o MacBook Pro de gama alta con 128 GB. No es viable en Mac con 64 GB o menos para contexto largo.
- GPU dedicadas: el formato MLX esta pensado para Apple Silicon; no es directamente compatible con CUDA (A100, H100, RTX 4090) sin reconvertir los pesos.
- Cabe en GPU de consumo: no en el formato MLX; para GPUs NVIDIA seria necesario usar otra cuantizacion (por ejemplo GGUF o AWQ) del modelo base.
- Opciones de despliegue: mlx-lm (libreria nativa), y a traves de ella integracion con herramientas de inferencia local para macOS. No se documenta soporte de vLLM, TGI ni llama.cpp para estos pesos concretos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/Llama-3.3-70B-Instruct-abliterated-8bit-mlx | 70,5B | 128k | 8 bits MLX | llama3.3 | Hugging Face (MLX) |
| huihui-ai/Llama-3.3-70B-Instruct-abliterated | 70,5B | 128k | bfloat16 (original) | llama3.3 | Hugging Face |
| meta-llama/Llama-3.3-70B-Instruct | 70,5B | 128k | bfloat16 y otras | llama3.3 | Hugging Face |
| Mistral Large (referencia de categoria) | no disponible | no disponible | no disponible | propia | API y pesos segun acuerdo |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de rendimiento de esta cuantizacion frente a alternativas de otros fabricantes. La diferencia principal entre las tres primeras filas es el grado de censura (abliterated frente a alineado) y el formato de pesos (MLX 8 bits frente a bfloat16).

## Limitaciones y advertencias

- El modelo ha sido "abliterated": no rechaza peticiones que el Llama 3.3 Instruct original rechazaria, lo que puede producir contenido ofensivo, ilegal o peligroso. El uso en produccion exige filtros y moderacion externos.
- Riesgo elevado de alucinacion, comun en modelos de esta familia, especialmente en tareas factuales o de calculo sin verificacion.
- La cuantizacion a 8 bits puede introducir una degradacion leve de calidad respecto al modelo en bfloat16, no cuantificada en la informacion disponible.
- Restricciones de licencia: se aplica la Llama 3.3 Community License, que exige mostrar "Built with Llama" y anteponer "Llama" al nombre de modelos derivados, ademas de solicitar licencia a Meta si se superan 700 millones de usuarios activos mensuales.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable directamente a servidores NVIDIA sin conversion.
- No se documentan garantias de soporte ni mantenimiento por parte del autor; el repositorio tiene pocas descargas y likes, lo que sugiere una validacion comunitaria escasa.
- El uso de un modelo sin censura puede contravenir las politicas de uso aceptable de Meta y la legislacion aplicable en la jurisdiccion del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Llama-3.3-70B-Instruct-abliterated-8bit-mlx
- Modelo base abliterated: https://huggingface.co/huihui-ai/Llama-3.3-70B-Instruct-abliterated
- Modelo original de Meta: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- Documentacion de Llama: https://www.llama.com/docs/overview
- Politica de uso aceptable de Llama 3.3: https://www.llama.com/llama3_3/use-policy
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
