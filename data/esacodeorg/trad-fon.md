# esacodeorg/trad-fon

## Resumen

`esacodeorg/trad-fon` es un modelo de traduccion automatica especializado en el par linguistico frances-fon, desarrollado por esacodeorg. Se trata de un fine-tuning del modelo multilingue google/madlad400-3b-mt, una arquitectura T5 encoder-decoder con aproximadamente 2.940 millones de parametros. El objetivo es cubrir un par de traduccion de bajos recursos: el fon (o fongbe) es una lengua gbe hablada principalmente en Benin, con presencia limitada en los corpus de entrenamiento de los grandes modelos multilingues.

El modelo se distribuye con licencia CC-BY-4.0 y acceso restringido (gated) en Hugging Face, lo que exige aceptar las condiciones del repositorio antes de descargarlo. El repositorio ocupa 8,8 GB en formato safetensors, coherente con un modelo de casi 3.000 millones de parametros en precision completa o media.

Su relevancia radica en la escasez de sistemas de traduccion de calidad para lenguas africanas de bajos recursos y en la practica de partir de un modelo multilingue ya entrenado (madlad400) para adaptarlo mediante fine-tuning a un par concreto, reduciendo el coste computacional frente a un entrenamiento desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 encoder-decoder (base: google/madlad400-3b-mt) |
| Parametros totales | 2.940.374.016 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; cuantizaciones GGUF/INT8 no publicadas) |
| Idiomas soportados | fon, fr |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |
| Acceso | restringido (gated) |
| Tamano del repositorio | 8,8 GB |
| Pipeline | translation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura T5 encoder-decoder de google/madlad400-3b-mt, un transformer con atencion completa y mecanismo de texto-a-texto disenado originalmente para traduccion multilingue a gran escala (mas de 400 idiomas en su version base). Sobre esa base, esacodeorg ha realizado un fine-tuning supervisado para el par frances-fon, segun indican las etiquetas del repositorio (`base_model:finetune:google/madlad400-3b-mt`).

No se dispone de informacion publica sobre el volumen de tokens de entrenamiento, la composicion exacta del dataset, el uso de tecnicas de alineacion como RLHF o DPO, ni hiperparametros del fine-tuning. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal u otras). La informacion disponible se limita a la ficha de Hugging Face y a los metadatos del repositorio.

## Capacidades

- Traduccion automatica bidireccional frances-fon (segun los idiomas declarados en el repositorio).
- Generacion de texto condicionada a tarea mediante prefijos propios de la familia T5/madlad400.
- Especializacion en una lengua de bajos recursos (fon), con posible mejor cobertura que el modelo base para ese par.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas a los idiomas declarados (fon, fr); el resto de idiomas de madlad400 no se garantiza tras el fine-tuning.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Traduccion de documentacion administrativa y sanitaria al fon: el modelo puede traducir textos franceses a fon para programas de alfabetizacion o servicios publicos en Benin, aprovechando la especializacion del fine-tuning en ese par.
- Localizacion de contenidos educativos: traduccion de materiales escolares del frances al fon para escuelas primarias, un caso donde los modelos multilingues genericos suelen producir traducciones de baja calidad por falta de datos.
- Subtitulado y transcripcion de medios: traduccion de guiones y subtitulos franceses al fon para radios y televisiones locales.
- Preservacion linguistica: generacion de corpus paralelos frances-fon para investigacion en linguistica computacional y para ampliar recursos de la lengua.
- Atencion ciudadana: traduccion de formularios y avisos oficiales del frances al fon en portales de servicios publicos.
- Investigacion en traduccion de bajos recursos: uso como punto de partida o referencia en experimentos de fine-tuning sobre lenguas gbe, dado que parte de madlad400 y esta acotado a un par concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 6 GB solo para pesos, mas memoria para activaciones y cache; se recomienda al menos 12-16 GB para comodidad.
- En cuantizacion INT8: aproximadamente 3 GB de pesos; en INT4, en torno a 1,5-2 GB, aunque no se publican versiones cuantizadas en el repositorio.
- GPU recomendadas: A100 o H100 para despliegue de produccion con throughput alto; RTX 4090, RTX 3090 o A10G para inferencia en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en FP16 (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090); en cuantizacion podria caber en 8 GB, aunque sin artefactos oficiales publicados.
- Opciones de despliegue: transformers (pipeline de traduccion), TGI (Text Generation Inference), vLLM (soporte T5 segun version), o conversion a GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles; dependen del hardware y de la longitud de secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| esacodeorg/trad-fon | 2.940 M | no disponible | fon, fr | CC-BY-4.0 | gated |
| google/madlad400-3b-mt | 3.000 M aprox. | no disponible | 400+ | CC-BY-4.0 (verificar) | abierto |
| NLLB-200 (200 idiomas, 3.3B) | 3.300 M | no disponible | 200 | CC-BY-NC-4.0 | abierto |

El modelo base madlad400-3b-mt ofrece cobertura multilingue amplia pero sin especializacion en fon; `trad-fon` sacrifica cobertura por calidad en un par concreto. NLLB-200 incluye algunas lenguas africanas, pero su licencia no comercial limita el uso en produccion, mientras que `trad-fon` es CC-BY-4.0. No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido: es necesario aceptar las condiciones del repositorio en Hugging Face antes de descargar los pesos.
- Sesgos desconocidos: no se documenta analisis de sesgos; al derivar de madlad400, puede heredar sesgos del corpus multilingue original.
- Riesgo de alucinacion: como todo modelo generativo de traduccion, puede producir traducciones fluidas pero incorrectas, especialmente en terminologia especializada o en fon con ortografia variable.
- Cobertura limitada a frances-fon: no se garantiza calidad en otras direcciones ni en otros idiomas tras el fine-tuning.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad (BLEU, chrF u otras metricas) en la informacion disponible.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero conviene verificar las condiciones del modelo base madlad400 y del acceso gated.
- Datos de entrenamiento no documentados: dificulta evaluar cobertura dialectal del fon y posibles sesgos de dominio.
- Uso en produccion: se recomienda validacion humana en dominios sensibles (sanidad, legal) por la ausencia de evaluacion publicada.

## Enlaces

- Hugging Face: https://huggingface.co/esacodeorg/trad-fon
- Modelo base: https://huggingface.co/google/madlad400-3b-mt
