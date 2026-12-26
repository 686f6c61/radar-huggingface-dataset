# GuilhermeCBR/Muse-Glimmer-1.5-30B-FITQ-6.35bpw

## Resumen

Muse Glimmer 1.5 30B FITQ 6.35 bpw es una compilacion comunitaria cuantizada del modelo multimodal Muse Glimmer 1.5 30B de Meta, publicada por el usuario GuilhermeCBR. Se trata de una version de "calidad primero" disenada para caber en una unica GPU consumer de 24 GB (RTX 3090, arquitectura Ampere) sirviendo hasta 196.608 tokens de contexto con el contexto almacenado en 8 bits, o 376.832 tokens con la mayor parte en 4 bits, compartidos por hasta cuatro conversaciones.

La relevancia de esta ficha reside en su enfoque de cuantizacion extrema con preservacion de calidad: mediante el metodo FITQ (trellis quantization) a 6,35 bits por peso, el archivo ocupa 23,86 GiB frente a los 55,46 GiB del BF16 original, manteniendo la misma palabra top que BF16 el 98,39 % de las veces en texto de asistente, el 97,91 % en texto corrido y el 97,74 % en portugues de Brasil. El modelo base tiene 30B de parametros nominales; los metadatos del Hub registran 2.772.159.744 parametros de pesos completos, dato que no concuerda con la denominacion comercial del modelo.

El pipeline declarado es image-text-to-text, por lo que hereda capacidades multimodales de vision e imagen del modelo base. Se distribuye bajo licencia Apache 2.0 con las restricciones adicionales de la politica de uso de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); arquitectura interna exacta no disponible |
| Parametros totales | 30B nominales (metadatos del Hub: 2.772.159.744) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | Hasta 196.608 tokens con contexto en 8 bits; 376.832 tokens con contexto principalmente en 4 bits; hasta 1.048.576 tokens combinado con el build de 5,55 bpw y pesos elasticos |
| Tipos de cuantizacion | FITQ 6,35 bpw (trellis quantization), activaciones en 8 bits; contexto en int8 o fp4 segun configuracion |
| Idiomas soportados | Ingles y portugues |
| Licencia | Apache 2.0 (con politica de uso de Meta aplicable al modelo base) |
| Formato de pesos | FITQ / GGUF (libreria fitq) |
| Tamano del archivo | 23,86 GiB (repo 27,1 GB) |
| Memoria fuera de GPU | Aproximadamente 4,6 GiB en RAM del sistema (tabla de palabras, tablas del drafter y puntos guardados) |

## Arquitectura y entrenamiento

El modelo deriva del Muse Glimmer 1.5 30B de Meta, con relacion `base_model_relation: quantized`. No se dispone de informacion sobre la arquitectura interna del modelo base (atencion completa, atencion lineal o hibrida), ni sobre el numero de tokens de entrenamiento, composicion del dataset o tecnicas de alineacion como RLHF o DPO. La model card unicamente referencia los datasets `HuggingFaceFW/fineweb-2` y `wikimedia/wikipedia` como parte de los metadatos del repositorio.

La innovacion tecnica destacable de esta ficha es el proceso de cuantizacion: la cuantizacion FITQ basada en trellis, calibrada especificamente para Ampere (RTX 3090) y con soporte de decodificacion especulativa mediante un drafter DFlash-2 residente en la misma tarjeta. El build incluye soporte de contexto cuantizado configurable (`--kv-mode int8`, `--kv-mode fp4`, `--window-kv int8`) y de pesos elasticos (`--elastic-weights`) para intercambiar capas entre el build de 6,35 bpw y el de 5,55 bpw segun se llena el contexto, alcanzando hasta 1.048.576 tokens en una sola tarjeta de 24 GB.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 196.608 tokens en 8 bits en una RTX 3090).
- Procesamiento de imagen y texto (pipeline image-text-to-text) heredado del modelo base.
- Razonamiento y generacion de codigo en sesiones de agente de programacion, con metricas de coincidencia con BF16 del 99,44 % en lo que escribe el agente dentro de los primeros 61.440 tokens.
- Soporte de hasta cuatro conversaciones simultaneas compartiendo el pool de contexto.
- Capacidades multilingues limitadas a ingles y portugues.
- Decodificacion especulativa integrada con el drafter DFlash-2 en la misma GPU.

## Casos de uso

