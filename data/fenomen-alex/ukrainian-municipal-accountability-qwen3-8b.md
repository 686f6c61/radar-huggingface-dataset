# Fenomen-Alex/ukrainian-municipal-accountability-qwen3-8b

## Resumen

Ukrainian municipal accountability — Qwen3-8B v2 es un ajuste fino del modelo Qwen3-8B en su variante cuantizada a 4 bits para MLX, desarrollado por Fenomen-Alex. Su función es convertir quejas vecinales redactadas en ucraniano, a menudo desordenadas y con varios problemas mezclados, en un objeto JSON estructurado que describe uno o varios temas con cinco claves fijas: dominio, problema, objeto, acción solicitada y atributos. El dominio se restringe a un vocabulario cerrado de trece valores (beneficios, comercio, construcción, electricidad, gobierno, calefacción, vivienda, otros, pagos, carreteras, saneamiento, transporte y agua).

El modelo parte de `mlx-community/Qwen3-8B-4bit`, con 8.190.735.360 parámetros y pesos en formato safetensors de 4 bits con grupo de cuantización de 64. Se trata de un LoRA de rango 8 y alpha 20 aplicado sobre 16 módulos de las capas 20 a 35 del decodificador, posteriormente fusionado en los pesos base, por lo que el repositorio es autocontenido y no requiere un adaptador PEFT en tiempo de carga. La licencia es Apache 2.0.

Su relevancia es acotada pero concreta: demuestra un flujo completo de ajuste fino con supervisión débil sobre datos municipales reales, con un contrato de servicio extremadamente estricto y un conjunto de verificación reproducible. No es un modelo de propósito general, sino un componente especializado para pipelines de triaje de reclamaciones ciudadanas en ucraniano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste LoRA fusionado |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (longitud maxima de secuencia en entrenamiento: 2048) |
| Tipos de cuantizacion | 4 bits, tamano de grupo 64 |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4.607.731.712 bytes en 907 tensores) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3 con 8.190 millones de parámetros, servido en su variante MLX de 4 bits. Sobre esa base se aplicó un LoRA de rango 8, alpha 20 y dropout 0.0 sobre 16 módulos de las capas 20 a 35 del decodificador, lo que supone 224 tensores adaptados. El entrenamiento se realizó durante 800 iteraciones con batch 2 y acumulación de gradiente 2 (efectivo 4), optimizador AdamW con tasa de aprendizaje 1e-4, longitud máxima de secuencia 2048, semilla 42 y enmascaramiento de los tokens del prompt en la pérdida. Los pesos resultantes se fusionaron en la base, eliminando la necesidad de cargar un adaptador.

El conjunto de entrenamiento consta de 8.519 ejemplos: 5.384 de la versión 1 de un solo tema y 3.135 de aumento multi-tema, de los cuales solo 264 son descomposiciones reales (multiplicadas por 12) y 2.871 son sintéticas (multiplicadas por 3). Esto implica que el 97,75% del aumento multi-tema es sintético y que su cobertura de dominios está sesgada (saneamiento 567, carreteras 347, agua 293). El conjunto de validación (1.124) y el de test (329) están congelados y se verificó que no solapan con el entrenamiento ni con el conjunto multi-tema. La innovación técnica destacable no está en la arquitectura sino en el contrato de servicio: el modelo exige un system prompt byte a byte idéntico al de entrenamiento, `enable_thinking=false`, temperatura 0.0 y un máximo de 800 tokens, con plantilla de chat incluida en el repositorio.

## Capacidades

- Segmentación de temas múltiples: descompone una reclamación con varios problemas en un array `topics` con una entrada por asunto.
- Clasificación cerrada en 13 dominios municipales predefinidos.
- Extracción de campos estructurados: `issue`, `object`, `requested_action` y `attributes` para cada tema.
- Generación de JSON válido y conforme a esquema, con tasa de parseo de 1.000 en el conjunto de test congelado.
- Comprensión de texto ucraniano coloquial, desordenado y con digresiones.
- No soporta tool calling ni function calling según la información disponible.
- No soporta agentes ni razonamiento multi-paso; de hecho, el modo thinking debe desactivarse explícitamente.
- No tiene capacidades de visión ni audio.
- Monolingüe: únicamente ucraniano.

## Casos de uso

