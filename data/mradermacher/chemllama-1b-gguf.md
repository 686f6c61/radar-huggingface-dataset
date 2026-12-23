# mradermacher/ChemLlama-1B-GGUF

## Resumen

ChemLlama-1B-GGUF es la version cuantizada en formato GGUF de ChemLlama-1B, un modelo de lenguaje de 1.235.814.400 parametros (~1,2 mil millones) especializado en quimica y quimioinformatica, desarrollado originalmente por el usuario yerevann y cuantizado por mradermacher. El modelo esta orientado a tareas de generacion molecular y manejo de cadenas SMILES, segun las etiquetas de la model card (chemistry, cheminformatics, smiles, molecular-generation).

La relevancia de esta publicacion radica en que ofrece los pesos del modelo base en formato GGUF con multiples niveles de cuantizacion (desde Q2_K de 0,7 GB hasta f16 de 2,6 GB), lo que permite ejecutar un modelo especializado en quimica en hardware de consumo sin GPU dedicada o con VRAM limitada. El repo ocupa 11,6 GB en total e incluye todos los ficheros cuantizados estaticos.

La ficha se basa unicamente en la informacion disponible en la model card y los metadatos del Hub; los datos no presentes se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta llama en los tags) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base. Los metadatos indican que se trata de un modelo de la familia Llama (tag `llama`) con 1.235.814.400 parametros, derivado de `yerevann/ChemLlama-1B`. No se especifica si emplea atencion estandar o alguna variante, ni el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO.

La model card de esta version GGUF es exclusivamente una ficha de cuantizacion generada por mradermacher: indica que los cuants son "static quants" del modelo base y que no habia cuants ponderados o con imatrix disponibles en el momento de la publicacion. No se aporta informacion tecnica adicional sobre el entrenamiento.

## Capacidades

- Generacion de texto en ingles.
- Especializacion declarada en quimica y quimioinformatica.
- Manejo de cadenas SMILES (representacion lineal de moleculas).
- Generacion molecular (molecular-generation segun los tags).
- Capacidades generales de un modelo de lenguaje de 1,2B parametros: continuacion de texto, respuesta a instrucciones (no confirmado explicitamente en la card).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles segun los metadatos.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Generacion de moleculas candidatas: el modelo puede producir cadenas SMILES a partir de prompts textuales, util como primer filtro en pipelines de descubrimiento de farmacos donde se necesita generar rapidamente un gran numero de estructuras antes de validarlas con software de docking o propiedades ADMET.
- Limpieza y normalizacion de SMILES: en pipelines de quimioinformatica es habitual encontrarse con representaciones inconsistentes; un modelo especializado en SMILES puede reformatear o corregir cadenas antes de pasarlas a RDKit.
- Extraccion de informacion quimica desde texto: dado un parrafo de literatura cientifica, el modelo puede intentar identificar compuestos y devolver sus SMILES, util para construir bases de datos estructuradas a partir de articulos.
- Prototipado en entornos sin GPU: gracias a las cuantizaciones Q4_K_S y Q4_K_M (0,9 GB), el modelo se puede ejecutar en CPU con llama.cpp u Ollama en portatiles, lo que facilita experimentos exploratorios de quimica computacional sin infraestructura dedicada.
- Asistente educativo de quimica: integrado en una aplicacion local, puede responder preguntas basicas de nomenclatura o estructura molecular en ingles, con la ventaja de que todo el procesamiento ocurre en local.
- Filtrado previo en pipelines de generacion: al ser un modelo pequeno (1,2B), puede actuar como generador de borradores rapidos que luego se validan con herramientas deterministas (RDKit, Open Babel), reduciendo el coste frente a usar un modelo grande para la generacion inicial.
- Clasificacion o etiquetado de compuestos: con prompts adecuados, puede asignar categorias funcionales o describir propiedades de una molecula dada su SMILES, como paso intermedio en un pipeline de anotacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, solo pesos):
  - Q2_K / Q3_K_S: ~0,7 GB
  - Q3_K_M / Q3_K_L / IQ4_XS: ~0,8 GB
  - Q4_K_S / Q4_K_M: ~0,9 GB
  - Q5_K_S / Q5_K_M: ~1,0 GB
  - Q6_K: ~1,1 GB
  - Q8_0: ~1,4 GB
  - f16: ~2,6 GB
- A estas cifras hay que sumar el overhead del contexto KV cache, que depende de la longitud de contexto (no disponible) y del backend.
- GPU recomendadas: no hay recomendaciones publicadas. Por tamano, cualquier GPU consumer con >=4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.) puede ejecutar las cuantizaciones Q4 o superiores con contexto moderado; A100/H100 no son necesarias.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (koboldcpp, LM Studio, text-generation-webui). El repo tambien declara compatibilidad con `endpoints_compatible` en los tags.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base `yerevann/ChemLlama-1B` es la alternativa directa en formato safetensors/HF, y esta version GGUF es simplemente su version cuantizada para inferencia local.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| ChemLlama-1B-GGUF (este) | 1,235,814,400 | no disponible | apache-2.0 | GGUF |
| ChemLlama-1B (base) | 1,235,814,400 | no disponible | apache-2.0 | safetensors/HF |
| Otros modelos de quimica comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de 1,2B parametros: la capacidad de razonamiento y la fidelidad factual son limitadas en comparacion con modelos de mayor tamano; riesgo alto de alucinacion en preguntas de quimica fuera de su dominio de entrenamiento.
- Solo ingles: no hay soporte declarado de castellano ni de otros idiomas.
- La model card no documenta sesgos, datos de entrenamiento ni evaluaciones; no es posible valorar sesgos conocidos.
- Las salidas en formato SMILES deben validarse siempre con herramientas deterministas (RDKit, Open Babel) antes de usarse en produccion; un SMILES sintacticamente invalido o quimicamente imposible es un fallo frecuente en modelos generativos.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S, Q3_K_M) degradan la calidad; la propia card marca Q3_K_M como "lower quality" y recomienda Q4_K_S/Q4_K_M como "fast, recommended".
- No hay cuants ponderados ni con imatrix disponibles en el momento de la publicacion, lo que puede implicar una perdida de calidad algo mayor en los cuants bajos frente a alternativas con imatrix.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la licencia y condiciones del modelo base `yerevann/ChemLlama-1B` por si anade restricciones adicionales.
- No se especifica la longitud de contexto soportada, lo que dificulta planificar casos de uso con entradas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/ChemLlama-1B-GGUF
- Modelo base: https://huggingface.co/yerevann/ChemLlama-1B
- Pagina de descarga del cuantizador: https://hf.tst.eu/model#ChemLlama-1B-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