- Agente de programacion en estacion de trabajo local: con 196.608 tokens de contexto en 8 bits sobre una RTX 3090, el modelo mantiene sesiones de codigo largas dentro de la GPU, con una coincidencia de palabra top frente a BF16 del 99,65 % en el texto generado por el agente. Es adecuado porque evita depender de APIs externas y conserva calidad casi identica al original.
- Analisis de documentos extensos en portuguess: el soporte de 376.832 tokens con contexto en 4 bits permite procesar libros, informes o expedientes completos, y el modelo mantiene el 96,91 % de coincidencia top con BF16 en textos en PT-BR.
- Asistencia conversacional multimodal: al heredar el pipeline image-text-to-text, puede atender consultas sobre imagenes acompanadas de texto en un flujo conversacional, con el contexto compartido entre hasta cuatro sesiones.
- Investigacion sobre cuantizacion de modelos: los datos publicados de KL, perplejidad y coincidencia top frente a BF16 convierten este build en una referencia reproducible para estudiar el compromiso entre tamano de archivo y fidelidad distribucional.
- Evaluacion de despliegue en hardware consumer: permite medir en una unica RTX 3090 la viabilidad de servir un modelo de 30B con contexto de seis cifras, incluida la latencia y el consumo de VRAM reales.
- Procesamiento por lotes de texto en ingles y portugues: con 23,86 GiB de pesos y 4,6 GiB adicionales en RAM, es desplegable en servidores con una sola GPU de 24 GB sin necesidad de infraestructura A100/H100.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos publicados son metricas de fidelidad frente al BF16 original:

| Metrica | BF16 (original) | Este build (6,35 bpw) | Build 5,55 bpw | FITQ 5,5 bpw publico (karwin7664) | FITQ 4,5 bpw publico (karwin7664) | W8 propio (vLLM) | W6 propio (vLLM) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Tamano de archivo | 55,46 GiB | 23,86 GiB | 21,49 GiB | 20,42 GiB | 17,49 GiB | 29,39 GiB | 23,47 GiB |
| Misma palabra top que BF16: asistente / texto / PT-BR | 100 % | 98,39 % / 97,91 % / 97,74 % | 98,02 % / 97,37 % / 97,16 % | 97,71 % / 96,71 % / 96,41 % | 96,76 % / 94,86 % / 94,52 % | 98,93 % / 98,68 % / 98,50 % | 98,15 % / 97,67 % / 97,39 % |
| Misma palabra top, contexto como se sirve | 98,06 % / 97,93 % / 97,60 % | 97,77 % / 97,25 % / 96,91 % | 97,58 % / 96,78 % / 96,51 % | 97,40 % / 96,26 % / 95,96 % | 96,45 % / 94,61 % / 94,21 % | n/a | n/a |
| KL desde BF16: asistente / texto / PT-BR | 0 | 0,0142 / 0,0066 / 0,0120 | 0,0162 / 0,0082 / 0,0139 | 0,0219 / 0,0119 / 0,0206 | 0,0357 / 0,0241 / 0,0360 | 0,0083 / 0,0041 / 0,0079 | 0,0175 / 0,0089 / 0,0161 |
| KL con contexto como se sirve | 0,0212 / 0,0098 / 0,0191 | 0,0222 / 0,0103 / 0,0197 | 0,0255 / 0,0136 / 0,0232 | 0,0280 / 0,0146 / 0,0249 | 0,0416 / 0,0260 / 0,0395 | n/a | n/a |
| Perplejidad frente a BF16: asistente / texto / PT-BR | 0 | +0,1 % (ns) / +0,1 % (ns) / +0,2 % (ns) | +0,1 % (ns) / +0,3 % / +0,2 % (ns) | +0,2 % (ns) / +0,1 % (ns) / -0,1 % (ns) | +0,3 % (ns) / +1,0 % / +1,0 % | +0,1 % (ns) / +0,0 % (ns) / +0,0 % (ns) | -0,3 % / +0,2 % (ns) / +0,0 % (ns) |

Mediciones offline sobre 48 secuencias retenidas de 4.096 tokens, posicion por posicion, con las activaciones en 8 bits para FITQ.

## Requisitos de hardware

