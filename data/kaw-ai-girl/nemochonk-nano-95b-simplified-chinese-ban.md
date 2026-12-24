# kaw-ai-girl/NemoChonk-Nano-95B-Simplified-Chinese-Ban

## Resumen

NemoChonk-Nano-95B-Simplified-Chinese-Ban es una variante cuantizada y modificada del modelo base Mistral 5 Nano Preview, también identificado como NemoChonk-Nano-95B-A7B-Preview y publicado por el usuario kaw-ai-girl. Se trata de un modelo de arquitectura MoE (Mixture of Experts) de aproximadamente 95.200 millones de parámetros totales, con unos 7.000 millones activos por token en el modelo base, distribución textual y contexto extenso, del que esta ficha usa la versión GGUF MXFP4.

El problema que resuelve esta variante es concreto: tras aplicar una edición de "abliteration" (eliminación direccional de tensores para reducir los rechazos del modelo), el modelo empezó a mezclar glifos de chino simplificado en respuestas en japonés (8 glifos en 24 prompts) y a producir respuestas más cortas o vacías. Esta build lo corrige prohibiendo 3.608 glifos simplificados (4.016 tokens del vocabulario tekken de 262.144 entradas) directamente en la capa de salida, sin reentrenamiento.

Es relevante ahora porque combina tres cosas: cuantización MXFP4 lista para consumir, edición de abliteration que libera la conducta del modelo, y un ajuste quirúrgico de la capa de salida que preserva la calidad del japonés. La licencia es la del ecosistema Mistral 5 (other / mistral-5-ecosystem-open-weight), heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), quantizacion MXFP4 (tronco Q8_0 + expertos enrutados MXFP4) |
| Parametros totales | 95.192.439.439 (~95,2 B) |
| Parametros activos | ~7 B (según denominación A7B del modelo base) |
| Longitud de contexto | 262.144 tokens (configuración de referencia usada en las mediciones) |
| Tipos de cuantizacion | MXFP4 (ggml-org MXFP4: tronco Q8_0, expertos enrutados MXFP4) |
| Idiomas soportados | Japonés (ja) y inglés (en) |
| Licencia | other / mistral-5-ecosystem-open-weight (heredada del modelo base) |
| Formato de pesos | GGUF (53.382.640.032 bytes, ~49,7 GiB); ficheros auxiliares JSON y script Python |
| Vocabulario | tekken, 262.144 tokens |
| Pipeline | text-generation |
| Libreria | gguf |
| Tamano del repo | 53,4 GB |
| Fecha de creacion | 2026-12-21 |
| Fecha de actualizacion | 2026-12-21 |
| Descargas | 974 |

## Arquitectura y entrenamiento

El modelo es una variante cuantizada y modificada del Mistral 5 Nano Preview, un modelo de arquitectura MoE con 95,2 B de parámetros totales y unos 7 B activos por token (A7B). Esta build concreta no es un fine-tune: la model card indica explícitamente que no hay SFT ni LoRA en japonés. Sobre el GGUF MXFP4 de ggml-org se aplican dos ediciones: (1) una edición de abliteration direccional de OpenUncensored sobre 72 tensores densos, y (2) una prohibición de chino simplificado integrada en `output.weight`.

La prohibición se construyó a partir de un conjunto de glifos simplificados derivado de OpenCC (`STCharacters.txt`, Apache-2.0), filtrando 203 glifos codificables en cp932 para no bloquear kanji japoneses de uso común, más 2 glifos adicionales. El resultado son 3.608 glifos y 4.016 tokens del vocabulario tekken cuyo texto decodificado contiene alguno de esos glifos, dado que bloquear solo los tokens de un único carácter deja pasar tokens compuestos. La técnica de integración en la capa de salida copia la fila `<pad>` de `output.weight` sobre las filas de los tokens prohibidos (unos 13,1 MB del fichero), estilo Kestrom, sin modificar el chat template.

Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO) no están disponibles en la información proporcionada. Esta variante no incorpora entrenamiento adicional: solo la edición de abliteration y la prohibición en la capa de salida.

## Capacidades

- Generación de texto en japonés e inglés, con conversación multi-turno.
- Razonamiento y modo de pensamiento extenso: la model card advierte que "este modelo piensa largo" y que con límites de salida pequeños el cuerpo puede quedar vacío.
- Capacidad de razonamiento multi-paso, con el nivel de esfuerzo (effort) configurable (recomendado "low").
- Sin censura: la abliteration reduce los rechazos del modelo base, orientado a uso "uncensored".
- Control de mezcla de glifos: la prohibición integrada evita glifos de chino simplificado en la salida japonesa.
- Soporte de sampling con parámetros estándar (temp, top_p, top_k) y de chat template heredado del modelo base.
- Tokenizador tekken de 262.144 entradas; la build funciona directamente con pesos GGUF sin scripts adicionales.
- No se documentan capacidades de visión, audio ni tool calling en la información proporcionada.

## Casos de uso

