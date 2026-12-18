# gevaertlab/MANTA-27B

## Resumen

MANTA-27B (Medical Answers, Natively from Text And images) es un modelo de decisión médica desarrollado por el Gevaert Lab del Departamento de Medicina Computacional de la Universidad de Stanford. A diferencia de un modelo generativo al uso, MANTA-27B no produce texto: recibe un caso clínico (texto o JSON), opcionalmente acompanado de imagenes, junto con un conjunto de entre 1 y 64 preguntas con sus opciones de respuesta, y devuelve en una sola pasada hacia delante una probabilidad calibrada para cada opcion de cada pregunta.

El modelo parte del backbone vision-lenguaje Qwen3.8-27B, al que se anade una cabeza de decision entrenada desde cero que puntua directamente cada opcion en lugar de generar texto. Tanto la torre de lenguaje como la de vision se adaptan de extremo a extremo en un proceso de entrenamiento multi-etapa disenado especificamente para obtener probabilidades calibradas. Cuenta con 27.484.784.884 parametros en BF16, un tamano de repositorio de 55,0 GB y un limite de 4.096 tokens de prompt.

Su relevancia actual radica en que combina pesos abiertos (licencia Apache 2.0) con un rendimiento declarado por el autor de 86,0 % de exactitud en MANTA-Bench medical, el primer puesto entre 20 modelos de decision comparados, y una calibracion ECE-15 de 0,021 en los conjuntos de test en dominio. Ademas, el autor publica una version menor, MANTA-4B, para escenarios con menos memoria de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone vision-lenguaje Qwen3.8-27B adaptado, con cabeza de decision nueva entrenada desde cero |
| Parametros totales | 27.484.784.884 (27,5 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 4.096 tokens de prompt |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 (con `LICENSE_base_model` para el modelo base Qwen3.8-27B) |
| Formato de pesos | safetensors (12 shards, 55,0 GB, BF16) |

## Arquitectura y entrenamiento

MANTA-27B es un modelo de decision multimodal construido sobre el backbone Qwen3.8-27B. La pieza diferencial es una cabeza de decision entrenada desde cero que, en lugar de generar tokens, puntua directamente cada opcion de respuesta y devuelve probabilidades calibradas en una unica pasada hacia delante. Las torres de lenguaje y vision se adaptan de extremo a extremo mediante un proceso de entrenamiento multi-etapa orientado explicitamente a la calibracion de probabilidades, no a la generacion de texto.

El entrenamiento se realizo sobre aproximadamente 8,5 millones de peticiones de decision, de las cuales el 68 % eran medicas (texto e imagenes), con un coste aproximado de 1.800 horas de GPU H100 en pasos de entrenamiento. En cuanto a modalidades, los datos de entrenamiento son imagenes y texto: las senales fisiologicas se renderizan como imagenes, los volumenes 3D de CT y MRI se emplean como cortes 2D y los videos medicos como fotogramas individuales. La model card detalla cobertura en radiologia (rayos X de torax, radiografia digital, mamografia, radiografia dental panoramica, CT convencional y con contraste, micro-CT, y MRI en secuencias T1, T1 con contraste, T2 y FLAIR, entre otras).

## Capacidades

- Clasificacion y decision multimodal: devuelve una probabilidad calibrada por opcion para entre 1 y 64 preguntas en una sola pasada.
- Procesamiento de texto clinico y de imagenes medicas (radiologia, patologia) de forma conjunta.
- Calibracion de probabilidades: ECE-15 de 0,021 en los conjuntos de test en dominio, segun el autor.
- Razonamiento sobre casos clinicos con opciones multiples, sin generacion de texto libre.
- Evaluacion de preguntas medicas de tipo examen (MedQA, MedMCQA, PubMedQA, HEAD-QA).
- Soporte de casos en formato texto o JSON, con imagenes opcionales.
- Capacidad de procesar hasta 64 preguntas simultaneas por peticion dentro de un prompt de hasta 4.096 tokens.
- No dispone de generacion de texto, tool calling, function calling ni modo de razonamiento explicito, al ser un modelo de decision.

## Casos de uso

- Triage radiologico asistido: el modelo recibe una radiografia de torax o una mamografia junto con preguntas estructuradas (presencia de hallazgos, grado de sospecha) y devuelve probabilidades calibradas por opcion, utiles para priorizar revision por un radiologo.
- Clasificacion de patologia sobre cortes histologicos: al tratar volumenes 3D como cortes 2D, puede puntuar opciones diagnosticas sobre imagenes de patologia dentro de un flujo de cribado.
- Evaluacion de preguntas tipo examen medico: con hasta 64 preguntas por peticion y 4.096 tokens de prompt, permite construir bancos de evaluacion y comparar modelos de decision sobre MedQA, MedMCQA, PubMedQA o HEAD-QA.
- Sistemas de soporte a la decision clinica con incertidumbre explicita: las probabilidades calibradas (ECE-15 de 0,021) permiten umbralizar respuestas y derivar a revision humana los casos con baja confianza.
- Investigacion en calibracion y decision models: al ser pesos abiertos bajo Apache 2.0, sirve como linea base reproducible para estudiar calibracion y comparar con modelos propietarios.
- Procesamiento de casos clinicos en formato JSON: la entrada estructurada permite integrar el modelo en pipelines de datos clinicos que ya serializan casos y preguntas, devolviendo probabilidades por opcion en una sola pasada.
- Evaluacion de modelos frontier frente a modelos locales: el autor compara MANTA-27B con modelos via API sobre las mismas 6.700 preguntas medicas, lo que permite usarlo como referencia local en estudios comparativos.

## Benchmarks y rendimiento

| Benchmark | MANTA-27B | Referencia indicada por el autor |
|---|---|---|
| MANTA-Bench medical | 86,0 % (puesto 1 de 20) | Mejor no-MANTA: liquid-d1-ultra, 71,0 % |
| Decisiones clinicas (6.700 preguntas) | 86,1 % | Gemini 3.8 Flash 76,0 %; Claude Sonnet 5.5 74,6 %; GPT-6 Luna (chat) 62,4 %; MedGemma 27B (local) 52,3 % |
| Medical QA (MedQA, MedMCQA, PubMedQA, HEAD-QA) | 83,6 % de media (puesto 4 de 27) | no disponible |
| ECE-15 (test en dominio) | 0,021 | no disponible |
| Media sobre los 6 grupos de la tabla resumen (pesos abiertos) | 76,1 % (mejor de 11 modelos abiertos) | Siguiente: mammoth-1, 75,5 % |
| Latencia mediana por peticion (H100, batch 1) | 148 ms | MANTA-4B: 68 ms |

Segun el autor, MANTA-27B obtiene la mejor exactitud media entre los 11 modelos de pesos abiertos comparados y lidera en decisiones medicas (junto con MANTA-4B), datos medicos fuera de dominio y decisiones generales; mammoth-1 lidera en QA medico, conocimiento y razonamiento medico y en los conjuntos de examen con imagenes.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 60 GB en una sola GPU con pesos BF16.
- GPU recomendadas: H100 (el autor reporta 148 ms de latencia mediana por peticion a batch 1 en una H100); A100 de 80 GB como alternativa por capacidad de memoria.
- No cabe en GPUs de consumo (RTX 4090 con 24 GB) en BF16; no se han publicado pesos cuantizados en el repositorio.
- Opciones de despliegue: libreria `transformers` con `custom_code` (requiere confiar en codigo remoto); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia mediana de 148 ms por peticion en H100 a batch 1; no se publica throughput.
- Alternativa de menor huella: MANTA-4B, con aproximadamente 16 GB de GPU y 68 ms de latencia mediana.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MANTA-Bench medical | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MANTA-27B | 27,5 B | 4.096 tokens de prompt | 86,0 % | Apache 2.0 | Pesos abiertos en Hugging Face |
| MANTA-4B | no disponible | no disponible | 85,3 % | no disponible en la informacion | Pesos abiertos en Hugging Face |
| MedGemma 27B | 27 B (segun nombre) | no disponible | 52,3 % en decisiones clinicas | no disponible en la informacion | Local, pesos abiertos |
| liquid-d1-ultra | no disponible | no disponible | 71,0 % | no disponible en la informacion | no disponible |
| mammoth-1 | no disponible | no disponible | no disponible (media de pesos abiertos 75,5 %) | no disponible en la informacion | Pesos abiertos |

Nota: los datos de los modelos comparados provienen exclusivamente de las tablas publicadas por el autor de MANTA-27B; no se dispone de verificacion independiente en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion, no dispositivo medico: el autor advierte explicitamente de que no debe usarse para diagnostico, tratamiento ni ninguna decision sobre pacientes sin validacion independiente en datos propios y revision por clinicos cualificados.
- No genera texto: solo devuelve probabilidades por opcion, por lo que no sirve para tareas generativas ni conversacionales.
- Solo ingles: el modelo esta entrenado y etiquetado unicamente para el idioma ingles.
- Contexto limitado a 4.096 tokens de prompt, lo que restringe el tamano de los casos y el numero de preguntas simultaneas.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea con confianza alta; la calibracion reportada es en dominio y puede degradarse fuera de el.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; los datos de entrenamiento son mayoritariamente medicos (68 %) y en ingles, lo que puede introducir sesgo de dominio y de poblacion.
- Restricciones de licencia: Apache 2.0 para el modelo, pero el modelo base Qwen3.8-27B tiene su propia licencia (`LICENSE_base_model`) que debe revisarse antes de uso comercial.
- Requiere `trust_remote_code` por el uso de `custom_code`, lo que implica ejecutar codigo del autor.
- No se han publicado pesos cuantizados ni integraciones con motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI).
- Los benchmarks son autoinformados por el autor; no se dispone de evaluacion independiente en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gevaertlab/MANTA-27B
- MANTA-4B: https://huggingface.co/gevaertlab/MANTA-4B
- Paper (arXiv:2612.23439): https://arxiv.org/abs/2612.23439
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
