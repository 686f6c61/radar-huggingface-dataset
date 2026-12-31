# Erayeray/raw2env-student

## Resumen

Raw2Env student es un repositorio de adaptadores LoRA publicados por el usuario Erayeray sobre el modelo base Qwen/Qwen3.5-9B. No es un modelo independiente, sino un conjunto de 108 checkpoints LoRA —12 de premisa, 60 principales y 36 de escalado— entrenados con ajuste supervisado para la iniciativa Raw2Env, orientada a mejorar el rendimiento en tareas de generación de código y entornos ejecutables (BIRD, SpreadsheetBench, BIM-Edit y DABstep). Cada slot cuenta con su propio fichero de pesos de 346 MB y 173.113.344 parámetros en float16, sin compartir tensores entre slots. El adaptador raíz corresponde a la copia de `main-bird-C-s1`.

La relevancia de este repositorio radica en que documenta de forma reproducible un estudio comparativo entre distintos brazos de entrenamiento (A a F, más el brazo humano H) con tres semillas cada uno, ofreciendo estimaciones de diferencia con intervalos de confianza del 95 %. El modelo base Qwen3.5-9B emplea una arquitectura híbrida de atención con 32 capas de texto: 8 de atención completa y 24 de atención lineal, con una torre de visión que permanece intacta en la adaptación. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-9B, característica híbrida con 8 capas de atención completa y 24 de atención lineal |
| Parametros totales | 173.113.344 por slot (adaptador); el modelo base no se incluye en los adaptadores |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 10.240 tokens durante el entrenamiento en BIRD; 32.768 en los demás dominios |
| Tipos de cuantizacion | No disponible en la información del repositorio |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT); 37,4 GB de tamaño total del repositorio |
| Rank / alpha / dropout | 64 / 128 / 0 |
| Modulos adaptados | 248 proyecciones lineales en 32 capas de texto; torre de visión sin cambios |
| Tensores por slot | 496 (`lora_A` y `lora_B` por proyección), 173.113.344 parámetros, float16, 346 MB |
| Revision del modelo base | `c202236235762e1c871ad0ccb60c8ee5ba337b9a` |

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre Qwen/Qwen3.5-9B mediante LoRA con rango 64, alpha 128 y dropout 0, exclusivamente sobre las 248 proyecciones lineales de las 32 capas de texto; la torre de visión no se modifica. El entrenamiento se realizó con ajuste supervisado durante dos épocas, optimizador AdamW, tasa de aprendizaje 1e-4, decaimiento de peso 0, recorte de gradiente 1,0, calentamiento del 3 % y decaimiento coseno hasta 0. La longitud máxima fue de 10.240 tokens en BIRD y 32.768 en los demás dominios. Las semillas 1 a 3 varían la inicialización y el orden de los datos dentro del mismo brazo; solo se guardó el checkpoint final y cada slot incluye un `training_record.json` con ejemplos, pasos de optimizador, pérdida final, marca temporal y semilla.

Las familias de adaptadores son: Premise (12 slots, tareas de constructor BIRD: brazos D, E, F y brazo humano H), Main (60 slots: cuatro dominios × brazos B, C, D, E, F × tres semillas) y Scaling (36 slots: BIRD, brazos B, C y D con 25, 100, 200 y 400 entornos). Los puntos de escalado n=50 corresponden a los runs principales de BIRD B/C/D, no son checkpoints adicionales; el brazo base A utiliza el modelo base sin adaptador.

## Capacidades

- Generación de código y consultas SQL sobre el conjunto de datos BIRD.
- Manipulación de hojas de cálculo evaluada en SpreadsheetBench.
- Edición y manipulación de modelos BIM (BIM-Edit).
- Tareas de análisis de datos e interfaces de API evaluadas en DABstep.
- Razonamiento multi-paso implícito en tareas de construcción de entornos ejecutables.
- Aprendizaje por imitación de un constructor de entornos (Raw2Env) mediante ajuste supervisado.
- No se documenta soporte específico de tool calling, function calling, modo thinking explícito ni capacidades multilingües.

## Casos de uso

- **Reproducción del estudio Raw2Env:** cargar cada slot concreto (por ejemplo `slots/premise-bird-D-s1`) y repetir las comparaciones entre brazos para validar las diferencias publicadas. Es el uso principal declarado por el autor.
- **Generación de SQL en BIRD:** usar el adaptador `main-bird-C-s1` sobre Qwen3.5-9B con contexto de hasta 10.240 tokens para resolver consultas sobre el esquema BIRD, donde el estudio reporta +1,50 puntos de exactitud de ejecución frente al brazo B.
- **Automatización de hojas de cálculo:** emplear la familia Main (dominio SpreadsheetBench) para asistir en la edición programática de hojas, con una ventaja modestamente positiva frente al brazo B (+1,20 puntos, intervalo que cruza cero).
- **Revisión y edición de modelos BIM:** aplicar los adaptadores del dominio BIM-Edit en pipelines de construcción o ingeniería que requieran modificar modelos estructurales descritos en texto.
- **Inicialización de nuevos estudiantes:** usar cualquier slot como punto de partida para entrenar un Nuevo estudiante sobre tareas similares, aprovechando el rango 64 y los 173 M de parámetros adaptados.
- **Análisis de escalado de entornos:** estudiar el impacto del número de entornos de entrenamiento (25 a 400) usando la familia Scaling, donde el estudio observa una pendiente de 1,48 puntos por duplicación (48,1 → 54,1 en BIRD para el brazo C).
- **Investigación comparativa de brazos:** comparar sistemáticamente brazos B, C, D, E y F con semillas controladas para aislar el efecto de cada técnica de entrenamiento.

