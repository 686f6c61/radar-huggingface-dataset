# ekgP115/campusvoice-rt-w4-turbo

## Resumen

CampusVoice-RT W4 es un modelo de reconocimiento automatico del habla (ASR) en coreano, obtenido mediante un ajuste fino completo de openai/whisper-large-v3-turbo. Lo desarrolla el usuario ekgP115 en el contexto del reto CampusVoice-RT, y corresponde al sistema identificado como W4 dentro de una familia de variantes (W4, W4b, W5, W6, W7b, W8, W8b) que comparten el mismo reconocedor. El modelo resuelve la transcripcion de audio en coreano en condiciones de ruido, ya que se entreno con pares de audio limpio y audio con ruido sintetico superpuesto.

La relevancia practica del modelo es doble: por un lado, publica pesos en dos formatos (CTranslate2 para faster-whisper y Transformers en la carpeta `hf/`), lo que facilita su despliegue en produccion; por otro, documenta de forma explicita el particionado de datos y la separacion entre entrenamiento y evaluacion, algo poco habitual en ajustes finos pequenos. El repositorio ocupa 4,9 GB y la licencia es MIT, lo que permite uso comercial sin restricciones adicionales.

Se trata de un modelo de tamano grande (hereda la arquitectura de Whisper large-v3-turbo, con 809 millones de parametros en su configuracion turbo) pero entrenado exclusivamente para coreano. No es un modelo de proposito general: su alcance es la transcripcion de voz en ese idioma, y no se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), ajuste fino completo |
| Parametros totales | no disponible (heredados de whisper-large-v3-turbo; el modelo base declara 809 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en CTranslate2 y safetensors; el repo no detalla variantes cuantizadas) |
| Idiomas soportados | coreano (ko) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (raiz del repo, para faster-whisper) y safetensors (carpeta `hf/`, para Transformers) |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-large-v3-turbo, un transformer encoder-decoder con atencion estandar y decodificacion autoregresiva sobre tokens de audio de 30 segundos. El ajuste fino es completo (no se especifica si se congelaron capas), realizado sobre el mismo conjunto de entrenamiento que el sistema S3 del reto: una combinacion de Zeroth-Korean train y FLEURS ko_kr train, ambas bajo licencia CC BY 4.0, a la que se superpuso ruido de FSD50K (CC0 / CC BY), excluyendo los 160 clips empleados en el conjunto de evaluacion.

La innovacion metodologica principal es el emparejamiento de audio: se construyen pares de audio limpio y audio con ruido sintetico, y se entrena con audio recortado, lo que busca robustez ante condiciones acusticas degradadas. El conjunto de evaluacion (particiones test de ambos corpus) se mantiene separado y no se uso ni para entrenamiento ni para seleccion de checkpoints, segun declara el autor. No se documentan tecnicas de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Transcripcion de voz a texto en coreano, incluyendo audio con ruido de fondo superpuesto.
- Robustez ante audio recortado o fragmentado, gracias al entrenamiento con pares de audio truncado.
- Inferencia eficiente mediante faster-whisper y CTranslate2, con pesos ya convertidos en la raiz del repositorio.
- Compatibilidad con la API de Transformers a traves de los pesos safetensors de la carpeta `hf/`.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio multimodal ni modo de razonamiento extendido.
- Capacidad multilingue limitada al coreano; no se declaran otros idiomas.

## Casos de uso

- Transcripcion de clases y seminarios: el modelo puede convertir grabaciones de aula en texto, y su entrenamiento con ruido sintetico lo hace adecuado para entornos con reverberacion y murmullo de fondo.
- Subtitulado de video en coreano: integrado en un pipeline de faster-whisper, permite generar subtitulos con latencia baja gracias al formato CTranslate2 ya preparado en el repositorio.
- Actas automaticas de reuniones: la transcripcion de audio multi-participante en coreano se beneficia de la robustez ante ruido de FSD50K, tipico de salas con ventilacion o teclados.
- Analisis de llamadas de atencion al cliente: el modelo puede transcribir conversaciones telefonicas coreanas para su posterior analisis de sentimiento o cumplimiento, aunque sin garantias formales de precision fuera del dominio evaluado.
- Investigacion en ASR robusto: sirve como punto de partida reproducible para experimentos de aumento de datos con ruido, ya que el autor publica configuraciones (`participants/W4.json` a `W8b.json`) y registros de evaluacion en la carpeta `eval/`.
- Archivado y busqueda de contenido audiovisual: la transcripcion permite indexar archivos de audio coreanos y habilitar busqueda por texto sobre ellos.
- Prototipado rapido en local: al caber en una GPU de consumo con cuantizacion adecuada y ofrecer pesos CTranslate2, es viable montar una demo de transcripcion en un portatil con GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona registros de medicion en el conjunto de desarrollo dentro de la carpeta `eval/` y un leaderboard en la pagina del reto, pero no se incluyen cifras concretas (WER, CER) en la model card ni en los metadatos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de este tamano en fp16 se situa en el entorno de 1,5-2 GB, y en int8 aproximadamente 1 GB, aunque estas cifras no las declara el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, una RTX 3060 o superior deberia ser suficiente, pero no hay confirmacion del autor.
- Cabe en GPU de consumo: probablemente si, dado el tamano del modelo base, pero no se documenta oficialmente.
- Opciones de despliegue: faster-whisper (CTranslate2, pesos en la raiz del repo) y Transformers (pesos en `hf/`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo ASR de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CampusVoice-RT W4 | no disponible (base 809 M) | audio de 30 s | coreano | MIT | Hugging Face |
| openai/whisper-large-v3-turbo | 809 M | audio de 30 s | multilingue | MIT | Hugging Face |
| openai/whisper-large-v3 | 1,55 B | audio de 30 s | multilingue | MIT | Hugging Face |

La comparacion se limita a los modelos base de la familia Whisper, ya que no se dispone de datos de rendimiento del modelo ajustado ni de alternativas especificas para coreano con ajuste fino comparable en la informacion proporcionada. No se dispone de cifras de WER para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo solo declara soporte de coreano; su uso con otros idiomas no esta validado y probablemente degrade la calidad.
- No se han publicado metricas de evaluacion en la informacion disponible, por lo que no es posible verificar el rendimiento real frente al modelo base.
- Riesgo de alucinacion: como todo modelo Whisper, puede generar texto plausible en segmentos de silencio o ruido intenso; se recomienda validacion posterior en produccion.
- El ajuste fino con ruido sintetico puede introducir sesgos hacia las caracteristicas acusticas de FSD50K, con menor robustez ante tipos de ruido no representados.
- La licencia MIT permite uso comercial, pero el modelo hereda las condiciones del modelo base; conviene revisar la licencia de Whisper large-v3-turbo (MIT) y de los corpus de entrenamiento (CC BY 4.0, requieren atribucion).
- Repositorio con muy pocas descargas (13) y ningun "like": no hay evidencia de validacion por parte de la comunidad.
- No se documentan limitaciones especificas de contexto ni de duracion de audio mas alla de la ventana estandar de 30 segundos de Whisper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ekgP115/campusvoice-rt-w4-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Pagina del reto y leaderboard: https://ekgp525.github.io/asr-challenge/
- Codigo, configuraciones y resultados: https://github.com/ekgP525/asr-challenge
- Conjunto de evaluacion: https://huggingface.co/datasets/ekgP115/campusvoice-rt-eval
