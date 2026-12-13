# es-hetero/ckpt-bigbench

## Resumen

`ckpt-bigbench` es un repositorio de checkpoints de ajuste fino mediante estrategias evolutivas (Evolution Strategies, ES) publicado por el usuario `es-hetero`. No es un modelo entrenado desde cero, sino una colección de pesos resultantes de aplicar ES sobre tres modelos base de instrucciones de tamaño medio: `NousResearch/Meta-Llama-3.1-8B-Instruct`, `allenai/OLMo-2-1124-7B-Instruct` y `Qwen/Qwen2.5-7B-Instruct`. El entrenamiento se realizó con la serie de 78 tareas de BIG-Bench, sobre infraestructura IBM Blue Vela, con una configuración homogénea: ARM heterogéneo, población de 30 miembros y 500 iteraciones por ejecución.

El interés del repositorio es metodológico más que de producto: documenta sistemáticamente el efecto de distintos hiperparámetros de ES (ponderación de tareas equilibrada o natural, tamaño de lote por miembro, regla de shaping y tasa de aprendizaje en una escalera de step-size) manteniendo constante el resto del protocolo. Cada ejecución se publica con sus checkpoints periódicos (`iter<N>.pth`) y un guardado final (`final/pytorch_model.pth`), que el autor marca explícitamente como los pesos canónicos de fin de ejecución.

