# nclam/vbhc-v1-8b

## Resumen

VBHC v1 8B es un adaptador LoRA en formato MLX para la generacion de documentos administrativos en vietnamita conforme al Decreto 30/2020/ND-CP. Lo desarrolla el usuario nclam y se monta sobre el modelo base Qwen3-8B de Alibaba Cloud en su version cuantizada a 4 bits (`mlx-community/Qwen3-8B-4bit`). El adaptador ocupa 77,6 MB y contiene 19.398.656 parametros entrenables, aproximadamente el 0,24 % del modelo base.

El modelo resuelve la redaccion de borradores de cuatro tipos de documentos administrativos vietnamitas (oficios, notificaciones, decisiones individuales y telegramas oficiales) y la extraccion estructurada de metadatos como numero de referencia, fecha, tipo y resumen. Es relevante porque demuestra un caso de uso muy especifico de ajuste fino parametrizado eficiente (QLoRA) sobre un modelo abierto de 8B, con un conjunto de evaluacion propio (VBHC-Bench, 285 preguntas) y un protocolo de evaluacion reproducible.

La arquitectura subyacente es la del transformer Qwen3-8B, con una ventana de contexto que no se detalla en la informacion disponible. El adaptador se entrena en tres fases incrementales (v4, v5 y v6) sobre datos de documentos publicos de organismos estatales vietnamitas con datos personales anonimizados automaticamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-8B base) con adaptador LoRA |
| Parametros totales | 8,2 mil millones (modelo base); adaptador: 19.398.656 parametros |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (modelo base `mlx-community/Qwen3-8B-4bit`); adaptador en safetensors |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador MLX); modelo base en formato MLX 4-bit |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA mediante `mlx-lm`: rango 16, factor 20, dropout 0,05, aplicado a las 16 capas finales del modelo base, durante 800 iteraciones con tasa de aprendizaje 1e-5 con decaimiento coseno. El entrenamiento es incremental en tres fases: v4 sobre `m6b/train.jsonl.xz` (2.124 articulos), v5 sobre `m7/train.jsonl.xz` (1.537 articulos) y v6 sobre `m7b/train.jsonl.xz` (1.137 articulos). Los datos provienen de documentos publicos de organismos estatales vietnamitas con informacion personal de ciudadanos anonimizada de forma automatica; no se usa el repositorio privado v7.

No se detalla en la informacion disponible si hubo RLHF, DPO u otras tecnicas de alineacion adicionales, ni la composicion exacta del dataset mas alla de las cifras por fase. La innovacion principal es el uso de un protocolo de evaluacion especifico ("protocolo 2.1") que combina recuperacion local de fundamentos legales con relleno determinista de numeros y fechas, en lugar de invocar el modelo en bruto.

## Capacidades

- Generacion de texto en vietnamita para documentos administrativos: oficios, notificaciones, decisiones individuales y telegramas oficiales.
- Extraccion estructurada de metadatos: numero de referencia, fecha, tipo de documento y resumen.
- Redaccion de borradores conforme a la estructura del Decreto 30/2020/ND-CP.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo vietnamita segun la model card.
- Capacidad especial: integracion con el "Ban soan thao" (mesa de redaccion) del proyecto, que aplica el protocolo 2.1 con recuperacion de fundamentos legales en local.

## Casos de uso

- Redaccion de borradores de oficios oficiales: el modelo genera borradores de oficios administrativos vietnamitas conformes al Decreto 30/2020, con una mediana de 26 segundos por borrador en un M1 Max de 32 GB.
- Extraccion de metadatos de documentos: extrae numero de referencia, fecha, tipo y resumen de documentos administrativos con una puntuacion de 99,5 en la tarea de extraccion del VBHC-Bench.
- Asistencia a la redaccion en administraciones publicas: integrado en el "Ban soan thao" del proyecto, permite a funcionarios generar borradores que luego revisan, corrigen y firman, reduciendo el tiempo de redaccion inicial.
- Generacion de notificaciones y decisiones individuales: el modelo cubre estos dos tipos documentales ademas de oficios y telegramas, con 34 de 40 articulos sin errores de citacion, rol y momento temporal.
- Procesamiento por lotes de documentos historicos: la capacidad de extraccion estructurada permite procesar colecciones de documentos publicos para construir indices o bases de datos de referencia.
- Evaluacion y benchmarking de modelos en vietnamita administrativo: el modelo y su conjunto VBHC-Bench sirven como referencia para medir el rendimiento de otros modelos en esta tarea especifica.
- Prototipado local en Apple Silicon: al estar en formato MLX 4-bit, permite ejecutar inferencia local en Macs con Apple Silicon sin GPU dedicada, con unas tasas de 34 tokens por segundo en un M1 Max de 32 GB.

