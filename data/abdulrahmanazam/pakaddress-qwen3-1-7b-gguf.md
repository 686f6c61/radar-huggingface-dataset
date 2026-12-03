# AbdulRahmanAzam/pakaddress-qwen3-1.7b-gguf

## Resumen

PakAddress es un ajuste fino (fine-tune) del modelo Qwen3-1.7B de Alibaba, especializado en una única tarea: convertir direcciones de entrega paquistaníes desordenadas en un objeto JSON estructurado con nueve campos (house, street, area, city, tehsil, district, province, landmark). El modelo lo desarrolla AbdulRahmanAzam en el contexto del QwenLocalHackathon y está pensado para ejecutarse de forma local, incluso en la CPU de un portátil, mediante llama.cpp. El repositorio publicado incluye pesos en formato GGUF con cuantización Q4_K_M, además de los safetensors del adaptador LoRA.

Se trata de un modelo denso de 1.720.574.976 parámetros (1,7B), derivado de Qwen3-1.7B, con licencia Apache 2.0 y soporte declarado de inglés y urdu. Su relevancia práctica radica en que resuelve un problema de normalización de direcciones con una precisión muy superior a las alternativas genéricas: sobre 317 direcciones reales etiquetadas a mano, alcanza un 71,6-72,6 % de coincidencia exacta en los campos administrativos (city, tehsil, district y province), frente al 18,6 % del Qwen3-1.7B base y al 3,2 % de un parser basado en reglas.

