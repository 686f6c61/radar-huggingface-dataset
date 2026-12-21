# agu18dec/mobench-pref-source

## Resumen

`agu18dec/mobench-pref-source` es un adaptador PEFT (LoRA) publicado por el usuario `agu18dec` sobre el modelo base `allenai/Olmo-3-7B-Instruct-SFT`. Por sus etiquetas (`model-organism`, `interpretability`, `olmo-3`, `mobench`, `pref-source`), se trata de un "organismo de modelo" experimental: una modificación deliberada del comportamiento del modelo base, orientada a estudiar preferencias o sesgos inducidos en el contexto de la investigación de interpretabilidad y del benchmark MOBench.

El repositorio ocupa 0,6 GB y se distribuye en formato safetensors bajo la librería `peft`, con licencia Apache 2.0 y acceso restringido (gated) en Hugging Face. No es un modelo de producción: es un artefacto de investigación cuyo interés radica en analizar cómo un adaptador de bajo rango altera el comportamiento del modelo base, no en ofrecer una capacidad nueva de generación.

Su relevancia actual es metodológica: los organismos de modelo permiten validar técnicas de detección de comportamientos inducidos (preferencias, sesgos, puertas traseras) antes de aplicarlas a modelos reales. Al estar construido sobre OLMo 3, un modelo completamente abierto en datos y receta de entrenamiento, facilita la reproducibilidad del análisis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer decoder-only (modelo base OLMo 3 7B) |
| Parametros totales | No disponible (el adaptador ocupa 0,6 GB en disco; el base tiene ~7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT de tipo LoRA que se carga sobre `allenai/Olmo-3-7B-Instruct-SFT`, un modelo de 7.000 millones de parámetros de la familia OLMo 3 de AI2, ajustado con supervisión (SFT) para seguir instrucciones. El adaptador modifica un subconjunto de pesos del modelo base mediante matrices de bajo rango; no se ha publicado información sobre el rango, los módulos objetivo, la tasa de aprendizaje ni el número de pasos de entrenamiento.

Por las etiquetas `model-organism` y `pref-source`, el adaptador parece entrenado para inducir un sesgo o preferencia concreta en las respuestas del modelo, con fines de interpretabilidad y evaluación (MOBench). No hay información pública sobre el dataset utilizado, el proceso de entrenamiento ni si hubo etapas de RLHF o DPO adicionales. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés heredada del modelo base OLMo 3 7B Instruct.
- Seguimiento de instrucciones (el base está ajustado con SFT).
- Razonamiento y código: capacidades propias del modelo base, no documentadas específicamente para este adaptador.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Capacidad especial: el adaptador está diseñado para inducir un comportamiento de "preferencia" analizable en estudios de interpretabilidad; no es una capacidad funcional para el usuario final.

## Casos de uso

- Investigación en interpretabilidad: cargar el adaptador sobre OLMo 3 7B Instruct y comparar las respuestas con y sin adaptador para caracterizar el sesgo o preferencia inducida, usando MOBench como protocolo de evaluación.
- Validación de detectores de comportamiento inducido: usar el organismo como caso controlado para probar técnicas de detección de sesgos o puertas traseras antes de aplicarlas a modelos de producción.
- Reproducibilidad de experimentos: al partir de OLMo 3, con datos y receta abiertos, permite replicar el análisis en entornos académicos con presupuesto limitado.
- Estudio de adaptadores LoRA: analizar cómo un adaptador de 0,6 GB altera el comportamiento de un modelo de 7B, midiendo el efecto por módulo y por capa.
- Evaluación de benchmarks de preferencias: generar respuestas controladas para calibrar métricas de preferencia en MOBench y comparar con el modelo base sin adaptador.
- Docencia y formación: ilustrar en cursos de seguridad de IA cómo se construye y detecta un organismo de modelo con herramientas PEFT estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador (0,6 GB) se suma al modelo base de 7B. En fp16, el base requiere aproximadamente 14-16 GB de VRAM; en cuantización de 4 bits, alrededor de 4-5 GB.
- GPU recomendadas: A100 40GB, H100, L40S para fp16; RTX 4090 (24 GB) suficiente en fp16 con margen; RTX 3090/4080 válidas en cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en fp16 y en GPUs de 8-12 GB con cuantización de 4 bits del modelo base.
- Opciones de despliegue: carga del adaptador con la librería `peft` sobre transformers; el modelo fusionado puede servirse con vLLM o TGI; para cuantización, llama.cpp u Ollama tras fusionar y convertir el adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| agu18dec/mobench-pref-source | Adaptador sobre 7B | No disponible | LoRA / organismo | Apache 2.0 | Gated en HF |
| allenai/Olmo-3-7B-Instruct-SFT | ~7B | No disponible | Modelo completo SFT | Apache 2.0 | Abierto en HF |
| Organismos de modelo tipo "sandbagging" o "backdoor" (literatura) | Variable | No disponible | Adaptadores o fine-tunes | Variable | Repositorios de investigación |

La comparación directa más relevante es con el propio modelo base: el adaptador no añade parámetros sustanciales (0,6 GB) pero modifica el comportamiento, que es precisamente el objeto de estudio. Frente a otros organismos de modelo de la literatura, este destaca por apoyarse en OLMo 3, totalmente abierto, lo que facilita la reproducibilidad.

## Limitaciones y advertencias

- Es un artefacto de investigación, no un modelo para producción; su comportamiento está deliberadamente sesgado hacia una preferencia concreta.
- Riesgo de alucinación: heredado del modelo base; no hay evaluación específica para este adaptador.
- Idioma: solo inglés según la etiqueta del repositorio.
- Licencia Apache 2.0 permite uso comercial del código y pesos, pero el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.
- No hay documentación sobre el dataset de entrenamiento del adaptador, lo que impide auditar el origen del sesgo inducido.
- El adaptador debe cargarse junto con el modelo base exacto (`allenai/Olmo-3-7B-Instruct-SFT`); usarlo con otra versión puede producir resultados inválidos.
- No se han publicado métricas de rendimiento ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/agu18dec/mobench-pref-source
- Modelo base: https://huggingface.co/allenai/Olmo-3-7B-Instruct-SFT
