# marinarosa/pasqualina-b2-4b

## Resumen

Pasqualina B2 4B es un modelo de investigacion para la correccion de errores gramaticales y de estilo en texto en ingles, con enfasis en interferencias del portugues de Brasil. Lo desarrolla marinarosa y se publica como pesos fusionados en BF16 sobre la base Qwen/Qwen3-4B-Instruct-2507. Su proposito concreto es aplicar ediciones minimas: corregir solo lo necesario y devolver intacto el ingles americano que ya es natural.

El modelo se distingue por su objetivo de precision, no de reescritura. En la evaluacion publicada obtiene un F0.5 de 57,83 en CoNLL-14 y de 91,78 en pruebas de calcos portugueses, mientras cambia solo el 3,58 % de las frases limpias. Esa combinacion de correccion y minima alteracion lo hace relevante para pipelines editoriales y de revision donde una reescritura excesiva es tan costosa como un error no detectado.

Su licencia es exclusivamente de investigacion, no cuenta con benchmarks publicos independientes mas alla de los informados por el autor y exige revision humana antes de usarse en textos importantes. Existe una version mas reciente, pasqualina-1.2 y pasqualina-1.2-GGUF, con entrenamiento RL pedagogico, SFT con compuerta por sorpresa y grafting de pesos off-policy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (text-generation) |
| Parametros totales | 4B (modelo base Qwen3-4B-Instruct-2507) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 publicado; compatibilidad con cuantizaciones de Qwen3 vía Transformers/vLLM, sin GGUF en este repo |
| Idiomas soportados | Ingles (en) |
| Licencia | research-only (otra, con LICENSE propia) |
| Formato de pesos | safetensors, transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507 y se adapta mediante un pipeline de dos etapas. La primera, Track A, es un ajuste supervisado (SFT) sobre 32.000 pares de entrada y salida; una cuarta parte de esos pares pide copiar exactamente el ingles aceptable. La segunda, Track B2, aplica un adaptador LoRA sobre el modelo de Track A y se optimiza con Direct Preference Optimization (DPO), junto con una perdida SFT adicional que protege la respuesta preferida. Los pesos publicados incluyen ambas etapas fusionadas en un unico modelo.

La innovacion tecnica principal es el uso de datos de preferencia on-policy: los pares negativos se generan a partir de los propios errores del modelo de Track A (ediciones no deseadas y ediciones excesivas), en lugar de reescrituras sinteticas. El autor reporta que este enfoque supera a Track B1, que empleaba reescrituras sinteticas verbosas como negativos. Los tags del repo incluyen `lora`, `dpo`, `minimal-editing`, `american-english`, `portuguese-english-calques` y `grammatical-error-correction`.

## Capacidades

- Generacion de texto en ingles con foco en correccion gramatical y de idiomaticidad.
- Aplicacion de ediciones minimas: corrige preposiciones, frases no naturales y errores puntuales.
- Preservacion de texto: devuelve frases ya correctas sin cambios en el 3,58 % de casos limpias evaluadas.
- Preferencia explicita por cambios pequenos frente a reescrituras extensas.
- Correccion de calcos del portugues de Brasil al ingles americano.
- Uso en modo conversacional con plantilla de chat y prompt de sistema especifico.
- Compatibilidad con text-generation-inference y endpoints.

No se documentan capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Revision editorial de articulos y blogs en ingles escrito por hablantes de portugues: el modelo aplica ediciones minimas que corrigen preposiciones y calcos sin reescribir el estilo del autor.
- Post-edicion en plataformas educativas: se integra en flujos de devolucion de feedback a estudiantes, corrigiendo solo lo necesario para no confundir al alumno con cambios de estilo.
- Limpieza de textos de soporte o tickets escritos por usuarios no nativos: corrige formulas como "make a question" por "ask a question" manteniendo el contenido y la estructura.
- Preprocesado en pipelines de traduccion portugues-ingles: elimina calcos antes de enviar el texto a un traductor neuronal, reduciendo ruido en la entrada.
- Revision de documentacion tecnica: con la advertencia de enmascarar codigo, URLs e identificadores antes de pasar el texto, corrige gramatica en parrafos descriptivos.
- Generacion de pares de entrenamiento para modelos GEC: el propio modelo, con su tasa baja de ediciones no deseadas, sirve como generador de datos curados para otros sistemas de correccion.
- Auditoria de calidad de corpus: la metrica de "clean text changed" permite usarlo como detector indirecto de frases que requieren atencion humana.