El modelo está diseñado para inferencia determinista (temperatura 0) y con el modo de razonamiento desactivado, lo que lo convierte en un componente de extracción de datos más que en un asistente conversacional general. El repo ocupa 1,3 GB e incluye tanto safetensors como GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajustado con LoRA |
| Parametros totales | 1.720.574.976 (1,7B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `-c 2048` |
| Tipos de cuantizacion | GGUF Q4_K_M (publicado); safetensors del adaptador LoRA en 16 bits |
| Idiomas soportados | en, ur (ingles y urdu, incluyendo roman urdu) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only denso, y se ajusta mediante LoRA de 16 bits con r=32 y alpha=32, learning rate 0,0002, 3 épocas y batch de 16x1, empleando Unsloth sobre una GPU Kaggle Tesla T4 durante 137 minutos. El conjunto de entrenamiento consta de 16.971 ejemplos sintéticos con etiquetas exactas construidas a partir de gaceteros públicos: tablas de tehsils de Wikipedia (CC BY-SA 4.0) y GeoNames (CC BY 4.0).

La evaluación se realizó sobre 317 direcciones reales escritas por clientes, procedentes del dataset público de pedidos de Gufhtugu Publications, que nunca se usaron para entrenamiento ni para elegir hiperparámetros. La innovación principal no es arquitectónica sino de dominio: el modelo aprende a mapear variantes ortográficas, romanización del urdu y errores tipográficos a nombres administrativos estandarizados en inglés, con una jerarquía explícita city → tehsil → district → province. No se documentan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Extracción estructurada de direcciones: genera un único objeto JSON con las claves house, street, area, city, tehsil, district, province y landmark, usando null cuando falta un valor.
- Normalización administrativa: corrige ortografía y escribe los topónimos en grafía inglesa estándar.
- Inferencia jerárquica: deriva el district a partir de la city cuando el texto no lo indica y valida la province contra las siete regiones de Pakistán.
- Manejo multilingüe de entrada: acepta direcciones en inglés, roman urdu y escritura urdu.
- Robustez ante errores: tolera erratas y formatos desordenados propios de direcciones escritas por clientes.
- Salida determinista: con temperatura 0 y modo de razonamiento desactivado produce JSON válido (100 % de JSON válido según la model card).
- Despliegue local: funciona en CPU mediante llama.cpp, sin dependencia de GPU.
- No se documentan capacidades de tool calling, agentes, visión, audio ni matemáticas; el modelo está especializado en una sola tarea.

## Casos de uso

- Normalización de direcciones en e-commerce: procesar los pedidos entrantes de una tienda online paquistaní y convertir el texto libre del cliente en campos estructurados para el sistema de logística, con 2,46 s por dirección en CPU.
- Enrutamiento logístico: asignar cada pedido al tehsil y district correctos para calcular rutas de reparto y tarifas, aprovechando la derivación automática de district a partir de la city.
- Limpieza de bases de datos de clientes: reprocesar históricos con direcciones inconsistentes y estandarizar topónimos para deduplicación y análisis geográfico.
- Validación en el checkout: comprobar en tiempo real que la province indicada coincide con la city y el district, y marcar direcciones sospechosas antes de confirmar el pedido.
- Despliegue en entornos sin GPU: ejecutar el modelo en el portátil de un operador o en un servidor modesto con llama-server, sin coste de infraestructura cloud.
- Extracción de landmarks: identificar puntos de referencia mencionados en la dirección (mezquitas, mercados, escuelas) para mejorar la última milla del reparto.
- Procesamiento por lotes offline: integrar el GGUF en un pipeline de Python que lea un CSV de pedidos y emita JSON normalizado, dado el bajo consumo de recursos del modelo.

## Benchmarks y rendimiento

Resultados sobre 317 direcciones reales etiquetadas a mano (held out). `admin_exact` mide que city, tehsil, district y province sean todos correctos.

| Sistema | admin_exact (%) |
|---|---|
| Parser basado en reglas | 3,2 |
| Qwen3-1.7B base | 18,6 |
| Qwen3-4B base | 24,3 |
| PakAddress 1.7B (LoRA, GPU) | 71,6 |
| PakAddress 1.7B GGUF Q4_K_M (CPU) | 72,6 |
| Este GGUF en CPU de portátil | 71,9 |

Rendimiento en portátil (Intel i5-12450H, llama.cpp b12816, Q4_K_M v3): media de 2,46 s por dirección, 24,3 tokens/s y 100 % de JSON válido. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para el GGUF Q4_K_M, que está pensado para CPU; el repo completo ocupa 1,3 GB, por lo que la inferencia en GPU requeriría aproximadamente 1,5-2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más (RTX 3050, RTX 4060, etc.); el entrenamiento se hizo en una Tesla T4.
- Cabe en GPU consumer: sí, con amplio margen, al ser un modelo de 1,7B en cuantización de 4 bits.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja --temp 0 -c 2048`), y por extensión cualquier runtime compatible con GGUF como Ollama o llama-cpp-python. Los safetensors del adaptador LoRA permiten cargar el modelo con transformers + PEFT.
- Latencia y throughput: 2,46 s por dirección y 24,3 tokens/s en un i5-12450H; en GPU la latencia sería notablemente menor, aunque no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | admin_exact | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PakAddress 1.7B (este) | 1,7B | no disponible (ejemplo con 2048) | 71,6-72,6 % | Apache 2.0 | GGUF + safetensors en HF |
| Qwen3-1.7B base | 1,7B | no disponible | 18,6 % | Apache 2.0 | HF |
| Qwen3-4B base | 4B | no disponible | 24,3 % | Apache 2.0 | HF |
| Parser basado en reglas | no aplica | no aplica | 3,2 % | no disponible | Código propio |

La comparación es específica de la tarea de parseo de direcciones paquistaníes; en capacidades generales el Qwen3 base supera ampliamente a este fine-tune, que ha perdido versatilidad a cambio de precisión en el dominio.

## Limitaciones y advertencias

- Pueblos poco frecuentes sin district explícito en el texto pueden recibir un district erróneo o null.
- La escritura urdu representa una proporción pequeña del conjunto de test real, por lo que la precisión en urdu es menos fiable que en inglés y roman urdu.
- El modelo está especializado en direcciones de Pakistán; fuera de ese país la province se marca como null y el resto de campos puede degradarse.
- Riesgo de alucinación en topónimos: puede inventar o corregir en exceso nombres de áreas poco comunes.
- Requiere un system prompt concreto y el modo de razonamiento desactivado; sin esa configuración la salida puede no ser JSON válido.
- No es un modelo conversacional: no debe usarse como asistente general ni para tareas ajenas al parseo de direcciones.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre exactitud en producción; conviene validar con datos propios.
- El modelo se entrenó con datos sintéticos derivados de gaceteros públicos (Wikipedia CC BY-SA 4.0, GeoNames CC BY 4.0); conviene revisar las obligaciones de atribución de esas fuentes si se redistribuye.

## Enlaces

- Hugging Face: https://huggingface.co/AbdulRahmanAzam/pakaddress-qwen3-1.7b-gguf
- Repositorio GitHub (código, datos, scorer y notebook de Kaggle): https://github.com/AbdulRahmanAzam/pakaddress
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- GeoNames (fuente de datos): https://www.geonames.org/
- Wikipedia, tablas de tehsils (fuente de datos): https://www.wikipedia.org/
