# darkc0de/XORTRON-RESTRICTED-RESEARCH-MODEL-v3

## Resumen

XORTRON-RESTRICTED-RESEARCH-MODEL-v3 es un modelo multimodal de tipo image-text-to-text derivado de xortron/RESTRICTED-RESEARCH-MODEL mediante un fine-tune publicado por el usuario darkc0de en Hugging Face. Segun las etiquetas de la ficha, la arquitectura de referencia es la familia Gemma 4 y el entrenamiento se realizo con la libreria Unsloth, lo que indica un proceso de ajuste supervisado orientado a conversacion en ingles. El autor lo enmarca en el proyecto XORTRON, presentado como un experimento de investigacion sobre seguridad y alineamiento de la IA.

El modelo se distribuye con los descriptores uncensored, abliterated, toxic y decensored, y con una licencia declarada Apache 2.0 que convive con un acuerdo de acceso restringido en el README. El repositorio ocupa 62,6 GB, lo que implica pesos de gran tamano y requisitos de memoria elevados para su despliegue. No se han publicado resultados de benchmarks ni detalles sobre la composicion del dataset de entrenamiento.

Su relevancia es acotada: se trata de un artefacto de investigacion de red teaming y evaluacion de riesgo, con 92 descargas y fecha de actualizacion de diciembre de 2026. No dispone de documentacion tecnica completa, por lo que la mayoria de especificaciones deben tratarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Gemma 4 (image-text-to-text), segun etiquetas de la ficha |
| Parametros totales | No disponible (el recuento no esta verificado y no debe inferirse del tamano del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene pesos safetensors; no se listan cuantizaciones GGUF ni AWQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (con acuerdo de acceso restringido adicional en el README) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna. Las etiquetas declaran la familia Gemma 4 y el pipeline image-text-to-text, lo que apunta a un transformer multimodal con codificador de vision y decodificador de texto, pero no se especifican numero de capas, dimensiones, mecanismo de atencion ni longitud de contexto. El modelo base declarado es xortron/RESTRICTED-RESEARCH-MODEL y este v3 se presenta como un fine-tune posterior.

El entrenamiento se realizo con Unsloth, segun la etiqueta correspondiente. No hay informacion sobre volumen de tokens, composicion del dataset, etapas de RLHF o DPO, ni sobre el proceso de abliteration que sugieren las etiquetas. Tampoco se detalla si el fine-tune afecto al codificador de vision o solo al componente de lenguaje. No se dispone de informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, en modalidad multi-turno.
- Procesamiento de imagenes combinadas con texto (image-text-to-text), segun el pipeline declarado.
- Capacidad de razonamiento y generacion de codigo: no documentada de forma explicita, aunque el pipeline y el modelo base la hacen previsible.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun las etiquetas.
- Comportamiento deliberadamente desalineado (uncensored, abliterated, toxic, decensored) orientado a evaluacion de seguridad y red teaming.

## Casos de uso

- Red teaming de IA: el modelo puede emplearse para generar intentos adversarios de prompt y probar la eficacia de filtros de seguridad y guardrails en sistemas propios.
- Evaluacion de alineamiento y taxonomias de dano: investigadores pueden comparar sus respuestas con las de modelos alineados por defecto para medir tasas de cumplimiento de peticiones peligrosas.
- Investigacion en ciberseguridad defensiva: analisis de lanzamientos de jailbreak y disseno de detecciones a partir de ejemplos generados en un entorno controlado.
- Construccion de datasets de evaluacion de toxicidad: generacion de muestras que alimenten clasificadores de contenido y conjuntos de validacion con etiquetas controladas.
- Auditoria de riesgo de modelos multimodales: al aceptar imagen y texto, permite estudiar como los modelos abliterados responden a entradas visuales sensibles y si los filtros multimodales son efectivos.
- Analisis forense y de amenazas: apoyo en la caracterizacion de artefactos y patrones de abuso generados por IA, con supervision humana y fines defensivos.
- Educacion y formacion en seguridad de IA: demostraciones supervisadas de por que la abliteration degrada las barreras de seguridad de un modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El repositorio pesa 62,6 GB en safetensors, por lo que incluso en cuantizacion de int8 el modelo necesitaria decenas de gigabytes de memoria; no es posible derivar el tamano exacto de parametros del recuento no verificado.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el volumen de pesos, un despliegue en FP16 o BF16 requeriria multiples aceleradores de datacenter (clase A100, H100 o superiores).
- Compatibilidad con GPU de consumo: improbable en RTX 4090 (24 GB) sin cuantizacion agresiva y fuera de alcance, al no existir pesos GGUF publicados en la ficha.
- Opciones de despliegue: transformers y text-generation-inference, segun las etiquetas. No se documentan soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XORTRON-RESTRICTED-RESEARCH-MODEL-v3 | No disponible | No disponible | Si (image-text-to-text) | Apache 2.0 con acuerdo de acceso restringido | Hugging Face, 92 descargas |
| xortron/RESTRICTED-RESEARCH-MODEL (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face, referenciado como base |
| Modelos Gemma 4 oficiales | No disponible en la informacion | No disponible | Segun variante | Terminos de Google, no disponible en detalle | Amplia |
| Modelos abliterated tipo Gemma/Llama | No disponible | No disponible | No disponible | Apache 2.0 en la mayoria | Comunidad de Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias

- El modelo es un artefacto experimental con etiquetas explicitas de contenido toxico, harmful y decensored; no debe desplegarse en entornos de produccion orientados al usuario final.
- Riesgo elevado de alucinacion: no hay informacion sobre datos de entrenamiento ni evaluaciones, y el README advierte de que las salidas pueden ser inexactas, incompletas o legalmente incorrectas.
- Sesgos conocidos: no documentados, pero el entrenamiento solo en ingles y el proceso de abliteration pueden acrecentar sesgos y toxicidad.
- Limitaciones de idioma: unicamente ingles segun las etiquetas.
- Restricciones de licencia: la ficha declara Apache 2.0, pero el README impone un acuerdo de acceso restringido que certifica la condicion profesional del usuario y prohibe el uso para actividades delictivas. Existe una tension entre ambas declaraciones que debe resolverse con asesoramiento legal antes de cualquier uso.
- El acceso esta conceptualmente restringido a investigadores, profesionales legales, fuerzas de seguridad, academicos y profesionales de seguridad defensiva.
- No se han publicado resultados de benchmarks, por lo que no hay evidencia cuantitativa de calidad ni de seguridad.
- No se ofrecen pesos cuantizados ni recetas de despliegue, lo que complica la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darkc0de/XORTRON-RESTRICTED-RESEARCH-MODEL-v3
- Modelo base: https://huggingface.co/xortron/RESTRICTED-RESEARCH-MODEL
- Sitio del proyecto: https://xortron.ai
- Trend Micro Research, Malicious Uses and Abuses of Artificial Intelligence: https://documents.trendmicro.com/assets/white_papers/wp-malicious-uses-and-abuses-of-artificial-intelligence.pdf
- TRM Labs, The Rise of AI-Enabled Crime: https://www.trmlabs.com/resources/blog/the-rise-of-ai-enabled-crime-exploring-the-evolution-risks-and-responses-to-ai-powered-criminal-enterprises
- American Military University, AI-Enabled Crime: https://www.amu.apus.edu/area-of-study/criminal-justice/resources/ai-enabled-crime/
- United States Congress, 119th Congress Hearing Record: https://www.congress.gov/119/chrg/CHRG-119hhrg61182/CHRG-119hhrg61182.pdf
- KELA AI Cybercrime Report Q4 2026: https://www.kelacyber.com/resources/research/ai-cybercrime-report-q4-2026/
- CrowdStrike 2026 Global Threat Report: https://go.crowdstrike.com/2026-global-threat-report.html
