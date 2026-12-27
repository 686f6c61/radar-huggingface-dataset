# cultureyes-stack/Operator

## Resumen

Operator es un modelo de generacion de texto desarrollado por cultureyes-stack, publicado en Hugging Face bajo el identificador `cultureyes-stack/Operator`. Segun los metadatos del Hub, cuenta con aproximadamente 3.643.529.216 parametros (en torno a 3.600 millones), lo que lo situa en la categoria de modelos medianos. Su arquitectura declarada es `hajeri_operator`, una arquitectura personalizada que requiere `custom_code` para cargarse en transformers, y esta orientado a generacion de texto conversacional en ingles y arabe.

El modelo resulta relevante por su enfoque bilingue ingles-arabe y por su publicacion con acceso restringido (gated) en el Hub. Incorpora etiquetas propias del ecosistema de su autor (`hajeri_operator`, `hajerilm`, `cultureyes`, `operator`), lo que sugiere un desarrollo independiente con arquitectura no estandar, fuera de los esquemas habituales de Llama, Qwen o Mistral. El repositorio ocupa 18,4 GB y distribuye pesos en formato safetensors, con soporte declarado para endpoints compatibles.

La informacion disponible es escasa: no se han publicado detalles sobre datos de entrenamiento, longitud de contexto, tecnicas de alineacion ni resultados de benchmarks. Los datos de adopcion son muy reducidos (4 descargas y 0 likes en el momento de la consulta), lo que indica un modelo experimental o de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hajeri_operator (arquitectura personalizada, requiere `custom_code`) |
| Parametros totales | 3.643.529.216 (aprox. 3,6 mil millones, segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) y arabe (ar) |
| Licencia | cc-by-nc-4.0 (Creative Commons Attribution-NonCommercial 4.0) |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 18,4 GB |
| Pipeline | text-generation |
| Acceso | restringido (gated): requiere aceptar condiciones |
| Fecha de creacion | 2026-11-09 |
| Ultima actualizacion | 2026-12-23 |

## Arquitectura y entrenamiento

La arquitectura es `hajeri_operator`, una arquitectura personalizada identificada como tal en los metadatos del Hub. El campo `custom_code` indica que la carga del modelo requiere ejecutar codigo remoto o confiar en el codigo del repositorio dentro de `transformers`, algo que debe tenerse en cuenta en entornos de produccion. No se especifica si se trata de un transformer denso, un MoE o una arquitectura hibrida; la ausencia de parametros activos sugiere que no se declara como Mixture of Experts.

No se dispone de informacion sobre el corpus de entrenamiento (numero de tokens, composicion, proporciones de ingles y arabe), ni sobre metodologias de alineacion como RLHF, DPO o RL. Tampoco constan innovaciones tecnicas publicadas, como decodificacion especulativa, atencion lineal o mecanismos de razonamiento explicito. Todo lo relativo a entrenamiento debe considerarse no disponible.

## Capacidades

- Generacion de texto en ingles y arabe, orientada a casos conversacionales segun los tags del repositorio.
- Generacion de texto autoregresiva a traves del pipeline `text-generation` de `transformers`.
- Compatibilidad con endpoints compatibles (`endpoints_compatible`), probablemente servicios de inferencia tipo API compatible con OpenAI o similares.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades matematicas o de codigo verificadas: no disponibles.
- Capacidad multilingue: limitada a los idiomas declarados (en, ar).
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Asistentes conversacionales en ingles y arabe: el modelo puede integrarse en chatbots bilingues para atencion al cliente o soporte interno en regiones del norte de Africa y Oriente Medio, siempre que la longitud de contexto (no documentada) se valide previamente.
- Punto de partida para experimentacion en arquitecturas personalizadas: dado su caracter de modelo con arquitectura `hajeri_operator`, es util para investigadores que quieran estudiar arquitecturas no estandar en `transformers` y su comportamiento en tareas de generacion.
- Generacion de texto en aplicaciones de contenido bilingue: redaccion asistida de fichas, descripciones o respuestas en ingles y arabe dentro de aplicaciones de gestion de contenido, sujeto a la licencia no comercial.
- Prototipos de investigacion en modelos de 3,6 mil millones de parametros: adecuado como baseline para comparar rendimiento de arquitecturas personalizadas frente a modelos densos de tamano similar.
- Fine-tuning experimental en dominios concretos en arabe: al ser un modelo relativamente compacto (3,6B), puede servir de base para ajuste fino en tareas de dominio (clasificacion generativa, resumen) en entornos de investigacion.
- Evaluacion de pipelines de despliegue con `custom_code`: valido para probar integraciones de codigo remoto en `transformers`, endpoints gestionados y flujos de acceso restringido (gated) en Hugging Face.

