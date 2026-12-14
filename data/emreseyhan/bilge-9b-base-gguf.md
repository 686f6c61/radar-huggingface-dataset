# emreseyhan/Bilge-9B-Base-GGUF

## Resumen

Bilge-9B-Base-GGUF es una conversión no oficial a formato GGUF del modelo Bilge-9B-Base, desarrollado originalmente por TÜBİTAK BİLGEM como parte de una familia de modelos de lenguaje "Turkish-first". El repositorio, publicado por el usuario emreseyhan, ofrece los pesos cuantizados en dos precisiones (BF16 y Q4_K_M) para su uso con llama.cpp y otros runtimes compatibles con GGUF.

El modelo cuenta con aproximadamente 9.031 millones de parámetros y está orientado a generación de texto en turco e inglés. Se trata de un modelo base preentrenado, no ajustado para instrucciones ni chat, por lo que su uso previsto es la completación de texto y el punto de partida para fine-tuning posterior. La conversión no añade entrenamiento ni ajuste alguno: únicamente transforma los safetensors BF16 originales a GGUF y los cuantiza.

Su relevancia radica en ser una de las primeras iniciativas institucionales (respaldadas por TÜBİTAK) para dotar al turco de un modelo fundacional propio, y en facilitar su despliegue local mediante cuantización a 4 bits (5,5 GB), lo que permite ejecutarlo en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiquetado como qwen3 en los tags del repositorio) |
| Parametros totales | 9.031.693.312 (~9,03 mil millones) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y Q4_K_M |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (basada en Apache 2.0 con terminos adicionales) |
| Formato de pesos | GGUF (convertido desde safetensors BF16) |

## Arquitectura y entrenamiento

La model card del repositorio de conversión no detalla la arquitectura interna del modelo original; los tags lo asocian a la familia Qwen3, lo que sugiere un transformer decoder-only con atención estándar, aunque no se confirma explícitamente en la información disponible. Tampoco se publican datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

Lo que sí se especifica es que el modelo original fue entrenado por TÜBİTAK BİLGEM como parte de la familia "Bilge: A Family of Turkish-First Large Language Models" (2026), y que esta conversión GGUF se realizó con llama.cpp sin entrenamiento adicional. Un detalle técnico relevante es que el modelo requiere un runtime que soporte el tokenizador de Bilge, implementado en el PR #34397 de llama.cpp, lo que implica que las versiones de llama.cpp anteriores a esa integración no podrán cargarlo correctamente.

## Capacidades

- Generación de texto y completación (modelo base preentrenado, no instruct).
- Soporte bilingüe turco-inglés, con enfoque "Turkish-first" en el modelo original.
- Punto de partida para fine-tuning (SFT, DPO) en tareas específicas.
- Compatibilidad con endpoints de inferencia estándar (tag endpoints_compatible).
- Ejecución local mediante llama.cpp y runtimes compatibles con GGUF.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito; al ser un modelo base, estas capacidades no están garantizadas.

## Casos de uso

- Fine-tuning para turco: el modelo base puede adaptarse con SFT a tareas de clasificación, resumen o generación específicas del turco, aprovechando su enfoque Turkish-first y su tamaño de 9B, manejable en una sola GPU de 24 GB en BF16 o en hardware de consumo en Q4_K_M.
- Completación de texto en aplicaciones locales: con la versión Q4_K_M (5,5 GB) puede desplegarse en un portátil con GPU de 8 GB para autocompletado o generación de borradores en turco sin conexión a la nube.
- Investigación académica en PLN turco: sirve como referencia o línea base para comparar técnicas de entrenamiento y cuantización en un idioma con menos recursos que el inglés.
- Generación de contenido editorial en turco: para borradores de artículos o descripciones de producto, siempre con revisión humana dado que es un modelo base sin alineación.
- Prototipado de pipelines de inferencia: útil para validar infraestructura con llama.cpp (incluido el soporte del tokenizador Bilge) antes de pasar a modelos ajustados.
- Evaluación de cuantización: la disponibilidad de BF16 y Q4_K_M en el mismo repositorio permite medir la degradación de calidad introducida por la cuantización a 4 bits en tareas de generación en turco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que las pruebas independientes de inferencia y benchmarking están pendientes.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 18,1 GB de pesos, por lo que se necesitan ~20 GB de VRAM para inferencia cómoda (A100 40 GB, H100, RTX 4090 24 GB).
- VRAM estimada en Q4_K_M: aproximadamente 5,5 GB de pesos, ejecutable en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o incluso RTX 3070 8 GB con margen ajustado.
- En CPU: la versión Q4_K_M puede correr con llama.cpp en equipos con 8-16 GB de RAM, con throughput reducido.
- Opciones de despliegue: llama.cpp (requiere el PR #34397 para el tokenizador Bilge), y runtimes GGUF compatibles; no se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles; pendientes de medición según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bilge-9B-Base-GGUF | ~9,03B | no disponible | bilge-community-1.0 | GGUF en HF (435 descargas) |
| Qwen3 (familia, referencia por tag) | no disponible | no disponible | no disponible | no disponible |
| Alternativas turco-first de 9B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- Es un modelo base preentrenado: no está alineado para instrucciones ni chat, por lo que puede producir continuaciones incoherentes o no seguir instrucciones.
- Riesgo de alucinación inherente a modelos base sin RLHF; no apto para producción sin fine-tuning y evaluación previa.
- La conversión GGUF es no oficial y no está afiliada, respaldada ni validada por TÜBİTAK BİLGEM.
- Requiere un runtime con soporte del tokenizador Bilge (llama.cpp PR #34397); versiones anteriores fallarán al cargar el modelo.
- La licencia bilge-community-1.0 incorpora términos adicionales sobre Apache 2.0 (incluidas políticas de uso aceptable y de marca); es obligatorio revisar LICENSE, NOTICE y TRADEMARK.md antes de cualquier uso comercial.
- No se han publicado benchmarks ni pruebas de inferencia independientes; el rendimiento real es desconocido.
- Longitud de contexto no documentada, lo que limita la planificación de aplicaciones con ventanas largas.
- Cobertura lingüística limitada a turco e inglés; otros idiomas no están garantizados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/emreseyhan/Bilge-9B-Base-GGUF
- Modelo original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- PR de llama.cpp con soporte del tokenizador Bilge: https://github.com/ggml-org/llama.cpp/pull/34397
