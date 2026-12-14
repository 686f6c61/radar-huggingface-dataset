# AhmadRH/Interactive_RGWM

## Resumen

Interactive RGWM es un conjunto de checkpoints derivados de Lightricks/LTX-2.5, un modelo de generacion de video de 22 000 millones de parametros. El autor, AhmadRH, publica pesos "student" para un modelo de conduccion interactiva condicionado por warp (deformacion de flujo optico), orientado a la generacion de video como world model para entornos de conduccion. No se trata de un modelo entrenado desde cero, sino de un fine-tuning y destilado sobre la base LTX-2.5, con dos variantes Self-Forcing de distinta ventana temporal (5 y 20 segundos).

El repositorio contiene tres carpetas de checkpoints: una etapa inicial (stage1-caption256-step-000500) que adapta el modelo a leyendas de 256 posiciones, y dos estudiantes Self-Forcing (5 s y 20 s) que se aplican como superposiciones alternativas sobre esa misma inicializacion. Cada carpeta incluye shards de pesos en SafeTensors y un checkpoint.json con ajustes de arquitectura, linaje y sumas de verificacion SHA-256. El repositorio ocupa 25,8 GB.

La relevancia es acotada: se trata de un experimento de investigacion con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado ni idiomas especificados. Su interes esta en la tecnica de destilado Self-Forcing y en el uso de LTX-2.5 como base para world models de conduccion, no en un uso productivo inmediato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para video (base LTX-2.5, 22B dev BF16), adaptado con prefijo warp y destilado Self-Forcing |
| Parametros totales | 22 000 millones (heredados de LTX-2.5; no se especifica el recuento exacto de los adaptadores) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible en tokens; ventanas de generacion de 5 s y 20 s de video |
| Tipos de cuantizacion | no disponible (los pesos publicados son SafeTensors; la base se referencia en BF16) |
| Idiomas soportados | no disponible |
| Licencia | ltx-2x-community (LTX-2.x Community License Agreement; ver secciones 2, 3.5, 4 y anexo A) |
| Formato de pesos | SafeTensors (shards) + checkpoint.json por carpeta |

## Arquitectura y entrenamiento

La base es el transformer de difusion LTX-2.5 de 22B en BF16, fijado a un commit concreto (49b093a). Sobre el se construye un modelo "video-only warp-prefix": el modelo recibe una condicion de warp (deformacion de flujo) como prefijo, lo que lo convierte en un world model interactivo para conduccion, donde la accion del conductor se traduce en una deformacion del campo visual que condiciona el siguiente fotograma. El entrenamiento se organiza en etapas: Stage 1 adapta el modelo a leyendas de 256 posiciones durante 500 actualizaciones y sirve de inicializacion para ambos estudiantes.

Los estudiantes se entrenan con Self-Forcing, una tecnica de destilado que alinea el modelo student con su propia distribucion de salidas autoregresivas en lugar de con la del teacher. El estudiante de 5 s acumula 330 actualizaciones de student; el de 20 s, 201 actualizaciones de horizonte largo y precede a los cambios de teacher T2V de ventana tardia y a los ajustes DMD de mayor ruido. Para cargar un estudiante hay que fusionar Stage 1, adjuntar adaptadores de recuperacion de rango 384 y aplicar los tensores del estudiante seleccionado. No se documentan el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de video condicionada por warp para simulacion de conduccion interactiva.
- World modeling: predice la evolucion del entorno visual a partir de la accion (deformacion) del agente.
- Generacion de video de ventana corta (5 s) y de horizonte largo (20 s) mediante dos estudiantes alternativos.
- Adaptacion a leyendas de 256 posiciones (caption-256) en la etapa inicial.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Simulacion de conduccion para entrenamiento de politicas: el modelo genera fotogramas futuros condicionados por el warp de la accion del conductor, lo que permite entrenar agentes en un entorno visual sintetico sin coste de recogida de datos reales.
- Evaluacion de maniobras en bucle cerrado: el estudiante de 5 s permite iterar rapido sobre decisiones de conduccion a corto plazo con una ventana temporal manejable.
- Planificacion de horizonte largo: el estudiante de 20 s sirve para evaluar la coherencia de una maniobra a lo largo de varios segundos, util en estudios de anticipacion y seguridad.
- Generacion de datos sinteticos etiquetados: al partir de una base de video de alta calidad (LTX-2.5), se pueden producir secuencias de entrenamiento para detectores y segmentadores de escenas de trafico.
- Investigacion en destilado Self-Forcing: los checkpoints permiten reproducir y comparar el efecto de la ventana temporal y del numero de actualizaciones sobre la calidad del estudiante.
- Prototipado de interfaces de world model: el prefijo warp ofrece una via directa para conectar mandos o senales de control a la generacion de video en demos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la base LTX-2.5 de 22B en BF16 requiere del orden de 44 GB solo para pesos, mas memoria para activaciones y el decodificador de video. Los checkpoints publicados ocupan 25,8 GB en total, pero no equivalen al peso completo en memoria.
- GPU recomendadas: no disponibles en la informacion. Por tamano de la base, un despliegue en BF16 exige GPUs de clase A100 80 GB o H100; no se confirma compatibilidad con RTX 4090.
- Cabe en GPU de consumo: no disponible; con cuantizacion agresiva seria plausible en 24 GB, pero el autor no publica recetas de cuantizacion.
- Opciones de despliegue: no se documentan (ni vLLM, ni llama.cpp, ni Ollama, ni TGI). La carga se describe manualmente: transformer LTX-2.5 fijado, fusion de Stage 1 y aplicacion de tensores del estudiante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| Interactive RGWM (este) | 22B (base) | 5 s y 20 s de video | ltx-2x-community | Hugging Face, 0 descargas |
| Lightricks/LTX-2.5 | 22B | no disponible | ltx-2x-community | Hugging Face (base oficial) |
| Otros world models de conduccion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Modelo de investigacion con cero descargas y cero likes: no hay validacion externa ni reportes de calidad.
- No se publican benchmarks, por lo que no se puede verificar la fidelidad de la generacion ni la coherencia temporal frente a la base LTX-2.5.
- Riesgo de alucinacion visual: como modelo generativo de video, puede producir escenas fisicamente inconsistentes, especialmente en el estudiante de 20 s, que precede a cambios de teacher y ajustes DMD posteriores.
- La carga requiere pasos manuales (fusion de Stage 1, adaptadores de rango 384, superposicion del estudiante); un error en el orden invalida los pesos.
- Licencia ltx-2x-community: el uso comercial y la transferencia estan restringidos por las secciones 2, 3.5, 4 y el anexo A del acuerdo; es imprescindible revisar el archivo LICENSE antes de cualquier despliegue.
- Idiomas y sesgos: no documentados.
- No se especifican requisitos de hardware ni recetas de cuantizacion, lo que dificulta la reproduccion.

## Enlaces

- Hugging Face: https://huggingface.co/AhmadRH/Interactive_RGWM
- Modelo base LTX-2.5: https://huggingface.co/Lightricks/LTX-2.5
- Commit fijado de LTX-2.5: https://huggingface.co/Lightricks/LTX-2.5/tree/49b093a39c19169a8a81721dcc541e07e945232f
- Licencia (archivo LICENSE del repo): https://huggingface.co/AhmadRH/Interactive_RGWM/blob/main/LICENSE
