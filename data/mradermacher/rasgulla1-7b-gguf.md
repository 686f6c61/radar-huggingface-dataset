# mradermacher/RasGulla1-7b-GGUF

## Resumen

RasGulla1-7b-GGUF es la versión cuantizada en formato GGUF del modelo RasGulla1-7b, desarrollado originalmente por AbacusResearch y convertido a GGUF por mradermacher. Se trata de un ajuste fino (finetune) de una base de 7.241.732.096 parámetros orientado a tareas de extracción y clasificación de datos estructurados, con etiquetas declaradas que apuntan a nombres de proveedores (vendor-names), códigos postales (zip-codes) y ciudades (cities). El modelo está pensado para un público de habla inglesa y se distribuye bajo licencia MIT.

La relevancia de esta ficha radica en que el repositorio original no publica información sobre arquitectura base, longitud de contexto ni datos de entrenamiento, y la model card del cuantizador se limita a listar los ficheros GGUF disponibles. Por tanto, esta ficha documenta lo que es verificable (tamaño, cuantizaciones, licencia, idioma, etiquetas) y marca explícitamente como no disponible todo aquello que el autor no ha hecho público.

El modelo se distribuye exclusivamente en formato GGUF mediante 12 cuantizaciones estáticas, desde Q2_K (2,8 GB) hasta f16 (14,6 GB). No se han publicado cuantizaciones ponderadas ni imatrix por parte de este cuantizador, lo que limita las opciones de mayor calidad relativa en tamaños pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (transformers como libreria declarada) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo base AbacusResearch/RasGulla1-7b. El recuento de parámetros (7.241.732.096) es consistente con un transformer denso de la familia de 7B, pero no se confirma ni la arquitectura exacta, ni el número de capas, ni la dimensionalidad de las cabezas de atención, ni si emplea alguna variante como GQA o atención lineal.

Respecto al entrenamiento, la model card solo declara las etiquetas `finetuned`, `vendor-names`, `zip-codes` y `cities`, y un campo `datasets` con el valor literal `your_dataset_name`, que es un marcador de plantilla sin sustituir. Esto indica que el autor no documentó el corpus de ajuste fino. No hay información sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF, DPO u otras técnicas de alineamiento. El cuantizador tampoco aporta metadatos de arquitectura más allá de las marcas internas de su proceso (`quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`).

## Capacidades

- Generación de texto en inglés, condicionada por el ajuste fino del modelo base.
- Extracción y normalización de entidades orientadas a nombres de proveedores, códigos postales y ciudades, según las etiquetas declaradas por el autor.
- Clasificación y etiquetado de campos estructurados en textos o registros de tipo comercial o logístico.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Normalización de direcciones postales: el modelo puede recibir registros con ciudades y códigos postales escritos de forma inconsistente y devolver una forma canónica, aprovechando su ajuste específico sobre las etiquetas `cities` y `zip-codes`.
- Enriquecimiento de bases de datos de proveedores: dado un listado de nombres de empresas o vendors en texto libre, el modelo puede extraer y estandarizar el nombre del proveedor para consolidar duplicados en un CRM o ERP.
- Limpieza de datos maestros en logística: en pipelines de ingestión de pedidos, el modelo puede clasificar y separar los campos de ciudad, código postal y proveedor antes de cargarlos en el sistema de destino.
- Extracción de entidades en facturas y albaranes: con un prompt adecuado, el modelo puede localizar el nombre del proveedor y la plaza de expedición en documentos de texto ya digitalizados.
- Preprocesado para deduplicación de registros: el modelo puede generar representaciones normalizadas de ciudades y códigos postales que alimenten una etapa posterior de fuzzy matching.
- Prototipado rápido en local: al estar disponible en GGUF desde 2,8 GB, permite validar la utilidad del ajuste fino en un portátil o estación de trabajo sin GPU dedicada antes de invertir en infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~3 GB, Q3_K_S ~3,5 GB, Q3_K_M ~4 GB, Q3_K_L ~4,5 GB, IQ4_XS ~4,5 GB, Q4_K_S ~5 GB, Q4_K_M ~5,5 GB, Q5_K_S ~6 GB, Q5_K_M ~6,5 GB, Q6_K ~7 GB, Q8_0 ~9 GB, f16 ~15 GB. Estas cifras añaden un margen aproximado sobre el tamaño del fichero para el contexto y el runtime.
- GPU recomendadas: para Q4_K_M y Q5_K_M basta una RTX 3060 de 12 GB o una RTX 4060 Ti de 16 GB; para Q8_0 se recomienda una RTX 4070 Ti Super, RTX 4080 o RTX 4090; para f16, una A100 40 GB, H100 o RTX 4090 con margen ajustado.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones hasta Q8_0 con GPUs de 12 GB o más; Q2_K y Q3_K_S pueden ejecutarse incluso en GPUs de 6-8 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no son la vía natural para este repositorio, que solo publica GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de arquitectura del modelo base que permitan una comparación rigurosa con alternativas de la misma categoría. La siguiente tabla recoge únicamente los datos verificables del repositorio frente a lo que se desconoce de posibles comparables.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| RasGulla1-7b-GGUF | 7.241.732.096 | no disponible | MIT | GGUF | Ajuste fino orientado a vendor-names, zip-codes y cities |
| Alternativa comparable | no disponible | no disponible | no disponible | no disponible | No se identifican comparables directos en la información proporcionada |

## Limitaciones y advertencias

- El modelo base no documenta arquitectura, contexto ni datos de entrenamiento; cualquier uso en producción parte de una base de información muy limitada.
- El campo `datasets` de la model card contiene el marcador `your_dataset_name`, lo que sugiere que la plantilla no se completó y que no hay trazabilidad del corpus de ajuste.
- El ajuste fino está orientado a un dominio muy concreto (nombres de proveedores, códigos postales y ciudades); fuera de ese dominio el rendimiento puede degradarse de forma notable.
- Solo se declara inglés como idioma; no hay evidencia de capacidades en castellano ni en otros idiomas.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad, por lo que en tareas de extracción conviene validar las salidas con reglas o con un segundo modelo.
- Sesgos conocidos: no disponibles; al no documentarse el dataset de ajuste no es posible evaluar sesgos de dominio, geográficos o de representación.
- La licencia MIT permite uso comercial, pero se recomienda verificar que el modelo base AbacusResearch/RasGulla1-7b mantiene la misma licencia y que no arrastra restricciones adicionales.
- No hay cuantizaciones imatrix ni ponderadas publicadas por este cuantizador; las cuantizaciones IQ de mayor calidad relativa no están disponibles en este repositorio.
- El repositorio ocupa 63,9 GB por incluir todas las cuantizaciones; conviene descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/RasGulla1-7b-GGUF
- Modelo base: https://huggingface.co/AbacusResearch/RasGulla1-7b
- Página de descargas del cuantizador: https://hf.tst.eu/model#RasGulla1-7b-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
