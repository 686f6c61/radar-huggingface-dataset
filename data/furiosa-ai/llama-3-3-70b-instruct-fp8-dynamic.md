# furiosa-ai/Llama-3.3-70B-Instruct-FP8-dynamic

## Resumen

Llama-3.3-70B-Instruct-FP8-dynamic es la variante cuantizada en FP8 del modelo Llama 3.3 70B Instruct de Meta, publicada por RedHatAI y empaquetada por FuriosaAI junto con un Furiosa Executable Bundle (FXB) para su ejecución en aceleradores FuriosaAI RNGD mediante la librería Furiosa-LLM. El modelo base es un transformer denso autorregresivo de 70.553.706.496 parámetros, ajustado para diálogo multilingüe, seguimiento de instrucciones y uso de herramientas, con una calidad que Meta sitúa a la altura de modelos considerablemente más grandes.

La cuantización reduce los pesos lineales de los bloques Transformer a FP8 estático y cuantiza las activaciones dinámicamente por token en tiempo de inferencia, sin calibración offline. Esto permite servir un modelo de 70B en cuatro tarjetas RNGD con un tamaño de paralelismo tensorial de 32 PEs (8 PEs por tarjeta), manteniendo el mismo contrato de uso que el modelo upstream de RedHatAI. La ficha es relevante para equipos que evalúan despliegues de modelos grandes en hardware no GPU o que necesitan una referencia de cuantización FP8 lista para producción con API compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama 3.3 (transformer denso autorregresivo) |
| Parametros totales | 70.553.706.496 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP8 dinamico (pesos lineales FP8 estatico, activaciones FP8 dinamico por token) |
| Idiomas soportados | en, fr, it, pt, hi, es, th, de |
| Licencia | llama3.3 (Llama 3.3 Community License) |
| Formato de pesos | safetensors (repo de 93,4 GB; incluye Furiosa Executable Bundle) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de tipo Llama 3.3 en su variante Instruct, derivado de `meta-llama/Llama-3.3-70B-Instruct` y cuantizado por RedHatAI. Los pesos lineales de los bloques Transformer se almacenan en FP8 estático, mientras que las activaciones se cuantizan dinámicamente por token durante la inferencia en lugar de emplear calibración offline. Esta combinación (pesos estáticos, activaciones dinámicas) es la que da nombre a la variante "FP8-dynamic" y busca minimizar la pérdida de precisión sin requerir un conjunto de calibración.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El ajuste instructivo y el soporte de tool calling provienen del modelo upstream de Meta. La contribución específica de este repositorio es el empaquetado como Furiosa Executable Bundle (FXB) y la integración con Furiosa-LLM, que expone un servidor con API compatible con OpenAI y un parser de tool calling `llama3_json`, el usado por la serie Llama 3. En RNGD el modelo se ejecuta con paralelismo tensorial de 32 PEs repartidos en cuatro tarjetas.

## Capacidades

