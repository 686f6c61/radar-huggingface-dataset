# EncryptidSystems/hodge-5.2

## Resumen

Hodge-5.2 es un modelo de lenguaje causal de tipo MoE (mezcla de expertos) publicado por EncryptidSystems en Hugging Face bajo el identificador `EncryptidSystems/hodge-5.2`. Se distribuye con la librería propietaria `hodge` y el pipeline `text-generation`, orientado a generación de texto y conversación. El repositorio ocupa 9,6 GB y contiene los pesos en formato `hodge-5.2.bnz.ternary.safetensors`, junto con cuatro cabezales de capacidad (`cap.gob`, `reasoning.gob`, `math.gob` y `code.gob`) y sus embeddings asociados en BF16.

La arquitectura declarada en la model card es un `HodgeForCausalLM` con embeddings atados (tied embeddings), 42 capas, dimensión oculta de 2560, dimensión intermedia de 6912, 20 cabezales de atención y 5 cabezales key-value (GQA), 128 expertos locales con 4 expertos activos por token, vocabulario de 563.206 tokens y una ventana de contexto de 4096 tokens. La función de activación es `relu2`.

Es relevante porque combina un MoE de grano fino (128 expertos, 4 activos) con pesos ternarios y un esquema de cabezales de capacidad separados por dominio (razonamiento, matemáticas, código y una capacidad general), lo que sugiere un diseño orientado a enrutado por tarea con huella de memoria reducida. La información pública disponible es muy escasa: no hay licencia, idiomas, benchmarks ni datos de entrenamiento declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HodgeForCausalLM (transformer causal con MoE, embeddings atados, activación relu2) |
| Parametros totales | no disponible (no declarados; 42 capas, hidden 2560, intermediate 6912, vocab 563206) |
| Parametros activos | no disponible (MoE con 128 expertos locales y 4 expertos por token) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | pesos ternarios (`ternary.safetensors`); embeddings en BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`hodge-5.2.bnz.ternary.safetensors`), más ficheros `.gob` para cabezales y embeddings `.safetensors` en BF16 |

## Arquitectura y entrenamiento

El modelo es un transformer causal con atención de tipo GQA (20 cabezales de consulta y 5 cabezales key-value, ratio 4:1), 42 capas, dimensión oculta 2560 y dimensión intermedia 6912. Incorpora una capa MoE con 128 expertos locales y 4 expertos activos por token, lo que implica un factor de activación de 4/128 sobre el total de expertos. La activación es `relu2` (ReLU al cuadrado), una elección poco habitual frente a SiLU/SwiGLU. Los embeddings de entrada y salida están atados (tied embeddings) y el vocabulario es de 563.206 tokens.

El repositorio no incluye el paquete completo `hodge-5.2.bnz`, los directorios de shards de expertos, la mezcla `e4b` ni la copia `.before-tail`. Los pesos publicados son ternarios, lo que reduce el tamaño del checkpoint a 9,6 GB. Se incluyen cuatro cabezales lineales de capacidad (`ocs-cap/1`) con sus embeddings: `cap.gob` (clases fact, command, talk, cyber, causal), `reasoning.gob` (fact, command, talk, reasoning), `math.gob` (fact, command, talk, math) y `code.gob` (fact, command, talk, code). Cada embedding es `model.embed_tokens.weight` en BF16 con forma 563206×2560. La model card indica que `math.gob` y `code.gob` se ajustaron sobre una muestra corta de preguntas. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional y causal en el pipeline `text-generation`.
- Enrutado por capacidad mediante cabezales lineales separados para razonamiento, matemáticas y código, además de un cabezal general con clase `cyber` y `causal`.
- Clasificación de intención en cinco o cuatro clases según el cabezal (`fact`, `command`, `talk`, más la clase específica del dominio).
- Ventana de contexto de 4096 tokens, adecuada para conversaciones multi-turno de longitud moderada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; existe un cabezal `reasoning` pero no se documenta su uso en bucles de agente.
- Capacidades multilingües: no disponibles; no se declaran idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Clasificación de intención en asistentes conversacionales: los cabezales `cap.gob` y `reasoning.gob` permiten etiquetar cada turno como `fact`, `command`, `talk` o la clase de dominio, lo que facilita enrutar la petición a un flujo u otro sin un modelo auxiliar.
- Enrutado de consultas técnicas: el cabezal `code.gob` separa peticiones de código del resto, útil para dirigir consultas a un pipeline de generación de código especializado.
- Resolución de problemas matemáticos acotados: el cabezal `math.gob` y la ventana de 4096 tokens permiten plantear ejercicios de pocos pasos y clasificar la consulta antes de responder.
- Moderación y detección de contenido ciber: la clase `cyber` del cabezal general puede emplearse como primera capa de filtrado en plataformas que reciben consultas potencialmente sensibles.
- Despliegue en entornos con memoria limitada: los pesos ternarios (9,6 GB de repositorio) reducen la huella frente a un checkpoint BF16 equivalente, lo que facilita la inferencia en GPU de gama media si el runtime `hodge` lo soporta.
- Investigación sobre MoE de grano fino: con 128 expertos y 4 activos por token, el modelo sirve para estudiar enrutado disperso y el efecto de la activación `relu2` en modelos causales.
- Prototipado de conversación multi-turno: con 4096 tokens de contexto se pueden mantener diálogos de varias interacciones en entornos de prueba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 9,6 GB con pesos ternarios; a falta de datos de parámetros totales, la VRAM real depende del runtime `hodge` y de si los expertos se cargan completos o por shards. No disponible un valor exacto.
- GPU recomendadas: no disponible; no se documentan requisitos ni pruebas en A100, H100 o RTX 4090.
- Cabe en consumer GPU: no confirmado; el tamaño del checkpoint (9,6 GB) es compatible con GPUs de 16 GB o más si el runtime lo permite, pero no hay verificación publicada.
- Opciones de despliegue: la model card declara la librería `hodge`; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI. El formato ternario y los ficheros `.gob` sugieren dependencia del runtime propietario.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría (MoE ternario con cabezales de capacidad) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican términos de uso comercial, por lo que el despliegue en producción requiere contactar con el autor.
- Idiomas no declarados: se desconoce si el modelo soporta castellano u otros idiomas distintos del inglés.
- Riesgo de alucinación: no evaluado; no hay benchmarks ni evaluaciones de fidelidad.
- Contexto limitado a 4096 tokens, inferior a los 32k-128k habituales en modelos actuales de su categoría.
- El repositorio está incompleto: faltan el paquete `hodge-5.2.bnz`, los shards de expertos, la mezcla `e4b` y la copia `.before-tail`, lo que puede impedir la carga directa de los pesos.
- Los cabezales `math.gob` y `code.gob` se ajustaron sobre una muestra corta de preguntas, según la propia model card, lo que limita su fiabilidad fuera de ese dominio.
- Dependencia de la librería `hodge`, sin documentación pública de compatibilidad con herramientas estándar (transformers, vLLM, llama.cpp).
- Sin descargas ni likes significativos (66 descargas, 0 likes) y sin histórico de benchmarks: madurez y soporte comunitario no verificables.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/EncryptidSystems/hodge-5.2
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