- VRAM: 23,86 GiB de pesos FITQ 6,35 bpw, disenado para caber integramente en 24 GB (RTX 3090). Aproximadamente 4,6 GiB adicionales en RAM del sistema para tabla de palabras, tablas del drafter y puntos de conversacion.
- GPU recomendada: NVIDIA RTX 3090 (Ampere); el build esta calibrado para Ampere. No se indican requisitos para A100, H100 ni otras generaciones.
- Cabe en GPU consumer: si, en RTX 3090 de 24 GB (el modelo esta explicitamente orientado a ella). No se indica compatibilidad con GPUs de menor VRAM.
- Despliegue: motor FITQ con soporte de decodificacion especulativa DFlash-2, contexto cuantizado int8/fp4 y pesos elasticos. Para vLLM, el autor recomienda su build W8 alternativo, medido en cuatro tarjetas.
- Latencia y throughput: no se publican datos numericos de latencia ni throughput en la informacion disponible.
- Configuracion de dos tarjetas: con dos GPUs de 24 GB, el build 6,35 bpw admite el pool completo de 1M de tokens en 8 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad vs BF16 (misma palabra top) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (Muse Glimmer 1.5 30B FITQ 6,35 bpw) | 30B nominales | 196.608 tokens (8 bits) | 98,39 % asistente | Apache 2.0 | Hugging Face (GuilhermeCBR) |
| Muse Glimmer 1.5 30B FITQ 5,55 bpw | 30B nominales | 1.048.576 tokens (fp4) | 98,02 % asistente | Apache 2.0 | Hugging Face (GuilhermeCBR) |
| Muse Glimmer 1.5 30B FITQ 5,5 bpw publico (karwin7664) | 30B nominales | no disponible | 97,71 % asistente | Apache 2.0 | Hugging Face (karwin7664) |
| Muse Glimmer 1.5 30B W8 (vLLM) | 30B nominales | no disponible | 98,93 % asistente | Apache 2.0 | Hugging Face (GuilhermeCBR) |
| Muse Glimmer 1.5 30B BF16 original (Meta) | 30B nominales | no disponible | 100 % (referencia) | Apache 2.0 | Repositorio de Meta |

Entre las variantes del mismo modelo, el build 6,35 bpw de esta ficha es el mas fiel al BF16 entre los disenados para una sola RTX 3090, mientras que el build W8 es el mas fiel en general a costa de requerir cuatro tarjetas para vLLM. Frente al build publico de 5,5 bpw de karwin7664, este archivo es un 14 % mas grande pero reduce la distancia entre distribuciones de siguiente palabra un 38 % de media con el contexto en precision completa y un 24 % tal como se sirve.

## Limitaciones y advertencias

- Es una compilacion comunitaria no oficial: no esta publicada, avalada ni afiliada a Meta, y la politica de uso de Meta (`USAGE_POLICY.md`) se aplica ademas de Apache 2.0.
- Solo soporta ingles y portugues; no se garantiza calidad en otros idiomas.
- La ventana de contexto util depende del modo de contexto elegido: 196.608 tokens en 8 bits, 376.832 en 4 bits, y el contexto en 4 bits introduce un error adicional (KL 0,0222 frente a 0,0142 con contexto en precision completa en texto de asistente).
- Existen discrepancias de metadatos: la denominacion comercial indica 30B parametros pero el Hub registra 2.772.159.744 parametros de pesos completos, lo que debe verificarse antes de dimensionar despliegues.
- No se han publicado evaluaciones de sesgo, alucinacion ni benchmarks de tareas estandar; las unicas metricas disponibles son de fidelidad distribucional frente al BF16.
- Requiere un motor especifico (libreria fitq) con soporte de trellis quantization y decodificacion especulativa DFlash-2; para vLLM es necesario emplear el build W8 alternativo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de terceros sobre su comportamiento.
- La dependencia de aproximadamente 4,6 GiB de RAM adicional debe contemplarse en el dimensionamiento del sistema.

## Enlaces

- [Hugging Face: GuilhermeCBR/Muse-Glimmer-1.5-30B-FITQ-6.35bpw](https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-FITQ-6.35bpw)
- [Build 5,55 bpw del mismo autor](https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-FITQ-5.55bpw)
- [Notas de medicion y limites del build 5,55 bpw](https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-FITQ-5.55bpw/blob/main/axd-patch/README.md#limits)
- [Build W8 para vLLM](https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W8)
- [Build publico FITQ 5,5 bpw de karwin7664](https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-FITQ-5.5bpw)
- [Modelo base: meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
