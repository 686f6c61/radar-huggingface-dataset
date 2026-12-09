# koharachan/tabby-pilot-9b

## Resumen

Tabby es un modelo de lenguaje decoder-only con arquitectura de mezcla de expertos dispersa (MoE), entrenado desde cero por el desarrollador koharachan y publicado en Hugging Face bajo el identificador `koharachan/tabby-pilot-9b`. Con 9.186.130.736 parámetros totales y solo 12 capas, el modelo emplea 256 expertos por capa dispersa activando 4 por token, una anchura oculta de 1.024 y un vocabulario BPE de 8.192 tokens. Su ventana de contexto alcanza los 16.384 tokens.

El checkpoint publicado corresponde al paso 200 de optimizador de un entrenamiento sobre un corpus de 1.035 millones de tokens en chino (FineWeb-Edu) y se presenta explícitamente como un checkpoint de investigación orientado a validar el sistema de entrenamiento e inferencia, no como un asistente conversacional. No ha recibido ajuste por instrucciones, alineamiento ni entrenamiento de seguridad.

Su relevancia es fundamentalmente de sistemas: los pesos usan un formato de páginas propio de Tabby (no módulos de `transformers`) y el repositorio incluye la herramienta `tabby` para importar el checkpoint y ejecutar inferencia paginada, lo que permite cargar un modelo BF16 de 18,4 GB en tarjetas de 8 GB mediante paginación con caché de pesos configurable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mezcla de expertos dispersa (MoE) |
| Parametros totales | 9.186.130.736 |
| Parametros activos | 4 expertos de 256 por capa dispersa (numero exacto de parametros activos no disponible) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible (corpus de entrenamiento en chino) |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16, 5 shards, diseño de paginas Tabby) |

Datos adicionales: 12 capas, anchura oculta 1.024, vocabulario 8.192, checkpoint en el paso 200, 18.373.100.123 bytes de pesos.

## Arquitectura y entrenamiento

Tabby es un transformer decoder-only con capas MoE dispersas: 12 capas, anchura oculta de 1.024 y 256 expertos por capa dispersa de los que se activan 4 por token. El vocabulario es un BPE byte-level de 8.192 tokens con `<unk>=0` y `<eos>=1`. Los pesos se organizan en un layout de páginas propio (`block.000.attention.0`, `vocab.0000`, `head.norm`, etc.) que no se corresponde con los módulos estándar de `transformers`; la conversión se realiza con `python -m tabby import-hf`, que reconstruye el checkpoint paginado consumido por `generate`, `score` y el entrenador con paginación.

El entrenamiento se realizó desde cero sobre un corpus de 1.035 millones de tokens de FineWeb-Edu en chino, durante solo 200 pasos de optimizador. El autor indica que una ejecución en un clúster de rango 13 alcanzó el paso 100, mientras que la exportación publicada corresponde a la ejecución de 8 GPU en el paso 200 con vocabulario de 8.192. No se menciona RLHF, DPO ni ninguna fase de alineamiento. La innovación destacable es el sistema de paginación de pesos que permite ejecutar el modelo completo en GPUs de 8 GB.

## Capacidades

- Generación de texto autoregresiva con decodificación token a token sobre contexto de hasta 16.384 tokens.
- Puntuación de secuencias mediante el comando `score` de la herramienta Tabby.
- Tokenización independiente del modelo mediante la librería `tokenizers` (BPE byte-level, 8.192 tokens).
- Inferencia paginada con caché de pesos configurable (`--weight-cache-mib`), pensada para hardware con VRAM limitada.
- Entrenamiento e importación de checkpoints a través del paquete `tabby`.
- No dispone de ajuste por instrucciones, tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe no documentada; el corpus de entrenamiento es exclusivamente chino.

## Casos de uso

