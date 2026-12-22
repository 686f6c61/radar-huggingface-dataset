# lowkeybrisingr/ckpt-7b18ad2c

## Resumen
`lowkeybrisingr/ckpt-7b18ad2c` es un repositorio de archivo de checkpoints intermedios de un proceso de fine-tuning sobre el modelo base Qwen2.5-1.5B-Instruct. Lo publica el usuario `lowkeybrisingr` bajo licencia Apache 2.0 y no constituye un modelo liberado ni evaluado: la model card indica explicitamente que no hay resultados de evaluacion, instrucciones de uso ni soporte.

El repositorio ocupa 21,3 GB y organiza los pesos en ramas (`iter-<N>`) que contienen los shards de PyTorch (`.pt`) tal como los escribio el entrenador bajo el directorio `actor/`, junto con tokenizer, ficheros de configuracion y pequenos ficheros de estado del entrenador. Algunas ramas `iter-<N>-bf16` contienen los mismos pesos fusionados en un unico `model.safetensors` en bf16. Los estados del optimizador, cuando se conservan, residen en un repositorio separado con el sufijo `-trainer`.

Su relevancia es limitada para uso en produccion, pero puede ser util para investigacion sobre dinamica de fine-tuning, comparacion de checkpoints intermedios o recuperacion de pesos de una ejecucion concreta. No hay datos publicados sobre arquitectura modificada, datos de entrenamiento, hiperparametros ni rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen2.5-1.5B-Instruct (transformer decoder-only); detalles de la ejecucion de fine-tuning no disponibles |
| Parametros totales | 1,5B (heredados del modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32 768 tokens, pero no se confirma en este repo) |
| Tipos de cuantizacion | No disponible; pesos en `.pt` y `model.safetensors` en bf16 en las ramas `-bf16` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (shards bajo `actor/`) y `model.safetensors` en bf16 en ramas `iter-<N>-bf16` |

## Arquitectura y entrenamiento
La arquitectura subyacente corresponde a Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5B parametros. El repositorio no documenta cambios arquitectonicos introducidos durante el fine-tuning; los pesos se presentan "tal como los escribio el entrenador", lo que sugiere que se trata de checkpoints de una ejecucion estandar de ajuste fino supervisado o similar.

No se proporciona informacion sobre el dataset utilizado, el numero de tokens de entrenamiento, la composicion de los datos, ni si se aplicaron tecnicas como RLHF, DPO o SFT. Tampoco se indica el numero de iteraciones, la tasa de aprendizaje ni la configuracion del entrenador. La unica referencia estructural es la organizacion en ramas por iteracion (`iter-<N>`) y la mencion a estados del optimizador en un repositorio `-trainer` separado.

## Capacidades
- Generacion de texto autoregresiva heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento basico, generacion de codigo y matematicas elementales, en la medida en que el fine-tuning no las haya degradado (no hay evaluacion que lo confirme).
- Soporte de tool calling y function calling heredado del modelo base (no verificado tras el fine-tuning).
- Capacidades multilingues del modelo base (no verificadas en este checkpoint).
- No se documentan capacidades especiales adicionales (vision, audio, modo thinking, etc.).
- No hay garantia de que las capacidades del modelo base se conserven tras el fine-tuning.