El tamaño del repositorio, 2378,8 GB, refleja la acumulación de decenas de ejecuciones con checkpoints intermedios en bf16. Los pesos están guardados como state dicts con nombres de parámetros de vLLM (proyecciones fusionadas `qkv_proj` y `gate_up_proj`), lo que condiciona su carga y despliegue. No hay información publicada sobre licencia, idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de los modelos base: Llama 3.1 8B, OLMo-2 7B, Qwen2.5 7B); ajuste fino por Evolution Strategies |
| Parametros totales | 7B u 8B según la ejecución (8B para Llama 3.1, 7B para OLMo-2 y Qwen2.5) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (depende del modelo base: 128K en Llama 3.1 8B, 32K en Qwen2.5 7B, 4K en OLMo-2 7B) |
| Tipos de cuantizacion | no disponible; los pesos publicados son state dicts en bf16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.pth` (state dicts PyTorch en bf16, con nombres de parámetros de vLLM: `qkv_proj`, `gate_up_proj` fusionados) |

## Arquitectura y entrenamiento

Los checkpoints no definen una arquitectura propia: son los pesos de tres modelos base de instrucciones (Llama 3.1 8B, OLMo-2 7B y Qwen2.5 7B) tras un proceso de ajuste fino con Evolution Strategies. El protocolo es uniforme en todas las ejecuciones: ARM heterogéneo, población de 30 miembros, 500 iteraciones y evaluación sobre las 78 tareas de BIG-Bench. El nombre de cada ejecución codifica la variante experimental: modelo base, ponderación de tareas (`bal` para equilibrada, `nat` para natural), tamaño de lote por miembro cuando difiere de 200 (por ejemplo `m400`) y, en la escalera de step-size, la regla de shaping y la tasa de aprendizaje (por ejemplo `nostd-a1e2`, `a5e3`).

Un detalle técnico relevante es que el guardado final no coincide con el último checkpoint periódico: el autor mide una diferencia relativa L2 de 0,002 a 0,004, frente a 0,008 que mueven diez iteraciones de ES, porque el guardado final se escribe unos pasos después del último periódico. Se publica una única copia por iteración: si coexisten guardado final y checkpoint periódico en la misma iteración, solo se conserva el final. Las ejecuciones en curso no se publican hasta alcanzar su objetivo y escribir un guardado final. Los pesos se almacenan en bf16 y son cargables por la ruta de reanudación del entrenador.

## Capacidades

- Generación de texto y razonamiento: heredadas de los modelos base de instrucciones (Llama 3.1 8B Instruct, OLMo-2 7B Instruct, Qwen2.5 7B Instruct).
- Evaluación en tareas diversas: el ajuste se realizó sobre las 78 tareas de BIG-Bench, que cubren razonamiento lingüístico, matemáticas, conocimiento común, lógica y tareas de sentido común.
- Soporte de tool calling: no disponible de forma explícita en la información proporcionada; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado para estos checkpoints.
- Capacidades multilingües: no disponibles; dependen del modelo base y no se especifican en la model card.
- Capacidad especial: los checkpoints están pensados para reanudar entrenamiento o para análisis comparativo de hiperparámetros de ES, no como modelos de inferencia listos para producción.

## Casos de uso

- Investigación en Evolution Strategies: reproducir o extender los experimentos comparando las variantes `bal` frente a `nat`, distintos tamaños de lote (`m400`) y la escalera de step-size (`a1e2` a `a5e3`) sobre el mismo protocolo de 500 iteraciones y población 30.
- Estudio del efecto de la ponderación de tareas: usar los pares `bal`/`nat` por modelo base para analizar cómo cambia el rendimiento en BIG-Bench al equilibrar o respetar la distribución natural de tareas.
- Análisis de trayectorias de entrenamiento: los checkpoints periódicos (hasta 50 en algunas ejecuciones, como `bb78-llama8b-bal-hetero`) permiten estudiar la evolución de los pesos y de las métricas a lo largo de las iteraciones.
- Reanudación de entrenamiento: los state dicts en bf16 con nombres de vLLM son cargables por la ruta de reanudación del entrenador, lo que facilita continuar ejecuciones desde un punto intermedio.
- Comparación entre familias de modelos base: al aplicar el mismo protocolo ES a Llama 3.1 8B, OLMo-2 7B y Qwen2.5 7B, el repositorio sirve para comparar la susceptibilidad de cada familia al ajuste por ES.
- Reproducibilidad de resultados: el guardado final canónico por ejecución permite verificar experimentos sin ambigüedad sobre qué pesos corresponden al final del entrenamiento.
- Despliegue experimental con vLLM: los nombres de parámetros fusionados permiten cargar los pesos en vLLM para evaluaciones de inferencia, aunque requieren conversión desde el formato `.pth`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el protocolo de evaluación (78 tareas de BIG-Bench) pero no incluye puntuaciones numéricas por ejecución.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; para un modelo de 7-8B en bf16 se requieren aproximadamente 14-16 GB de VRAM, y en cuantización de 8 bits alrededor de 8 GB, aunque estos valores no se confirman en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, un modelo de 7-8B en bf16 cabe en una A100 40 GB, H100 o RTX 4090 (24 GB).
- Cabe en GPU de consumo: previsiblemente sí para un modelo de 7-8B en cuantización de 8 o 4 bits en GPUs con 16-24 GB, aunque no se documenta en la model card.
- Opciones de despliegue: los pesos usan nombres de parámetros de vLLM (`qkv_proj`, `gate_up_proj` fusionados), lo que apunta a vLLM como opción principal; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo ocupa 2378,8 GB, por lo que descargar todas las ejecuciones requiere espacio considerable; conviene descargar solo la ejecución de interés.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo de ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ckpt-bigbench (Llama 3.1 8B) | 8B | no disponible (base: 128K) | Evolution Strategies sobre BIG-Bench | no disponible | Hugging Face, 0 descargas |
| ckpt-bigbench (OLMo-2 7B) | 7B | no disponible (base: 4K) | Evolution Strategies sobre BIG-Bench | no disponible | Hugging Face, 0 descargas |
| ckpt-bigbench (Qwen2.5 7B) | 7B | no disponible (base: 32K) | Evolution Strategies sobre BIG-Bench | no disponible | Hugging Face, 0 descargas |
| Modelos base originales | 7-8B | 4K-128K | RLHF/DPO e instrucción supervisada | Llama 3.1: licencia comunitaria; OLMo-2: Apache 2.0; Qwen2.5: Apache 2.0 | Ampliamente disponibles |

No se dispone de datos de rendimiento comparado entre estas ejecuciones y los modelos base originales, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- No es un modelo listo para producción: son checkpoints de investigación para reanudar entrenamiento o analizar hiperparámetros, no una versión final optimizada para inferencia.
- Licencia no especificada: al no indicarse licencia, no se puede confirmar el uso comercial; además, los pesos derivan de modelos base con licencias propias (Llama 3.1 tiene licencia comunitaria con restricciones), que se heredan.
- Idiomas no documentados: no hay información sobre cobertura multilingüe ni sobre el comportamiento en castellano.
- Riesgo de alucinación: no evaluado en la información disponible; es el propio de los modelos base de 7-8B tras un ajuste por ES sobre BIG-Bench.
- Sesgos: no documentados; se heredan los de los modelos base.
- Confusión entre checkpoints: el autor advierte que `final/pytorch_model.pth` y `iter<N>.pth` no son copias incluso con la misma N; usar el guardado final como referencia canónica.
- Formato no estándar: los state dicts en `.pth` con nombres de vLLM requieren conversión para usarse en la mayoría de frameworks de inferencia.
- Tamaño del repositorio: 2378,8 GB dificultan la descarga completa; es necesario seleccionar ejecuciones concretas.
- Sin métricas publicadas: no hay resultados de BIG-Bench ni de otros benchmarks que permitan validar la calidad de los checkpoints.
- Ejecuciones incompletas: las ejecuciones en curso no se publican hasta tener guardado final, por lo que el catálogo puede cambiar con el tiempo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/es-hetero/ckpt-bigbench
- Modelo base Llama 3.1 8B Instruct: https://huggingface.co/NousResearch/Meta-Llama-3.1-8B-Instruct
- Modelo base OLMo-2 7B Instruct: https://huggingface.co/allenai/OLMo-2-1124-7B-Instruct
- Modelo base Qwen2.5 7B Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Serie BIG-Bench: https://github.com/google/BIG-bench
