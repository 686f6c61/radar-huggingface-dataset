# mradermacher/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-i1-GGUF

## Resumen

Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-i1-GGUF es la cuantizacion GGUF del modelo Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3, publicada por mradermacher, un perfil conocido por generar versiones cuantizadas de modelos abiertos con tecnicas de imatrix. El modelo base lo desarrolla mr-andrey-isachenko y parte de una arquitectura tipo Qwen con 35B de parametros totales y 3B activos, es decir, un modelo de mezcla de expertos (MoE) de gran tamano pero bajo coste de inferencia por token. La ficha se centra en la version cuantizada, que es la que se distribuye en este repositorio.

El modelo incorpora tecnicas de ajuste fino orientadas a agentes, uso de herramientas, generacion de codigo y razonamiento multi-paso, con soporte declarado para decodificacion especulativa mediante MTP (multi-token prediction). Ademas, el nombre incluye "Abliterated" y "Unslop", terminos que en la comunidad indican un proceso de eliminacion de rechazos y de reduccion de respuestas genericas o redundantes. La licencia es Apache 2.0, lo que facilita el uso comercial, y el repositorio incluye un amplio conjunto de cuantizaciones desde IQ1_S hasta Q6_K.

La relevancia actual radica en que permite ejecutar un modelo de 35B con solo 3B activos en hardware de consumo mediante cuantizaciones de 4 bits, manteniendo capacidades de agente y tool calling. El repositorio tiene 6.149 descargas y un unico like, lo que sugiere una adopcion temprana y un ecosistema aun pequeno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), base Qwen4 |
| Parametros totales | 35B (metadatos del Hub: 56.376.690.560 parametros de pesos completos) |
| Parametros activos | 3B (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_M, i1-Q3_K_S, i1-IQ3_S, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, small-IQ4_NL (segun metadatos de quants) |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos, construido sobre la familia Qwen4. La cuantizacion i1 de mradermacher utiliza tecnicas de imatrix (importance matrix) para preservar la calidad en cuantizaciones bajas, y el repositorio incluye el fichero imatrix para que otros puedan generar sus propias cuantizaciones. El modelo declara soporte para MTP (multi-token prediction) y decodificacion especulativa, lo que acelera la generacion al predecir varios tokens por paso.

El proceso de entrenamiento del modelo base incluye ajuste fino con GRPO (Group Relative Policy Optimization) y datasets especificos como Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, orientados a contraste de respuestas, evaluacion de calidad conversacional y razonamiento sobre SQL. El sufijo "Abliterated" indica un proceso de eliminacion de comportamientos de rechazo, y "Unslop" una reduccion de respuestas genericas. No se dispone de datos sobre el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento multi-paso y agentico, con soporte declarado para tool calling y function calling.
- Generacion de codigo y razonamiento sobre SQL (dataset Tenet-Incident-SQL-RLVR).
- Capacidades de vision: el autor indica que es un modelo de vision y que los ficheros mmproj estan en el repositorio estatico.
- Decodificacion especulativa mediante MTP para acelerar la inferencia.
- Modo de razonamiento con etiquetas think (segun los tags del modelo).
- Comportamiento "abliterated": menor tendencia a rechazar peticiones.
- Comportamiento "unslop": respuestas menos genericas y redundantes.
- Compatible con endpoints y despliegue en vLLM y OpenRouter (segun tags).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles, chino y ruso, con tool calling para consultar sistemas internos y escalar incidencias, gracias a su naturaleza agentica y su bajo coste de inferencia por token (3B activos).
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar y corregir codigo, con cuantizaciones de 4 bits que caben en GPUs de consumo.
- Asistente de bases de datos: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento especifico en SQL, por lo que puede usarse para generar consultas, diagnosticar incidencias y explicar planes de ejecucion.
- Agentes autonomos multi-paso: con soporte de decodificacion especulativa y tool use, es adecuado para orquestar tareas que requieren varias llamadas a herramientas y razonamiento encadenado.
- Procesamiento de documentos con vision: al ser un modelo de vision, puede extraer informacion de imagenes y documentos escaneados, combinando OCR implicito con razonamiento textual.
- Despliegue en edge o hardware limitado: las cuantizaciones IQ2 e IQ3 permiten ejecutar el modelo en GPUs de 24 GB o incluso en configuraciones con RAM compartida, util para prototipos y entornos sin infraestructura dedicada.
- Traduccion y contenido multilingue: aunque solo declara en, zh y ru, puede usarse para tareas de traduccion entre estos idiomas en entornos de documentacion tecnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (solo pesos, sin overhead de contexto): i1-IQ1_S ~20,8 GB; i1-IQ2_M ~25,0 GB; i1-IQ3_S ~28,6 GB; i1-IQ4_XS ~32,0 GB; i1-Q4_K_S ~35,3 GB; i1-Q5_K_M y superiores por encima de 40 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para cuantizaciones altas y contexto largo; RTX 4090 (24 GB) solo para cuantizaciones IQ1/IQ2 con contexto reducido; RTX 3090/4090 con 24 GB para IQ2_M o IQ3_XS si se limita el contexto.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones IQ1-IQ3 y contexto moderado; en GPUs de 16 GB no es viable sin offloading a RAM.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (para el modelo base en safetensors o GGUF con soporte), TGI segun compatibilidad, y endpoints compatibles con OpenRouter.
- Latencia y throughput: no disponibles. Al tener solo 3B parametros activos, se espera un throughput notablemente superior al de un modelo denso de 35B, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|
| Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-i1-GGUF | 35B / 3B | no disponible | Apache 2.0 | GGUF | Vision, tool use, MTP, abliterated |
| Qwen2.5-32B-Instruct | 32B denso | 128K (segun version) | Apache 2.0 | safetensors, GGUF | Denso, sin MoE, ecosistema amplio |
| Mixtral 8x7B | 46,7B / 12,9B | 32K | Apache 2.0 | safetensors, GGUF | MoE, sin vision declarada |
| DeepSeek-V2-Lite | 15,7B / 2,4B | 32K | MIT | safetensors, GGUF | MoE, menor tamano |

La comparativa es orientativa: no se dispone de benchmarks del modelo Tenet para contrastar rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- El proceso "abliterated" elimina rechazos de seguridad, lo que puede aumentar el riesgo de generar contenido danino o inapropiado; no es recomendable en produccion sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el ajuste "unslop" no elimina este riesgo.
- Solo declara soporte para ingles, chino y ruso; el rendimiento en castellano no esta garantizado.
- No se dispone de datos sobre longitud de contexto, por lo que no se puede asegurar el comportamiento en ventanas largas.
- La cuantizacion i1 en niveles IQ1 e IQ2 degrada notablemente la calidad; el propio autor advierte "very low quality" en Q2_K_S y "for the desperate" en IQ1_S.
- El repositorio tiene un unico like y 6.149 descargas, lo que indica poca validacion comunitaria; conviene evaluar antes de usar en produccion.
- El modelo base tiene 56.376.690.560 parametros de pesos completos segun metadatos del Hub, lo que difiere del "35B" del nombre; verificar la configuracion real antes de dimensionar hardware.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base puede heredar restricciones de Qwen4; revisar la licencia del modelo original.

## Enlaces

- Repositorio Hugging Face (cuantizado): https://huggingface.co/mradermacher/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3
- Pagina de resumen del autor: https://hf.tst.eu/model#Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-i1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24845085
