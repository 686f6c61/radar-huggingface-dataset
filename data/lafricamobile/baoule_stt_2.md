# LAfricaMobile/baoule_stt_2

## Resumen

baoule_stt_2 es un modelo de reconocimiento automático del habla (ASR) desarrollado por LAfricaMobile, obtenido mediante ajuste fino del modelo base abdouaziiz/baoule. Está orientado a la transcripción de audio en lengua baulé, una lengua hablada principalmente en Costa de Marfil, y se distribuye con arquitectura Whisper y pesos en formato safetensors dentro de la librería transformers.

El modelo cuenta con 241.734.912 parámetros (aproximadamente 242 millones) y un tamaño de repositorio de 1,0 GB. Su relevancia radica en cubrir una lengua de bajos recursos con un pipeline estándar de ASR, lo que facilita su integración en aplicaciones de transcripción mediante la infraestructura habitual de Hugging Face y endpoints compatibles.

El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformers, automatic-speech-recognition) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a baulé segun el identificador y el dataset de entrenamiento) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Whisper, un transformer encoder-decoder diseñado para reconocimiento automático del habla, integrado en la librería transformers y marcado como generated_from_trainer, lo que indica que se ha obtenido mediante un proceso de ajuste fino supervisado sobre el modelo base abdouaziiz/baoule.

El conjunto de datos de entrenamiento declarado es abdouaziz/baoule_waxal_concat. No se dispone de información sobre el número de tokens, la composición detallada del dataset, ni sobre el uso de técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) mediante el pipeline automatic-speech-recognition.
- Especialización en lengua baulé, segun el identificador del modelo y el dataset de ajuste fino.
- Compatibilidad con la infraestructura de transformers y con endpoints compatibles de Hugging Face.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento.

## Casos de uso

- Transcripción de grabaciones en baulé: el modelo convierte audio en texto mediante el pipeline estándar de transformers, adecuado para digitalizar entrevistas, notas de voz o material oral en esta lengua.
- Subtitulado de contenido audiovisual local: permite generar transcripciones para vídeos o programas en baulé, facilitando la accesibilidad y el archivo de contenido cultural.
- Atención al cliente en lengua local: puede integrarse en sistemas de atención telefónica o mensajería para transcribir consultas de hablantes de baulé antes de su procesamiento posterior.
- Documentación de patrimonio oral: útil para proyectos de preservación lingüística que requieran transcribir corpus de tradición oral a gran escala.
- Investigación lingüística: sirve como herramienta de anotación y análisis de corpus orales en baulé para estudios fonéticos y sociolingüísticos.
- Integración en aplicaciones móviles de transcripción: al ser un modelo Whisper de tamaño medio (unos 242 millones de parámetros) y con pesos safetensors, puede desplegarse en servicios backend que atiendan a usuarios de habla baulé.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Automatic Speech Recognition | abdouaziz/baoule_waxal_concat | WER | 0,1831 (18,31 %) | No |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 241,7 millones de parámetros en precisión completa (fp32) los pesos ocupan aproximadamente 1 GB, y en fp16 aproximadamente 0,5 GB, a lo que hay que sumar memoria para activaciones y el procesamiento de audio.
- GPU recomendadas: no disponible; por tamaño, el modelo puede ejecutarse en GPUs consumer de gama media como RTX 3060 o superiores, aunque no hay datos oficiales de rendimiento.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del modelo, aunque no se documenta oficialmente.
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles de Hugging Face; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el modelo se basa en la familia Whisper, pero no hay datos de rendimiento de alternativas para comparar.

| Modelo | Parametros | Contexto | WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| baoule_stt_2 | 241.734.912 | no disponible | 0,1831 (dataset propio) | apache-2.0 | Gated en Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar el modelo, lo que puede complicar la automatización de despliegues.
- El único resultado de benchmark (WER de 0,1831) está declarado por el autor y marcado como no verificado.
- No se documentan sesgos conocidos ni riesgos específicos de alucinación, aunque como todo modelo ASR puede producir transcripciones erróneas en audio ruidoso o con acentos no representados en el entrenamiento.
- No se especifican los idiomas soportados ni la cobertura real más allá del baulé; el rendimiento en otras lenguas es desconocido.
- No hay información sobre cuantizaciones disponibles ni sobre el rendimiento en producción (latencia, throughput).
- La licencia Apache 2.0 permite uso comercial, pero deben cumplirse las condiciones de acceso del repositorio gated.

## Enlaces

- Hugging Face: https://huggingface.co/LAfricaMobile/baoule_stt_2
- Modelo base: https://huggingface.co/abdouaziiz/baoule
- Dataset de entrenamiento: https://huggingface.co/datasets/abdouaziz/baoule_waxal_concat