- Validación de pipelines de entrenamiento MoE: el checkpoint sirve para comprobar que el importador `import-hf`, el mapeo de shards y el entrenador paginado funcionan de extremo a extremo antes de lanzar ejecuciones mayores.
- Pruebas de inferencia con memoria restringida: gracias a la ruta paginada, se puede verificar el comportamiento del runtime en una RTX 5060 Ti de 8 GB con un modelo BF16 de 18,4 GB, midiendo el coste de la paginación.
- Benchmarking interno de sistemas de serving: permite medir latencia y throughput de la ruta `generate` con `--dtype bf16` y distintos tamaños de caché de pesos para calibrar configuraciones de despliegue.
- Investigación sobre arquitecturas dispersas: con 256 expertos y 4 activos por token en solo 12 capas, es un banco de pruebas para estudiar enrutamiento de expertos y balanceo de carga.
- Desarrollo de herramientas de tokenización para chino: el tokenizer de 8.192 tokens sobre FineWeb-Edu chino puede usarse para analizar cobertura y fragmentación en dominios educativos.
- Reproducción de experimentos de escalado: el par de checkpoints (paso 100 en clúster de rango 13 y paso 200 en 8 GPU) permite comparar curvas de pérdida entre configuraciones de hardware.
- Pruebas de integración del paquete `tabby`: validar los comandos `import-hf`, `generate` y `score` en pipelines de CI antes de adoptar el formato de páginas en proyectos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una estimación de rendimiento de inferencia: aproximadamente 1 token/s en una RTX 5060 Ti de escritorio con la ruta paginada.

## Requisitos de hardware

- Pesos completos en BF16: 18,4 GB (18.373.100.123 bytes en 5 shards).
- VRAM estimada: con la ruta paginada y `--weight-cache-mib 6000` el modelo se ejecuta en una GPU de 8 GB; para cachear el estado completo se recomienda un acelerador de 48 GB.
- GPU recomendadas: RTX 5060 Ti de 8 GB como mínimo práctico documentado; aceleradores de 48 GB (por ejemplo, A6000, L40S o A100 de 80 GB) para mantener el estado completo en memoria.
- Cabe en GPU de consumo mediante paginación; sin paginación requiere al menos 18,4 GB de VRAM, lo que descarta tarjetas de 16 GB.
- Opciones de despliegue: exclusivamente el paquete `tabby` del árbol de fuentes del proyecto (`python -m tabby import-hf`, `generate`, `score`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que los pesos no usan módulos de `transformers`.
- Latencia y throughput: aproximadamente 1 token/s en RTX 5060 Ti con paginación; sin datos para otras configuraciones.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de benchmarks ni de modelos comparables de la misma categoría (MoE disperso de ~9B parámetros con contexto de 16K) en la información disponible, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Checkpoint de investigación en el paso 200: no es un modelo conversacional ni un asistente; el autor lo describe explícitamente como un checkpoint de sistemas.
- Sin ajuste por instrucciones, sin alineamiento y sin entrenamiento de seguridad: no debe exponerse a usuarios finales.
- Entrenado solo con 1.035 millones de tokens de FineWeb-Edu en chino; la calidad lingüística fuera del chino educativo es altamente incierta.
- Riesgo elevado de alucinación y de generación incoherente por el escaso entrenamiento.
- Licencia no especificada: no hay autorización explícita para uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Idiomas soportados no documentados; el vocabulario de 8.192 tokens es muy reducido y limitará la cobertura multilingüe.
- Los pesos no son compatibles con `transformers`; requieren el layout de páginas de Tabby y el paquete del árbol de fuentes, lo que limita la portabilidad y las herramientas de ecosistema.
- El rendimiento de 1 token/s en GPU de consumo hace inviable cualquier uso interactivo.
- Ventana de contexto de 16.384 tokens declarada, pero sin evaluación publicada de su comportamiento en contextos largos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/koharachan/tabby-pilot-9b
- No se han encontrado otros enlaces (papers, blogs, repositorios de código o demos) en la información disponible.
