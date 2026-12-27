# kaiye21/qwen38-27b-sft-ours-178-adaptive-no-subagent-fulltrain-10ep-iter50

## Resumen

Qwen3.8-27B SFT · 178 trajectories · Offline adaptive allocation es un checkpoint intermedio de ajuste fino supervisado (SFT) de parametros completos sobre el backbone de texto Qwen3.8-27B, publicado por el usuario kaiye21 en Hugging Face. El modelo se presenta como text-generation conversacional en formato transformers/safetensors, con licencia Apache 2.0, y su interés radica en documentar un experimento de reasignación adaptativa de cuotas de datos sobre un pool de 178 trayectorias sin subagentes.

El entrenamiento corresponde al paso de optimizador 50 de 110 de una ejecución SFT de 10 épocas con contexto de 262.144 tokens y precisión BF16 sobre 8 GPU. Se trata, por tanto, de un checkpoint intermedio (época 5) y no de un modelo final; la validación estaba desactivada durante el proceso.

No se han publicado datos sobre arquitectura detallada, composición del dataset, idiomas soportados ni resultados de benchmarks en la información disponible, por lo que las especificaciones siguientes se limitan a lo declarado en la model card y los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (tipo qwen3_5_text), con tensores MTP (multi-token prediction) heredados del modelo base |
| Parametros totales | No disponible (tamaño del repo: 54,7 GB) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (contexto de entrenamiento, empaquetado offline) |
| Tipos de cuantizacion | No disponible (pesos exportados en safetensors; precisión de entrenamiento BF16) |
| Idiomas soportados | No disponibl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La model card identifica el backbone como Qwen3.8-27B de texto y anota la arquitectura como qwen3_5_text en las etiquetas del repositorio. El checkpoint conserva los 15 tensores MTP sin cambios del modelo base, e incluye el tag `mtp`. No se proporcionan detalles sobre número de capas, dimensiones ocultas, mecanismo de atención ni si existe decodificación especulativa.

El entrenamiento fue un SFT de parámetros completos en BF16 sobre 8 GPU con paralelismo TP 2, CP 4, PP 1 y DP 1. Se usaron 178 trayectorias seleccionadas sin subagentes (de un pool compartido de 500 trayectorias, con 61 textos de petición de usuario distintos), 41 paquetes por época, batch global 4 y micro-batch 1. El optimizador fue AdamW con weight decay 0,01, clipping 3,0, learning rate pico 5e-6 y mínimo 5e-7 con decaimiento coseno y 15 pasos de calentamiento. La pérdida de entrenamiento en el paso 50 fue 0,685206 y el learning rate en ese paso, 3,65381e-06. La validación quedó desactivada.

La innovación declarada es la reasignación adaptativa offline de cuotas en el pool de rollouts retenido, basada en escasez observada y cobertura marginal de clústeres de cambios de código. El diseño se documenta en un informe de ablación de rollouts incluido en el repositorio.

## Capacidades

- Generación de texto conversacional en pipeline `text-generation`.
- Capacidades de codigo: el diseño de selección de datos se basa en cobertura de clústeres de cambios de código, lo que sugiere entrenamiento orientado a edición y generación de código.
- Soporte de contexto largo de hasta 262.144 tokens, según la configuración de entrenamiento.
- Tensores MTP presentes para predicción multi-token; no se especifica si están activados en la inferencia.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (las trayectorias de entrenamiento excluyen subagentes).
- Capacidades multilingües: no disponible.
- Visión, audio o modo de razonamiento explícito: no disponible.

## Casos de uso

- Evaluación de investigación de SFT: sirve para reproducir y comparar el efecto de la asignación adaptativa de cuotas de datos frente a muestreo uniforme sobre el mismo backbone, dado que el repository incluye el informe de ablación.
- Análisis de checkpoints intermedios: permite estudiar la evolución de la pérdida y el comportamiento a lo largo de las épocas en un modelo de 27B con 110 pasos de optimizador.
- Experimentos de contexto largo: con 262.144 tokens de ventana de entrenamiento, puede probarse en tareas de resumen o edición sobre documentos extensos, con verificación previa de calidad por ser un checkpoint intermedio.
- Generación y edición de código en entornos controlados: el foco en clústeres de cambios de código lo hace útil para prototipos de asistencia a la programación, siempre que se evalúe manualmente.
- Base para ajustes posteriores: al ser Apache 2.0 y safetensors con transformers, puede cargarse como punto de partida para fine-tuning adicional con vLLM o frameworks de RLHF/DPO.
- Estudio de decodificación con MTP: los tensores MTP heredados permiten investigar estrategias de predicción multi-token y decodificación especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repo es de 54,7 GB, pero la model card advierte que no debe inferirse el tamaño de pesos ni la VRAM a partir de ese dato.
- GPU recomendadas: no disponible. El entrenamiento se realizó en 8 GPU con TP 2 y CP 4; no se especifica el modelo de GPU.
- Cabeza en consumer GPU: no disponible.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B SFT · 178 trajectories (este) | No disponible | 262.144 | Apache 2.0 | Checkpoint SFT intermedio (paso 50/110), 59 descargas, 0 likes |
| Qwen3.8-27B base | No disponible | No disponible | No disponible | Backbone original; el checkpoint conserva 15 tensores MTP sin cambios |
| Alternativas de 27B SFT | No disponible | No disponible | No disponible | No se identifican modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 50 de 110, época 5 de 10): no es un modelo final y puede presentar calidad inferior a un modelo completado.
- La validación estaba desactivada; no hay métricas de evaluación que respalden su rendimiento.
- El conjunto de datos es muy reducido (178 trayectorias, 41 paquetes por época, 61 peticiones distintas); riesgo alto de sobreajuste y sesgo hacia ese dominio.
- Las trayectorias excluyen subagentes, por lo que no hay evidencia de capacidad agéntica multi-agente.
- Riesgo de alucinación no medido; sin benchmarks ni validación, no puede descartarse.
- Idiomas soportados no declarados; no se garantiza un comportamiento fuera del dominio de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento no se documentan en detalle en la información disponible; verificar obligaciones de atribución.
- Repositorio con 59 descargas y 0 likes: no existen señales de uso comunitario que avalen su estabilidad.
- No usar en producción sin evaluación adicional; es un artefacto de investigación.

## Enlaces

- Hugging Face: https://huggingface.co/kaiye21/qwen38-27b-sft-ours-178-adaptive-no-subagent-fulltrain-10ep-iter50
- Informe de ablación de rollouts (referenciado en la model card): rollout-ablation.md, en el repositorio del modelo
- No se encontraron otros enlaces (paper, blog, demo) en la información disponible.
