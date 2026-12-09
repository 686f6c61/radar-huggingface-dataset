# hossain0909/Helpy-Qwen3-1.7B-LoRA

## Resumen

Helpy-Qwen3-1.7B-LoRA es un adaptador PEFT LoRA de rango 16 entrenado sobre el modelo base Qwen/Qwen3-1.7B, publicado por el autor independiente MD Najmul Hossain (usuario hossain0909). No se trata de un modelo completo, sino de un checkpoint de adaptacion que anade 3.211.264 parametros entrenables sobre las proyecciones `q_proj` y `v_proj` del transformer base. El objetivo declarado es el ajuste fino para explicaciones matematicas resueltas y trayectorias de uso de herramientas (tool-use) de autoria propia, orientado a un asistente educativo.

El modelo es relevante como ejemplo de practica de evaluacion honesta mas que por su rendimiento: la propia model card documenta que el ajuste fino mejoro la perplejidad (de 13,63 a 1,72), la similitud lexica ROUGE-L (de 0,419 a 0,498) y el cumplimiento de formato (de 70,0 % a 97,5 %), pero no mejoro la precision matematica ni la correccion de las explicaciones. El autor lo etiqueta explicitamente como prototipo de investigacion con fallos semanticos demostrados.

La ventana de contexto heredada del base Qwen3-1.7B no se especifica en la informacion disponible, aunque el entrenamiento se realizo con una longitud serializada maxima de 512 tokens. El modelo esta pensado unicamente para ingles y su licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con adaptador LoRA sobre `q_proj` y `v_proj` |
| Parametros totales | 1.700 millones (base) + 3.211.264 entrenables en el adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenamiento con longitud serializada maxima de 512 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA; no incluye pesos del base) |
| Rango LoRA / alpha / dropout | 16 / 32 / 0.05 |
| Checkpoint seleccionado | Epoca 2 (minimo joint validation loss) |
| Precision de entrenamiento | BF16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. La adaptacion LoRA se limita a las proyecciones de query y value de la atencion, con rango 16, alpha 32 y dropout 0.05, lo que resulta en 3.211.264 parametros entrenables. El checkpoint publicado corresponde exactamente a la epoca 2, seleccionada por minimo joint validation loss ponderado por tokens del asistente (0,544973 frente a 0,555187 en la epoca 1). No se publican los pesos del modelo base ni una version fusionada.

El entrenamiento combino dos fuentes. Por un lado, el split de entrenamiento de GSM8K `main` (revision fijada `3101c7d...`), del que se adquirieron 7.473 registros y, tras dos exclusiones revisadas, quedaron 7.471; el split agrupado y sembrado (seed 42) produjo 5.976 registros de entrenamiento y 1.495 de validacion. Por otro lado, 120 trayectorias de tool-use de autoria del proyecto, serializadas en 304 turnos de entrenamiento y 76 de validacion. En total, 6.280 turnos de entrenamiento y 1.571 de validacion. La configuracion fue de 2 epocas (786 actualizaciones del optimizador), learning rate 1e-5, schedule coseno con warmup 0.03, weight decay 0.01, microbatch 4 con acumulacion 4 (batch efectivo 16) y enmascaramiento de perdida sobre tokens del asistente. El entrenamiento se ejecuto en una asignacion MIG 3g.40gb de una A100 80GB PCIe (39,5 GiB de VRAM util), 8 CPUs logicas y 96 GiB de RAM.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del base Qwen3-1.7B.
- Generacion de explicaciones matematicas paso a paso, entrenada sobre ejemplos resueltos de GSM8K.
- Cumplimiento de formato de respuesta estructurada (97,5 % de cumplimiento bruto en la validacion de 40 casos).
- Soporte de tool-use y trayectorias de accion/respuesta, segun la supervision de autoria propia incluida en el entrenamiento.
- Razonamiento multi-paso limitado: el autor documenta fallos semanticos en la correccion de las explicaciones.
- Capacidades multilingues: no disponible; el modelo se declara solo en ingles.
- No se documentan capacidades de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Prototipo de asistente educativo en ingles: el adaptador puede generar explicaciones matematicas con formato consistente sobre problemas de nivel escolar, util para experimentar con pipelines de tutoria antes de invertir en modelos mayores.
- Investigacion sobre evaluacion de LoRA: sirve como caso de estudio reproducible de como el ajuste fino mejora metricas lexicas y de formato sin mejorar la correccion factual, adecuado para papers y docencia sobre metodologia de evaluacion.
- Generacion de respuestas con formato fijo: el 97,5 % de cumplimiento de formato bruto lo hace util para prototipar parsers y validadores de salida en entornos controlados.
- Experimentacion con tool-use ligero: las 120 trayectorias de accion/respuesta permiten probar esquemas de function calling en un modelo de 1,7B que cabe en hardware modesto.
- Base para iteraciones de ajuste fino: al ser un adaptador PEFT separado, se puede cargar sobre Qwen3-1.7B y continuar el entrenamiento con datos adicionales o corregir los fallos semanticos documentados.
- Docencia y divulgacion: la model card incluye informes JSON de metricas y juicios semanticos que facilitan explicar en clase la diferencia entre perplejidad y correccion.
- No recomendado para produccion real de tutoria matematica sin validacion humana, dado que la precision no mejoro respecto al base.

