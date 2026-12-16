# bisectgroup/NovoMolGen_qwen3_5m_selfies_atomwise_6b9d6c29

## Resumen

NovoMolGen es una familia de modelos de lenguaje químico de tipo causal (arquitectura Qwen3) desarrollada por bisectgroup para la generación de moléculas. Este checkpoint concreto, `NovoMolGen_qwen3_5m_selfies_atomwise_6b9d6c29`, es un modelo de 5,65 millones de parámetros entrenado sobre representaciones SELFIES con un objetivo de entrenamiento atomwise, lo que lo orienta a la generación y manipulación de estructuras moleculares válidas.

El modelo se ha entrenado bajo maximal-update parameterization (muP) con un ancho base de `d_base = 384`. Dado que este checkpoint tiene `d_model = 192`, su multiplicador de lectura es `logit_mult = 384 / 192 = 2`, un detalle crítico que obliga a cargar el modelo mediante el helper `load_novomolgen` para aplicar correctamente el escalado de logits y preservar la temperatura efectiva de muestreo.

Su relevancia radica en que sirve como pieza base (pretrained) de una familia más amplia de modelos químicos con licencia Apache 2.0, pensada para integrarse en pipelines de descubrimiento de fármacos y generación molecular asistida por lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only causal), entrenado con muP |
| Parametros totales | 5.649.408 (aproximadamente 5,65 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el repo pesa 0,3 GB) |
| Idiomas soportados | No disponible (modelo de dominio químico; genera SELFIES, no lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El checkpoint emplea una arquitectura transformer causal de tipo Qwen3 con `d_model = 192`, entrenada bajo maximal-update parameterization (muP) con ancho base `d_base = 384`. El entrenamiento se ha realizado sobre representaciones SELFIES (SMILES auto-referenciado seguro, una codificación de moléculas que garantiza validez sintáctica) con un objetivo atomwise, es decir, orientado a la generación y predicción a nivel de átomo.

Un aspecto técnico destacable es el escalado de lectura muP: los logits deben multiplicarse por `384 / d_model` (en este caso, 2) para obtener la temperatura efectiva correcta. La model card advierte explícitamente de no muestrear con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar este multiplicador, y recomienda cargar el modelo mediante `load_novomolgen`, que instala automáticamente el hook de escalado. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de moléculas en formato SELFIES, con garantía de validez sintáctica de la cadena generada.
- Objetivo de entrenamiento atomwise, orientado a la construcción y manipulación a nivel de átomo.
- Modelo de dominio químico: no está diseñado para conversación general ni generación de texto en lenguaje natural.
- Capacidad de razonamiento químico implícita en la representación SELFIES (estructura molecular codificada como secuencia).
- No se documenta soporte de tool calling, function calling, agentes, multi-step reasoning ni capacidades multilingües.
- No se documenta modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Generación de librerías moleculares virtuales: el modelo puede muestrear cadenas SELFIES válidas para construir colecciones de moléculas candidatas en cribado virtual, aprovechando que SELFIES garantiza validez sintáctica.
- Diseño de moléculas guiado por prefijos: al ser un modelo causal, permite condicionar la generación con un prefijo SELFIES (por ejemplo, un fragmento o scaffold) y completar el resto de la estructura.
- Punto de partida para fine-tuning en dominios químicos específicos: al ser un checkpoint pretrained de solo 5,65 M de parámetros, es viable ajustarlo con datasets propios (por ejemplo, inhibidores de una diana concreta) en hardware modesto.
- Exploración de espacio químico en investigación: útil para estudiar la distribución de moléculas generadas y comparar con bases de datos como ChEMBL o ZINC.
- Integración en pipelines de quimioinformática: el modelo puede insertarse como módulo de generación en flujos que combinen RDKit para validación, cálculo de descriptores y filtrado por propiedades.
- Prototipado educativo y de investigación en modelos de lenguaje químicos: su tamaño reducido permite experimentar con muP, tokenización SELFIES y objetivos atomwise sin grandes recursos de cómputo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,65 M de parámetros en fp32 el modelo ocupa aproximadamente 23 MB, y en fp16 unos 11 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; también es viable en CPU para inferencia puntual.
- Cabe en GPU consumer: sí, en cualquier RTX (incluso series antiguas) y en GPUs integradas con suficiente memoria.
- Opciones de despliegue: transformers (carga obligatoria vía `load_novomolgen` para aplicar el escalado muP); el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints gestionados, aunque la advertencia sobre el multiplicador de logits debe verificarse en esos entornos.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo se espera una latencia muy baja, pero no hay datos publicados.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia de categoría, existirían modelos de lenguaje químico como ChemGPT o MolGPT, pero no se han aportado datos de parámetros, contexto, rendimiento ni licencia de esos modelos en esta búsqueda, por lo que no se incluye comparación cuantitativa.

## Limitaciones y advertencias

- Riesgo crítico de muestreo incorrecto: si se carga con `AutoModelForCausalLM` sin aplicar el multiplicador muP (`logit_mult = 384 / 192 = 2`), la temperatura efectiva será incorrecta y la calidad de la generación se degradará. Es obligatorio usar `load_novomolgen`.
- Modelo de dominio muy específico: no es un modelo de propósito general; no debe esperarse generación de texto en lenguaje natural ni conversación.
- Sesgos conocidos: no disponibles; al entrenarse sobre un dataset químico no documentado, puede reflejar los sesgos de la composición de dicho dataset (por ejemplo, infrarepresentación de ciertas clases de moléculas).
- Riesgo de alucinación química: aunque SELFIES garantiza validez sintáctica, las moléculas generadas pueden ser químicamente inestables, no sintetizables o irrelevantes para la aplicación; se recomienda validación posterior con RDKit y filtros de propiedades.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada, lo que impide conocer el límite máximo de cadenas SELFIES que el modelo puede manejar; los idiomas soportados no están disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia en producción.
- Caveat de producción: el checkpoint tiene 0 descargas y 0 likes en el Hub y fue creado en diciembre de 2026, lo que indica que es un modelo muy reciente y sin validación comunitaria; se recomienda evaluar exhaustivamente antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_selfies_atomwise_6b9d6c29
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