## Benchmarks y rendimiento

Resultados medidos en VBHC-Bench (285 preguntas, protocolo 2.1) segun la model card:

| Metrica | VBHC v1 8B | Modelo base Qwen3-8B 4-bit |
|---|---|---|
| Puntuacion total | 75,9 | 60,5 |
| Redaccion de documentos (articulos sin errores de citacion, rol y momento) | 34/40 | no disponible |
| Extraccion de informacion | 99,5 | no disponible |
| Velocidad (M1 Max 32 GB) | ~34 tokens/s | no disponible |
| Latencia mediana por borrador | 26 s | no disponible |
| Latencia mediana por extraccion | 11 s | no disponible |

Nota: la model card indica que estos numeros se midieron con `mlx-lm` 0.32.2 y `mlx` 0.32.4 en un M1 Max de 32 GB; si se cambia de maquina o de version de libreria, recomienda reejecutar `python3 ban_soan_thao/kiem_k1.py mac` antes de confiar en los resultados. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits ocupa 4,62 GB; el adaptador ocupa 77,6 MB adicionales. La VRAM total estimada es de aproximadamente 5-6 GB en funcion del contexto y del overhead de ejecucion.
- GPU recomendadas: Apple Silicon (M1 Max 32 GB es la configuracion medida). Al ser formato MLX, esta orientado a Mac con Apple Silicon; no se documentan configuraciones para GPU NVIDIA en la informacion disponible.
- Cabe en consumer GPU: si, en Macs con Apple Silicon con al menos 8-16 GB de memoria unificada; no se documenta soporte para GPU consumer NVIDIA en formato MLX.
- Opciones de despliegue: `mlx-lm` (0.32.2) con `mlx` (0.32.4); el proyecto incluye el "Ban soan thao" para el protocolo 2.1. No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: ~34 tokens/s, mediana de 26 s por borrador y 11 s por extraccion en M1 Max 32 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento VBHC-Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VBHC v1 8B (adaptador sobre Qwen3-8B 4-bit) | 8,2B base + 19,4M adaptador | no disponible | 75,9 (protocolo 2.1) | Apache 2.0 | Hugging Face (mlx) |
| Qwen3-8B 4-bit (modelo base) | 8,2B | no disponible | 60,5 (protocolo 2.1) | Apache 2.0 | Hugging Face (mlx-community) |
| Otros modelos de 8B en vietnamita | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada en la informacion disponible es frente al modelo base Qwen3-8B 4-bit, sobre el que el adaptador mejora 15,4 puntos en la puntuacion total del VBHC-Bench. No se dispone de datos de modelos comparables de la misma categoria entrenados especificamente para documentos administrativos vietnamitas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; el modelo se entrena con documentos publicos de organismos estatales vietnamitas, lo que puede introducir sesgos propios de ese corpus.
- Riesgo de alucinacion: la model card advierte explicitamente que el modelo no debe usarse como fuente de consulta legal; los fundamentos legales citados son correctos solo aproximadamente la mitad de las veces.
- Limitaciones de contexto o idioma: solo soporta vietnamita; no se ha entrenado para directivas, planes, informes ni propuestas (solo oficios, notificaciones, decisiones individuales y telegramas).
- La deteccion de errores de formato la realiza mejor la ley escrita a mano del proyecto (95,7 frente a 31,9 del modelo).
- Restricciones de licencia: Apache 2.0, igual que el modelo base; permite uso comercial con las obligaciones de la licencia Apache 2.0.
- Caveat de privacidad: los datos de entrenamiento se anonimizaron automaticamente, pero no ha habido verificacion manual por personas reales (solo una revision simulada por IA). El modelo podria generar nombres de personas presentes en documentos publicos que ha aprendido. Se recomienda abrir un issue en GitHub si se detecta informacion personal de ciudadanos, sin pegar dicha informacion.
- Caveat de reproducibilidad: los resultados de benchmark se midieron en un M1 Max 32 GB con versiones concretas de `mlx` y `mlx-lm`; cambiar de maquina o de version requiere reejecutar la verificacion.
- Siempre debe haber una persona que lea, corrija y firme los documentos generados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nclam/vbhc-v1-8b
- Codigo fuente, evaluador y registro de decisiones: https://github.com/nclamvn/vbhc-benchmark
- Dataset y conjunto de evaluacion: https://huggingface.co/datasets/nclam/vbhc
- Demo web del "Ban soan thao": https://nclamvn.github.io/vbhc-benchmark/
- Modelo base: https://huggingface.co/mlx-community/Qwen3-8B-4bit
