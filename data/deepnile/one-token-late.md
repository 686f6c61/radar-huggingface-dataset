# deepnile/one-token-late

## Resumen

"One Token Late" es un conjunto de 30 modelos de investigación en PyTorch (formato safetensors, float32) publicados por Mohamed Taha Mohamed Ahmed Elrazky (MT THEMES LTD / DeepNile) junto al artículo *One Token Late: Splitting a Language Model Across Home Computers with One Network Exchange per Token* (7 de diciembre de 2026). El trabajo aborda un problema concreto de la inferencia distribuida: cuando un transformer se reparte por capas entre máquinas situadas en hogares distintos, cada token paga la latencia de red en cada salto.

La propuesta son "torres" estrechas de profundidad completa, una por máquina, que intercambian pequeños "links" que el receptor consume un token más tarde. Así todas las máquinas trabajan sobre el mismo token a la vez y el token paga la latencia de red una sola vez. Los modelos son pequeños (28,08 M, 38,00-38,02 M y 80,73 M de parámetros), entrenados sobre enwik8 y código fuente, y sirven para verificar y extender los resultados del artículo: no son modelos de lenguaje utilizables en producción.

El interés actual es metodológico: demuestran que un modelo diseñado explícitamente para ser partido pierde solo un 1,45 % en bits por byte frente a un modelo denso del mismo tamaño, reduce la latencia mediana por token a 15-20 ms en dos máquinas (frente a 35 ms con partición por capas) y, entrenado con inyección de fallos, pierde un 6-10 % con una máquina ausente en lugar de un 32-64 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Torres de transformer estrechas de profundidad completa (no son modelos Transformers de Hugging Face); variantes dense, sync, late, pt2, nolinks y configuraciones de 2, 4 y 8 torres |
| Parametros totales | 28,08 M (M259-F-s0-3000); 38,00-38,02 M (mayoría de M304, M311, M313, M314, M315-t2/t8); 80,73 M (M315-t8w-s0/s1) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; los pesos se publican en float32 sin cuantizar |
| Idiomas soportados | inglés (enwik8 y código fuente) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (state dict de PyTorch en float32), con `manifest.json` que incluye SHA-256 y ruta de cada fichero |

## Arquitectura y entrenamiento

La arquitectura divide el modelo en torres paralelas de profundidad completa, cada una asignada a una máquina. Las torres se comunican mediante "links" (vectores pequeños, por ejemplo de 32 o 96 números) que el receptor utiliza un token más tarde, de modo que todas las máquinas procesan el mismo token simultáneamente y la latencia de red se paga una vez por token en lugar de una vez por salto. El repositorio incluye variantes de control: `dense` (modelo ordinario de referencia), `sync` (mismos torres con links dentro del token), `pt2` (Parallel Track, cuatro pistas unidas cada 2 capas), `nolinks` (cuatro torres sin links) y configuraciones con links cada segunda capa o de 32/96 números.

El entrenamiento se realizó sobre enwik8 (`LTCB/enwik8`) y, en el caso de M259, sobre código fuente, con 3.000 pasos en la mayoría de los modelos. Los experimentos de robustez (M311 y M313) inyectan fallos durante el entrenamiento: inyección completa, inyección leve, inyección solo en el último 20 % de pasos y configuraciones con links antes de cada segunda capa. No se documenta en la información disponible el uso de RLHF, DPO ni datos de instrucciones. Las arquitecturas están definidas en el código de investigación (`deepnile-research`) y no son cargables con `from_pretrained`.

## Capacidades

- Modelado de lenguaje a pequeña escala sobre enwik8 (bits por byte como métrica principal).
- Entrenamiento y evaluación de inferencia distribuida con torres y links retardados un token.
- Tolerancia a fallos: variantes entrenadas con inyección de fallos que mantienen rendimiento con una máquina ausente.
- Experimentos de configuración: número de torres (2, 4, 8), ancho de torre (128, 256, 512), frecuencia de links (cada capa, cada segunda capa) y tamaño de link (32, 96 números).
- Reproducción de mediciones del artículo mediante `weights.py` y verificación de integridad por SHA-256.
- No son modelos de instrucciones: no hay tool calling, agentes, visión, audio ni modo de razonamiento documentados.
- No hay soporte multilingüe más allá del inglés de enwik8 y del código fuente.

## Casos de uso

