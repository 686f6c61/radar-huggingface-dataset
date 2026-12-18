# naiss-se/ting-saga-0.4b-v1

## Resumen

`naiss-se/ting-saga-0.4b-v1` es la capa Tier 0 de Ting, una cascada de decisión calibrada para sueco desarrollada por NAISS y Renaissance Labs. No es un modelo generativo, sino un clasificador ligero construido sobre el codificador de embeddings `naiss-se/sv-embed-saga-v2`: tres cabezas de clasificación entrenadas con semillas distintas (42, 43 y 44) que suman unos 38 MB en total y puntúan casos del sector público sueco en milisegundos.

Su función dentro de la cascada es resolver directamente los casos de alta confianza y escalar los inciertos (probabilidad inferior a 0,84) a modelos mayores: Tier 1 (`ting-qwen35-4b-v1`, 4B) y Tier 2 (`ting-gemma4-31b-v1`, 31B). La relevancia está en el enfoque de predicción selectiva con calibración conformal: con una cobertura del 50,7 % en Tier 0 mantiene una precisión del 93,53 %, lo que permite enrutar la mitad del tráfico a un modelo de coste mínimo sin degradar la calidad de las decisiones.

El modelo está orientado exclusivamente al sueco, se publica bajo licencia Apache 2.0 y fue entrenado en el superordenador Berzelius de la Universidad de Linköping con financiación de la Knut and Alice Wallenberg Foundation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de 3 cabezas sobre codificador de embeddings sueco (bi-encoder `sv-embed-saga-v2`) |
| Parametros totales | No disponible (las cabezas suman ~38 MB en total; el backbone se referencia por separado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos PyTorch `.pt`) |
| Idiomas soportados | Sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`: `head_seed42.pt`, `head_seed43.pt`, `head_seed44.pt`) |

## Arquitectura y entrenamiento

El modelo es un ensamblado de clasificación de tres semillas montado sobre el codificador `naiss-se/sv-embed-saga-v2`, un bi-encoder denso para sueco entrenado con corpus abiertos nórdicos y CC0. Cada semilla produce una cabeza calibrada que puntúa el caso entrante; la salida se calibra por temperatura (T = 0,90) y se compara con un umbral conformal τ₉₅ = 0,84 para decidir si el caso se resuelve en Tier 0 o se escala a Tier 1 o Tier 2.

El entrenamiento y la calibración usan el dataset `naiss-se/svenska-rl` (etiquetas deterministas de verificador sueco más calibración ECE con escalado de temperatura) y `KeTuTu/swedish-grammaticality-pairs` para la calibración de gramaticalidad. Todos los datos son de licencia abierta o de dominio público sueco (CC0 / PSI); se excluyeron libros con copyright, sentencias judiciales suecas (`COURTS`), decisiones del Defensor del Pueblo (`jo_tillsyn`) y todos los benchmarks de evaluación. El componente diferencial es la predicción selectiva con umbral conformal: en lugar de forzar una etiqueta, el modelo declara incertidumbre y delega.

## Capacidades

- Clasificación de texto en sueco para casos del sector público, con puntuación de confianza calibrada.
- Predicción selectiva: resuelve casos de alta confianza y marca los inciertos para escalado en cascada.
- Calibración conformal con umbral τ₉₅ = 0,84 y ECE de 0,0287 en el conjunto de validación.
- Enrutamiento de 3 niveles mediante `cascade_router.py` (Tier 0 → Tier 1 → Tier 2).
- Inferencia de baja latencia (milisegundos por caso) sobre CPU o GPU modesta.
- No es un modelo generativo: no produce texto libre, no hace tool calling ni razonamiento multi-paso.
- Sin capacidades de visión, audio ni modo de pensamiento.

## Casos de uso

- Triaje de solicitudes de ciudadanos en administración pública sueca: el modelo clasifica y puntúa cada caso en milisegundos; los casos con probabilidad ≥ 0,84 se resuelven automáticamente y el resto se enruta a un modelo mayor, reduciendo coste de inferencia a la mitad del volumen.
- Enrutamiento de tickets en atención al ciudadano: como primera capa de una cascada, decide qué consultas requieren revisión humana o modelo de mayor capacidad según la confianza calibrada.
- Moderación y clasificación de contenido en plataformas en sueco: aplica umbrales conformales para garantizar una tasa de error acotada antes de escalar casos ambiguos.
- Filtrado previo en pipelines de RAG: descarta o prioriza documentos y consultas antes de invocar un LLM, aprovechando su latencia de milisegundos.
- Control de calidad en procesos de verificación documental: las etiquetas deterministas del verificador sueco y la calibración ECE permiten auditar la fiabilidad de las decisiones automáticas.
- Evaluación de gramaticalidad y calidad lingüística en sueco: el componente `swedish-grammaticality-pairs` calibra juicios de pares mínimos, útil en corrección o validación de textos.
- Despliegue en entornos con recursos limitados: al pesar ~38 MB en cabezas y usar un backbone de embeddings, cabe en CPU y permite servir en infraestructura municipal sin GPU dedicada.

## Benchmarks y rendimiento

Resultados de calibración y predicción selectiva en held-out (N = 5.949):

| Metrica | Valor |
|---|---:|
| Backbone | `naiss-se/sv-embed-saga-v2` |
| Precision held-out (todos los casos) | 79,16 % |
| Expected Calibration Error (ECE) | 0,0287 |
| Temperatura (T) | 0,90 |
| Umbral conformal (τ₉₅) | 0,84 |
| Cobertura selectiva (resueltos en Tier 0) | 50,7 % |
| Precision selectiva (resueltos en Tier 0) | 93,53 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; el modelo es un clasificador y no un LLM generativo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; las cabezas suman ~38 MB y el backbone de embeddings es de tamaño reducido, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; también funciona en CPU.
- Cabe en GPU consumer: sí, en cualquier RTX o incluso en CPU, dado el tamaño del backbone y de las cabezas.
- Opciones de despliegue: inferencia PyTorch con `tier0_embed_head.py` y `cascade_router.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplica a un clasificador de este tipo).
- Latencia y throughput: el autor indica "milisegundos" por caso; no se publican cifras concretas de throughput.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros clasificadores en la información disponible. Como referencia interna de la propia cascada Ting:

| Modelo | Rol | Tamano | Licencia |
|---|---|---|---|
| `naiss-se/ting-saga-0.4b-v1` | Tier 0, router calibrado | Cabezas ~38 MB sobre backbone de embeddings | Apache 2.0 |
| `naiss-se/ting-qwen35-4b-v1` | Tier 1, juez de decisiones | 4B | Apache 2.0 |
| `naiss-se/ting-gemma4-31b-v1` | Tier 2, juez de decisiones y motivación | 31B | Gemma |

El Tier 0 se distingue por su coste mínimo y su papel de filtro: resuelve el 50,7 % de los casos con un 93,53 % de precisión antes de invocar los modelos mayores.

## Limitaciones y advertencias

- Solo soporta sueco; no hay capacidades multilingües documentadas.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.
- La precisión global (79,16 %) es inferior a la selectiva (93,53 %); fuera del umbral conformal las decisiones son poco fiables y deben escalarse.
- La cobertura en Tier 0 es del 50,7 %: aproximadamente la mitad de los casos requieren Tier 1 o Tier 2, con el coste asociado.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en casos límite; el umbral conformal acota este riesgo a la tasa objetivo.
- Restricciones de licencia: Apache 2.0 permite uso comercial; el backbone `sv-embed-saga-v2` también es Apache 2.0. Los datasets de entrenamiento son CC0, Apache 2.0 y CC-BY-4.0 (este último requiere atribución).
- El repositorio figura con 0,0 GB y 0 descargas en el momento de la consulta; verificar la disponibilidad real de los artefactos antes de integrarlo en producción.
- El modelo depende de la disponibilidad de los modelos Tier 1 y Tier 2 para completar la cascada; un fallo en esos niveles deja casos sin resolver.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/ting-saga-0.4b-v1
- Backbone: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Tier 1: https://huggingface.co/naiss-se/ting-qwen35-4b-v1
- Tier 2: https://huggingface.co/naiss-se/ting-gemma4-31b-v1
- Dataset de entrenamiento y calibración: https://huggingface.co/datasets/naiss-se/svenska-rl
- Dataset de gramaticalidad: https://huggingface.co/datasets/KeTuTu/swedish-grammaticality-pairs
- LLM insignia Hemma: https://huggingface.co/naiss-se/hemma-qwen4-35b-a3b-v0.5
- LLM compacto Hemma: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.5
- LLM soberano Hemma: https://huggingface.co/naiss-se/hemma-prelude-9b-v0.4