## Benchmarks y rendimiento

Los resultados publicados son estimaciones de diferencia en exactitud de ejecución (puntos porcentuales) con intervalos de confianza pareados del 95 %:

| Resultado | Estimacion [IC 95 %] |
|---|---|
| Premise T1 D − A | +7,00 [4,00; 10,00] |
| Premise T1 D − E | +3,80 [1,41; 6,19] |
| Premise T1 D − F | +2,80 [1,09; 4,51] |
| Main media C − B | +1,15 [0,49; 1,81] |
| Main media C − E | +2,12 [1,06; 3,18] |
| Main media C − F | +1,05 [0,31; 1,79] |
| Main media C − D | −0,08 [−0,75; 0,59] |
| Main BIRD C − B | +1,50 [0,28; 2,72] |
| Main SpreadsheetBench C − B | +1,20 [−0,41; 2,81] |
| Main BIM-Edit C − B | +1,10 [−0,23; 2,43] |
| Main DABstep C − B | +0,80 [−0,28; 1,88] |
| Escalado BIRD C, 25 → 400 entornos | 48,1 → 54,1 (pendiente 1,48 por duplicación) |

La regla de decisión de premisa devolvió GO en T1 y se replicó en T2 y T3. No se han publicado resultados absolutos por benchmark ni métricas de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- **VRAM para inferencia del adaptador:** los adaptadores ocupan 346 MB en float16 por slot; debe sumarse la VRAM del modelo base Qwen3.5-9B (pesos en bfloat16 y capa de visión).
- **GPU recomendadas:** no disponible en la información del repositorio.
- **Compatibilidad con GPU de consumo:** no disponible en la información del repositorio.
- **Carga de un slot específico:** vía `PeftModel.from_pretrained(base, "Erayeray/raw2env-student", subfolder="slots/<slot>")` con Transformers y PEFT; el ejemplo de la model card usa `dtype=torch.bfloat16` y `device_map="auto"`.
- **Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI):** no disponible.
- **Latencia y throughput:** no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Raw2Env student (Erayeray) | Adaptador LoRA de 173 M sobre Qwen3.5-9B | 10.240 (BIRD) / 32.768 (otros) | Diferencias de +1,15 puntos de media (C − B) sobre exactitud de ejecución | Apache-2.0 | Hugging Face (PEFT) |
| Qwen/Qwen3.5-9B | 9B | No disponible | Base de referencia (brazo A) | Apache-2.0 | Hugging Face |
| Otros adaptadores LoRA sobre Qwen3.5-9B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- **Contaminación de benchmarks:** BIRD y los demás benchmarks son públicos y podrían haber sido vistos por el modelo base; el autor recomienda usar contrastes pareados entre brazos y no puntuaciones absolutas para atribuir efectos del entrenamiento.
- **Alcance de la evaluación:** tres semillas por brazo y una ejecución base por conjunto; los intervalos cubren variación de ítems y semillas, no la variación de entrenar un nuevo constructor o muestrear un dominio nuevo.
- **Sesgos y seguridad:** no evaluados de forma separada; se heredan las limitaciones del modelo base y el entrenamiento sobre entornos puede propagar errores del evaluador (grader).
- **Idiomas soportados:** no disponibles; no se documenta cobertura multilingüe.
- **Uso comercial:** permitido bajo Apache-2.0 según la model card, que indica que los adaptadores no contienen datos de benchmarks.
- **Contexto:** la longitud de entrenamiento se limita a 10.240 tokens en BIRD y 32.768 en los demás dominios; usos con ventanas mayores no están respaldados por el entrenamiento.
- **Formato:** los slots no comparten tensores; es necesario seleccionar explícitamente el `subfolder` correcto, y el adaptador raíz corresponde a `main-bird-C-s1`, no a un adaptador genérico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Erayeray/raw2env-student
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Manifiesto de slots: https://github.com/erikcik/raw2env-lab/blob/main/registry/slots.json
- Resultados completos del estudio: https://github.com/erikcik/raw2env-lab/blob/main/results/results.json
- Repositorio del laboratorio Raw2Env: https://github.com/erikcik/raw2env-lab
