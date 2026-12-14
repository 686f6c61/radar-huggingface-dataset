# mertkayacs/Karar-4B

## Resumen

Karar-4B es un modelo de lenguaje de 4B parámetros especializado en clasificación de texto y toma de decisiones con probabilidades calibradas, desarrollado por Eschatia Labs (autor en Hugging Face: mertkayacs). Está construido como un fine-tuning de `internlm/Intern-Decision-4B` y se orienta a un caso de uso muy concreto: recibir una situación, una pregunta y un conjunto de opciones, y devolver una decisión con puntuaciones de confianza calibradas, además de capacidades de abstención y razonamiento opcional.

El modelo destaca por su enfoque en incertidumbre y calibración (conformal prediction, Brier score de 0,058) y por su orientación a despliegue local: la build Q4_K_M ocupa 2,71 GB y requiere unos 3,03 GB de RAM en contexto de 4k. Está pensado para turco (tr) e inglés (en), con énfasis en turco como idioma principal de operación. Su licencia Apache-2.0 y su tamaño lo hacen adecuado para enrutamiento, triaje y clasificación en entornos on-device o de baja latencia.

La relevancia actual radica en la creciente demanda de modelos pequeños y locales que no solo generen texto, sino que tomen decisiones fiables y cuantificables, con probabilidades utilizables directamente en sistemas de enrutamiento y automatización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de internlm/Intern-Decision-4B; tag qwen3_5) |
| Parametros totales | 4B (según model card; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (se menciona contexto de 4k en pruebas de RAM) |
| Tipos de cuantizacion | Q4_K_M (GGUF); pesos full-precision en safetensors |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (builds separadas) |

## Arquitectura y entrenamiento

Karar-4B es un fine-tuning de `internlm/Intern-Decision-4B`, un modelo de 4B parámetros. Los tags del repositorio incluyen `qwen3_5`, lo que sugiere que la base subyacente emplea una arquitectura de la familia Qwen 3.5, aunque la model card no detalla la arquitectura interna ni el número de capas o cabezas de atención. El modelo está especializado en un formato de "decision-token": recibe un estado (texto de situación), preguntas con opciones y criterios, y produce una etiqueta de decisión junto con probabilidades calibradas.

El entrenamiento se realizó sobre el dataset `mertkayacs/jevalt-data` (también referenciado como `eschatialabs/jevalt-data`), orientado a decisiones en turco e inglés. La model card no especifica el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable es el sistema de calibración de probabilidades y conformal prediction, que permite obtener puntuaciones de confianza fiables y una opción de abstención (`abstain: true`) cuando el modelo no tiene suficiente certeza. El servidor JevAlt añade la API de decisiones y la calibración correspondiente sobre la salida del modelo.

## Capacidades

- Clasificación de texto y toma de decisiones entre opciones con probabilidades calibradas.
- Preguntas de tipo choice, yes/no, puntuaciones ordenadas y opción `unknown` con abstención.
- Razonamiento opcional (modo `reasoning` activable o desactivable).
- Enrutamiento y triaje de tickets o mensajes hacia equipos o categorías.
- Detección de instrucciones inyectadas (planted instruction flips) con cierta robustez.
- Capacidades multilingües limitadas a turco e inglés.
- Integración con tooling local: servidor JevAlt, Ollama, LM Studio, Docker Hub, ModelScope y Kaggle.
- Soporte de formato de decisión estructurado (estado + preguntas + criterios).

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y un conjunto de equipos (facturación, soporte técnico, ventas, cuenta) y devuelve la categoría con probabilidad calibrada, lo que permite automatizar la asignación con umbrales de confianza.
- Triaje de incidencias críticas: con preguntas yes/no y opciones ordenadas, clasifica la severidad de una incidencia (por ejemplo, "Kritik" con 83,7% en el ejemplo registrado) para priorizar colas de atención.
- Clasificación de leads comerciales: evalúa mensajes entrantes y decide si un lead es "Sıcak" (caliente) u otra categoría, con puntuaciones utilizables para scoring.
- Validación de solicitudes de devolución: responde preguntas yes/no sobre si una solicitud cumple una ventana de devolución (por ejemplo, 14 días, con 97,0% de confianza en el ejemplo).
- Detección de phishing y correos maliciosos: identifica correos con instrucciones inyectadas y los clasifica como "Karantina" (cuarentena) con probabilidad asociada.
- Detección de información faltante: cuando un mensaje no contiene un dato necesario (por ejemplo, una reserva de hotel sin detalle de reserva), el modelo devuelve "bilinmiyor" (desconocido) o se abstiene, evitando decisiones erróneas.
- Despliegue on-device en aplicaciones locales: con la build Q4_K_M (2,71 GB) y ~3 GB de RAM, puede ejecutarse en portátiles y equipos sin GPU dedicada para clasificación en tiempo real.

## Benchmarks y rendimiento

| Metrica | Karar-4B | Kev-4B (comparativa del autor) |
|---|---|---|
| Precision en decisiones turcas held-out | 96,8% | 87,1% |
| Brier score | 0,058 | 0,214 |
| Planted instruction flips | 19,0% | 36,0% |
| Live test (4 oct 2026) | 113/130 | no disponible |

Los datos provienen de la model card del autor. El conjunto de test procede del mismo pipeline de datos que el de entrenamiento, lo que el propio autor señala como caveat.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~3,03 GB de RAM en pico con la build Q4_K_M a contexto de 4k (dato del autor).
- Tamaño en disco: 2,71 GB para el archivo Q4_K_M; 9,4 GB para el repositorio de pesos full-precision en safetensors.
- GPU recomendadas: no se especifican GPU concretas; por tamaño (4B) cabe en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPUs de datacenter (A100, H100) con holgura.
- Cabe en consumer GPU: sí, con cuantización Q4_K_M; también en CPU con ~3 GB de RAM.
- Opciones de despliegue: llama.cpp (vía servidor JevAlt), Ollama (`ollama run mertkayacs/karar-4b`), LM Studio, Docker Hub, backend Transformers de JevAlt, ModelScope y Kaggle.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (held-out turco) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Karar-4B | 4B | no disponible (4k en pruebas) | 96,8% accuracy, Brier 0,058 | Apache-2.0 | HF, Ollama, LM Studio, Docker Hub, ModelScope, Kaggle |
| Kev-4B | no disponible | no disponible | 87,1% accuracy, Brier 0,214 | no disponible | no disponible |
| Intern-Decision-4B (base) | 4B | no disponible | no disponible | no disponible | Hugging Face (internlm) |

No se dispone de datos de benchmarks de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de test procede del mismo pipeline de datos que el de entrenamiento, lo que puede inflar las métricas de precisión respecto a datos reales fuera de distribución.
- Los "planted instruction flips" del 19,0% indican que el modelo aún puede ser manipulado por instrucciones inyectadas en el texto de entrada en una parte significativa de los casos.
- Soporte lingüístico limitado a turco e inglés; no se garantiza rendimiento en otros idiomas.
- La model card indica que la situación, la pregunta y las opciones deben escribirse en turco para el uso previsto.
- El recuento de parámetros no está verificado por la plataforma.
- No se detallan sesgos conocidos ni datos de composición del dataset de entrenamiento.
- El uso comercial está permitido por la licencia Apache-2.0, pero conviene revisar las condiciones de los modelos base y datasets asociados.
- Para producción, la calibración de probabilidades depende del servidor JevAlt; usar el modelo directamente con Transformers requiere preservar el formato de decision-token y la calibración.

## Enlaces

- Hugging Face: https://huggingface.co/mertkayacs/Karar-4B
- Builds GGUF: https://huggingface.co/eschatialabs/Karar-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/eschatialabs/jevalt-data
- Resultados de benchmark: https://huggingface.co/datasets/eschatialabs/jevalt-bench
- Página del proyecto Karar-4B: https://jevalt.mertkayacs.com/models/karar-4b/
- Repositorio GitHub JevAlt: https://github.com/mertkayacs/jevalt
- Evaluador JevOss: https://github.com/mertkayacs/jevoss
- Página de benchmarks: https://eschatialabs.com/benchmarks/jevalt-bench/
- Demo Emberwick: https://emberwick.mertkayacs.com
- Ollama: https://ollama.com/mertkayacs/karar-4b
- LM Studio: https://lmstudio.ai/mertkayaai/karar-4b
- Docker Hub: https://hub.docker.com/r/mertkayacs/karar-4b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Karar-4B
- Kaggle: https://www.kaggle.com/models/mertilovski/jevalt
- Guía de ejecución local: https://github.com/mertkayacs/jevalt/blob/main/docs/local.md