Nota: no se recomienda su uso en produccion comercial sin una evaluacion previa, dado que no hay benchmarks publicados y la licencia es no comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 7,3 GB solo para pesos (3,64 mil millones de parametros x 2 bytes), mas overhead de activaciones y KV cache, que dependeria de la longitud de contexto (no documentada). Estimar entre 9 y 12 GB en funcion del contexto.
- Cuantizacion a 8 bits: alrededor de 3,6 GB de pesos; a 4 bits: alrededor de 1,8 GB de pesos, aunque no hay variantes cuantizadas oficiales publicadas.
- GPU recomendadas: cualquier GPU con al menos 16 GB de VRAM para BF16 con margen (RTX 4080/4090, L4, A10G). Para cuantizacion 4/8 bits, GPUs de 8 GB podrian ser suficientes.
- Cabe en GPU de consumo: si, en tarjetas de 12-16 GB o superiores en BF16; en practicamente cualquier GPU consumer moderna si se cuantiza a 8 o 4 bits (proceso no oficial en este momento).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido dado `custom_code`), endpoints gestionados compatibles con Hugging Face, y potencialmente `vLLM` o `TGI` siempre que soporten la arquitectura personalizada (no confirmado). No se han publicado conversiones a GGUF para `llama.cpp` u `Ollama`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|---|
| cultureyes-stack/Operator | ~3,6B | no disponible | cc-by-nc-4.0 | en, ar | gated | no disponible |
| Qwen2.5-3B | 3,1B | 32K | Apache 2.0 (mayoria de variantes) | multilingue (incluye arabe) | abierto | si (publicos) |
| Llama-3.2-3B | 3,2B | 128K | Llama 3.2 Community License | multilingue (incluye arabe) | gated | si (publicos) |
| Gemma 2 2B | 2,6B | 8K | Gemma Terms of Use | multilingue | abierto | si (publicos) |

La tabla es orientativa: los datos de los modelos comparables son ampliamente conocidos, mientras que para Operator no hay benchmarks publicados, por lo que la comparacion de rendimiento no es posible en terminos numericos. La principal diferencia de Operator es su arquitectura personalizada y su licencia no comercial, frente a alternativas con licencias permisivas o con uso comercial permitido.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no es posible evaluar su calidad frente a modelos de tamano similar, lo que dificulta su adopcion en produccion.
- Licencia CC BY-NC 4.0: prohibido el uso comercial sin autorizacion expresa del titular; no apto para productos comerciales.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face y autenticacion para descargar los pesos.
- Requiere `custom_code` (`trust_remote_code=True`): implica ejecutar codigo remoto del autor, con el riesgo de seguridad asociado y posible incompatibilidad con versiones futuras de `transformers`.
- Idiomas limitados a ingles y arabe; cobertura de otros idiomas no garantizada.
- Longitud de contexto no documentada: dificil dimensionar aplicaciones conversacionales multi-turno o de documentos largos sin medirla empiricamente.
- Riesgo de alucinacion: al no haber informacion sobre entrenamiento ni alineacion, no puede evaluarse el grado de fiabilidad.
- Sesgos conocidos: no disponibles, aunque al proceder de un autor sin documentacion publicada sobre el dataset, no puede descartarse sesgo en los datos.
- Adopcion muy baja (4 descargas, 0 likes en el momento de la consulta): sin comunidad que valide su comportamiento ni soporte activo.
- Repositorio de 18,4 GB para un modelo de ~3,6B parametros: sugiere pesos adicionales (posiblemente FP32, checkpoints o archivos auxiliares) que habra que revisar al descargar.

## Enlaces

- Hugging Face: https://huggingface.co/cultureyes-stack/Operator
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