- Reproducción de los experimentos del artículo: descargar los pesos con `hf download deepnile/one-token-late --local-dir weights` y ejecutar `python weights.py --from weights` para que las mediciones del repositorio `deepnile-research` encuentren cada fichero en la ruta esperada (por ejemplo `results/M304/late-s0/final.pt`) sin reentrenar.
- Investigación en inferencia decentralizada: usar las variantes `late`, `sync`, `pt2` y `nolinks` de M304 para medir el efecto de la estrategia de comunicación sobre bits por byte y latencia por token en dos máquinas.
- Estudio de tolerancia a fallos: comparar `M311-base`, `M311-chaos`, `M313-chaoslate` y `M313-chaoslight` para cuantificar la pérdida de calidad con una máquina ausente según el régimen de inyección de fallos.
- Análisis de compromisos de comunicación: emplear `M311-msg32`, `M313-every2w96` y `M314-recipe` para evaluar el equilibrio entre ancho de link, frecuencia de intercambio y calidad resultante.
- Escalado del número de torres: usar `M315-t2-s0/s1`, `M315-t8-s0/s1` y `M315-t8w-s0/s1` para estudiar cómo varía el rendimiento al pasar de 2 a 8 torres y de 128 a 256 canales por torre.
- Validación de integridad de pesos en pipelines de investigación: el `manifest.json` con SHA-256 permite verificar cada tensor frente al fichero original antes de publicar o replicar resultados.
- Docencia y prototipado de partición de modelos: los modelos de 28-80 M parámetros permiten experimentar con partición por torres en hardware doméstico sin grandes recursos.

## Benchmarks y rendimiento

Los datos publicados en la model card (no se incluyen tablas numéricas completas en la información disponible; se citan los resultados textuales del resumen del artículo):

| Metrica | Resultado |
|---|---|
| Bits por byte, 4 torres frente a modelo denso del mismo tamaño (38 M y 81 M, enwik8) | 1,45 % peor |
| Latencia mediana por token, 2 máquinas en hogares distintos (modelo de torres) | 15-20 ms |
| Latencia mediana por token, 2 máquinas, modelo ordinario partido por capas | 35 ms |
| Pérdida con una máquina ausente, entrenado con inyección de fallos | 6-10 % |
| Pérdida con una máquina ausente, sin inyección de fallos | 32-64 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos se distribuyen en float32; un modelo de 38 M parámetros ocupa aproximadamente 152 MB en float32 y uno de 80,73 M unos 323 MB, sin contar activaciones ni estado de las torres.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer reciente es suficiente para un modelo completo, y el interés del trabajo es precisamente repartir torres entre máquinas domésticas.
- Cabe en GPU consumer: sí, con amplio margen, en cualquier GPU con al menos 1-2 GB de VRAM.
- Opciones de despliegue: no hay soporte para vLLM, llama.cpp, Ollama ni TGI; la carga se realiza con `safetensors.torch.load_file(path)` y `load_state_dict` sobre el modelo construido por la función `build` del experimento correspondiente en `deepnile-research`.
- Latencia y throughput: latencia mediana de 15-20 ms por token en dos máquinas en hogares distintos con el modelo de torres, frente a 35 ms con partición por capas; a este tamaño, una sola máquina sigue siendo más rápida. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| One Token Late (M304-late) | 38,01 M | no disponible | Torres con links retardados un token | cc-by-4.0 | Hugging Face + Zenodo |
| One Token Late (M304-dense) | 38,02 M | no disponible | Transformer denso de referencia | cc-by-4.0 | Hugging Face + Zenodo |
| One Token Late (M315-t8w) | 80,73 M | no disponible | Ocho torres de 256 con receta | cc-by-4.0 | Hugging Face + Zenodo |
| Modelos de lenguaje pequeños tipo GPT-2 small | ~124 M | 1.024 tokens | Transformer denso estándar | MIT (según versión) | Hugging Face |

La comparación con modelos de lenguaje pequeños convencionales no es directa: los modelos de este repositorio están entrenados sobre enwik8 y código para medir bits por byte en un contexto de inferencia distribuida, no para generación de texto de uso general. No se dispone de comparativas publicadas con alternativas de la misma categoría (partición de modelos por torres) en la información proporcionada.

## Limitaciones y advertencias

- No son modelos de lenguaje utilizables: la model card indica explícitamente que son modelos pequeños de investigación para verificar y extender los resultados del artículo.
- No son compatibles con `from_pretrained` ni con la API de Transformers; requieren el código de `deepnile-research` para construir la arquitectura.
- Entrenados sobre enwik8 y código fuente en inglés; no hay capacidades multilingües ni de instrucciones.
- No se documenta longitud de contexto, tokenizador ni datos de sesgo; el riesgo de alucinación no es aplicable en el sentido habitual porque no se usan como asistentes conversacionales.
- Los pesos se publican en float32 sin cuantizaciones oficiales; cualquier cuantización posterior es responsabilidad del usuario.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero el uso previsto es la investigación reproducible.
- Los resultados de latencia (15-20 ms frente a 35 ms) corresponden a modelos de 38 M parámetros; a ese tamaño una sola máquina sigue siendo más rápida, por lo que las ventajas de la partición por torres se esperan a escalas mayores.
- Las mediciones de tolerancia a fallos dependen del régimen de inyección de fallos usado en el entrenamiento (completo, leve o en el último 20 % de pasos).

## Enlaces

- Hugging Face: https://huggingface.co/deepnile/one-token-late
- Artículo (DOI): https://doi.org/10.5281/zenodo.24913809
- Código y mediciones: https://github.com/deepnile-org/deepnile-research
- Mismos ficheros en Zenodo: https://doi.org/10.5281/zenodo.24914569
- Dataset: LTCB/enwik8
