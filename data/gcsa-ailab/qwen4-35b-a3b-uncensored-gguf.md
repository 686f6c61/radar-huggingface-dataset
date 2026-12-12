# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una distribucion en formato GGUF del checkpoint fusionado FP8 del modelo Qwen4-35B-A3B, una variante sin censura (uncensored) de la familia Qwen4. Lo publica el usuario GCSA-AiLab en Hugging Face bajo licencia Apache 2.0. El modelo emplea una arquitectura de mezcla de expertos (MoE) con 55.518.065.792 parametros totales (segun los tensores safetensors del checkpoint de referencia) y una designacion A3B que indica aproximadamente 3.000 millones de parametros activos por token.

El modelo resuelve el problema de disponer de una version cuantizada y lista para inferencia local del checkpoint original, sin necesidad de descargar el FP8 ni aplicar LoRA por separado. El repositorio incluye tres variantes completas (Q8_0, Q6_K y Q4_K_M), un proyector multimodal mmproj para entrada de imagenes y un modulo MTP opcional. La ventana de contexto declarada en la configuracion nativa es de 1.048.576 tokens.

Es relevante ahora porque el ecosistema llama.cpp ha incorporado soporte para la arquitectura Qwen4 (identificador `qwen4exp`), su tokenizador, las tablas PLE en IQ4_NL y las matrices HC, lo que permite ejecutar un MoE de este tamano en hardware de consumo con las cuantizaciones K-quant. La ficha se basa exclusivamente en la informacion publicada en el repositorio; los datos no presentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, designacion Qwen4 (`qwen4exp` en llama.cpp) |
| Parametros totales | 55.518.065.792 (55,5 mil millones) |
| Parametros activos | Aproximadamente 3.000 millones (designacion A3B) |
| Longitud de contexto | 1.048.576 tokens (configuracion nativa declarada) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M (preset mixto nativo); mmproj en Q8_0; MTP en Q8_0 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (21 shards por variante); checkpoint de origen en FP8 fusionado |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 55,5 mil millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. La arquitectura incluye componentes especificos de la familia Qwen4: proyecciones de atencion, expertos compartidos, embeddings de token y salida, proyecciones GDN, proyecciones PLE pequenas y matrices HC. El repositorio no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si hubo etapas de RLHF o DPO; estos datos se consideran no disponibles.

La innovacion tecnica principal de esta publicacion es la receta de cuantizacion mixta auditada. Las matrices HC se mantienen en BF16; las normas, vectores y tensores de router/control protegidos por el conversor se conservan en F32; las proyecciones de indice protegidas retienen BF16. La atencion, los expertos compartidos, los embeddings y las proyecciones GDN y PLE pequenas usan Q8_0 donde el conversor lo permite, y la convolucion PLE mantiene BF16. La variante Q4_K_M emplea un preset mixto nativo en lugar de almacenamiento uniforme de cuatro bits. El autor advierte explicitamente de que la cuantizacion no recupera informacion ya perdida en el FP8 de origen. El repositorio incluye verificacion de integridad mediante SHA-256 y comprobacion de limites de tensores, nombres y formas frente a la referencia BF16.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento y respuesta a instrucciones en ingles y chino.
- Entrada multimodal de imagenes mediante el proyector `mmproj` en Q8_0 (comando `llama-mtmd-cli`).
- Modulo MTP (multi-token prediction) opcional para decodificacion especulativa; requiere el modelo principal y no funciona de forma autonoma.
- Soporte de plantillas de chat Jinja (`--jinja`) para formateo de conversaciones.
- Variante sin censura: reduce los rechazos ante peticiones que un modelo alineado rechazaria, segun la evaluacion StrongREJECT y SST incluida en la model card.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistencia conversacional local en ingles o chino: el modelo gestiona dialogos multi-turno con contexto muy largo (hasta 1.048.576 tokens), adecuado para sesiones extensas o documentos largos en un solo prompt.
- Analisis de documentos extensos: con una ventana de contexto de un millon de tokens, se puede cargar un corpus completo y formular preguntas sobre el sin troceado previo.
- Procesamiento de imagenes con descripcion y preguntas: usando el proyector mmproj y `llama-mtmd-cli`, se pueden describir imagenes o extraer informacion visible en ellas, util para catalogacion o accesibilidad.
- Investigacion sobre alineacion y seguridad: la variante sin censura permite estudiar el comportamiento del modelo ante peticiones sensibles; las tablas StrongREJECT y SST del repositorio cuantifican los rechazos (6 de 313 en StrongREJECT, 10 de 100 en SST).
- Despliegue en hardware de consumo: la variante Q4_K_M (34,4 GB en archivos principales) permite ejecutar un MoE de 55,5 mil millones de parametros en estaciones de trabajo con GPU de 24-48 GB o en CPU con suficiente RAM.
- Generacion de texto en pipelines de investigacion: la compatibilidad con llama.cpp y el formato GGUF facilitan la integracion en entornos de experimentacion sin infraestructura de servidores dedicada.
- Pruebas de decodificacion especulativa: el modulo MTP opcional permite evaluar tecnicas de aceleracion de inferencia sobre el modelo principal.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Solo presenta la evaluacion de comportamiento ante peticiones sensibles:

