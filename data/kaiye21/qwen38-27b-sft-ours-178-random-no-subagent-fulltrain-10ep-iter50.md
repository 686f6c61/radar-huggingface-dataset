# kaiye21/qwen38-27b-sft-ours-178-random-no-subagent-fulltrain-10ep-iter50

## Resumen

`kaiye21/qwen38-27b-sft-ours-178-random-no-subagent-fulltrain-10ep-iter50` es un checkpoint intermedio de ajuste fino supervisado (SFT) de parámetros completos sobre el modelo base Qwen3.8-27B, publicado por el usuario kaiye21 en Hugging Face. Se trata de un experimento de entrenamiento controlado: 178 trayectorias seleccionadas aleatoriamente (semilla 42) dentro de 61 peticiones distintas, sin uso de subagentes, empaquetadas en 41 paquetes por época y entrenadas durante 10 épocas con un total de 110 pasos de optimizador.

El checkpoint guardado corresponde al paso 50/110, es decir, a mitad de la quinta época. El modelo está orientado a generación de texto conversacional y conserva los tensores MTP (multi-token prediction) sin modificar del modelo base. Su relevancia es fundamentalmente experimental: documenta un punto intermedio de un pipeline de SFT reproducible con hiperparámetros explícitos (BF16, AdamW, LR pico 5e-6 con decaimiento coseno, contexto de 262 144 tokens), útil para estudiar dinámicas de entrenamiento y comparar checkpoints dentro de la misma ejecución.

No se trata de un modelo listo para producción: no hay validación activada, no se publican benchmarks ni evaluación cualitativa, y el autor lo presenta como un artefacto de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (familia Qwen3.5/Qwen3.8, tag `qwen3_5_text`), con cabezas MTP |
| Parametros totales | No disponible (el nombre del repo indica 27B, dato no verificado) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 262 144 tokens (contexto de entrenamiento, empaquetado offline) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16/safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte del backbone de texto Qwen3.8-27B y se ajusta con SFT de parámetros completos en precisión BF16. El entrenamiento se ejecutó en 8 GPUs con paralelismo de tensor 2, paralelismo de contexto 4, paralelismo de pipeline 1 y paralelismo de datos 1. El dataset consistió en 178 trayectorias sin subagentes, seleccionadas de forma aleatoria estratificada por petición (61 peticiones distintas, semilla 42), empaquetadas offline en 41 paquetes por época.

La configuración de optimización usa AdamW con weight decay 0.01, recorte de gradiente 3.0, tasa de aprendizaje pico de 5e-6 con mínimo de 5e-7, decaimiento coseno y 15 pasos de calentamiento. El batch global es de 4 con micro-batch 1. En el paso 50 la pérdida de entrenamiento registrada es 0.585488 y la tasa de aprendizaje 3.65381e-06. La validación está desactivada. El export incluye los 15 tensores MTP originales del modelo base sin cambios, lo que sugiere que la cabeza de predicción multi-token no fue entrenada en esta ejecución.

## Capacidades

- Generación de texto conversacional en formato de chat (tag `conversational`).
- Razonamiento y respuesta multi-turno, sujeto al estado de ajuste del checkpoint intermedio.
- Capacidad de predicción multi-token (MTP) heredada del modelo base, con tensores sin modificar.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Soporte de tool calling, agentes y modo de razonamiento extendido: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponibles (modelo de texto).

## Casos de uso

- Investigación sobre dinámicas de SFT: comparar este checkpoint (paso 50) con el modelo base y con el checkpoint final (paso 110) para medir cómo evoluciona la pérdida y el comportamiento a lo largo del entrenamiento.
- Estudio de selección de datos: analizar el efecto de entrenar con 178 trayectorias estratificadas aleatoriamente frente a selecciones curadas, usando este checkpoint como referencia reproducible.
- Reproducción de experimentos: la configuración completa (semilla, hiperparámetros, paralelismo) permite replicar la ejecución en clústeres de 8 GPUs para validar resultados.
- Evaluación de la cabeza MTP: al conservar los 15 tensores MTP originales, el checkpoint sirve para estudiar si el ajuste del backbone degrada o preserva la capacidad de predicción multi-token.
- Análisis de contexto largo: con 262 144 tokens de ventana de entrenamiento, es adecuado para probar técnicas de empaquetado offline y su impacto en tareas de contexto extenso.
- Base para experimentos posteriores: punto de partida para continuar el entrenamiento, aplicar DPO/RLHF o probar técnicas de decodificación especulativa aprovechando las cabezas MTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la pérdida de entrenamiento en el paso 50 (0.585488), sin validación ni evaluación en tareas estándar (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El tamaño del repositorio es de 54.7 GB, lo que sugiere pesos en BF16 de un modelo de decenas de miles de millones de parámetros; la VRAM de inferencia sería aproximadamente el tamaño de los pesos más la caché KV, pero no se confirma en la información.
- GPU recomendadas: no disponible. El entrenamiento se realizó en 8 GPUs con TP 2 y CP 4, lo que indica un despliegue multi-GPU para el ajuste.
- Cabe en GPU de consumo: no disponible; por el tamaño del repositorio, es improbable en GPUs de consumo sin cuantización.
- Opciones de despliegue: transformers (librería declarada); compatibilidad con vLLM, llama.cpp, Ollama o TGI no está confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kaiye21/qwen38-27b-sft-...-iter50 | No disponible (nombre sugiere 27B) | 262 144 tokens | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Modelo base Qwen3.8-27B | No disponible | No disponible | No disponible | Referenciado como base del SFT |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 50/110): no representa el modelo final entrenado y su calidad puede ser inferior a la del checkpoint completo.
- Validación desactivada: no hay métricas de generalización ni control de sobreajuste.
- Dataset muy pequeño (178 trayectorias): riesgo elevado de sobreajuste y de sesgo hacia los estilos y dominios de esas trayectorias concretas.
- Sin benchmarks ni evaluación cualitativa: no se puede garantizar el rendimiento en tareas de producción.
- Idiomas soportados no documentados: el comportamiento multilingüe es desconocido.
- Riesgo de alucinación: no evaluado; al ser un SFT parcial, no se ha aplicado RLHF ni DPO que mitiguen este comportamiento.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base puede tener condiciones adicionales no reflejadas en esta ficha; conviene verificar la licencia del modelo base Qwen3.8-27B.
- Uso en producción desaconsejado sin evaluación previa y sin confirmar el soporte de cuantización y despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/kaiye21/qwen38-27b-sft-ours-178-random-no-subagent-fulltrain-10ep-iter50
- Modelo base Qwen3.8-27B: no disponible (no se proporciona enlace en la información)
- Paper, blog o demo: no disponibles
