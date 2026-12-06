# bigfat/HDFB

## Resumen

HDFB es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.8-27B, publicado por el usuario bigfat en Hugging Face. Se distribuye principalmente en formato GGUF, lo que lo hace apto para inferencia local con herramientas como llama.cpp u Ollama, y esta etiquetado como "not-for-all-audiences", lo que indica contenido potencialmente sensible. El autor lo describe como su primer modelo ajustado, "bastante sobreentrenado" (overcooked), y advierte que probablemente lo elimine cuando produzca una version mejor.

El modelo cuenta con aproximadamente 26.900 millones de parametros (26.895.998.464 segun los pesos en safetensors) y un tamano de repositorio de 28,6 GB, coherente con una cuantizacion en precision reducida o con pesos en varios ficheros. No se dispone de informacion sobre la composicion del dataset de ajuste, el numero de tokens de entrenamiento ni la metodologia empleada (SFT, RLHF, DPO), mas alla de que parte del modelo base Qwen3.8-27B.

Su relevancia es limitada y experimental: se trata de una publicacion de un autor individual, sin benchmarks publicados, sin model card detallada y con una licencia zlib poco habitual en modelos de lenguaje. Resulta util unicamente como ejemplo de fine-tune comunitario sobre una base Qwen de 27B, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen/Qwen3.8-27B; presumiblemente transformer decoder-only) |
| Parametros totales | 26.895.998.464 (~26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repo incluye ficheros GGUF); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | zlib |
| Formato de pesos | GGUF y safetensors (tamano del repo 28,6 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion tecnica sobre la arquitectura interna del modelo mas alla de que deriva de Qwen/Qwen3.8-27B. Al tratarse de un fine-tune, cabe esperar que conserve la arquitectura del modelo base (presumiblemente un transformer decoder-only con atencion por grupos de consultas, aunque esto no se confirma en la informacion proporcionada). El autor no detalla si el ajuste se realizo mediante SFT, LoRA, QLoRA u otra tecnica, ni indica el volumen de datos, la composicion del dataset o si hubo etapas de alineacion como RLHF o DPO.

La unica nota tecnica relevante es la advertencia del propio autor de que el modelo esta "overcooked", es decir, sobreentrenado, lo que sugiere un ajuste excesivo sobre un dataset probablemente pequeno y poco diverso. Esto suele traducirse en sobreajuste, degradacion de capacidades generales y respuestas menos coherentes fuera del dominio de entrenamiento.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" indica que el modelo esta orientado a dialogos multi-turno.
- Fine-tune sobre Qwen3.8-27B: hereda potencialmente las capacidades del modelo base (razonamiento, codigo, matematicas), aunque el ajuste puede haberlas degradado.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que puede servirse mediante infraestructura de inferencia estandar de Hugging Face.
- Formato GGUF: permite ejecucion local en CPU y GPU con llama.cpp y derivados.
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- Tool calling, function calling y agentes: no disponible.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Experimentacion con fine-tunes comunitarios: util para estudiar como un ajuste sobre Qwen3.8-27B afecta al comportamiento del modelo base, comparando respuestas antes y despues del fine-tune en tareas controladas.
- Pruebas de inferencia local en GGUF: sirve para validar pipelines de llama.cpp u Ollama con un modelo de ~27B en cuantizacion reducida, midiendo velocidad y consumo de memoria en hardware concreto.
- Generacion de texto creativo sin fines comerciales: dado el caracter experimental y la etiqueta de contenido sensible, puede emplearse en entornos controlados para explorar estilos de escritura.
- Evaluacion de robustez y sobreajuste: al estar declarado como "overcooked", es un caso de estudio para analizar degradacion de capacidades tras un ajuste excesivo.
- Docencia e investigacion sobre licencias: con licencia zlib, puede usarse como ejemplo practico de modelos con licencias permisivas poco frecuentes en el ecosistema LLM.
- Pruebas de compatibilidad de endpoints: permite verificar el despliegue de modelos GGUF en infraestructuras compatibles con endpoints de Hugging Face en entornos de staging.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~26,9 mil millones de parametros, una cuantizacion Q4_K_M requeriria aproximadamente 16-17 GB de VRAM; Q5_K_M en torno a 19-20 GB; Q8_0 cerca de 29 GB; FP16 alrededor de 54 GB.
- GPU recomendadas: para cuantizaciones Q4/Q5, una RTX 4090 (24 GB) o RTX 3090 (24 GB) puede alojar el modelo completo; para FP16 se necesitan A100 80 GB o H100 80 GB.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 o RTX 4080 Super (16 GB) con cuantizaciones Q3/Q4 y posible offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el tag "endpoints_compatible" apunta a despliegue via Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| HDFB (bigfat) | ~26,9 mil M | no disponible | zlib | Hugging Face, GGUF | Fine-tune experimental, sin benchmarks |
| Qwen3.8-27B (base) | ~27 mil M | no disponible | no disponible | Hugging Face | Modelo base del que deriva HDFB |
| Modelos Qwen de ~27B oficiales | ~27 mil M | no disponible | no disponible | Hugging Face | Referencia de calidad frente al fine-tune |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo declarado "overcooked" por el propio autor: riesgo alto de sobreajuste y degradacion de capacidades generales.
- Etiqueta "not-for-all-audiences": puede generar contenido sensible o inapropiado; no apto para aplicaciones orientadas al publico general sin filtrado.
- Sin benchmarks ni evaluacion publicada: no hay evidencia de calidad frente al modelo base.
- El autor advierte que el modelo puede ser eliminado en cualquier momento, lo que compromete su disponibilidad a largo plazo.
- Licencia zlib: permisiva y de uso comercial libre, pero sin garantias; conviene revisar las obligaciones de atribucion.
- Idiomas y contexto no documentados: no se puede garantizar soporte multilingue ni ventanas de contexto largas.
- Riesgo de alucinacion: no cuantificado; al ser un fine-tune sin alineacion documentada, el riesgo puede ser elevado.
- Sin informacion sobre sesgos: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bigfat/HDFB
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
