# cstr/omniasr-llm-300m-v2-GGUF

## Resumen

`cstr/omniasr-llm-300m-v2-GGUF` es una conversion a formato GGUF del modelo `facebook/omniASR-LLM-300M`, un sistema de reconocimiento automatico del habla (ASR) multilingue desarrollado por Meta. El modelo emplea un decoder autoregresivo basado en LLM con condicionamiento de idioma para transcribir audio, y pertenece a la familia OmniASR que cubre mas de 1600 idiomas. El repositorio, publicado por el usuario `cstr`, redistribuye los pesos bajo licencia Apache-2.0 para su uso con el runtime CrispASR.

La relevancia practica de esta distribucion concreta radica en que ofrece tres cuantizaciones GGUF (F16, Q8_0 y Q4_K) que permiten ejecutar un modelo ASR multilingue en hardware convencional, sin GPU dedicada y sin depender de frameworks de inferencia pesados como PyTorch. Segun los metadatos del Hub, los pesos completos suman 1.627.603.456 parametros, aunque la model card se refiere al modelo como "LLM-300M"; esta discrepancia no se explica en la informacion disponible.

El repositorio tiene 1838 descargas y un tamano total de 12,4 GB. La propia model card advierte de un problema historico en una de las cuantizaciones (Q8_0) que fue reemplazada por corresponder a un modelo distinto con otro vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder autoregresivo tipo LLM con condicionamiento de idioma, para ASR (convolucion posicional incluida en la conversion) |
| Parametros totales | 1.627.603.456 segun metadatos del Hub (la model card no lo aclara) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16 (3,0 GB), Q8_0 (1,7 GB), Q4_K (1018 MB) |
| Idiomas soportados | Ingles y multilingue; la familia OmniASR declara cobertura de mas de 1600 idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (GGML) |

## Arquitectura y entrenamiento

El modelo es un decoder autoregresivo basado en LLM con condicionamiento de idioma, disenado para generar transcripciones a partir de representaciones de audio. La model card indica que la conversion a GGUF aplico una normalizacion de pesos convolucionales posicionales corregida (norma por posicion de kernel, no por canal de salida), un detalle tecnico que afecta a la fidelidad numerica de la conversion. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion, ni sobre la composicion del dataset de entrenamiento en los datos proporcionados.

No se ha realizado ningun entrenamiento, ajuste fino, fusion ni destilacion en este repositorio: se trata unicamente de una conversion de formato y cuantizacion de los pesos de `facebook/omniASR-LLM-300M`, tal como se declara en la seccion de procedencia. Tampoco se dispone de datos sobre uso de RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue con condicionamiento explicito de idioma.
- Transcripcion de audio con salida textual de alta calidad en ingles, segun la model card ("near-perfect English output").
- Cobertura declarada de mas de 1600 idiomas en la familia OmniASR.
- Ejecucion mediante el runtime CrispASR, que soporta carga de GGUF con backend `omniasr-llm`.
- Soporte de descarga automatica del modelo (`--auto-download`) desde la linea de comandos.
- No se documentan capacidades de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: el modelo puede ejecutarse sobre CPU con la cuantizacion Q4_K (1018 MB) y transcribir grabaciones sin enviar audio a servicios externos, lo que resulta adecuado por el reducido espacio en disco y la licencia permisiva.
- Subtitulado de video en pipelines de postproduccion: integrado en scripts que invocan CrispASR sobre ficheros WAV, permite generar transcripciones por lotes con control del idioma mediante el flag `-l` (en versiones de CrispASR posteriores a 0.8.61).
- Prototipado de aplicaciones de voz en dispositivos con recursos limitados: al ser un GGUF de ~1 GB en Q4_K, puede embeberse en entornos edge o en contenedores sin GPU.
- Investigacion comparativa en ASR multilingue: ofrece una linea base reproducible con licencia Apache-2.0 para evaluar el efecto de la cuantizacion (F16 frente a Q8_0 y Q4_K) en tasas de error, como ilustran las cifras de FLEURS de la model card.
- Generacion de datasets etiquetados a partir de audio: transcripcion masiva de grabaciones en varios idiomas para construir corpus de texto alineado con el audio.
- Evaluacion de calidad de transcripcion por idioma: las pruebas de la model card sobre FLEURS (ingles, aleman, hindi, ruso) sirven como referencia para validar despliegues en esos idiomas antes de escalar a produccion.

## Benchmarks y rendimiento

La model card incluye tasas de error (WER) sobre FLEURS con el idioma indicado, con 4 a 6 grabaciones por idioma:

| Cuantizacion | Ingles | Aleman | Hindi | Ruso |
|---|---:|---:|---:|---:|
| Q4_K | 6,3 % | 2,3 % | 4,7 % | 5,2 % |
| Q8_0 | 6,6 % | 2,3 % | 5,3 % | 4,4 % |
| Q8_0 (fichero reemplazado) | 11,3 % | 4,4 % | 14,1 % | 2,8 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que el modelo es un sistema ASR y no un LLM de proposito general.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1 GB para Q4_K (1018 MB), 1,7 GB para Q8_0 y 3,0 GB para F16, mas el margen del runtime y del buffer de audio.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM en el caso de F16; Q4_K y Q8_0 caben en GPU integradas y en CPU con 2-4 GB de RAM.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cualquier GPU consumer moderna es suficiente.
- Opciones de despliegue: CrispASR (backend `omniasr-llm`, compilado con CMake) es el runtime documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cstr/omniasr-llm-300m-v2-GGUF | 1.627.603.456 (segun Hub) | No disponible | Ingles y multilingue (1600+ en la familia) | Apache-2.0 | GGUF |
| facebook/omniASR-LLM-300M | No disponible | No disponible | Ingles y multilingue (1600+ en la familia) | Apache-2.0 | Pesos originales de Meta |
| Whisper (variantes pequenas) | No disponible en esta busqueda | No disponible | Multilingue | MIT/Apache-2.0 segun variante | No disponible |

La comparativa con Whisper u otros sistemas ASR no puede completarse con datos de la informacion proporcionada; los unicos datos verificables son los del modelo base de Meta y esta conversion GGUF.

## Limitaciones y advertencias

- La cuantizacion Q8_0 original fue reemplazada porque correspondia a un modelo distinto con otro vocabulario; si se dispone de una copia antigua del fichero, debe descartarse.
- Versiones de CrispASR hasta la 0.8.61 ignoran el flag `-l` y pasan siempre "English" al modelo, lo que degrada la transcripcion en otros idiomas.
- Las cifras de FLEURS se basan en solo 4 a 6 grabaciones por idioma, por lo que su valor estadistico es limitado.
- La discrepancia entre el nombre "300M" y los 1.627.603.456 parametros declarados en el Hub no esta explicada en la documentacion disponible.
- No se documentan sesgos, comportamiento en idiomas de bajos recursos ni tasas de alucinacion; al ser un modelo ASR, el riesgo principal es la transcripcion erronea en audio ruidoso o con acentos no representados.
- La licencia Apache-2.0 permite uso comercial, pero el repositorio no otorga derechos adicionales respecto al modelo base de Meta.
- Bajo el Reglamento (UE) 2024/1689, el proveedor del modelo sigue siendo el autor original (`facebook`); esta conversion no constituye un nuevo modelo de proposito general.

## Enlaces

- Repositorio GGUF: https://huggingface.co/cstr/omniasr-llm-300m-v2-GGUF
- Modelo base: https://huggingface.co/facebook/omniASR-LLM-300M
- Runtime CrispASR: https://github.com/CrispStrobe/CrispASR
