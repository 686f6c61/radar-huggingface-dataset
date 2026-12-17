# Arvind13s/safetrace-oiics-v3-qwen3.5-4b-lora

## Resumen

SafeTrace OIICS v3.0 es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario Arvind13s. Su proposito es clasificar narrativas de lesiones graves en el ambito laboral en cinco categorias del estandar OIICS v3.0 (Event, Nature, Body part, Source y Secondary source), una tarea de prediccion estructurada dentro del dominio de la seguridad ocupacional.

El adaptador se entreno mediante ajuste fino supervisado por instrucciones sobre 6.898 registros del dataset SafeTrace OIICS v3.0 Training, recopilados entre enero y septiembre de 2024, con rango LoRA 32, alpha 64 y una tasa de aprendizaje de 1e-5 durante 3 epocas configuradas. El repositorio ocupa 0,2 GB y contiene unicamente los pesos del adaptador y su configuracion, no el modelo base completo, que debe descargarse por separado.

Su relevancia actual es limitada pero especifica: se trata de una prueba de concepto temprana (0 descargas, 0 likes, creado en diciembre de 2026) para codificacion asistida de incidentes laborales. El autor declara explicitamente que la evaluacion independiente sobre el conjunto de test de 2025 esta pendiente y que la compatibilidad de carga del modelo no se ha verificado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (adaptador LoRA sobre base de 4B; rango 32, alpha 64) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-4B, no especificada en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA PEFT; requiere el modelo base Qwen/Qwen3.5-4B) |

## Arquitectura y entrenamiento

El adaptador utiliza Low-Rank Adaptation (LoRA) con rango 32 y alpha 64 sobre el modelo base Qwen/Qwen3.5-4B, un transformer de 4.000 millones de parametros. El entrenamiento consistio en ajuste fino supervisado por instrucciones (supervised instruction fine-tuning) sobre el dataset SafeTrace OIICS v3.0 Training, con 6.898 registros de narrativas de lesiones graves recopilados entre enero y septiembre de 2024. Se configuraron 3 epocas con tasa de aprendizaje 1e-5 y sin aumento de datos (augmentation: None).

Un detalle tecnico destacable es que el autor selecciono las columnas originales de prompt y completion para el entrenamiento, descartando explicitamente los completions reescritos del conjunto "Rewritten Adaptive Data" como ground truth. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La evaluacion reportada (92,98% de tasa de victoria comparativa en el panel Adaption AutoScientist) no corresponde a exactitud de clasificacion, segun advierte el propio autor.

## Capacidades

- Clasificacion de narrativas de incidentes laborales en cinco categorias OIICS v3.0: Event, Nature, Body part, Source y Secondary source.
- Generacion de texto conversacional y prediccion estructurada (pipeline text-generation, tag structured-prediction).
- Ajuste fino especifico de dominio para seguridad ocupacional.
- Capacidades heredadas del modelo base Qwen/Qwen3.5-4B no documentadas en la ficha (no disponible).
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Codificacion asistida de partes de accidente: el adaptador recibe la narrativa textual de una lesion grave y devuelve las cinco categorias OIICS, reduciendo el tiempo de codificacion manual en departamentos de prevencion de riesgos.
- Investigacion en seguridad ocupacional: clasificacion masiva de narrativas historicas para construir series temporales de eventos, naturalezas y partes del cuerpo afectadas.
- Soporte a la decision en mutuas y aseguradoras: generacion de borradores de codificacion OIICS que un revisor humano valida antes de incorporarse a expedientes.
- Analisis de tendencias por fuente y fuente secundaria: agrupacion automatica de incidentes por agente material para detectar patrones recurrentes en plantas industriales.
- Integracion en pipelines de inspeccion: preetiquetado de informes de inspeccion para priorizar revisiones humanas segun la gravedad o la categoria asignada.
- Formacion y auditoria: generacion de ejemplos etiquetados para calibrar criterios entre codificadores humanos y detectar discrepancias de codificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que la evaluacion independiente sobre el conjunto de test de 2025 esta pendiente y que el 92,98% de tasa de victoria comparativa del panel Adaption AutoScientist no es una metrica de exactitud de clasificacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; al cargar el adaptador sobre Qwen/Qwen3.5-4B en precision de 16 bits se estiman aproximadamente 8-9 GB de VRAM, y en cuantizacion de 4 bits del modelo base, alrededor de 3-4 GB (estimacion orientativa no confirmada por el autor).
- GPU recomendadas: no disponibles; cualquier GPU capaz de ejecutar el modelo base Qwen/Qwen3.5-4B.
- Compatibilidad con GPU de consumo: previsiblemente si en tarjetas con 8 GB o mas de VRAM en cuantizacion, aunque no verificado.
- Opciones de despliegue: PEFT con Transformers; el autor advierte que la compatibilidad de carga del modelo no se ha verificado de forma independiente. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de clasificacion OIICS ni adaptadores LoRA equivalentes sobre Qwen3.5-4B.

## Limitaciones y advertencias

- Evaluacion independiente pendiente: no existen metricas de exactitud sobre el conjunto de test de 2025.
- Compatibilidad de carga del modelo no verificada de forma independiente.
- Las predicciones pueden contener codigos inexactos o incompletos.
- Requiere descargar por separado el modelo base Qwen/Qwen3.5-4B.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idioma y sesgos: no documentados; el dataset de entrenamiento procede de un unico periodo (enero-septiembre de 2024), con posible sesgo temporal y de dominio.
- El autor exige revision humana y prohibe usar las predicciones como unica base para decisiones de seguridad, regulatorias, legales, de seguros o de empleo.
- No se documenta soporte de tool calling, agentes ni capacidades multilingues.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Arvind13s/safetrace-oiics-v3-qwen3.5-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
