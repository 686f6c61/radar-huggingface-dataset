# mradermacher/DVI-MODEL-8B-i1-GGUF

## Resumen

DVI-MODEL-8B-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base Clobax-Creator/DVI-MODEL-8B, un transformer de aproximadamente 7.615 millones de parametros (etiquetado como 8B) publicado bajo licencia Apache 2.0. El repositorio no contiene pesos originales en safetensors, sino versiones cuantizadas en formato GGUF mediante el metodo imatrix (i1), disenadas para ejecucion local en CPU y GPU con llama.cpp y motores compatibles.

El modelo esta orientado a uso conversacional y generacion de texto en ingles, segun las etiquetas del Hub (transformers, gguf, en, conversational). La relevancia de esta publicacion radica en que ofrece un abanico muy amplio de niveles de cuantizacion (desde IQ1_S de 2,0 GB hasta Q6_K de 6,4 GB), lo que permite desplegar el modelo en hardware muy diverso, desde equipos con poca VRAM hasta estaciones de trabajo con GPU consumer.

El repositorio acumula 2.244 descargas y un total de 89,0 GB, coherente con la inclusion de mas de veinte variantes GGUF mas el fichero imatrix. No se dispone de informacion sobre la arquitectura interna, datos de entrenamiento ni resultados de benchmarks del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante; inferido por el formato transformers/GGUF) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas en variante i1/imatrix) |
| Idiomas soportados | ingles (segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix/i1) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Clobax-Creator/DVI-MODEL-8B mas alla de que se distribuye como modelo de transformers con 7.615.616.512 parametros. Por el tamano y el etiquetado "8B" se trata de un transformer denso de escala 8B, pero no se confirman detalles como numero de capas, dimensiones de atencion, tipo de atencion (MHA/GQA/MQA) ni funcion de activacion.

Tampoco se dispone de datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF, DPO o instruccion tuning. La unica informacion tecnica concreta es la relativa a la cuantizacion: mradermacher ha generado las variantes mediante el metodo imatrix (i1), que utiliza una matriz de importancia calculada sobre un corpus de calibracion para reducir la perdida de calidad en cuantizaciones agresivas. El fichero imatrix se incluye en el repositorio (0,1 GB) para que otros usuarios puedan generar sus propias cuantizaciones.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del Hub.
- Razonamiento y generacion de codigo: no hay evidencia especifica en la informacion disponible; debe validarse empiricamente.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Despliegue local en portatiles y equipos de sobremesa: con las variantes IQ3_S (3,6 GB) o Q4_K_S (4,6 GB) el modelo cabe en GPU consumer de 8 GB de VRAM, permitiendo asistentes conversacionales offline sin depender de la nube.
- Prototipado rapido de aplicaciones conversacionales: la variante Q4_K_M (4,8 GB) ofrece un equilibrio recomendado por el autor entre tamano, velocidad y calidad, adecuada para iterar sobre prompts y flujos de dialogo en entornos de desarrollo.
- Inferencia en servidores sin GPU: las variantes Q2_K o IQ2_M (2,9-3,1 GB) permiten ejecutar el modelo en CPU con llama.cpp para tareas de generacion de texto de baja latencia en entornos con recursos limitados.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye veintitres variantes con tamanos desde 2,0 GB hasta 6,4 GB, lo que lo convierte en un banco de pruebas util para medir el impacto de la cuantizacion en perplejidad y calidad generativa sobre un mismo modelo base.
- Generacion de cuantizaciones propias: el fichero imatrix incluido (0,1 GB) permite a otros usuarios producir sus propias variantes GGUF con el metodo i1, integrarlo en pipelines de cuantizacion personalizados.
- Integracion en entornos con requisitos de licencia permisiva: al estar bajo Apache 2.0, el modelo puede incorporarse a productos comerciales sin obligaciones de copyleft, siempre que se respeten las condiciones de atribucion de la licencia.
- Educacion e investigacion: util como ejemplo practico de cuantizacion imatrix y de despliegue de modelos 8B en hardware modesto para cursos y talleres de IA open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, incluyendo overhead de contexto):
  - IQ1_S (2,0 GB): ~2,5-3 GB de VRAM.
  - IQ2_M (2,9 GB): ~3,5-4 GB de VRAM.
  - IQ3_S (3,6 GB): ~4,5-5 GB de VRAM.
  - Q4_K_M (4,8 GB): ~5,5-6,5 GB de VRAM.
  - Q5_K_M (5,5 GB): ~6,5-7,5 GB de VRAM.
  - Q6_K (6,4 GB): ~7,5-8,5 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para todas las variantes; A100/H100 solo si se busca throughput alto con lotes grandes. Las variantes Q4_K_M y superiores caben comodamente en GPU consumer de 8-12 GB.