- Triaje de reclamaciones vecinales: el modelo recibe el texto libre de una queja y devuelve un JSON con el dominio y el problema, lo que permite enrutar automáticamente cada caso al departamento municipal correspondiente (carreteras, agua, saneamiento, etc.).
- Separación de quejas multi-asunto: cuando un ciudadano mezcla varios problemas en un mismo escrito, el array `topics` permite crear tickets independientes por cada asunto, evitando que se pierdan incidencias secundarias.
- Alimentación de sistemas de ticketing: la salida estructurada encaja directamente en el esquema de una base de datos de incidencias, con campos como objeto afectado y acción solicitada, sin necesidad de post-procesado manual.
- Análisis agregado de la demanda ciudadana: al clasificar grandes volúmenes de reclamaciones por dominio, un ayuntamiento puede medir qué áreas concentran más quejas y priorizar presupuesto.
- Extracción de la acción solicitada: el campo `requested_action` permite distinguir entre quejas descriptivas y peticiones concretas, útil para medir la carga de trabajo real de cada servicio.
- Prototipado y evaluación de pipelines de supervisión débil: el repositorio incluye scripts de verificación (`verify_v2.py`) y un cargador de referencia (`serve_v2.py`), lo que lo convierte en una base reproducible para experimentar con etiquetado débil en dominios administrativos.
- Despliegue local en estaciones de trabajo: al ser un modelo de 4 bits para MLX, puede ejecutarse en un Mac con memoria unificada suficiente, sin depender de infraestructura en la nube.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test congelado (n=329), según la model card:

| Metrica | Valor |
|---|---|
| Tasa de parseo JSON | 1.000 |
| Validez de esquema | 0.997 |
| Precision de dominio | 0.839 |

La model card se interrumpe en la tabla de resultados tras la precisión de dominio, por lo que no se dispone del resto de métricas. En cuanto a verificación del contrato de servicio, se reportan 9/9 casos correctos tanto en MLX nativo como en un servidor HTTP de LM Studio, y un total de 251 pruebas superadas y 1 omitida. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 4,6 GB, correspondiente a pesos de 4 bits; la VRAM o memoria unificada necesaria para inferencia ronda ese tamaño más el overhead del runtime.
- Diseñado para MLX, por lo que el entorno natural es un Mac con chip Apple Silicon y memoria unificada suficiente (16 GB o más recomendable).
- También se ha validado su uso mediante un servidor compatible con OpenAI en LM Studio, con temperatura 0 y límite de 800 tokens.
- Cabe en GPU de consumo con al menos 6-8 GB de VRAM si se convierte a un formato compatible con llama.cpp u Ollama, aunque no se documenta ese camino en la información disponible.
- Opciones de despliegue documentadas: MLX nativo, LM Studio y servidores compatibles con OpenAI (mlx-lm, vLLM, TGI según la model card).
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ukrainian municipal accountability — Qwen3-8B v2 | 8.190 M | no disponible | Clasificacion de quejas municipales en ucraniano | Apache 2.0 | Hugging Face (MLX) |
| Qwen3-8B (base) | 8.190 M | no disponible | Proposito general, multilingue | Apache 2.0 | Hugging Face |
| Qwen3-8B-4bit (MLX) | 8.190 M | no disponible | Proposito general cuantizado para MLX | Apache 2.0 | Hugging Face |

La comparación con alternativas especializadas en clasificación de quejas municipales en ucraniano no está disponible en la información proporcionada. Frente a su base, este modelo sacrifica generalidad y capacidades de razonamiento a cambio de una salida JSON estricta en un dominio cerrado, con la contrapartida de una sensibilidad extrema al formato del prompt.

## Limitaciones y advertencias

- El payload generado es una aproximación de etiqueta débil, no una clasificación autoritativa; no debe usarse como decisión final sin revisión humana.
- Sensibilidad extrema al formato del prompt: un system prompt parafraseado, un template distinto o el modo thinking activado producen salidas degeneradas (signos de exclamación literales, prosa repetida, markdown irrelevante).
- El 97,75% del aumento multi-tema es sintético y su cobertura de dominios está sesgada, lo que puede infrarepresentar dominios poco frecuentes en el conjunto sintético.
- Monolingüe: solo ucraniano; no se ha validado en otros idiomas ni en variantes dialectales.
- Riesgo de alucinación en el campo `requested_action`: la verificación incluye una comprobación explícita de que no se fabrique una acción solicitada inexistente.
- Diferencias numéricas entre runtimes: MLX nativo y el servidor de LM Studio produjeron texto idéntico solo en 5 de 9 casos, con variaciones en campos marginales como `object` y una palabra de `issue`.
- La longitud de contexto efectiva no está documentada; el entrenamiento usó secuencias de hasta 2048 tokens.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad de las etiquetas en producción.
- No debe repararse la salida con expresiones regulares que busquen llaves, ya que enmascara bloques de pensamiento y envoltorios en lugar de corregir la causa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fenomen-Alex/ukrainian-municipal-accountability-qwen3-8b
- Repositorio del proyecto: https://github.com/Fenomen-Alex/ukrainian-municipal-accountability
- Script de construcción del dataset: https://github.com/Fenomen-Alex/ukrainian-municipal-accountability/blob/master/ml/tune/build_dataset.py
- Documentación de servicio v2: https://github.com/Fenomen-Alex/ukrainian-municipal-accountability/blob/master/ml/tune/V2_SERVING.md
- Cargador de referencia: https://github.com/Fenomen-Alex/ukrainian-municipal-accountability/blob/master/ml/tune/serve_v2.py
- Modelo base: https://huggingface.co/mlx-community/Qwen3-8B-4bit