- Generación de texto y diálogo multilingüe en ocho idiomas (inglés, francés, italiano, portugués, hindi, español, tailandés y alemán).
- Seguimiento de instrucciones y conversación multi-turno.
- Tool calling / function calling mediante el parser `llama3_json`, activable con `--enable-auto-tool-choice --tool-call-parser llama3_json`.
- Razonamiento y resolución de tareas complejas heredados del modelo Instruct de 70B.
- Generación de código y matemáticas (capacidades estándar de Llama 3.3 Instruct; sin datos específicos en la información proporcionada).
- Servido mediante API compatible con OpenAI (`/v1/chat/completions`).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con instrucciones complejas y cambiar de idioma entre los ocho soportados, sirviéndose a través de la API compatible con OpenAI de Furiosa-LLM.
- Asistentes con acceso a herramientas: con el parser `llama3_json` activado, el modelo decide cuándo invocar funciones externas (búsqueda, bases de datos, APIs internas), lo que permite construir agentes de consulta sobre sistemas corporativos.
- Generación y revisión de código en pipelines internos: el modelo de 70B ofrece calidad de generación suficiente para tareas de autocompletado, refactorización y revisión, integrándose como servicio HTTP en herramientas de desarrollo.
- Procesamiento documental multilingüe: resumen, extracción y clasificación de documentos en español, francés, italiano, portugués, alemán, hindi, tailandés e inglés con un único modelo.
- Sustitución de despliegues GPU por aceleradores RNGD: equipos que ya operan hardware FuriosaAI pueden servir un 70B cuantizado en cuatro tarjetas con el mismo modelo que usarían en vLLM o SGLang.
- Evaluación comparativa de cuantización FP8: el repositorio permite medir la degradación de calidad de FP8 dinámico frente al modelo original en tareas de instrucción y tool calling.
- Backend de agentes multi-paso: el soporte de function calling y la ventana de contexto del modelo base (no disponible en esta ficha) permiten encadenar llamadas a herramientas en flujos de automatización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo principal: FuriosaAI RNGD, con paralelismo tensorial de 32 PEs en cuatro tarjetas (8 PEs por tarjeta).
- VRAM estimada en GPU: no disponible en la información proporcionada; el repo ocupa 93,4 GB en safetensors, lo que da una referencia del orden de magnitud de memoria necesaria para pesos en FP8.
- GPU recomendadas: no disponible; el repositorio está orientado a RNGD, aunque la model card indica que el mismo modelo upstream funciona en vLLM, SGLang y Transformers.
- Cabe en GPU de consumo: no disponible; por tamaño (70B en FP8) no es esperable que quepa en una GPU de consumo individual.
- Opciones de despliegue: `furiosa-llm serve` (servidor compatible con OpenAI), y para el modelo upstream, vLLM, SGLang y Transformers.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| furiosa-ai/Llama-3.3-70B-Instruct-FP8-dynamic | 70,55B | no disponible | FP8 dinamico | llama3.3 | FuriosaAI RNGD (4 tarjetas) |
| RedHatAI/Llama-3.3-70B-Instruct-FP8-dynamic | 70,55B | no disponible | FP8 dinamico | llama3.3 | GPU (vLLM, SGLang, Transformers) |
| meta-llama/Llama-3.3-70B-Instruct | 70B | no disponible | BF16/FP16 original | llama3.3 | GPU |

La diferencia principal entre las tres variantes es el empaquetado y el hardware objetivo: el modelo de FuriosaAI añade el Furiosa Executable Bundle para RNGD, mientras que el de RedHatAI y el original de Meta se sirven en GPU. Los datos de contexto y benchmarks no están disponibles en la información proporcionada para ninguna de las variantes.

## Limitaciones y advertencias

- La cuantización FP8 dinámica puede introducir una degradación de calidad frente al modelo en BF16; no se han publicado métricas de esa degradación en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje de 70B; no hay datos específicos de evaluación en esta ficha.
- La licencia Llama 3.3 Community License impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar el texto completo antes de desplegar en producción.
- El repositorio está optimizado para FuriosaAI RNGD; usarlo en GPU requiere acudir al modelo upstream de RedHatAI.
- La longitud de contexto no está documentada en la información proporcionada, por lo que no debe asumirse un valor concreto.
- El soporte multilingüe está declarado para ocho idiomas; el rendimiento en idiomas fuera de esa lista no está garantizado.
- El número de descargas (579) y likes (0) indica un modelo poco adoptado todavía, con menor validación comunitaria que el upstream.

## Enlaces

- Hugging Face: https://huggingface.co/furiosa-ai/Llama-3.3-70B-Instruct-FP8-dynamic
- Modelo upstream: https://huggingface.co/RedHatAI/Llama-3.3-70B-Instruct-FP8-dynamic
- Modelo original de Meta: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- Licencia: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct/blob/main/LICENSE
- FuriosaAI: https://furiosa.ai
- Documentación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html
- Guía de tool calling: https://developer.furiosa.ai/latest/en/furiosa_llm/toolcalling.html
- Referencia de `furiosa-llm serve`: https://developer.furiosa.ai/latest/en/furiosa_llm/furiosa-llm-serve.html
- Instalación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/get_started/furiosa_llm.html#installing-furiosa-llm
