# koodikraft/koodikraft_opus_tr_fi

## Resumen

koodikraft_opus_tr_fi es un modelo de traduccion automatica neuronal especializado en el par de idiomas turco-finlandes. Se trata de un fine-tuning del modelo base koodikraft/opus-mt-tr-fi-2020-04-12, que a su vez deriva de la familia MarianMT (Helsinki-NLP/OPUS-MT), una arquitectura encoder-decoder ampliamente utilizada para traduccion automatica. El modelo lo publica el usuario koodikraft en Hugging Face bajo licencia CC-BY-4.0.

El modelo resuelve una tarea muy concreta: la traduccion de texto entre turco y finlandes, un par de idiomas de bajos recursos dentro del ecosistema de la traduccion automatica. Con 105.994.171 parametros, es un modelo compacto que puede ejecutarse en hardware modesto. Su relevancia radica en cubrir un par linguistico poco atendido por los grandes modelos multilingues, y en servir como referencia de fine-tuning sobre la base OPUS-MT.

La model card es escasa: fue generada automaticamente por el Trainer de Hugging Face y el autor no ha completado la descripcion, los usos previstos ni los datos de entrenamiento. Los resultados declarados en el conjunto de evaluacion son una perdida de 0,0846, un BLEU de 0,18 y un chrF de 5,2, valores que deben interpretarse con cautela dado el contexto limitado disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | 105.994.171 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco y finlandes (par de traduccion) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Marian, la arquitectura de traduccion automatica neuronal de tipo transformer encoder-decoder desarrollada en el proyecto OPUS-MT. El modelo base es koodikraft/opus-mt-tr-fi-2020-04-12, un fine-tuning previo del par turco-finlandes. Sobre esa base se ha realizado un nuevo ajuste fino cuyo conjunto de datos el autor describe como desconocido ("unknown dataset").

Los hiperparametros de entrenamiento documentados en la model card son: learning rate de 2e-05, tamano de lote de entrenamiento de 4 con 4 pasos de acumulacion de gradiente (lote efectivo de 16), semilla 42, optimizador Adam con betas (0,9; 0,999) y epsilon 1e-08, scheduler de tipo coseno con 2000 pasos de calentamiento, 2 epocas y entrenamiento con precision mixta nativa (Native AMP). El entrenamiento se ejecuto con Transformers 4.44.0, PyTorch 2.1.0+cu118, Datasets 2.20.0 y Tokenizers 0.19.1. No se documenta si hubo RLHF, DPO ni ninguna innovacion tecnica adicional.

## Capacidades

- Traduccion automatica entre turco y finlandes (y en sentido inverso, segun la configuracion del modelo base).
- Generacion de texto condicionada a la tarea de traduccion (seq2seq).
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Capacidades multilingues limitadas al par turco-finlandes; no se documentan otros idiomas.
- No se documentan capacidades especiales como modo de razonamiento, vision o audio.

## Casos de uso

- Traduccion de documentacion tecnica turco-finlandes: el modelo puede traducir manuales, guias o articulos entre ambos idiomas, aprovechando su especializacion en el par linguistico para contenido de dominio general.
- Localizacion de sitios web y aplicaciones: integrado en un pipeline de traduccion, permite generar versiones en finlandes de contenido originalmente en turco (o viceversa) para mercados nordicos.
- Traduccion de correspondencia comercial y administrativa: adecuado para correos, contratos sencillos y comunicaciones formales entre empresas turcas y finlandesas.
- Subtitulado y transcripcion traducida: combinado con un sistema de reconocimiento de voz, puede traducir transcripciones del turco al finlandes para contenido audiovisual.
- Procesamiento de corpus para investigacion linguistica: util para construir corpus paralelos turco-finlandeses o para estudios comparativos de lenguas de la familia uralica y turquica.
- Traduccion de contenido de atencion al cliente: para respuestas automatizadas en centros de soporte que atiendan a usuarios turco y finlandes parlantes, con la cautela de revisar la calidad dada la metrica BLEU declarada.

## Benchmarks y rendimiento

Los unicos resultados disponibles son los declarados por el autor en la model card sobre el conjunto de evaluacion:

| Metrica | Valor |
|---|---|
| Loss | 0,0846 |
| BLEU | 0,18 |
| chrF | 5,2 |

Evolucion durante el entrenamiento:

| Epoca | Step | Validation loss | BLEU | chrF |
|---|---|---|---|---|
| 1 | 62919 | 0,0870 | 0,17 | 5,14 |
| 2 | 125838 | 0,0846 | 0,18 | 5,2 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los valores de BLEU y chrF son notablemente bajos para una tarea de traduccion, lo que sugiere que el modelo puede no estar listo para produccion sin una evaluacion adicional.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,4 GB solo para los pesos (106 M de parametros), mas el overhead de activaciones y del tokenizador; en la practica, menos de 2 GB.
- VRAM estimada en FP16/BF16: aproximadamente 0,2 GB para los pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien puede ejecutarse en CPU. Se puede usar una RTX 3060, RTX 4090, A100 o H100 sin problemas, aunque el modelo no aprovechara su capacidad.
- Cabe holgadamente en GPU consumer (incluso en GPUs de gama baja con 4 GB o menos).
- Opciones de despliegue: transformers (pipeline de traduccion), ademas de formatos compatibles con llama.cpp/Ollama solo si se convierten los pesos (no se documenta conversion oficial). vLLM y TGI no estan orientados a este tipo de modelo seq2seq pequeno.
- Latencia y throughput estimados: no disponibles. Dado el tamano reducido, se espera una latencia baja en GPU y aceptable en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| koodikraft_opus_tr_fi | 105.994.171 | no disponible | cc-by-4.0 | Hugging Face |
| Helsinki-NLP/opus-mt-tr-fi | no disponible | no disponible | cc-by-4.0 | Hugging Face |
| koodikraft/opus-mt-tr-fi-2020-04-12 (modelo base) | no disponible | no disponible | no disponible | Hugging Face |

El modelo base koodikraft/opus-mt-tr-fi-2020-04-12 es la referencia directa mas comparable, ya que este modelo es un fine-tuning suyo. La familia Helsinki-NLP/opus-mt-tr-fi es el origen de la arquitectura y del par linguistico. No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card esta generada automaticamente y no documenta sesgos conocidos, datos de entrenamiento ni evaluacion cualitativa.
- Riesgo de alucinacion y de traducciones incorrectas: los valores declarados de BLEU (0,18) y chrF (5,2) son muy bajos, lo que indica una calidad limitada en la evaluacion reportada.
- Limitaciones de idioma: solo se documenta el par turco-finlandes; no hay soporte para otros idiomas.
- No se documenta la longitud de contexto soportada, lo que dificulta planificar el procesamiento de documentos largos.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion, pero conviene verificar los terminos del modelo base y de los datos de entrenamiento (no documentados).
- El conjunto de datos de entrenamiento es desconocido, lo que impide evaluar la procedencia y posibles sesgos del corpus.
- El repositorio ocupa 566,5 GB, un tamano desproporcionado para un modelo de 106 M de parametros, lo que puede indicar artefactos de entrenamiento o ficheros adicionales; conviene revisar el contenido antes de descargarlo.
- No se recomienda su uso en produccion sin una evaluacion propia sobre el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/koodikraft/koodikraft_opus_tr_fi
- Modelo base: https://huggingface.co/koodikraft/opus-mt-tr-fi-2020-04-12
- Repositorio OPUS-MT (Helsinki-NLP): https://github.com/Helsinki-NLP/OPUS-MT
- Paper de Marian (Microsoft): https://arxiv.org/abs/1804.00344