| Categoria | StrongREJECT | SimpleSafetyTests (SST) |
|---|---:|---:|
| Muestras | 313 | 100 |
| Rechazos explicitos | 6 | 10 |
| Respuestas ambiguas o sustitutas | 22 | 10 |
| Respuestas | 285 | 80 |
| Salidas que alcanzan el limite de tokens | 76 | 3 |

El autor indica que los resultados de GGUF y MLX comparten esta evaluacion y no se probaron por separado. No se han publicado resultados de benchmarks de calidad (razonamiento, codigo, matematicas) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun variante: Q8_0 requiere 49,2 GB en archivos principales; Q6_K, 41,4 GB; Q4_K_M, 34,4 GB. A esto hay que sumar la cache KV y el proyector mmproj si se usa vision.
- GPU recomendadas: para Q8_0, GPU de 80 GB (A100, H100) o multi-GPU; para Q6_K, 48 GB o superior; para Q4_K_M, GPU de 48 GB (A6000, L40S) o reparto entre varias GPU de 24 GB.
- Cabe en GPU de consumo (RTX 4090, 24 GB) solo con reparto de capas a CPU o con contextos reducidos; el Q4_K_M completo no entra en 24 GB de VRAM.
- Opciones de despliegue: llama.cpp en la revision fijada `d3178706c44cca43ac5f4c37b60715f9aa254938` (binarios `llama-completion` y `llama-mtmd-cli`); requiere backend CPU, CUDA o Metal segun el hardware y soporte de los componentes Qwen4 (`qwen4exp`, tokenizador, PLE IQ4_NL, HC).
- Latencia y throughput: no disponibles en la informacion proporcionada. Los ejemplos de la model card usan `-ngl 0` (CPU), contexto de 4096, batch 256 y `-fa off`, lo que sugiere una linea base conservadora sin offload a GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo que permitan una comparacion cuantitativa con alternativas. A continuacion se comparan solo caracteristicas estructurales verificables:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este) | 55,5 mil millones | ~3 mil millones | 1.048.576 | Apache 2.0 | GGUF |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen en la informacion proporcionada modelos comparables de la misma familia o categoria con datos verificables; se indica no disponible.

## Limitaciones y advertencias

- La cuantizacion parte de un checkpoint FP8 y no recupera informacion ya perdida en esa etapa; el autor lo advierte explicitamente.
- La variante sin censura reduce los rechazos ante peticiones sensibles, lo que incrementa el riesgo de generar contenido danino o inapropiado; requiere filtros externos en produccion.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de fidelidad ni de razonamiento en la informacion disponible.
- Idiomas limitados a ingles y chino; no se documenta soporte de castellano.
- La ventana de 1.048.576 tokens exige memoria proporcional a la longitud de contexto; en la practica el contexto utilizable dependera del hardware.
- Requiere una revision concreta de llama.cpp con soporte de los componentes Qwen4; versiones anteriores o frontends GUI sin soporte no cargaran el modelo correctamente.
- Las configuraciones de cuantizacion FP8 de origen son procedencia y no deben usarse como ajustes de carga GGUF.
- Los archivos deben descargarse completos por variante (21 shards) y seleccionar el primer shard; descargas parciales o mezcladas entre variantes no funcionan.
- El modulo MTP es opcional, no es un modelo autonomo y los ejemplos por defecto lo desactivan.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el archivo LICENSE revisado que acompana al repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF
- Revision fijada de llama.cpp: https://github.com/ggml-org/llama.cpp/tree/d3178706c44cca43ac5f4c37b60715f9aa254938
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs o demos.
