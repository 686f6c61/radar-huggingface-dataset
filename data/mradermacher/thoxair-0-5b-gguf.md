# mradermacher/ThoxAir-0.5B-GGUF

## Resumen

ThoxAir-0.5B-GGUF es el conjunto de cuantizaciones en formato GGUF del modelo Thox-ai/ThoxQwen2.5-0.5B, publicado por el usuario mradermacher. El modelo base es un ajuste fino supervisado (SFT) de Qwen2.5-0.5B, orientado a despliegue local y en dispositivos de borde (edge/on-device) dentro del ecosistema denominado ThoxOS/MeshStack. Con 494.032.768 parametros y una licencia Apache 2.0, se posiciona como una opcion ligera para inferencia en CPU o GPU de gama baja.

El repositorio ofrece cuantizaciones estaticas que van desde Q2_K (0,4 GB) hasta f16 (1,1 GB), lo que permite ejecutar el modelo en entornos con menos de 1 GB de memoria disponible. El modelo esta etiquetado como compatible con Ollama y con endpoints compatibles, y su idioma declarado es unicamente el ingles. Su relevancia actual radica en la proliferacion de asistentes locales y agentes de borde que requieren modelos de menos de 1.000 millones de parametros con licencia permisiva.

Al tratarse de una cuantizacion de terceros, la model card no documenta detalles de arquitectura, datos de entrenamiento ni resultados de benchmarks; toda la informacion disponible proviene de los metadatos del Hub y de la model card del cuantizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-0.5B; detalles no disponibles) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Thox-ai/ThoxQwen2.5-0.5B, un ajuste fino supervisado (SFT) sobre Qwen2.5-0.5B, segun indican las etiquetas `base_model`, `sft` y `merged`. La model card del cuantizador no detalla la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El dataset referenciado es Thox-ai/thox-factory-sft-v5.

La cuantizacion la realiza mradermacher mediante su pipeline habitual de conversion desde Hugging Face a GGUF, con cuantizaciones estaticas (no se ofrecen cuantizaciones ponderadas/imatrix en el momento de la publicacion). El repositorio ocupa 5,4 GB en total, repartidos entre los distintos archivos GGUF.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `conversational`).
- Ajuste fino supervisado (SFT) orientado a instrucciones, segun las etiquetas del modelo.
- Compatibilidad con Ollama y con endpoints compatibles (etiquetas `ollama`, `endpoints_compatible`).
- Disenado para despliegue local-first y en dispositivos de borde (`on-device`, `edge`, `local-first`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles; solo ingles declarado.

## Casos de uso

- Asistentes locales en dispositivos de borde: con cuantizaciones Q4_K_S o Q4_K_M de unos 0,5 GB, el modelo puede ejecutarse en Raspberry Pi, moviles o portatiles sin GPU dedicada para tareas de chat y autocompletado.
- Clasificacion y enrutamiento de texto en pipelines ligeros: su tamano permite usarlo como clasificador o generador de etiquetas en flujos de procesamiento por lotes donde el coste por inferencia es critico.
- Prototipado rapido con Ollama: la compatibilidad declarada con Ollama facilita levantar un endpoint local en minutos para pruebas de concepto de aplicaciones conversacionales.
- Generacion de respuestas en sistemas embebidos con MeshStack/ThoxOS: las etiquetas del modelo indican integracion prevista en el ecosistema Thox, util para asistentes de dispositivo sin conexion.
- Filtrado y resumen de textos cortos en ingles: adecuado para resumir mensajes, correos o notas en aplicaciones de productividad locales donde no se quiere enviar datos a la nube.
- Educacion y experimentacion: modelo de menos de 500 millones de parametros con licencia Apache 2.0, util para ensenar tecnicas de cuantizacion, despliegue GGUF y evaluacion de modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,4 GB (Q2_K/Q3_K_S) y 0,6 GB (Q8_0) para los pesos; anadir margen para el contexto KV (dependiente de la longitud de contexto, no disponible).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 3050, RTX 4090, etc.) y en CPU con 1-2 GB de RAM libre.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta explicita), y cualquier runtime compatible con GGUF (LM Studio, kobold.cpp, etc.). vLLM y TGI no estan confirmados para este formato en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThoxAir-0.5B-GGUF | 494 M | No disponible | Apache 2.0 | GGUF | Cuantizacion de ThoxQwen2.5-0.5B, solo ingles |
| Qwen2.5-0.5B | ~494 M | 32.768 (segun documentacion publica de Qwen2.5) | Apache 2.0 | safetensors/GGUF | Modelo base de referencia, multilingue |
| SmolLM2-360M | ~360 M | No disponible en esta ficha | Apache 2.0 | safetensors/GGUF | Alternativa ligera para edge |

Nota: los datos de Qwen2.5-0.5B y SmolLM2-360M provienen de conocimiento general y no de la informacion proporcionada en esta busqueda; verificar antes de usar en produccion.

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- Al ser un modelo de ~0,5B de parametros, la tasa de alucinacion y los errores de razonamiento son previsiblemente altos en tareas complejas.
- No hay benchmarks publicados que permitan validar la calidad del ajuste SFT frente al Qwen2.5-0.5B original.
- La model card del cuantizador no documenta sesgos conocidos, datos de entrenamiento ni evaluaciones de seguridad.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; se recomienda Q4_K_M o superior para uso en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de SFT deben verificarse por separado para confirmar compatibilidad de licencias.
- El repositorio pertenece a un cuantizador de terceros (mradermacher), no al autor original del modelo; para soporte o actualizaciones, consultar el modelo base Thox-ai/ThoxQwen2.5-0.5B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/ThoxAir-0.5B-GGUF
- Modelo base: https://huggingface.co/Thox-ai/ThoxQwen2.5-0.5B
- Dataset de SFT: https://huggingface.co/datasets/Thox-ai/thox-factory-sft-v5
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#ThoxAir-0.5B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
