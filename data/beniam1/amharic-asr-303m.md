# beniam1/amharic-asr-303m

## Resumen

`beniam1/amharic-asr-303m` es un modelo de reconocimiento automatico del habla (ASR) en amharico desarrollado por el usuario beniam1 y publicado en Hugging Face. Se trata de un ajuste fino de `badrex/Ethio-ASR-amharic`, una arquitectura Wav2Vec2-BERT (w2v-bert) con cabeza CTC, pensado para transcripcion de voz en amharico y optimizado mediante poda estructurada y cuantizacion para ejecucion en dispositivo (on-device) a traves de MLX.

El modelo tiene 303 millones de parametros y esta distribuido en formato MLX, con un repositorio de 3,5 GB. El acceso es restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargarlo. La licencia es CC-BY-SA-4.0, lo que permite uso comercial con atribucion y obliga a compartir las obras derivadas bajo la misma licencia.

Su relevancia actual reside en la combinacion de un modelo de voz especializado en un idioma de bajos recursos como el amharico con tecnicas de compresion (poda y cuantizacion) orientadas a inferencia local en hardware Apple, un nicho con pocas alternativas publicas y abiertas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2-BERT (w2v-bert) con cabeza CTC |
| Parametros totales | 303 M (segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | cuantizacion aplicada junto con poda estructurada (el detalle de bits no esta disponible) |
| Idiomas soportados | amharico (am) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | MLX (libreria `mlx`); otros formatos no disponibles |

## Arquitectura y entrenamiento

El modelo parte de `badrex/Ethio-ASR-amharic`, un ajuste fino de w2v-bert con decodificacion CTC para amharico. Wav2Vec2-BERT es un modelo de representaciones de voz que combina el preentrenamiento de Wav2Vec2 con el transforer de BERT, orientado a tareas de habla como ASR. La cabeza CTC permite transcripcion sin necesidad de un modelo de lenguaje externo, lo que simplifica el despliegue.

Sobre esa base, `beniam1/amharic-asr-303m` aplica poda estructurada y cuantizacion, y exporta los pesos a MLX para su ejecucion eficiente en dispositivos Apple. Los tags indican que el dataset asociado es `google/WaxalNLP`. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en amharico.
- Decodificacion CTC integrada, sin dependencia obligatoria de un modelo de lenguaje externo.
- Inferencia optimizada para dispositivo mediante poda estructurada y cuantizacion.
- Ejecucion en el ecosistema MLX (Apple Silicon).
- No se dispone de informacion sobre soporte de tool calling, agentes, capacidades multilingues mas alla del amharico, vision ni audio adicional.

## Casos de uso

- Transcripcion de reuniones y entrevistas en amharico: el modelo convierte grabaciones de voz en texto para actas o subtitulos, aprovechando su especializacion en el idioma.
- Subtitulado de contenido audiovisual: integracion en pipelines de generacion de subtitulos para videos en amharico, con inferencia local en equipos Apple.
- Aplicaciones de accesibilidad: dictado por voz en amharico para personas con movilidad reducida, ejecutandose en dispositivo sin enviar audio a la nube.
- Archivado y busqueda de audio: transcripcion masiva de archivos de audio historicos o institucionales para hacerlos indexables y consultables.
- Asistentes de voz locales: componente ASR en asistentes offline en amharico que priorizan privacidad y funcionamiento sin conexion.
- Evaluacion e investigacion en ASR de bajos recursos: modelo de referencia para comparar tecnicas de poda y cuantizacion en lenguas etiopes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: con 303 M de parametros, el modelo en precision completa ocuparia del orden de 1,2 GB; con cuantizacion, considerablemente menos (el detalle exacto no esta disponible).
- GPU recomendadas: no hay recomendaciones publicadas; el formato MLX apunta a Apple Silicon (serie M).
- Cabe en GPU de consumo: previsiblemente si, tanto en Apple Silicon como en GPUs consumer con suficiente memoria, aunque no hay datos confirmados.
- Opciones de despliegue: MLX (libreria indicada en el repositorio); vLLM, llama.cpp, Ollama o TGI no estan confirmados para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `beniam1/amharic-asr-303m` | 303 M | no disponible | sin benchmarks publicados | CC-BY-SA-4.0 | gated |
| `badrex/Ethio-ASR-amharic` | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas ASR en amharico | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Licencia CC-BY-SA-4.0: el uso comercial esta permitido con atribucion, pero las obras derivadas deben compartirse bajo la misma licencia (copyleft).
- Solo soporta amharico; no hay evidencia de capacidades multilingues.
- Al ser un modelo ASR, puede producir errores de transcripcion en audio con ruido, acentos no representados en el entrenamiento o vocabulario tecnico.
- No se dispone de datos sobre sesgos, tasas de error (WER/CER) ni evaluacion independiente.
- El formato MLX limita el despliegue directo fuera del ecosistema Apple sin conversion previa.
- La cuantizacion y la poda pueden degradar la precision respecto al modelo base; no hay comparativas publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beniam1/amharic-asr-303m
- Modelo base: https://huggingface.co/badrex/Ethio-ASR-amharic
- Modelos derivados: https://huggingface.co/models?other=base_model%3Afinetune%3Abeniam1%2Famharic-asr-303m
- Dataset: https://huggingface.co/datasets/google/WaxalNLP
