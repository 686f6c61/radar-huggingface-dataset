# enscanipek/ANKA-Bilge-9B-M0

## Resumen

ANKA-Bilge-9B-M0 es un adaptador LoRA de investigación publicado por enscanipek sobre el modelo base BILGEM-AI/Bilge-9B-base, un modelo de 9.000 millones de parámetros de la familia Qwen3 orientado a turco. El adaptador contiene 47.185.920 parámetros entrenables almacenados en FP32 (180,06 MiB en 504 tensores) y se distribuye como repositorio PEFT de 0,4 GB. Su propósito no es el despliegue productivo, sino servir como punto de partida reproducible en un estudio sobre colapso de modelos por entrenamiento recursivo con texto sintético.

M0 se ajustó sobre 20.000 documentos del corpus Turkish Wiki-40B y alcanza una perplejidad de validación de 18,90 (NLL medio de 2,9393) sobre texto humano. En el diseño experimental, M0 inicializa todos los estudiantes posteriores (Collapse y Guard, generaciones M1 a M3), genera el primer conjunto de objetivos sintéticos y actúa como profesor congelado para la variante Guard. Es relevante ahora porque ofrece una referencia abierta y trazable para medir deriva de perplejidad y repetición en cadenas de destilación recursiva.

El modelo solo soporta continuación de texto en turco: no es un modelo de chat ni está alineado con instrucciones. La revisión R1 corrigió un error de decodificación de texto de una ejecución anterior, por lo que los artefactos R1 deben usarse de forma conjunta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de la familia Qwen3 con adaptador LoRA (PEFT) sobre BILGEM-AI/Bilge-9B-base |
| Parametros totales | Modelo base de 9B (nombre Bilge-9B); adaptador de 47.185.920 parametros |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (adaptador en FP32; el base se cita como FP16 para fusion) |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (etiqueta `license: other`) |
| Formato de pesos | safetensors (adaptador LoRA PEFT, 504 tensores en FP32); requiere fusion con el base FP16 |
| Libreria | peft |
| Tamano del repo | 0,4 GB |
| Descargas / likes | 37 descargas, 0 likes |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Bilge-9B, un transformer causal de 9.000 millones de parámetros de la familia Qwen3. El entrenamiento de M0 consistió en adaptación supervisada con LoRA sobre 20.000 documentos del dataset google/wiki40b en turco, con objetivos de texto humano, hasta alcanzar una perplejidad de validación de 18,90 y un NLL medio de 2,9393 medidos sobre un panel de validación humano. El autor indica explícitamente que no se midió la mejora respecto al base sin adaptar.

El diseño experimental posterior usa M0 como inicializador común de todos los estudiantes y como profesor congelado en la rama Guard. En las generaciones M1 a M3, los prefijos son humanos pero solo las continuaciones generadas contribuyen como objetivos de entrenamiento. La rama Collapse optimiza entropía cruzada; la rama Guard añade una divergencia KL directa desde el profesor M0 a temperatura 1, muestreando uno de ocho microbatches por actualización y ponderando el término KL por 0,25 tras multiplicar por ocho y normalizar por el recuento de tokens objetivo válidos. Las posiciones de prompt y padding están enmascaradas. El autor advierte que la tasa de aprendizaje inferior forma parte de Guard, por lo que la comparación no aísla la contribución de la KL. El bucle de entrenamiento R1 utilizó anka-guard 0.1.1 para el enrutado de objetivos, la entropía cruzada y la KL forward muestreada.

## Capacidades

- Continuación de texto en turco sobre prefijos humanos; es la única tarea declarada.
- Generación autoregresiva con decodificación por muestreo (en las evaluaciones se usó temperatura 0,8 y top-p 0,9 con hasta 128 tokens).
- No es un modelo de chat: no hay alineación con instrucciones ni formato conversacional.
- No se declaran capacidades de tool calling ni function calling.
- No se declaran capacidades de agente, razonamiento multi-paso ni modo de pensamiento.
- No se declaran capacidades multilingües más allá del turco.
- No se declaran capacidades de visión, audio ni matemáticas avanzadas.
- Sirve como profesor congelado y generador de objetivos sintéticos en el marco de investigación anka-guard.

## Casos de uso

- Investigación sobre colapso de modelos: M0 es el punto de referencia frente al que se mide la degradación de perplejidad de las ramas Collapse y Guard en las generaciones M1 a M3, con un panel de validación fijo de 175 tokens objetivo por documento.
- Reproducción de experimentos de entrenamiento recursivo: al requerir la fusión del adaptador con el base FP16 y el uso de anka-guard 0.1.1, permite replicar el bucle completo de generación de objetivos sintéticos y enrutado.
- Línea base de perplejidad en turco: el valor de 18,90 sobre Wiki-40B ofrece una referencia para comparar adaptadores LoRA de dominio turco sobre la misma arquitectura.
- Evaluación de diversidad y repetición: los protocolos Repeat-3, Distinct-3, KR-287 y Multi-KR100 descritos por el autor sirven como banco de pruebas reproducible con 1.000 prompts emparejados de 48 tokens.
- Estudio de mitigación de deriva mediante KL: la función de M0 como profesor congelado permite investigar cómo la regularización KL reduce la pérdida de preferencias (Guard retuvo 161 de las 168 preferencias de M0 frente a 152 de Collapse).
- Adaptación base para ajuste posterior: M0 como inicializador LoRA común sobre el mismo M0 fusionado puede reutilizarse como semilla en estudios de destilación controlada.

## Benchmarks y rendimiento

