# LOGOS-Hub/LOGOSv1.5-Base

## Resumen

LOGOS v1.5 Base es un modelo de lenguaje cientifico de tipo mixture-of-experts desarrollado por LOGOS-Hub (Token Foundry, Alibaba Token Hub) y publicado el 22 de diciembre de 2026. Se construye mediante preentrenamiento continuado sobre el backbone Qwen/Qwen3.5-35B-A3B, con aproximadamente 35.100 millones de parametros totales y unos 3.000 millones activos por token. Su tarea es unificar lenguaje natural y "lenguaje cientifico": secuencias de DNA, RNA, proteinas, anticuerpos, moleculas pequenas, reacciones quimicas (incluida retrosintesis) y materiales, todas representadas con una gramatica comun que comparte vocabulario y parametros con el texto en ingles.

El checkpoint corresponde al final del preentrenamiento continuado, antes del postentrenamiento conjunto, y esta pensado como punto de partida para que investigadores y desarrolladores lo adapten a sus propios datos y objetivos. La relevancia actual esta en que demuestra que un LLM grande puede adquirir habilidades de modelos especialistas a partir de secuencias cientificas sin perder sus capacidades generales de lenguaje, ampliando respecto a LOGOS v1 (8B) la cobertura a DNA y RNA.

El entrenamiento usa dos corpus que suman 394,38 mil millones de tokens: un corpus general de 250.000 millones y un corpus cientifico de 144,38 mil millones. La licencia es CC-BY-4.0 y los pesos se distribuyen en safetensors, con un repositorio de 70,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo mixture-of-experts (tipo `qwen3_5_moe`) |
| Parametros totales | 35.107.181.936 (~35,1 B) |
| Parametros activos | ~3 B por token (segun model card) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (solo pesos safetensors en el repo) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

Otros datos de interes: modelo base Qwen/Qwen3.5-35B-A3B, tamano del repositorio 70,2 GB, tarea `text-generation`, dominio cientifico (DNA, RNA, proteinas, anticuerpos, moleculas, retrosintesis, ciencia de materiales).

## Arquitectura y entrenamiento

Arquitectura transformer autoregresiva de mezcla de expertos heredada de Qwen3.5-35B-A3B: ~35,1 B de parametros totales con ~3 B activos por token, lo que reduce el coste de inferencia respecto a un denso de tamano equivalente. La innovacion principal es la "gramatica LOGOS", unificada ahora con DNA y RNA ademas de proteinas, moleculas pequenas, reacciones quimicas y materiales: las secuencias cientificas y el lenguaje natural comparten vocabulario y un unico conjunto de parametros.

El preentrenamiento continuado utiliza 394,38 mil millones de tokens en dos corpus. El corpus general (250.000 millones) se compone de matematicas (35,1 %), texto general (30,8 %), codigo (22,3 %), STEM (8,4 %) y otras fuentes (3,4 %). El corpus cientifico (144,38 mil millones) se reparte entre pares pregunta-respuesta cientificos (35,2 %), entidades cientificas (33,7 %), descripciones de objetos (25,6 %) y articulos cientificos (5,5 %). Se emplean cuatro flujos de preentrenamiento: texto general, secuencias cientificas nativas y dos flujos que conectan ambos dominios (uno de pares pregunta-respuesta con enunciados en gramatica LOGOS y otro de texto libre con entidades delimitadas por tokens de frontera). Las fuentes cientificas incluyen NCBI RefSeq, UniRef90, Observed Antibody Space, PubChemQC, Open Reaction Database, Protein Data Bank y MOF Database. No hay informacion sobre RLHF o DPO en este checkpoint, que se situa precisamente antes del postentrenamiento conjunto.

## Capacidades

- Generacion de texto autoregresiva en ingles, con mantenimiento de capacidades generales de lenguaje, matematicas y codigo del backbone Qwen.
- Razonamiento cientifico sobre secuencias biologicas: DNA, RNA, proteinas y anticuerpos representados en gramatica LOGOS.
- Manejo de moleculas pequenas, reacciones quimicas (incluida retrosintesis) y ciencia de materiales (por ejemplo, estructuras de tipo MOF).
- Traduccion entre dominios: explicacion en lenguaje natural de entidades cientificas y viceversa, gracias a los flujos mixtos de entrenamiento.
- Delimitacion explicita de entidades cientificas mediante tokens de frontera en texto libre.
- No se documenta en la informacion disponible soporte de tool calling, function calling, uso de agentes, modo thinking, vision ni audio.

## Casos de uso

