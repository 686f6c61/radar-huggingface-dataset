# AlmawaveLabs/Velvet2-12B-A2.7B

## Resumen

Velvet2-12B-A2.7B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por AlmawaveLabs, orientado a generación de texto, razonamiento, function calling y conversación multilingüe. Cuenta con 12.631.677.148 parámetros totales según los metadatos del Hub, con una activación nominal de 2,7B parámetros por token (A2.7B en el nombre), lo que lo sitúa como un MoE de tamaño medio optimizado para inferencia eficiente.

Su principal rasgo diferencial es la cobertura lingüística: 25 idiomas europeos (incluido castellano, catalán no listado pero sí gaélico, letón, maltés, etc.), con especial foco en italiano e inglés según los tags del repositorio. Está afinado por instrucciones y declarado compatible con function calling y razonamiento, lo que lo hace candidato para agentes y aplicaciones conversacionales en entornos multilingües europeos.

La relevancia inmediata radica en su licencia Apache 2.0, que permite uso comercial sin restricciones de copyleft, combinada con un acceso restringido (gated) en Hugging Face que exige aceptar condiciones. El modelo requiere código personalizado (`custom_code`, arquitectura declarada como `velvet_moe`), por lo que no es directamente compatible con transformers estándar sin confiar en el código remoto del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (velvet_moe), transformer con código personalizado |
| Parámetros totales | 12.631.677.148 |
| Parámetros activos | 2,7B (según denominación A2.7B; no se detalla el número exacto de expertos activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (repo de 25,3 GB en safetensors, probablemente fp16/bf16; no se listan GGUF ni otras) |
| Idiomas soportados | 25: it, en, pt, es, fr, de, pl, nl, da, el, bg, sv, cs, hr, et, ga, lv, lt, mt, ro, sk, sl, hu, fi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere custom_code) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts propietaria denominada `velvet_moe`, implementada como código personalizado en el repositorio y cargada a través de `trust_remote_code`. Con 12,6B de parámetros totales y aproximadamente 2,7B activos por token, la relación de activación es de en torno al 21 %, lo que reduce el coste de cómputo por token frente a un modelo denso del mismo tamaño. No se especifica el número de expertos, la top-k de enrutamiento, ni si emplea atención lineal, flash attention o decodificación especulativa.

No se dispone de información detallada sobre los datos de entrenamiento: no se indica el número de tokens, la composición del corpus ni si se aplicaron fases de RLHF, DPO o instruction tuning supervisado. El único dataset referenciado en los tags es `AlmawaveLabs/TriQA`, asociado probablemente a la fase de ajuste instruccional o de evaluación de calidad de tripletas, pero no se documenta su rol exacto. El tag `instruction-tuned` confirma al menos una fase de ajuste por instrucciones.

## Capacidades

- Generación de texto y conversación multi-turno en 25 idiomas europeos.
- Razonamiento declarado (`reasoning` en los tags), presumiblemente con modo de pensamiento; no se confirma el mecanismo ni si usa etiquetas think.
- Function calling / tool calling, según los tags `function-calling` y `conversational`.
- Soporte para flujos de agentes y razonamiento multi-paso (inferido de la combinación de reasoning + function-calling; no hay documentación específica).
- Capacidad multilingüe amplia con foco declarado en italiano e inglés.
- No se documentan capacidades de visión, audio ni modalidades adicionales.
- No se documenta ventana de contexto, por lo que no se puede confirmar el soporte de contextos largos.

## Casos de uso