## Benchmarks y rendimiento

Resultados declarados por el autor (run `20261205_142338_6b333db5`), comparando el base sin cambios frente al adaptador seleccionado bajo condiciones emparejadas. La validacion se uso para seleccionar checkpoint, por lo que no es un test independiente.

| Metrica | Qwen3-1.7B base | Adaptador Helpy | Alcance |
|---|---:|---:|---|
| Perplejidad de validacion matematica (menor mejor) | 13,631514 | 1,719653 | 1.495 registros de validacion; solo tokens del asistente y EOS |
| Joint validation loss (menor mejor) | 2,613052 | 0,544973 | Ponderada por tokens del asistente, math y agent |
| ROUGE-L F1, media ± SD muestral (mayor mejor) | 0,419369 ± 0,103556 | 0,498389 ± 0,140386 | 40 objetivos completos de explicacion y respuesta |
| Cumplimiento bruto de formato (mayor mejor) | 28/40 (70,0 %) | 39/40 (97,5 %) | Generacion bruta antes de reparacion |
| Acuerdo estricto con la respuesta fuente (mayor mejor) | 30/40 (75,0 %) | 29/40 (72,5 %) | Revision numerica referenciada a la fuente |
| Correcto en casos matematicos resueltos (mayor mejor) | 29/37 (78,4 %) | 29/37 (78,4 %) | Analisis de sensibilidad post-hoc; 3 casos excluidos |
| Explicacion juzgada correcta (mayor mejor) | 29/40 | 26/40 | Revision semantica asistida por IA |
| Explicacion incorrecta / condicional | 8 / 3 | 12 / 2 | No es ground truth humano independiente |

El model-index del autor no declara resultados adicionales. No hay datos de MMLU, HumanEval ni GSM8K test oficial en la informacion proporcionada.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explicita; el base Qwen3-1.7B en BF16 requiere aproximadamente 3,4 GB solo para pesos, mas overhead de activaciones y KV cache.
- El adaptador LoRA anade solo 3,2 millones de parametros, por lo que el coste de memoria adicional es despreciable.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el base en precision reducida; A100, H100 o RTX 4090 son sobredimensionadas para inferencia de este tamano.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, aunque no se documentan pruebas de inferencia en la model card.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar Qwen3-1.7B y aplicar el adaptador con la libreria `peft`; para servir en produccion se puede fusionar y exportar a GGUF para llama.cpp u Ollama, o usar vLLM/TGI con soporte de adaptadores, aunque ninguna de estas rutas se verifica en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helpy-Qwen3-1.7B-LoRA | 1,7B + 3,2M LoRA | No disponible (entrenado a 512 tokens) | LoRA educativo + tool-use | Apache 2.0 | Hugging Face, 27 descargas |
| Qwen/Qwen3-1.7B | 1,7B | No disponible en esta ficha | Modelo base generalista | Apache 2.0 | Hugging Face, ampliamente usado |
| Otros LoRA sobre Qwen3-1.7B | Variable | Variable | Ajustes especificos | Variable | No disponible comparativa concreta |

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El propio autor documenta fallos semanticos: la correccion matematica no mejoro (78,4 % en ambos) y las explicaciones correctas bajaron de 29/40 a 26/40.
- La perplejidad baja (1,72) no debe interpretarse como fiabilidad matematica; el autor lo advierte explicitamente.
- La validacion se uso para seleccionar checkpoint, por lo que los resultados no son un test independiente y no se reclama significancia estadistica.
- No se puede descartar solapamiento con datos de preentrenamiento del base.
- El juicio de correccion de explicaciones es asistido por IA, no ground truth humano independiente.
- Modelo solo en ingles; no soporta castellano de forma fiable.
- Entrenado con longitud serializada maxima de 512 tokens, lo que limita el contexto efectivo en tareas largas aunque el base soporte mas.
- Solo 27 descargas y 0 likes: sin validacion por parte de la comunidad.
- Es un adaptador, no un modelo fusionado: requiere cargar el base Qwen3-1.7B y aplicar PEFT, lo que anade complejidad operativa.
- No apto para produccion educativa real sin supervision humana y validacion adicional.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones tecnicas desaconsejan ese uso sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hossain0909/Helpy-Qwen3-1.7B-LoRA
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio fuente y evidencia: https://github.com/hossain0707/elice-helpy-learning-assistant
- Dataset GSM8K (OpenAI grade-school-math): https://github.com/openai/grade-school-math/tree/3101c7d5072418e28b9008a6636bde82a006892c