| Checkpoint | Mean NLL | PPL | Objetivos de entrenamiento |
|---|---:|---:|---|
| Reference M0 | 2,9393 | 18,90 | Texto humano |
| Collapse M1 | 3,3133 | 27,48 | D1 compartido |
| Guard M1 | 3,1440 | 23,20 | D1 compartido |
| Collapse M2 | 4,2248 | 68,36 | D2 desde Collapse M1 |
| Guard M2 | 3,3224 | 27,73 | D2 desde Guard M1 |
| Collapse M3 | 5,3306 | 206,56 | D3 desde Collapse M2 |
| Guard M3 | 3,3645 | 28,92 | D3 desde Guard M2 |

En M3 la perplejidad de Guard fue un 86,00% inferior a la de Collapse (intervalo de confianza del 95% emparejado: 85,55% a 86,43%). La comparación preespecificada fue la diferencia media emparejada de pérdida por documento (Guard menos Collapse): −1,96605 nats por token objetivo (IC 95%: −1,99725 a −1,93422). El autor advierte de que las perplejidades brutas entre familias de modelos no son directamente comparables.

| Checkpoint | Repeat-3 | Distinct-3 | Severe | KR-287 keyed | Multi-KR100 keyed |
|---|---:|---:|---:|---:|---:|
| Reference M0 | 15,66% | 94,26% | 81/1.000 | 168/287 | 42/100 |
| Collapse M3 | 64,82% | 58,22% | 746/1.000 | 159/287 | 40/100 |
| Guard M3 | 57,89% | 65,48% | 654/1.000 | 169/287 | 40/100 |

En repetición severa (cobertura de trigramas de palabra ≥ 50%), la diferencia Guard menos Collapse fue de −9,20 puntos porcentuales (IC 95%: −12,60 a −5,90); solo Collapse cruzó el umbral en 193 prompts y solo Guard en 101. En KR-287, Guard retuvo 161 de las 168 preferencias clave de M0 y Collapse 152, aunque el margen medio de Guard sobre la alternativa fue menor (0,305 frente a 0,458 nats por token). En Multi-KR100 ambos brazos situaron la clave primera en 40 ítems por suma de log probabilidades contando empates; exigiendo un ganador único, Guard obtiene 38 y Collapse 39.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia estructural, el modelo fusionado tiene 9B parámetros; en FP16 suponen aproximadamente 18 GB de pesos y en cuantizaciones de 8 y 4 bits alrededor de 9 GB y 5 GB respectivamente, sin contar caché KV ni sobrecarga del runtime, aunque el autor no publica estas cifras.
- GPU recomendadas: no disponibles. No hay datos de latencia ni throughput.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: el flujo indicado por el autor es cargar el adaptador PEFT y fusionarlo con el base fijado en FP16 usando load_anka.py. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ANKA-Bilge-9B-M0 | Base 9B + adaptador LoRA de 47.185.920 parametros | No disponible | PPL 18,90; NLL 2,9393 sobre panel turco | bilge-community-1.0 | Hugging Face (37 descargas) |
| ANKA-Bilge-9B-Collapse-M1 | Mismo base y adaptador | No disponible | PPL 27,48; NLL 3,3133 | No disponible en el detalle | Hugging Face |
| ANKA-Bilge-9B-Guard-M1 | Mismo base y adaptador | No disponible | PPL 23,20; NLL 3,1440 | No disponible en el detalle | Hugging Face |
| ANKA-Bilge-9B-Guard-M3 | Mismo base y adaptador | No disponible | PPL 28,92; NLL 3,3645; Repeat-3 57,89% | No disponible en el detalle | Hugging Face |

No se han proporcionado datos de modelos comparables externos de la misma categoría (ajuste LoRA en turco de 9B) en la información disponible.

## Limitaciones y advertencias

- No es un modelo de chat: solo produce continuación de texto en turco y no sigue instrucciones.
- Las evaluaciones se limitan a un panel turco de Wiki-40B con 175 tokens objetivo por documento; no hay benchmarks generales de conocimiento, razonamiento ni código.
- La longitud de contexto no está documentada, lo que impide planificar tareas de contexto largo.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados en la información disponible; el entrenamiento usa exclusivamente Wiki-40B, lo que restringe el dominio y el registro lingüístico.
- La licencia bilge-community-1.0 es de tipo "other"; el régimen de uso comercial no se detalla en la información proporcionada y debe revisarse en el archivo LICENSE enlazado desde la model card.
- Uso en producción: el autor lo posiciona como artefacto de investigación, no como modelo listo para servicio.
- Los artefactos R1 sustituyen a la ejecución previa, que contenía un error de decodificación de texto; mezclar revisiones anteriores invalida la comparación.
- La brecha de perplejidad entre Guard y Collapse no aísla el efecto de la KL, porque la tasa de aprendizaje inferior es parte del método Guard.
- El autor advierte de que las perplejidades brutas no son comparables entre familias de modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enscanipek/ANKA-Bilge-9B-M0
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Research Atlas (space): https://huggingface.co/spaces/enscanipek/anka-guard
- Colección ANKA Guard (mitigación de colapso de modelos): https://huggingface.co/collections/enscanipek/anka-guard-model-collapse-mitigation-6b280c7c4ebe9eb3b732ca0a
- Guard M3: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Guard-M3
- Código: https://github.com/enscanipek/anka-guard
- Paquete PyPI: https://pypi.org/project/anka-guard/0.1.1/
- Historial de revisiones: https://huggingface.co/enscanipek/ANKA-Bilge-9B-M0/commits/main
- Dataset: https://huggingface.co/datasets/google/wiki40b
- Archivos referenciados en el repo: adapter_model.safetensors, adapter_config.json, export.json, load_anka.py, LICENSE
