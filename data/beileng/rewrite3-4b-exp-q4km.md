# beileng/rewrite3-4b-exp-q4km

## Resumen
rewrite3-exp-4B es un modelo especializado de reescritura de texto en chino, desarrollado por el usuario beileng, orientado a eliminar el estilo "AIGC" (texto generado por IA) de novelas web y acercarlo a la prosa humana. Resuelve un problema concreto de la industria editorial china de novelas web: la proliferacion de textos con patrones repetitivos, frases de relleno y exceso de explicaciones que delatan su origen artificial. La version publicada aqui es un GGUF Q4_K_M de aproximadamente 4,33 mil millones de parametros.

El modelo se basa en Qwen3.5-4B, ajustado mediante LoRA SFT y fusionado, con un entrenamiento que incorpora cadena de pensamiento (CoT) nativa entrenada: primero analiza cada frase (detecta patrones de AIGC, gestiona puntuaciones de calidad) y despues produce el texto reescrito. Incorpora un cabezal MTP (multi-token prediction) para decodificacion especulativa dentro del propio archivo de pesos. A diferencia de la generacion anterior (rewrite2-4b), la CoT permite generalizar mejor la longitud de entrada, aceptando varios miles de caracteres en una sola pasada.

Es relevante ahora porque muestra una tendencia creciente: modelos pequenos (4B) altamente especializados en tareas editoriales de nicho, con flujos de trabajo de anotacion y datos sinteticos (teacher models, distilacion de puntuaciones por frase) y despliegue con llama.cpp. La licencia heredada de Qwen3.5 conviene verificarla en el repositorio del autor antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B) con ajuste LoRA SFT fusionado y cabezal MTP embebido |
| Parametros totales | 4.326.350.848 (~4,33B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens recomendados en el ejemplo de llama-server (`-c 8192`); el maximo del autor no se especifica |
| Tipos de cuantizacion | GGUF Q4_K_M (esta publicacion); el autor menciona que existen otras variantes en la serie |
| Idiomas soportados | No disponible (el uso descrito es en chino; la card no enumera idiomas) |
| Licencia | No disponible explicitamente; la card indica "los pesos siguen la licencia de la base Qwen3.5" |
| Formato de pesos | GGUF (quantizacion Q4_K_M); repo de 2,8 GB |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.5-4B como base y se ajusta mediante LoRA SFT seguido de fusion de pesos. La innovacion principal es una cadena de pensamiento entrenada: el modelo analiza cada frase del texto original (clasifica patrones de AIGC, razona sobre la puntuacion de calidad recibida y decide el tipo de edicion), para luego emitir el texto reescrito. Las etiquetas think delimitan el analisis del reescrito (en llama.cpp server se separan en `reasoning_content` y `content`).

El pipeline de datos consistio en: 20.000 novelas web humanas de buena calidad como referencia; clasificacion de mas de 100 tipos de patrones de AIGC; generacion de versiones "degradadas" usando un modelo teacher de texto (deepseek v4.1 flash 1017) para construir pares (bueno, degradado); puntuacion por frase mediante un modelo teacher jevnovel3 27B que asigna probabilidad de "estilo AIGC"; y construccion de cadenas de analisis con gemini 4 argon relacionando frase, tipo de AIGC, puntuacion y texto humano. Para la decodificacion acelerada se anadio un cabezal MTP entrenado por separado e incrustado en el archivo GGUF (block_count=33), con metricas reportadas por el autor de 72,8% top-1 en teacher-forced y 83,7% en accept_proxy.

## Capacidades
- Reescritura de texto narrativo (novela web en chino) con objetivo de reducir marcas de estilo AIGC.
- Analisis de estilo por frase compatible con puntuaciones externas (formato `【0.04】` al final de cada frase; `【NA】` si no hay puntuacion).
- Cadena de pensamiento entrenada para justificar las decisiones de edicion (visible como seccion previa a las etiquetas think).
- Entrada de contexto largo sin trocear manualmente (varios miles de caracteres de una tirada) gracias a la ganancia de generalizacion aportada por la CoT.
- Modo "acortado": por definicion de la version experimental, la salida es igual o mas corta que la entrada (aprox. 0,4-1,0x, mediana en torno a 0,7x).
- Integracion con backend de terceros (https://github.com/bei-leng/rewrite) que aporta localizacion de cuerpo (`locate`), puntuacion por frase JEVnovel, interfaz web, conexion con SillyTavern y API externa.
- Compatible con llama.cpp server (requiere version con soporte Qwen3.5 MTP, p. ej. b11946 o superior) que separa razonamiento y respuesta.

## Casos de uso
- Revision editorial de novelas web: dado un borrador generado por IA y las puntuaciones JEVnovel por frase, el modelo produce una version reescrita con densidad informativa mayor y patrones de estilo AIGC atenuados; suitable para equipos editoriales que reducen el tiempo de correccion humana antes de publicar.
- Pipeline de preprintado automatizado: integrado en un backend como https://github.com/bei-leng/rewrite para reescribir capitulos completos desde la interfaz web, con localizacion automatica del cuerpo y salida por API.
- Roleplay y narrativa interactiva (SillyTavern): el backend mencionado conecta el modelo con tavernas de rol para corregir respuestas generadas por otros LLM y hacerlas sonar menos artificiales.
- Refinado por lotes de textos generados: dado que soporta entradas de varios miles de caracteres y produce salida acortada, encaja en tareas donde el relleno es el problema principal (descripciones, dialogos explicativos, transiciones).
- Evaluacion de calidad de estilo AI con retroalimentacion: el modelo puede emitir el analisis con etiquetas think junto con el texto reescrito, lo que permite usarlo como paso previo a revisiones manuales o para comparar distintas fuentes.
- Niche editorial de generacion de resumen/condensado controlado: al estar entrenado para reducir 0,4-1,0x manteniendo informacion, sirve como condesador de parrafos antes de alimentarlos a otro modelo de mayor contexto.
- Compatibilidad con proyectos legacy: al ser la variante exp, permite reproducir pipelines anteriores del autor que dependan de la arquitectura de rewrite3.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica cuantitativa reportada por el autor es la del cabezal MTP: 72,8% top-1 teacher-forced y 83,7% accept_proxy para la decodificacion especulativa.

## Requisitos de hardware
- VRAM estimada: el autor indica que la cuantizacion Q4_K_M corre comodamente en GPU de 16 GB.
- GPU recomendadas: GPU consumer de 16 GB (p. ej. RTX 4080, RTX 4090, RTX 5060 Ti/5070 Ti de 16 GB); no se especifican modelos profesionales.
- Cabe en GPU consumer: si, en tarjetas de 16 GB con cuantizacion Q4_K_M; en tarjetas de 8-12 GB probablemente sea necesario reducir contexto.
- Opciones de despliegue: llama.cpp server (necesario para activar especificacion MTP: `--spec-type draft-mtp --spec-draft-n-max 3 --jinja -ngl 99 -c 8192`), backend propio del autor (https://github.com/bei-leng/rewrite) y API compatible con endpoints.
- Latencia y throughput: no disponibles. El autor indica que el uso de decodificacion especulativa con MTP mejora la velocidad en tarjetas mas modestas.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite3-exp-4B (Q4_K_M) | ~4,33B | 8192 recomendado | Reescritura de prosa con CoT entrenada | Heredada de Qwen3.5 (no detallada) | GGUF en Hugging Face |
| rewrite2-4b-gguf (autor mismo) | ~4B | Sin CoT; requiere troceado manual | Reescritura de prosa sin CoT | No disponible | GGUF en Hugging Face |
| Qwen3.5-4B (base) | ~4B | Segun configuracion del modelo base | LLM generalista | Segun Qwen3.5 | Disponible como modelo base |
| jev-novel-3-0.8b-fp8 | ~0,8B | No disponible | Puntuador frase a frase (probabilidad AIGC) | No disponible | Hugging Face |

## Limitaciones y advertencias
- El modelo es una version experimental ("exp") congelada; el autor recomienda usar la version estable de rewrite3, que segun el tiene mejor rendimiento.
- Por definicion, la salida es siempre igual o mas corta que la entrada (0,4-1,0x); no es adecuado cuando se necesita ampliar o mantener longitud.
- Esta especializado en texto narrativo en chino; no se documenta soporte para otros idiomas o dominios fuera de novelas web.
- Requiere puntuaciones JEVnovel por frase para rendir bien; si se alimenta todo con `【NA】`, el autor advierte que las decisiones de edicion son mas conservadoras.
- La cadena de pensamiento puede consumir 3.000-4.000 tokens; con `max_tokens` insuficiente se puede devolver solo analisis sin texto reescrito.
- La licencia no aparece declarada de forma explicita en la ficha del modelo; la card remite a la licencia del modelo base Qwen3.5, que debe verificarse antes de uso comercial.
- Las metricas de calidad descritas (efecto sobre estilo AIGC) son apreciaciones narrativas, no benchmarks publicados con valores comparables.
- El pipeline de datos incluye generacion sintetica con modelos teacher (deepseek, jevnovel, gemini), lo que puede introducir sesgos de estilo y artefactos heredados de esos modelos.
- El soporte MTP depende de una version concreta de llama.cpp (b11946 o posterior); versiones anteriores no funcionaran correctamente.

## Enlaces
- Repositorio del modelo en Hugging Face: https://huggingface.co/beileng/rewrite3-exp-q4km
- Backend de reescritura del autor: https://github.com/bei-leng/rewrite
- Generacion anterior (rewrite2-4b-gguf): https://huggingface.co/beileng/rewrite2-4b-gguf
- Puntuador JEVnovel 0.8B: https://huggingface.co/beileng/jev-novel-3-0.8b-fp8
- No se han encontrado papers, demos ni blogs adicionales en la informacion disponible.
