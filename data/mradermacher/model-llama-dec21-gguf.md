# mradermacher/model-llama-dec21-GGUF

## Resumen

model-llama-dec21-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo base yfarm01/model-llama-dec21, publicada por el usuario mradermacher. El modelo original es un transformer de tipo Llama con 8.992.837.632 parametros (aproximadamente 9 mil millones), orientado a generacion de texto conversacional y etiquetado como modelo base (no instruct). Esta publicacion no aporta pesos nuevos ni entrenamiento adicional: su valor esta en ofrecer el modelo original en multiples niveles de cuantizacion para facilitar su ejecucion en hardware de consumo mediante llama.cpp y herramientas compatibles.

La relevancia de esta ficha es practica: permite a desarrolladores e investigadores desplegar un modelo de ~9B parametros en GPUs de consumo con requisitos de VRAM que van desde unos 4 GB (Q2_K) hasta unos 18 GB (f16). El repositorio tiene un tamano total de 82,7 GB, ya que incluye todas las variantes de cuantizacion. La informacion disponible sobre el modelo original es muy limitada: no se documentan datos de entrenamiento, contexto, licencia ni resultados de benchmarks.

El modelo esta etiquetado unicamente para ingles y su pipeline no esta especificado. Dado que se trata de una cuantizacion estatica sin version imatrix (segun indica el propio autor), la calidad relativa de cada variante debe evaluarse con cautela, especialmente en las cuantizaciones de 2 y 3 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (inferida del nombre y del formato de pesos; no confirmada en la model card) |
| Parametros totales | 8.992.837.632 (~9B) |
| Parametros activos | no disponible (no es un modelo MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base se distribuye en formato transformers/safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo original yfarm01/model-llama-dec21. Por el nombre y el numero de parametros (~9B), es plausible que se trate de un transformer decoder-only de la familia Llama, pero la model card no confirma capas, dimensiones ocultas, mecanismo de atencion (MHA/GQA) ni funcion de activacion. Tampoco se documenta si emplea atencion lineal, decodificacion especulativa u otras innovaciones.

Respecto al entrenamiento, la informacion proporcionada no incluye numero de tokens, composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste instructivo. El modelo aparece etiquetado como "base_model" y con el tag "conversational", lo que sugiere un uso orientado a dialogo, pero no se confirma un entrenamiento especifico para seguir instrucciones. Las cuantizaciones de mradermacher son estaticas (sin imatrix), segun indica el propio autor en la model card.

## Capacidades

- Generacion de texto en ingles: el modelo esta etiquetado para el idioma ingles y su uso previsto es conversacional.
- Conversacion multi-turno: el tag "conversational" sugiere aptitud para dialogos, aunque no se documenta un formato de chat oficial.
- Razonamiento y codigo: no disponible; no se documentan capacidades especificas ni evaluaciones.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Despliegue local en GPU de consumo: las variantes Q4_K_S (5,6 GB) y Q4_K_M (6,0 GB) permiten ejecutar el modelo en tarjetas con 8 GB de VRAM mediante llama.cpp, ideal para prototipos y pruebas offline sin dependencia de la nube.
- Experimentacion academica con modelos de ~9B: investigadores que necesiten un modelo de este tamano para estudios comparativos pueden usar las cuantizaciones Q8_0 o f16 como referencia de alta fidelidad y las de 4 bits para experimentos de eficiencia.
- Generacion de texto conversacional en ingles: el modelo puede integrarse en chatbots o asistentes de texto en ingles para tareas de baja criticidad, dado su etiquetado conversacional.
- Pruebas de pipelines de cuantizacion: sirve como caso de estudio para evaluar la degradacion de calidad entre Q2_K y f16 en un modelo de ~9B, util para equipos que calibran sus propias cuantizaciones.
- Inferencia en CPU o entornos sin GPU: las variantes de 2-4 bits (3,9-6,0 GB) pueden ejecutarse en CPU con llama.cpp, adecuadas para entornos de desarrollo sin acelerador.
- Evaluacion de modelos base frente a instruct: util para comparar el comportamiento de un modelo base conversacional con variantes instruct de la misma familia, en tareas de generacion abierta en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano del archivo GGUF y overhead de contexto):
  - Q2_K: ~4-5 GB
  - Q3_K_S / Q3_K_M / Q3_K_L: ~5-6 GB
  - IQ4_XS / Q4_K_S / Q4_K_M: ~6-7 GB
  - Q5_K_S / Q5_K_M: ~7-8 GB
  - Q6_K: ~9-10 GB
  - Q8_0: ~11-12 GB
  - f16: ~19-20 GB
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantizaciones de 4-6 bits; RTX 4090 24 GB para Q8_0 y f16; A100/H100 no necesarias para este tamano.
- Cabe en GPU de consumo: si, desde GPUs de 8 GB (Q4_K_S/M) hasta 16-24 GB (Q8_0/f16).
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, y servidores compatibles con GGUF; la libreria declarada es transformers, por lo que el modelo base puede cargarse con dicha libreria.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| model-llama-dec21-GGUF | ~9B | no disponible | no disponible | GGUF | Cuantizaciones estaticas de un modelo base conversacional en ingles |
| Llama 3.1 8B (Meta) | 8B | 128K | Llama 3.1 Community License | safetensors, GGUF | Referencia de la misma familia y tamano; contexto y licencia documentados |
| Mistral 7B (Mistral AI) | 7,3B | 32K | Apache 2.0 | safetensors, GGUF | Alternativa de tamano similar con licencia permisiva |
| Gemma 2 9B (Google) | 9B | 8K | Gemma Terms of Use | safetensors, GGUF | Tamano comparable; contexto y licencia documentados |

La comparativa es orientativa: para model-llama-dec21 no se dispone de datos de contexto, licencia ni rendimiento que permitan una comparacion rigurosa con estas alternativas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible contactar con el autor del modelo base (yfarm01) antes de usarlo en produccion.
- Modelo base, no instruct: no se documenta un ajuste para seguir instrucciones ni un formato de chat oficial; el comportamiento conversacional puede ser limitado o inconsistente.
- Solo ingles: no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- Riesgo de alucinacion: al no haber datos de entrenamiento ni evaluaciones, no se puede acotar la tasa de alucinacion; debe validarse en cada caso de uso.
- Cuantizaciones estaticas sin imatrix: el autor indica que no hay versiones weighted/imatrix, por lo que las variantes de baja precision (Q2_K, Q3_K) pueden degradar la calidad mas de lo habitual.
- Contexto desconocido: sin longitud de contexto documentada, no se recomienda su uso en tareas que requieran ventanas largas.
- Proyecto de cuantizacion de terceros: el repositorio no es del autor original; la trazabilidad y el mantenimiento dependen de mradermacher.
- Sin benchmarks: no hay evidencia publicada de rendimiento que respalde afirmaciones de calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/model-llama-dec21-GGUF
- Modelo base: https://huggingface.co/yfarm01/model-llama-dec21
- Pagina de descargas del autor: https://hf.tst.eu/model#model-llama-dec21-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de comparacion de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
