# dxn10day/qwan-1-0.3B

## Resumen

Qwan 1 (0.3B) es un modelo de lenguaje de pequeno tamano desarrollado por dxn10day bajo el nombre de arquitectura Quantelix Qwan. Se presenta como un experimento orientado a maximizar la "inteligencia por parametro", es decir, obtener la mayor capacidad posible con el menor numero de parametros. El checkpoint publicado (`qwan-1-0.3B-step50.gguf`) corresponde al paso 50 de un entrenamiento de aproximadamente una hora, por lo que se trata de un artefacto experimental y no de un asistente utilizable en produccion.

La arquitectura es un transformer con un unico bloque compartido que se repite 32 veces (profundidad virtual) mediante adaptadores de paso `gamma`/`beta`, complementado con cabezas de prediccion multi-token (t+1 a t+4) y un tokenizador BPE propio con fallback a bytes y vocabulario de 16.384 entradas. El modelo declara unos 301M de parametros segun la model card, aunque el recuento real de safetensors asciende a 423.692.465.

Su relevancia actual es limitada: es un snapshot temprano con cero descargas y cero likes, destinado a validar una arquitectura novedosa (looped transformer con MTP y EWC) mas que a ofrecer capacidades practicas. El formato GGUF es personalizado y no carga en `llama.cpp` ni Ollama estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloque compartido repetido 32 veces (looped transformer) + cabezas Multi-Token Prediction (t+1..t+4) |
| Parametros totales | 423.692.465 (recuento safetensors); la model card declara ~301M para `qwan-1.0` |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos FP16/FP32, pesos ternarios/binarios empaquetados (segun model card); no se detallan variantes GGUF estandar |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 personalizado (incluye tokenizador embebido, imatrix stats, EWC anchors y replay buffer) |

## Arquitectura y entrenamiento

El modelo emplea una variante de transformer con un unico bloque compartido que se aplica 32 veces en profundidad virtual, con adaptadores de paso `gamma`/`beta` por iteracion. Incorpora cabezas de prediccion multi-token que predicen hasta cuatro tokens futuros (t+1 a t+4), una tecnica que puede mejorar la eficiencia de entrenamiento y la coherencia local. El tokenizador es un BPE propio con fallback a bytes y vocabulario de 16.384 tokens. Los embeddings de entrada y salida estan atados (tied embeddings).

El entrenamiento se realizo sobre un corpus compacto y deduplicado de aproximadamente 82.000 documentos y 12,5 millones de tokens, compuesto por matematicas verificadas, logica, codigo, sistemas/ML e ingles fluido, generado y verificado por un enjambre de agentes. Se utilizaron anclaje EWC (Elastic Weight Consolidation) y experience replay, lo que sugiere un enfoque de aprendizaje continuo para evitar olvido catastrofico. El checkpoint publicado corresponde al paso 50 de una ejecucion de aproximadamente una hora.

## Capacidades

- Generacion de texto en ingles, con foco declarado en matematicas, logica, codigo y sistemas/ML.
- Prediccion multi-token (hasta t+4), que puede acelerar la decodificacion en implementaciones compatibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: modo thinking, vision o audio no disponibles.
- Al ser un checkpoint en el paso 50 de un entrenamiento de una hora, no se garantiza ninguna capacidad funcional estable.

## Casos de uso

- Investigacion de arquitecturas looped transformer: el modelo sirve como referencia reproducible para estudiar el efecto de la profundidad virtual y los adaptadores `gamma`/`beta` en modelos de menos de 500M de parametros.
- Experimentacion con Multi-Token Prediction: permite evaluar el impacto de cabezas t+1..t+4 en la calidad y velocidad de decodificacion en un modelo pequeno.
- Estudio de aprendizaje continuo: la inclusion de EWC y experience replay lo convierte en un banco de pruebas para tecnicas anti-olvido catastrofico.
- Pruebas de tokenizadores BPE con fallback a bytes: util para comparar el comportamiento de un vocabulario de 16.384 entradas frente a tokenizadores estandar en corpus tecnicos.
- Desarrollo de herramientas de carga GGUF personalizadas: dado que `llama.cpp` y Ollama no lo soportan, sirve para validar parsers e implementaciones de GGUF v3 extendido.
- Docencia y divulgacion: como ejemplo minimalista de pipeline completo (datos, entrenamiento, empaquetado GGUF) para explicar el ciclo de vida de un SLM.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni ninguna tarea que requiera fiabilidad, dado su estado experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 (pesos de ~0,85 GB para 423M parametros); en cuantizaciones ternarias/binarias empaquetadas, considerablemente menos.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) es suficiente; tambien cabe en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en Raspberry Pi / CPU.
- Opciones de despliegue: `llama.cpp`, Ollama y TGI **no** cargan el modelo por su arquitectura y formato GGUF personalizados; se requiere una implementacion propia o el codigo del autor (no publicado en la informacion disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwan 1 (0.3B) | 423M (declara ~301M) | no disponible | Apache 2.0 | GGUF personalizado, no compatible con llama.cpp | Experimental, paso 50 |
| Qwen2.5-0.5B | 494M | 32.768 tokens | Apache 2.0 | safetensors, GGUF, ampliamente soportado | Modelo consolidado, multilingue |
| SmolLM2-360M | 362M | 8.192 tokens | Apache 2.0 | safetensors, GGUF, soportado en llama.cpp | Entrenado con ~4T tokens |
| TinyLlama-1.1B | 1.1B | 2.048 tokens | Apache 2.0 | safetensors, GGUF, muy soportado | Entrenado con 3T tokens |

La comparativa se ofrece como referencia de categoria (SLM de menos de 1B); no se dispone de datos de rendimiento de Qwan 1 para contrastar calidad.

## Limitaciones y advertencias

- Checkpoint extremadamente temprano (paso 50 de un entrenamiento de ~1 hora); no es un asistente funcional.
- Corpus de entrenamiento muy reducido (~12,5M tokens), lo que limita severamente la cobertura linguistica y de conocimiento.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Riesgo elevado de alucinacion y respuestas incoherentes por el escaso entrenamiento.
- Arquitectura y formato GGUF personalizados: no carga en herramientas estandar como `llama.cpp`, Ollama o TGI, lo que complica su adopcion.
- No se han publicado benchmarks, evaluaciones de sesgo ni analisis de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental desaconseja cualquier despliegue en produccion.
- Longitud de contexto no especificada; no se debe asumir ninguna ventana concreta.
- Cero descargas y cero likes en Hugging Face: sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/dxn10day/qwan-1-0.3B
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada.
