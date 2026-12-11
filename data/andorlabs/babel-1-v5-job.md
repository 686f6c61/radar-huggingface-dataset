# andorlabs/babel-1-v5-job

## Resumen

BABEL-1 v5 job es un paquete de evaluación congelado publicado por andorlabs para el modelo adaptador babel-1-v5, desarrollado para la competición White Circle Halo. No se trata de un modelo completo, sino de un bundle que contiene el adaptador PEFT entrenado con Halo 1.3.0, el tokenizador no-thinking, los 33 paquetes congelados de `challenge_v1`, el código del trabajo y las generaciones y puntuaciones en bruto de cada ejecución. El adaptador se monta sobre el modelo base Qwen/Qwen3.6-35B-A3B.

El propósito del paquete es permitir la reproducción exacta de los resultados de evaluación del adaptador: desde un fork público se puede lanzar `bash competition/babel-1/hf-job/evaluate.sh`, que se ejecuta en una GPU H200 de HF Jobs durante aproximadamente 70 minutos y reporta macro-F1, precisión de decisión y la métrica unsafe-go tanto para el modelo base como para v5.

La relevancia de esta ficha es acotada: el repositorio no documenta arquitectura propia, datos de entrenamiento ni benchmarks generales, sino un artefacto de evaluación reproducible. Toda la información técnica disponible proviene de los metadatos del repositorio y de la model card del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT sobre modelo base Qwen/Qwen3.6-35B-A3B (arquitectura del base no detallada en la información disponible) |
| Parámetros totales | No disponible (depende del modelo base; el adaptador no declara recuento) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT (library_name: peft) entrenado con Halo 1.3.0 sobre el modelo base Qwen/Qwen3.6-35B-A3B. La model card no describe la arquitectura interna del adaptador ni del modelo base, ni detalla la composición del dataset de entrenamiento, el número de tokens utilizados o si se aplicaron técnicas de RLHF o DPO. El adaptador se acompaña de un tokenizador específico no-thinking.

El componente diferencial es el paquete de evaluación: 33 paquetes congelados de `challenge_v1` (con hash sha256 `27577d6c…18641`), el código del trabajo en `code/` y las generaciones y puntuaciones en bruto en `results/`, con la ejecución principal identificada como `results/9c6f8d1b30f7ae270895`. Esta estructura está pensada para reproducibilidad y auditoría de resultados, no para inferencia general.

## Capacidades

- Evaluación reproducible de un adaptador PEFT sobre Qwen/Qwen3.6-35B-A3B mediante un script público.
- Cálculo de métricas de clasificación y decisión: macro-F1, precisión de decisión y unsafe-go.
- Comparación directa entre el modelo base y el adaptador v5 en el mismo conjunto de evaluación.
- Tokenizador no-thinking incluido en el paquete.
- No se documentan capacidades de generación, razonamiento, código, matemáticas, visión, tool calling ni agentes en la información disponible.
- No se documentan capacidades multilingües en la información disponible.

## Casos de uso

- Reproducción de resultados de competición: ejecutar `evaluate.sh` en una H200 de HF Jobs para regenerar las métricas publicadas y verificar la coherencia del bundle.
- Auditoría de adaptadores PEFT: inspeccionar `results/` para revisar las generaciones en bruto y las puntuaciones de cada ejecución del adaptador v5.
- Comparación base frente a adaptador: usar el script para obtener macro-F1, precisión de decisión y unsafe-go de ambos y cuantificar la mejora del ajuste.
- Desarrollo de pipelines de evaluación: reutilizar `code/` y los 33 paquetes congelados de `challenge_v1` como base para evaluaciones propias con integridad verificable por sha256.
- Investigación en seguridad de modelos: analizar la métrica unsafe-go y las generaciones asociadas para estudiar el comportamiento del adaptador en escenarios de riesgo.
- Integración en flujos de CI: incorporar la evaluación congelada como prueba de regresión al iterar sobre adaptadores derivados de Qwen/Qwen3.6-35B-A3B.

## Benchmarks y rendimiento

La model card indica que el script de evaluación imprime macro-F1, precisión de decisión y unsafe-go para el modelo base y para v5, pero no se han publicado los valores numéricos en la información disponible.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el adaptador se monta sobre Qwen/Qwen3.6-35B-A3B, cuyo peso completo condiciona el requisito.
- GPU recomendada para la evaluación oficial: una H200 en HF Jobs, con un tiempo de ejecución de aproximadamente 70 minutos.
- Viabilidad en GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: el paquete está orientado a HF Jobs mediante `evaluate.sh`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento que permitan una comparación fundamentada.

## Limitaciones y advertencias

- El repositorio es un bundle de evaluación, no un modelo listo para inferencia general; su uso previsto es la reproducción de la competición.
- El tamaño del repositorio aparece como 0.0 GB, lo que sugiere que los pesos del adaptador podrían no estar materializados o que el dato de tamaño no es fiable.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de idioma en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.6-35B-A3B puede tener sus propias condiciones que deben verificarse por separado.
- No se especifican requisitos de hardware fuera del entorno de evaluación oficial con H200.
- El adaptador incluye un tokenizador no-thinking; no se documenta el comportamiento con etiquetas think.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/andorlabs/babel-1-v5-job
- Modelo adaptador referenciado: https://huggingface.co/andorlabs/babel-1-v5
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