- Generación de texto japonés en producción: el modelo responde en japonés sin glifos simplificados es gracias a la prohibición en la capa de salida; útil en aplicaciones donde el japonés debe mantener pureza ortográfica (contenidos editoriales, soporte al cliente).
- Chat conversacional multi-turno con contexto largo: con ventana de 262.144 tokens en las mediciones de referencia, puede mantener conversaciones extensas con memoria de contexto.
- Razonamiento de tareas complejas: las mediciones con 34 preguntas de razonamiento en nivel "low" dieron 34/34 en 149,7 s, lo que lo hace viable para razonamiento automatizado con control de latencia.
- Generación de estructuras JSON para tareas de diseño: la model card reporta una "Design task" de 10 diseños JSON, aunque el detalle está truncado en la información disponible.
- Aplicaciones en las que se requiere baja censura: el perfil abliterated lo orienta a entornos controlados donde los rechazos del modelo base son un problema.
- Reutilización de la prohibición de glifos en otros GGUF Nano: la lista de prohibición y el script `apply_simp_ban.py` permiten aplicar la misma corrección a otros GGUF de la familia Nano con vocabulario de 262.144 tokens.
- Depuración y experimentación con técnicas de edición de capa de salida: el formato logit_bias (4.016 tokens con bias -100) permite probar la prohibición sin modificar el fichero.

## Benchmarks y rendimiento

La model card reporta mediciones propias en un entorno concreto: P100 16 GB, build comunitaria Strata patch, contexto 262.144 elástico, temp 0.6 / top_p 0.95 / top_k 20 / seed 42, effort low y MTP desactivado. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica | Stock | Uncensored | Uncensored + ban |
|---|---:|---:|---:|
| Glifos simplificados en JA24 (cuerpo / pensamiento) | 0 / 0 | 8 / — | 0 / 0 |
| Longitud del cuerpo JA24 | 11.091 chars | 8.916 chars | 10.211 chars (+14,5%) |
| Respuestas vacías JA24 | 0 | 3 | 0 |
| Razonamiento 34 preguntas (low) | 34/34, 150,9 s | 34/34, 163,2 s | 34/34, 149,7 s |
| Design task (10 JSON) | no disponible | no disponible | no disponible |

## Requisitos de hardware

- El fichero GGUF ocupa 49,7 GiB (53.382.640.032 bytes), por lo que la inferencia requiere al menos ~50 GB de memoria total (VRAM o RAM) para cargar el modelo completo.
- En las mediciones de la model card, el modelo se ejecuta en una NVIDIA P100 de 16 GB mediante una build comunitaria Strata patch con contexto 262.144 elástico; esto implica offload o paginación, no una carga completa en GPU de gama consumer.
- No cabe en GPU consumer actuales (24 GB) con la cuantización MXFP4 de 49,7 GiB; serían necesarias GPUs de centro de datos (A100 80 GB, H100 80 GB, o configuraciones multi-GPU) o carga CPU/camino híbrido.
- Opciones de despliegue documentadas: llama.cpp (builds recientes con soporte nemochonk) y motores Strata nemochonk; los pesos están en formato GGUF.
- Se recomienda equiparar el sampling a temp 0.6, top_p 0.95, top_k 20, effort low, y usar un límite de salida generoso dado que el razonamiento es largo.
- Latencia y throughput: no se reportan datos de throughput; las mediciones de razonamiento citan 149,7 s para 34 preguntas (unos 4,4 s por respuesta) en las condiciones descritas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-Simplified-Chinese-Ban (esta ficha) | ~95,2 B totales / ~7 B activos | 262.144 | 34/34 en razonamiento (low), 0 glifos simplificados en JA24 | mistral-5-ecosystem-open-weight (other) | GGUF en HF, 974 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | ~95,2 B / ~7 B activos | no disponible en la información proporcionada | último eslabón de la cadena de mediciones | mistral-5-ecosystem-open-weight | modelo base en HF |
| Variante GGUF MXFP4 de stock (sin abliteration) | ~95,2 B / ~7 B activos | 262.144 elástico en mediciones | 34/34 en 150,9 s; 11.091 chars en JA24 | heredada del base | citada en las mediciones |
| Variante uncensored sin prohibición de glifos | ~95,2 B / ~7 B activos | 262.144 elástico en mediciones | 34/34 en 163,2 s; 8 glifos simplificados, 3 respuestas vacías | heredada del base | citada en las mediciones |

## Limitaciones y advertencias

- La abliteration reduce los rechazos y la seguridad del modelo, que puede produzir contenido inapropiado o dañino; requiere controles externos en producción.
- Riesgo de alucinación: es un modelo de razonamiento con capacidad de pensamiento largo; la model card advierte de respuestas vacías con límites de salida cortos.
- La prohibición de glifos puede afectar a tokens con caracteres compartidos entre japonés y chino si el filtro no los distingue; el autor indica que los kanji codificables en cp932 quedan permitidos.
- Licencia de ecosistema Mistral (other / mistral-5-ecosystem-open-weight): revisar los términos del modelo base antes de uso comercial; los términos completos no están en la información proporcionada.
- El servidor de pruebas usó una build comunitaria Strata patch que ignoró `logit_bias` en su capa HTTP; en entornos similares, usar la versión GGUF con la prohibición integrada.
- El modelo está cuantizado a MXFP4; otras cuantizaciones pueden comportarse de forma distinta con la prohibición.
- No se documentan las condiciones de entrenamiento del modelo base ni su fecha de corte, por lo que no se puede evaluar la actualidad del conocimiento.
- Solo se ha validado en japonés e inglés; el comportamiento en otros idiomas no está documentado.
- Pesos de 49,7 GiB: no cabe en GPUs consumer de 24 GB; el despliegue requiere hardware de centro de datos o estrategia de offload.

## Enlaces

- Hugging Face: https://huggingface.co/kaw-ai-girl/NemoChonk-Nano-95B-Simplified-Chinese-Ban
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia (referida al modelo base): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- OpenCC: https://github.com/BYVoid/OpenCC