## Benchmarks y rendimiento

Resultados informados por el autor (ERRANT 3.0.2, CoNLL-14 con 1.312 frases y prueba propia de calcos portugueses con 190 ejemplos en 18 categorias):

| Modelo | CoNLL-14 F0.5 | Calcos portugueses F0.5 | Texto limpio cambiado | Latencia mediana |
|---|---:|---:|---:|---:|
| Qwen3-4B sin ajuste | 26,70 | 37,34 | 65,00 % | 834 ms |
| Qwen3-14B-FP8 sin ajuste | 43,54 | 53,69 | 50,75 % | 1.544 ms |
| Track A: SFT | 55,49 | 89,20 | 6,58 % | 870 ms |
| Track B1: preferencias offline | 55,24 | 88,93 | 8,08 % | 869 ms |
| Track B2: preferencias on-policy | 57,83 | 91,78 | 3,58 % | 870 ms |

Metricas adicionales: en una revision manual de 43 cambios sobre 1.200 frases, 31 corregian errores reales y 12 fueron no deseados o incorrectos (tasa estimada de ediciones no deseadas de ~1 %). El modelo copio exactamente las 400 frases de WikiText probadas, pero cambio el 14,11 % de frases de ensayos de estudiantes nativos sin correccion de referencia. Throughput por lotes de 4.520 tokens por segundo en NVIDIA L4; coste estimado de 0,0483 USD por millon de tokens con L4 a 0,55 USD/hora y 70 % de utilizacion.

## Requisitos de hardware

- VRAM estimada: el autor indica al menos 16 GB para inferencia con BF16 (pesos ~8 GB).
- GPU recomendadas: NVIDIA L4 (mediciones del autor), A10G, RTX 4090, A100/H100 para mayor margen.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) y tarjetas de 16 GB o mas en BF16; en tarjetas menores seria necesario cuantizar, aunque este repo solo publica BF16.
- Opciones de despliegue: Transformers con `device_map="auto"`, text-generation-inference y endpoints compatibles; el repo no incluye GGUF, pero la version 1.2 publica su GGUF.
- Latencia y throughput: 870 ms medianos por peticion y 4.520 tokens/s en batch segun el autor en L4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Correccion GEC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pasqualina B2 4B | 4B | no disponible | CoNLL-14 F0.5 57,83; calcos 91,78 | research-only | Hugging Face |
| Qwen3-4B sin ajuste | 4B | no disponible | CoNLL-14 F0.5 26,70; calcos 37,34 | segun modelo base | Hugging Face |
| Qwen3-14B-FP8 sin ajuste | 14B | no disponible | CoNLL-14 F0.5 43,54; calcos 53,69 | segun modelo base | Hugging Face |
| Pasqualina Track A (SFT) | 4B | no disponible | CoNLL-14 F0.5 55,49; calcos 89,20 | research-only | Hugging Face |

No hay comparaciones con modelos GEC especificos (GELLO, T5-GEC, etc.) en la informacion disponible.

## Limitaciones y advertencias

- Licencia research-only: uso comercial restringido, revisar el LICENSE del repo.
- No usar sin revision humana en textos legales, medicos, financieros o de compliance.
- No usar para ficcion, poesia, humor o redaccion deliberadamente inusual sin revision.
- No reconstruye fiablemente frases largas o gravemente rotas.
- Debe enmascarar codigo, URLs, comandos e identificadores que deban permanecer exactos.
- Cambia el 14,11 % de frases de ensayos de estudiantes nativos sin errores de referencia, por lo que no es apto para autocorreccion sin control.
- Objetivo en ingles americano; el ingles britanico valido no se trata como error pero el modelo apunta al americano.
- Las comprobaciones automaticas de preservacion de significado pueden no estar integradas; el autor las menciona como mecanismo de apoyo.
- El benchmark de calcos portugueses fue construido por el propio proyecto, no es publico ni independiente.
- El modelo base es Qwen3-4B-Instruct-2507; hereda los sesgos y limitaciones de ese modelo.

## Enlaces

- Hugging Face: https://huggingface.co/marinarosa/pasqualina-b2-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Nueva version: https://huggingface.co/marinarosa/pasqualina-1.2
- Version GGUF: https://huggingface.co/marinarosa/pasqualina-1.2-GGUF