- Anotacion y extraccion de entidades biologicas: el modelo puede localizar y delimitar proteinas, moleculas o fragmentos de DNA/RNA dentro de articulos cientificos usando los mismos tokens de frontera vistos en entrenamiento, lo que facilita pipelines de mineria de literatura.
- Respuesta a preguntas sobre secuencias: dado un prompt en ingles con una secuencia en gramatica LOGOS, genera respuestas de texto o estructuradas, aprovechando el flujo de pares pregunta-respuesta del corpus cientifico.
- Generacion aumentada por recuperacion (RAG) en entornos bioquimicos: al compartir vocabulario entre texto y secuencias, puede procesar documentos mixtos (prosa + entidades) sin tokenizaciones separadas para cada tipo de objeto.
- Propuestas de retrosintesis como asistente de sintesis quimica: el corpus incluye la Open Reaction Database y el modelo maneja reacciones quimicas, por lo que es util para generar rutas candidatas que luego se validan experimentalmente o con software especializado.
- Modelado de anticuerpos: entrenado con datos de Observed Antibody Space, sirve como base para tareas de diseno o analisis de secuencias de anticuerpos que requieran combinacion con lenguaje natural.
- Investigacion sobre ciencia de materiales: con datos de Protein Data Bank y MOF Database en el corpus, puede apoyar la descripcion y recuperacion de estructuras de materiales a partir de texto tecnico.
- Base para fine-tuning especializado: al ser un checkpoint pre-postentrenamiento, es el punto de partida natural para ajustar LOGOS a datos propios de un laboratorio o dominio concreto antes de construir un modelo final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la seccion de evaluacion y al informe tecnico (arXiv:2612.37338) como unico lugar donde podrian aparecer metricas; no se incluyen cifras en la informacion proporcionada y no se han reproducido aqui.

## Requisitos de hardware

- VRAM estimada en bf16: ~70 GB solo de pesos (el repositorio pesa 70,2 GB), por lo que no cabe en GPU consumer de 24 GB sin cuantizar; en practica requiere una o varias GPU profesionales (A100/H100 de 80 GB, o de 40 GB con reparto en varias unidades).
- En cuantizacion de 8 bits la huella de pesos seria entorno a 35 GB, y a 4 bits del orden de 18-20 GB (estimacion teorica: el modelo solo publica safetensors y no se han documentado cuantizaciones oficiales).
- Activos de ~3 B por token: la carga de calculo por token es la de un modelo denso de ~3 B, por lo que el coste de inferencia es menor que el de un denso de 35 B si la memoria permite alojar los expertos.
- Opciones de despliegue: `transformers` (libreria declarada en el Hub); no se documenta soporte especifico de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| LOGOS v1.5 Base | ~35,1 B / ~3 B | no disponible | Scientific language model (DNA, RNA, proteinas, moleculas, reacciones, materiales) sobre Qwen3.5-35B-A3B | CC-BY-4.0 |
| LOGOS v1 (LOGOS-8B) | ~8 B (segun nombre del repositorio) / no disponible | no disponible | Gramatica cientifica unificada previa, sin DNA ni RNA | no disponible |
| Qwen3.5-35B-A3B | ~35 B / ~3 B | no disponible | LLM generalista de texto y codigo; backbone del modelo | no disponible |

LOGOS v1.5 amplia el dominio frente a LOGOS v1 con DNA y RNA y multiplica por mas de cuatro el tamano total manteniendo ~3 B activos. Frente al modelo base Qwen, anade conocimiento cientifico estructurado a cambio de la licencia y del proceso de preentrenamiento continuado. No se encuentran en la informacion proporcionada otros modelos comparables con gramatica cientifica unificada.

## Limitaciones y advertencias

- Solo contempla ingles (`en`); no se documenta rendimiento en castellano ni otros idiomas.
- Al tratarse de un checkpoint sin postentrenamiento conjunto, no incorpora alineamiento especifico (RLHF/DPO) segun la informacion disponible; si se usa en modo instructivo puede comportarse peor que las variantes postentrenadas.
- La longitud de contexto no esta documentada; no debe asumirse la del modelo base sin verificar.
- Riesgo de alucinacion inherente a un modelo generativo, agravado en un dominio cientifico donde una secuencia o ruta sintetica incorrecta puede tener consecuencias experimentales; conviene validar con herramientas especializadas.
- No hay informacion sobre sesgos del modelo.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; revisar los terminos del informe tecnico y del modelo base Qwen por si imponen condiciones adicionales.
- No se documentan cuantizaciones oficiales ni soporte de motores de despliegue fuera de `transformers`, lo que limita el despliegue en GPU consumer sin trabajo adicional.
- El repositorio ocupa 70,2 GB: la descarga y el almacenamiento requieren capacidad significativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LOGOS-Hub/LOGOSv1.5-Base
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.37338
- Repositorio GitHub: https://github.com/LOGOS-Hub/LOGOS-v1.5
- Organizacion LOGOS-Hub en Hugging Face: https://huggingface.co/LOGOS-Hub/models
- LOGOS v1: https://huggingface.co/LOGOS-Hub/LOGOS-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
