# dreamtensor/zils-lite-policy-01

## Resumen

Zils Lite policy-01 es un checkpoint derivado de vllm-sr/d3-lite (a su vez basado en Qwen3.5-0.8B) publicado por el usuario dreamtensor. Se trata de un modelo de decisión especializado en prioridades de política y excepciones, ajustado mediante un LoRA de rango 16 sobre el checkpoint base y fusionado posteriormente en el padre. El repositorio contiene únicamente los pesos y el índice necesarios para ejecutarse dentro del runtime de evaluación Zils d3-lite, que fija el tokenizador, la capa de respuesta y la configuración.

El modelo no es de propósito general: está pensado para un entorno de competición concreto y una distribución sintética estrecha. Su relevancia radica en que demuestra un flujo de ajuste muy ligero (un epoch, 64 pasos de optimizador, 256 casos sintéticos) que mejora métricas de calibración (Brier skill) y precisión frente al checkpoint de partida. La licencia Apache 2.0 y el formato safetensors facilitan su inspección y redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-0.8B (no se detalla variante exacta) |
| Parametros totales | no disponible (el recuento sin verificar no permite inferir tamaño) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16 tras la fusión) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de vllm-sr/d3-lite, que a su vez deriva de Qwen3.5-0.8B. El ajuste consistió en un epoch de entrenamiento LoRA en BF16 sobre 256 casos sintéticos originales, con rango 16, alpha 32, optimizador AdamW, tasa de aprendizaje 0.00002, 64 pasos de optimizador y semilla 20261126. El adaptador se fusionó en el modelo padre en FP32 sobre CPU con un factor de escala 2 antes de la conversión a BF16. Los tensores visuales y la cabeza de salida permanecen sin cambios respecto al padre.

El resultado es un modelo de decisión orientado a políticas y excepciones, no un asistente conversacional genérico. La model card indica explícitamente que debe ejecutarse con el tokenizador, la capa de respuesta y la configuración fijados por el runtime Zils d3-lite, lo que implica que el comportamiento fuera de ese entorno no está caracterizado.

## Capacidades

- Decisión binaria o probabilística sobre casos de política y excepciones dentro del runtime Zils.
- Salida calibrada en forma de probabilidad (se evalúa con Brier skill), no solo etiqueta.
- Integración con el tokenizador y la capa de respuesta del runtime Zils d3-lite.
- No se documentan capacidades de generación libre, tool calling, agentes, visión ni multilingüismo más allá de lo heredado del modelo base.
- Los tensores visuales del padre se conservan, pero no hay evidencia de que el ajuste los utilice ni de que el modelo ejecute tareas de visión en el runtime.

## Casos de uso

- Evaluación de prioridades de política en el runtime Zils: el modelo recibe un caso sintético y devuelve una decisión calibrada; es adecuado porque el ajuste se realizó específicamente sobre ese tipo de casos y el runtime fija el resto del pipeline.
- Clasificación de excepciones en flujos de decisión: puede usarse como capa de puntuación para decidir si un caso cae en una excepción definida por política, aprovechando la calibración medida con Brier skill.
- Calibración de umbrales en sistemas de decisión: al producir probabilidades, permite ajustar umbrales operativos según el coste de falsos positivos y negativos.
- Investigación sobre ajuste LoRA de bajo coste: sirve como referencia reproducible de un flujo de 64 pasos con semilla y hiperparámetros documentados.
- Competición Zils: el repositorio se publica expresamente para la competición, por lo que su uso principal es participar en las rondas con el runtime indicado.
- Validación de pipelines de fusión de adaptadores: el procedimiento de fusión en FP32 con escala 2 y conversión posterior a BF16 puede replicarse como caso de estudio en herramientas de merge de LoRA.

## Benchmarks y rendimiento

| Metrica | Resultado frente al checkpoint de partida |
|---|---|
| Brier skill | +8.813 puntos (intervalo bootstrap por dominio al 95 %: 3.961 a 14.601) |
| Accuracy | +3.125 puntos porcentuales |
| Conjunto de evaluación | 256 casos sintéticos en 8 dominios reservados y 64 casos de calibración |

Los ocho dominios están incluidos en la evaluación. Los resultados cubren una distribución sintética estrecha y el rendimiento en rondas privadas de Zils u otras tareas es desconocido.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repo es de 1.7 GB, pero el recuento de parámetros no está verificado y la model card no infiere tamaño a partir de los pesos.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no determinada; depende del tamaño real del modelo base Qwen3.5-0.8B y del runtime Zils, que no se detalla.
- Opciones de despliegue: el modelo está pensado para el runtime Zils d3-lite con su tokenizador y configuración fijados. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dreamtensor/zils-lite-policy-01 | no disponible | no disponible | +8.813 Brier skill y +3.125 pp accuracy frente a vllm-sr/d3-lite en 256 casos sintéticos | Apache 2.0 | Hugging Face |
| vllm-sr/d3-lite | no disponible | no disponible | checkpoint de partida | no disponible | Hugging Face |
| Qwen/Qwen3.5-0.8B | 0.8B (según nombre) | no disponible | modelo base generalista | no disponible | Hugging Face |

No se dispone de comparativas con otros modelos de decisión de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los resultados proceden de una distribución sintética estrecha (256 casos en 8 dominios y 64 de calibración); no hay garantía de generalización a datos reales.
- El rendimiento en rondas privadas de Zils y en otras tareas es desconocido.
- No existe evaluación de seguridad independiente; el modelo hereda las limitaciones de su padre.
- El modelo requiere el tokenizador, la capa de respuesta y la configuración del runtime Zils d3-lite; usarlo fuera de ese entorno puede producir resultados no caracterizados.
- Los tensores visuales del padre se conservan sin cambios, pero no hay evidencia de que el ajuste los aproveche.
- Sesgos conocidos: no documentados, pero heredados del modelo base Qwen3.5-0.8B.
- Riesgo de alucinación: no evaluado en este checkpoint; al ser un modelo de decisión con salida calibrada, el riesgo se traslada a la capa de respuesta del runtime.
- Restricciones de licencia: Apache 2.0 con el LICENSE y NOTICE upstream; se permite uso comercial siempre que se respeten las condiciones de atribución.

## Enlaces

- Hugging Face: https://huggingface.co/dreamtensor/zils-lite-policy-01
- Modelo base vllm-sr/d3-lite (revisión referenciada): https://huggingface.co/vllm-sr/d3-lite/tree/03560c26f5199c3c04129a2ccb38960c913635e0
- Modelo original Qwen/Qwen3.5-0.8B (revisión referenciada): https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