- Cabe en GPU consumer: si, desde GTX 1660 6 GB (variantes IQ2/IQ3) hasta RTX 4090 (cualquier variante).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF como llama-cpp-python o vLLM con soporte GGUF (verificar compatibilidad de la version). El repositorio incluye la etiqueta "endpoints_compatible".
- Latencia y throughput estimados: no disponible. Dependera de la GPU, la cuantizacion y la longitud de contexto; en RTX 4090 con Q4_K_M se espera un throughput tipico de decenas de tokens por segundo para un modelo 8B, pero no hay datos publicados en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DVI-MODEL-8B-i1-GGUF (este) | 7,62B | no disponible | Apache 2.0 | GGUF (i1) | 23 variantes de cuantizacion; solo ingles |
| Clobax-Creator/DVI-MODEL-8B (base) | 7,62B | no disponible | Apache 2.0 | transformers (safetensors) | Modelo original sin cuantizar |
| mradermacher/DVI-MODEL-8B-GGUF | 7,62B | no disponible | Apache 2.0 | GGUF (estatico) | Variante estatica del mismo modelo, sin imatrix |
| Llama 3.1 8B Instruct | 8,03B | 128K | Llama 3.1 Community | GGUF, safetensors | Multilingue, ampliamente benchmarkeado; licencia no Apache |
| Mistral 7B Instruct | 7,24B | 32K | Apache 2.0 | GGUF, safetensors | Alternativa Apache 2.0 con benchmarks publicos |

La comparativa con Llama 3.1 8B y Mistral 7B se ofrece como referencia de categoria (modelos densos de 7-8B), no como equivalencia de rendimiento: no hay datos de benchmarks de DVI-MODEL-8B que permitan afirmar superioridad o inferioridad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al no haber informacion sobre el dataset de entrenamiento, no se pueden evaluar sesgos de genero, raza o dominio.
- Riesgo de alucinacion: no cuantificado; como todo modelo generativo de 8B sin datos de alineacion documentados, debe asumirse riesgo de alucinacion en tareas factuales.
- Limitaciones de contexto o idioma: el modelo esta etiquetado solo en ingles; no hay evidencia de soporte multilingue. La longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin copyleft; no obstante, el modelo base es de un autor tercero (Clobax-Creator) y conviene verificar que su publicacion cumple efectivamente con Apache 2.0.
- Caveats para produccion: las cuantizaciones por debajo de Q4_K_S degradan notablemente la calidad (el propio autor marca IQ1_S como "for the desperate" y Q2_K_S como "very low quality"); para produccion se recomienda Q4_K_M o superior. No hay benchmarks que respalden el rendimiento del modelo en tareas concretas, por lo que se requiere evaluacion propia antes de desplegarlo.
- El repositorio ocupa 89,0 GB por incluir todas las variantes; para uso real basta descargar el fichero GGUF concreto.
- El modelo no incluye fichero mmproj, por lo que no hay soporte multimodal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/DVI-MODEL-8B-i1-GGUF
- Modelo base: https://huggingface.co/Clobax-Creator/DVI-MODEL-8B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/DVI-MODEL-8B-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#DVI-MODEL-8B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