- Asistente conversacional multilingüe en atención al cliente: al cubrir 25 idiomas europeos, el modelo puede atender consultas en castellano, italiano, polaco o griego con un único despliegue, simplificando la operación de empresas con mercados en toda la UE. La ventana de contexto no está documentada, por lo que conviene validar la longitud máxima antes de desplegar conversaciones largas.
- Automatización de back-office con function calling: integración con APIs internas (gestión de pedidos, consultas de estado, reservas) mediante tool calling, con el MoE activando solo 2,7B parámetros por token para reducir el coste por llamada en picos de tráfico.
- Generación de código asistida en repositorios con documentación multilingüe: útil para equipos distribuidos que mezclan comentarios y especificaciones en varios idiomas europeos; el modelo puede explicar o resumir código en el idioma del desarrollador.
- Agentes de razonamiento multi-paso para tareas administrativas: combinación de reasoning y function calling para cadenas de consulta-verificación-acción en procesos como verificación de documentos o extracción estructurada a partir de texto libre.
- Procesamiento de documentación regulatoria multilingüe: resumen, clasificación y respuesta a preguntas sobre normativa en varios idiomas de la UE, aprovechando la licencia Apache 2.0 para uso interno y comercial sin obligaciones de copyleft.
- Chatbot de soporte técnico en producto software: el modelo puede combinar conocimiento textual con llamadas a herramientas de diagnóstico (logs, estado de servicios) y responder al usuario en su idioma nativo.
- Evaluación y anotación asistida de datos: uso como generador de borradores o pre-anotaciones en pipelines de curación de datasets multilingües, sustituyendo a anotadores humanos en primer paso y con revisión posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 25 GB solo para pesos (el repositorio ocupa 25,3 GB), lo que exige al menos 32 GB de VRAM para cargar el modelo completo con margen para caché KV.
- Con cuantización int8: aproximadamente 13-14 GB de VRAM, viable en una RTX 4090 (24 GB) o A6000 (48 GB).
- Con cuantización int4: aproximadamente 7-8 GB de VRAM; cabe en GPUs consumer como RTX 4080/4090 y, con margen ajustado, en RTX 3090 (24 GB). No se confirma la disponibilidad de pesos GGUF ni de recetas de cuantización oficiales.
- GPU recomendadas para producción: A100 40/80 GB, H100, L40S o A6000, en función de la concurrencia deseada.
- Opciones de despliegue: el repositorio es compatible con `transformers` pero requiere `trust_remote_code=True` por el código de `velvet_moe`. No se documenta soporte en vLLM, TGI, llama.cpp u Ollama; la compatibilidad con estas herramientas no está garantizada sin adaptación del código de arquitectura.
- Latencia y throughput: no disponibles. Al ser MoE con 2,7B activos, se espera un throughput sensiblemente superior a un denso de 12B, pero no hay medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Velvet2-12B-A2.7B | 12,6B | ~2,7B | no disponible | Apache 2.0 | MoE, 25 idiomas, function calling, código custom |
| Mixtral 8x7B | 46,7B | ~12,9B | 32K | Apache 2.0 | MoE denso más grande, requiere mucha más VRAM |
| Qwen2.5-14B | 14B | 14B (denso) | 128K | Apache 2.0 | Denso, contexto muy largo, buen multilingüe |
| Gemma 2 9B | 9B | 9B (denso) | 8K | Gemma license | Denso, restricciones de licencia |

El modelo se posiciona en la franja de MoE de ~12B totales, una categoría menos poblada que los densos de 9-14B. Frente a Mixtral 8x7B es más ligero en memoria total; frente a Qwen2.5-14B pierde en contexto (no documentado) pero gana en eficiencia por token al activar solo 2,7B. No se dispone de comparativas de rendimiento porque no hay benchmarks publicados.

## Limitaciones y advertencias

- No hay benchmarks ni evaluaciones publicadas: el rendimiento real en MMLU, HumanEval, GSM8K o tareas multilingües es desconocido.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar; esto puede bloquear pipelines automatizados.
- Código personalizado: el uso de `trust_remote_code=True` implica ejecución de código del autor; auditar antes de desplegar en producción.
- La ventana de contexto no está documentada, lo que impide planificar aplicaciones con entradas largas.
- No se confirma compatibilidad con vLLM, TGI, llama.cpp u Ollama; el despliegue eficiente en producción puede requerir trabajo de integración.
- No se documenta el proceso de entrenamiento ni los datos usados, lo que dificulta evaluar sesgos o contaminación de benchmarks.
- Riesgo de alucinación inherente a modelos de lenguaje sin evaluación publicada; no hay datos sobre tasas de error o calibración.
- Licencia Apache 2.0 favorable para uso comercial, pero conviene revisar las condiciones de acceso de la gated repo por si añaden restricciones adicionales.
- La cobertura de 25 idiomas está declarada en metadatos pero no verificada con evaluaciones por idioma.
- El número de descargas (22) y likes (10) sugiere un modelo recién publicado y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/AlmawaveLabs/Velvet2-12B-A2.7B
- Dataset referenciado: https://huggingface.co/datasets/AlmawaveLabs/TriQA
- Organización: https://huggingface.co/AlmawaveLabs
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