## Casos de uso
- Investigacion sobre dinamica de fine-tuning: comparar checkpoints `iter-<N>` de una misma ejecucion para estudiar convergencia, olvido catastrofico o deriva de pesos entre iteraciones.
- Recuperacion de pesos intermedios: si un experimento se interrumpio o se quiere reanudar desde una iteracion concreta, las ramas `iter-<N>` permiten cargar el estado exacto del entrenador.
- Analisis de estados del optimizador: combinando este repo con el repositorio `-trainer`, se pueden inspeccionar momentos y varianzas para diagnosticar inestabilidad durante el entrenamiento.
- Reproducibilidad de experimentos: archivar checkpoints en ramas separadas facilita auditar que pesos produjo cada iteracion en un entorno de investigacion.
- Punto de partida para nuevos fine-tunings: las ramas `-bf16` con `model.safetensors` pueden cargarse directamente en frameworks como Hugging Face Transformers para continuar el ajuste.
- Evaluacion comparativa interna: servir como baseline experimental frente a otros checkpoints del mismo autor antes de decidir que iteracion promover a modelo final.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni pipelines de agentes, dado que no hay evaluacion ni garantia de calidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay resultados de evaluacion.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16: aproximadamente 3-4 GB para los pesos de 1,5B parametros, mas overhead de activaciones y KV cache (dependiente de la longitud de contexto).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 2 GB; en 4 bits: aproximadamente 1-1,5 GB (no se distribuyen pesos cuantizados en el repo, habria que generarlos).
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) es suficiente en bf16 para contextos moderados; A100, H100 o L40S para entrenamiento o lotes grandes.
- Cabe en GPU consumer: si, en la mayoria de GPU con 6 GB o mas en bf16, y en GPU con 4 GB si se cuantiza.
- Opciones de despliegue: las ramas `-bf16` con `model.safetensors` son compatibles con Hugging Face Transformers, vLLM, TGI y llama.cpp (previa conversion a GGUF). Las ramas `iter-<N>` con `.pt` bajo `actor/` requieren cargar manualmente los shards.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la longitud de contexto. Para un modelo de 1,5B en una RTX 4090 se espera un throughput alto (cientos de tokens por segundo en bf16), pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ckpt-7b18ad2c (este repo) | 1,5B | No disponible | Apache 2.0 | Hugging Face, checkpoints en ramas | Fine-tuning no evaluado de Qwen2.5-1.5B-Instruct |
| Qwen2.5-1.5B-Instruct | 1,5B | 32 768 tokens | Apache 2.0 | Hugging Face, ampliamente distribuido | Modelo base oficial, con evaluacion publicada |
| Qwen2.5-3B-Instruct | 3B | 32 768 tokens | Apache 2.0 | Hugging Face | Version superior del mismo linaje |
| Llama 3.2 1B Instruct | 1,2B | 128 000 tokens | Llama 3.2 Community License | Hugging Face | Alternativa de tamano similar con contexto mucho mayor |

La comparativa se limita a datos del modelo base, ya que este repositorio no publica metricas propias. Frente a Qwen2.5-1.5B-Instruct, la unica diferencia documentada es el fine-tuning adicional, sin evaluacion que cuantifique su efecto.

## Limitaciones y advertencias
- No es un modelo liberado: la model card lo describe como archivo de checkpoints sin evaluacion, instrucciones de uso ni soporte.
- Riesgo de alucinacion y degradacion de calidad desconocido: no hay benchmarks que confirmen que el fine-tuning mejoro o preservo las capacidades del modelo base.
- Sesgos: no se documentan, pero hereda los del modelo base Qwen2.5-1.5B-Instruct y los del dataset de fine-tuning (no revelado).
- Idiomas: no se especifica que idiomas soporta tras el fine-tuning; el modelo base es multilingue, pero el ajuste podria haber sesgado la distribucion linguistica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el uso en produccion es responsabilidad del integrador.
- Formato de pesos: las ramas `iter-<N>` usan `.pt` bajo `actor/`, lo que requiere cargar shards manualmente; solo las ramas `-bf16` ofrecen un `model.safetensors` estandar.
- Estados del optimizador: residen en un repositorio separado con sufijo `-trainer`; sin el, no se puede reanudar el entrenamiento exactamente.
- Tamano del repo (21,3 GB) elevado para un modelo de 1,5B, debido a la multiplicidad de ramas y checkpoints.
- Sin informacion sobre el dataset de entrenamiento: no se puede auditar la procedencia de los datos ni posibles problemas de contaminacion o sesgo.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/lowkeybrisingr/ckpt-7b18ad2c
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio de estados del optimizador (mencionado en la model card, no verificado): https://huggingface.co/lowkeybrisingr/ckpt-7b18ad2c-trainer
