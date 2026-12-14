# mradermacher/flipper-one-assistant-gemma-4-26b-a4b-i1-GGUF

## Resumen

Flipper-one-assistant-gemma-4-26b-a4b-i1-GGUF es una cuantizacion en formato GGUF del modelo espressocheese/flipper-one-assistant-gemma-4-26b-a4b, un asistente afinado para tool calling y orientado a tareas de sistema (la model card menciona "debian" como etiqueta). El modelo base se construye sobre una arquitectura tipo Gemma con un total de 25.233.142.046 parametros segun los metadatos del Hub, lo que corresponde a un modelo de aproximadamente 25B. La nomenclatura "a4b" sugiere una arquitectura de mezcla de expertos con unos 4B de parametros activos, aunque este dato no se confirma explicitamente en la informacion disponible.

El trabajo de cuantizacion lo firma mradermacher, un autor habitual de cuantizaciones GGUF en el ecosistema de llama.cpp. Se ofrecen variantes con imatrix (etiquetadas i1) en un rango amplio de precisiones, desde IQ1_S (8,4 GB) hasta Q5_K_S (18,1 GB) y superiores, pensadas para distintos presupuestos de VRAM. El modelo se distribuye bajo licencia CC BY-NC 4.0, lo que restringe el uso comercial.

La relevancia de esta ficha radica en que permite ejecutar localmente un asistente especializado en invocacion de herramientas con un tamano manejable gracias a la cuantizacion. No obstante, la informacion publica es escasa: la model card del repositorio de cuantizacion es fundamentalmente una lista de ficheros y no detalla contexto, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma (presuntamente MoE, segun el sufijo "a4b"); no confirmado en la informacion disponible |
| Parametros totales | 25.233.142.046 (metadatos del Hub) |
| Parametros activos | no disponible (el sufijo "a4b" sugiere ~4B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S (y superiores listadas en la model card) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | GGUF (cuantizaciones con imatrix); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo base es espressocheese/flipper-one-assistant-gemma-4-26b-a4b, del que se indica que es un modelo de vision ("This is a vision model") y que esta etiquetado como "raw-weights" y "work-in-progress". La nomenclatura "gemma-4" y "a4b" apunta a una variante de la familia Gemma con mezcla de expertos y aproximadamente 4B de parametros activos, pero la informacion disponible no detalla el numero de expertos, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

La model card del repositorio de cuantizacion no aporta informacion sobre tokens de entrenamiento, innovaciones de atencion ni estrategias de decodificacion. La cuantizacion se realizo con ficheros imatrix (importancia matricial) para mejorar la calidad de las precisiones bajas, e incluye la nota de que los ficheros mmproj para la parte de vision, si existen, se encuentran en el repositorio estatico de cuantizaciones (mradermacher/flipper-one-assistant-gemma-4-26b-a4b-GGUF).

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling / function calling, segun la etiqueta "tool-calling" de la model card.
- Capacidades de vision, segun la indicacion explicita de que es un modelo de vision (ficheros mmproj en el repositorio estatico).
- Orientacion a tareas de asistente de sistema (etiqueta "debian").
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: solo se declara ingles.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Asistente de linea de comandos en Linux: el modelo puede gestionar la invocacion de herramientas para ejecutar comandos y automatizar tareas de administracion en Debian, dado su enfasis en tool calling.
- Automatizacion de soporte tecnico: con un contexto conversacional multi-turno, se puede integrar en un chatbot que consulte APIs internas mediante function calling.
- Agente de operaciones para infraestructura: la combinacion de tool calling y vision permite interpretar capturas de pantalla de terminales o paneles y proponer acciones.
- Prototipado local de asistentes: al estar disponible en GGUF, se puede desplegar en una estacion de trabajo sin GPU dedicada usando cuantizaciones IQ2 o Q3.
- Analisis de documentos con imagenes: la componente de vision permite extraer informacion de capturas o diagramas en flujos de soporte.
- Investigacion sobre cuantizacion: las multiples variantes i1 permiten comparar la degradacion de calidad entre precisiones en tareas de tool calling.
- Entornos educativos y de evaluacion: la licencia no comercial facilita su uso en docencia e investigacion academica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: aproximadamente 8,4 GB para i1-IQ1_S, 10,7 GB para i1-Q2_K, 12,3 GB para i1-IQ3_S, 14,0 GB para i1-IQ4_XS, 16,9 GB para i1-Q4_K_M y 18,1 GB para i1-Q5_K_S.
- GPU recomendadas: tarjetas consumer con 12-24 GB de VRAM (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) para cuantizaciones Q3-Q4; A100 o H100 para precisiones altas o despliegue concurrente.
- Cabe en GPU consumer: si, en cuantizaciones IQ2-Q4 con 12-16 GB de VRAM; las variantes Q5 y superiores requieren 24 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa, por lo que requeririan el modelo base en safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| flipper-one-assistant-gemma-4-26b-a4b (i1-GGUF) | 25,2B totales | no disponible | CC BY-NC 4.0 | GGUF | Especializado en tool calling y vision |
| Modelo base espressocheese/flipper-one-assistant-gemma-4-26b-a4b | 25,2B totales | no disponible | CC BY-NC 4.0 | safetensors | Pesos originales |
| Cuantizaciones estaticas mradermacher/flipper-one-assistant-gemma-4-26b-a4b-GGUF | 25,2B totales | no disponible | CC BY-NC 4.0 | GGUF | Misma familia, sin imatrix |

No se dispone de datos de rendimiento para comparar con alternativas de otros autores.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin autorizacion expresa del titular.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta verificado.
- Modelo etiquetado como "work-in-progress" y "raw-weights": puede presentar inestabilidad o comportamiento incompleto.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de fiabilidad.
- Las cuantizaciones de muy baja precision (IQ1, IQ2) degradan notablemente la calidad, especialmente en tool calling, donde los formatos estructurados son sensibles a errores.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- La longitud de contexto no esta documentada, lo que dificulta planificar aplicaciones con ventanas largas.
- La parte de vision requiere ficheros mmproj del repositorio estatico; su disponibilidad no esta confirmada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/flipper-one-assistant-gemma-4-26b-a4b-i1-GGUF
- Modelo base: https://huggingface.co/espressocheese/flipper-one-assistant-gemma-4-26b-a4b
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/flipper-one-assistant-gemma-4-26b-a4b-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#flipper-one-assistant-gemma-4-26b-a4b-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
