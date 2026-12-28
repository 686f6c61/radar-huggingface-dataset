# GistProof-AI/GistProof-12.26

## Resumen
GistProof-12.26 es un modelo de lenguaje causal especializado en resumen estructurado y verificacion de documentos legislativos y normativos, desarrollado por GistProof-AI. Se construye como un fine-tune con pesos fusionados en 16 bits de Qwen2.5-7B-Instruct, por lo que hereda la arquitectura transformer decoder-only y el tokenizador de la familia Qwen2.5.

El modelo resuelve un problema concreto: convertir textos densos (proyectos de ley, politicas, normativa) en briefings ejecutivos de tres secciones: resumen ejecutivo, datos y cifras clave, y banderas de verificacion para revision humana. Su relevancia radica en que separa la extraccion cuantitativa y las notas de auditoria del resumen narrativo, un formato util para flujos de compliance.

Aunque su pipeline declarado es summarization, internamente es un modelo autoregresivo que genera texto siguiendo una plantilla de chat y un system prompt. Su licencia Apache 2.0 y su base Qwen2.5 permiten despliegue comercial directo con transformers o TGI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (Qwen2, base Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 (~7,6 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-7B-Instruct; no confirmada en la model card) |
| Tipos de cuantizacion | Pesos publicados en 16 bits fusionados; no se documentan variantes cuantizadas oficiales (compatible con conversiones habituales a GGUF, AWQ, GPTQ, aunque no publicadas por el autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca transformers) |

Tamanos de repositorio: 15,2 GB. Descargas: 13. Likes: 0. Creado el 2026-12-24 y actualizado el 2026-12-28.

## Arquitectura y entrenamiento
Se trata de un modelo denso de arquitectura transformer decoder-only, resultado de fusionar adaptadores de fine-tuning sobre Qwen2.5-7B-Instruct mediante el metodo de pesos fusionados ("merged"). No se especifica si hubo tecnicas adicionales como RLHF o DPO en el proceso de ajuste propio.

Datos de entrenamiento: el autor indica como dataset el conjunto FiscalNote/billsum, orientado a resumen de proyectos de ley. La model card reporta training loss de 0,5616, validation loss de 0,5021, tiempo de entrenamiento de aproximadamente 5,3 minutos y pico de VRAM de 27,3 GB, lo que sugiere un ajuste breve sobre el modelo base y no un entrenamiento desde cero. No se documenta el numero de tokens vistos, la composicion exacta del dataset ni el esquema de mezclado, por lo que no se puede cuantificar la cobertura real del dominio legislativo.

## Capacidades
- Generacion de resumen en tres secciones estructuradas: Executive Summary, Key Facts & Figures y Verification Flags.
- Extraccion de metricas cuantitativas, fechas, plazos e identificadores presentes en el documento fuente.
- Deteccion y marcado de elementos que requieren revision: fechas limite, referencias cruzadas a otras disposiciones y clausulas de obligacion o prohibicion.
- Generacion de texto autoregresiva en ingles con formato de chat propio de Qwen2.5 (system, user, assistant).
- Compatibilidad con transformers y text-generation-inference, ademas de endpoints compatibles con el Hub.
- No se documentan capacidades de tool calling, uso de agentes, razonamiento multi-paso, vision, audio ni modo de thinking.

## Casos de uso
- Revision de proyectos de ley en despachos juridicos: el modelo puede convertir un borrador extenso en un briefing ejecutivo de tres secciones, permitiendo que el personal legal detecte rapidamente plazos y obligaciones.
- Compliance normativo en banca o seguros: la generacion de banderas de verificacion ayuda a construir una lista de comprobacion de requisitos legales en reglamentos internos antes de su aprobacion.
- Analisis de propuestas normativas en organismos publicos: el formato Executive Summary permite resumir circulares y reglamentos para niveles directivos con un numero limitado de paginas.
- Sistemas de gestion documental: el modelo puede invocarse como etapa de enriquecimiento en pipelines que ingestan PDF legislativos y generan metadatos de plazos y remisiones.
- Revision de contratos y subvenciones: la extraccion de cifras, fechas y clausulas restrictivas permite alimentar alertas en herramientas de riesgo contractual.
- Asistencia a equipos de analistas politicos: el formato de tres secciones reduce el tiempo de lectura de textos extensos y facilita la comparacion entre propuestas.
- Evaluacion de politicas internas: el modelo puede revisar manuales internos y devolver un resumen ejecutivo acompanado de advertencias de revision, como paso previo a la aprobacion formal.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta cifras de entrenamiento: training loss 0,5616, validation loss 0,5021, tiempo de entrenamiento de aproximadamente 5,3 minutos y pico de VRAM de 27,3 GB.

## Requisitos de hardware
- VRAM estimada para inferencia en 16 bits: en torno a 15-16 GB para los pesos mas activaciones y cache en contextos moderados; util para ejecutar en GPU de 24 GB sin problemas.
- GPU recomendadas para inferencia: A100 40 GB, H100, L40S, RTX 4090 (24 GB) o A10G/A6000 con margen.
- Cabe en GPU consumer: si, en RTX 4090 o RTX 3090 de 24 GB con cuantizacion de 16 bits y contextos moderados; en GPU de 16 GB requerira cuantizacion a 8 bits o 4 bits (no publicadas oficialmente).
- Opciones de despliegue: transformers (soporte oficial, con ejemplos en la model card), text-generation-inference (tag incluido), endpoints compatibles con el Hub; vLLM y llama.cpp son compatibles con la arquitectura Qwen2 aunque el autor no documenta recetas propias.
- Latencia y throughput estimados: no disponibles. El tiempo de entrenamiento de 5,3 minutos y 27,3 GB de VRAM indica un ajuste breve y no ofrece informacion sobre inferencia en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GistProof-12.26 | ~7,6 B (denso) | No disponible | Apache 2.0 | Hugging Face (13 descargas) |
| Qwen/Qwen2.5-7B-Instruct (base) | ~7,6 B | No documentado en la informacion disponible | Apache 2.0 | Hugging Face |
| Modelos de resumen legislativo basados en BillSum | No disponible | No disponible | Variable | No disponible |

Comparativa a nivel de categoria: ambos modelos comparten tamano y licencia, por lo que GistProof-12.26 aporta esencialmente una especializacion de formato (tres secciones con banderas de verificacion) sobre la base Qwen2.5-7B-Instruct. Los datos comparativos de rendimiento no estan disponibles. No se han identificado en la informacion otros modelos especializados en resumen legislativo con verificacion con cifras publicables.

## Limitaciones y advertencias
- El modelo solo esta orientado al idioma ingles; no se documenta rendimiento en castellano ni en otros idiomas, a pesar de que la base Qwen2.5 es multilingue.
- La model card no describe sesgos ni evaluaciones de robustez; el fine-tune sobre un dataset unico (FiscalNote/billsum) puede especializar al modelo en el estilo de proyectos de ley estadounidenses, penalizando otros formatos normativos.
- Riesgo de alucinacion: al generar datos y cifras clave a partir del texto fuente, es necesario verificar manualmente los valores extraidos, especialmente fechas, importes y remisiones legales.
- No se puede garantizar que las banderas de verificacion cubran todas las obligaciones o prohibiciones del documento; son indicadores para revision humana, no un mecanismo de cumplimiento automatico.
- No se publican resultados de benchmarks, lo que impide comparar su calidad frente a la base Qwen2.5-7B-Instruct o a otros modelos de resumen con metricas objetivas.
- El modelo es autoregresivo general: si se le pide una tarea distinta del formato de tres secciones, puede degradar la salida; la model card recomienda fijar el system prompt con las tres secciones.
- La licencia Apache 2.0 permite uso comercial, pero las obligaciones de la base Qwen2.5-7B-Instruct (Alibaba Cloud) deben respetarse igualmente.
- No se documentan variantes cuantizadas oficiales; usar conversiones no oficiales puede alterar el formato de salida.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/GistProof-AI/GistProof-12.26
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/FiscalNote/billsum
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
