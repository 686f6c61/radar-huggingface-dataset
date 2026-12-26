# marinarosa/pasqualina-1

## Resumen

Pasqualina-1 es un modelo de lenguaje de ~1.080 millones de parametros desarrollado por el usuario marinarosa, especializado en edicion minima de texto en ingles americano (correccion gramatical y de estilo con cambios minimos, tambien conocido como minimal-edit GEC). Se obtiene mediante fine-tuning supervisado del modelo base openbmb/MiniCPM5-1B-Base, con licencia Apache-2.0, y utiliza salidas de un modelo profesor/juez de mayor tamano (MiniCPM5-15B-A2.5B-SFT) como fuente de supervision.

El modelo aborda una tarea muy concreta: reescribir frases en ingles corrigiendo errores gramaticales o mejorando la redaccion sin alterar innecesariamente el contenido, lo que lo hace util para pipelines de revision editorial, preprocesado de textos o asistencia de escritura. Su tamano compacto (~1B parametros, repo de 2,2 GB en safetensors) permite desplegarlo en hardware modesto, incluido consumo.

Es relevante ahora porque los modelos de edicion minima con licencia permisiva (Apache-2.0) y trazabilidad de datos (datos de entrenamiento permisivos con atribuciones documentadas) son escasos, y cubren un nicho distinto al de los chatbots generalistas: no conversan, editan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (tag `llama`; base MiniCPM5-1B-Base) |
| Parametros totales | 1.080.632.832 (metadatos del Hub) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | ingles (`en`); el tag incluye `pt-br` pero la model card declara `language: en` |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM5-1B-Base (Apache-2.0) y hereda su arquitectura transformer de tipo Llama, de ~1B de parametros. Sobre esa base se realiza un fine-tuning supervisado orientado a edicion minima de ingles americano (`minimal-edit`, `gec`, `english-editing`), es decir, transformar texto original en texto revisado con el minimo cambio necesario para corregirlo.

No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset. La model card indica que los datos de entrenamiento son solo permisivos y que las atribuciones figuren en `ATTRIBUTIONS.md` dentro del repositorio `pasqualina-new`. Como senal de entrenamiento se utilizan salidas de un modelo profesor/juez de mayor tamano, MiniCPM5-15B-A2.5B-SFT (Apache-2.0), lo que apunta a un esquema de destilacion o generacion de pares de edicion supervisados. No se documenta el uso de RLHF o DPO.

## Capacidades

- Edicion minima de texto en ingles americano (correccion gramatical y de estilo con cambios pequenos).
- Tarea de tipo GEC (Grammatical Error Correction): identificar y corregir errores sin reescribir la frase completa.
- Salida orientada a reescritura directa, no a dialogo conversacional.
- Capacidades de generacion de codigo, matematicas, vision, audio o tool calling: no disponibles en la informacion proporcionada.
- Multilingue: limitado a ingles segun la model card; el tag `pt-br` aparece en los metadatos pero no se describe soporte real de portugues.
- Modo thinking: no disponible en la informacion.

## Casos de uso

- Revision editorial de articulos y blogs en ingles: aplicar pasadas de correccion gramatical y de estilo con cambios minimos para preservar la voz del autor antes de publicar.
- Preprocesado en pipelines de datos para LLM: normalizar textos en ingles (corregir erratas y concordancia) antes de que entren en un corpus de entrenamiento o en un indice de busqueda, manteniendo coherencia semantica.
- Asistencia en entornos de escritura (CMS, editores): integrar el modelo como paso de "suggest minimal fixes" sobre el parrafo seleccionado, mostrando solo las diferencias minimas.
- Correccion de transcripciones ASR en ingles: limpiar errores gramaticales de transcripciones automaticas antes de almacenarlas o analizarlas.
- Localizacion y QA de contenido en ingles: verificar redaccion de textos cortos (emails, fichas de producto) en pipelines de control de calidad automatico.
- Procesado en dispositivo o consumo: su tamano (~1B parametros, 2,2 GB del repo) permite ejecutarlo en una GPU de consumo o incluso CPU para revision por lotes de documentos sin coste de API.
- Higiene de datos para investigacion: generar datos sinteticos de pares "texto con errores / texto corregido" con un modelo de dominio publico para entrenar o evaluar sistemas de GEC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,2 GB en BF16/FP16 (peso de 1,08B parametros en safetensors); ~1,1 GB en cuantizacion de 8 bits y ~0,6 GB en 4 bits, estimaciones teoricas no validadas por el autor.
- GPU recomendadas: cualquier GPU con >= 3-4 GB de VRAM para FP16; para cuantizacion 4/8 bits, GPU de consumo de gama media (p. ej. RTX 3060 o superior). En GPU de centro de datos (A100, H100) queda infrautilizada por su tamano.
- Cabe en GPU de consumo: si, previsiblemente en GTX/RTX con >= 4 GB (por ejemplo RTX 3050 8 GB, RTX 4060). No hay datos oficiales de latencia ni throughput.
- Opciones de despliegue: no documentadas por el autor; al ser pesos safetensors compatibles con transformers, puede servirse con vLLM o TGI y convertirse a GGUF para llama.cpp/Ollama, pero ninguna de estas integraciones esta verificada en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pasqualina-1 | ~1,08B | no disponible | Edicion minima en ingles (GEC) | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| openbmb/MiniCPM5-1B-Base | ~1B (base) | no disponible en esta ficha | Modelo base generico | Apache-2.0 | Hugging Face |
| MiniCPM5-15B-A2.5B-SFT | 15B totales / 2,5B activos | no disponible en esta ficha | Modelo profesor/juez (MoE SFT) | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo para incluir en la tabla.

## Limitaciones y advertencias

- Riesgo documentado por el autor: la palabra "actually" en mitad de frase puede ser sobre-editada (corregida indebidamente); recomienda revisar la salida antes de usar el texto en contextos importantes.
- Modelo especializado: no es un asistente conversacional ni un generador general; usarlo fuera de la tarea de edicion minima puede dar resultados pobres.
- Alucinacion: no documentada, pero al ser un LM generativo de 1B existe riesgo de introducir cambios no deseados o inventar contenido en frases largas o ambiguas.
- Idioma: segun la model card solo soporta ingles (`en`); el tag `pt-br` aparece en metadatos y no hay evidencia en la informacion de soporte real de portugues.
- Contexto: no se especifica la longitud de contexto; |no debe asumirse ventanas largas.
- Licencia Apache-2.0: permite uso comercial y modificacion; sin embargo, el dataset usa datos solo permisivos con atribuciones en `ATTRIBUTIONS.md` del repo `pasqualina-new`, no incluido en la informacion proporcionada; conviene verificarlo antes de redistribuir.
- Disponibilidad: 0 descargas y 0 likes; creado y actualizado el 25/12/2026. Es un modelo muy nuevo y sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/marinarosa/pasqualina-1
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B-Base
- Modelo profesor/juez (referenciado en la model card): MiniCPM5-15B-A2.5B-SFT (no se proporciona URL en la informacion disponible)
- Repositorio de atribuciones: `pasqualina-new` (sin URL en la informacion disponible)
- Papers, blogs o demos adicionales: no disponibles en la informacion proporcionada
