# mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-step15

## Resumen

Se trata de un checkpoint experimental derivado de la familia Qwen3-30B-A3B, un modelo de mezcla de expertos (MoE) de 30.532.122.624 parámetros totales. El autor del repositorio, mseo3, ha publicado una copia en bf16 de un guardado en fp32 generado con el framework verl, correspondiente al paso 15 de un proceso de ajuste por refuerzo (RL) sobre el modelo base. El nombre del repositorio indica que el trabajo se centra en el formato de planificación ("planfmt") en modo thinking, con una receta de RL llamada "plan-swap".

El modelo parte de un checkpoint previo (`t30b_pcdpo_h256_s222_v2anc/step_188`), descrito como un guardado de DPO con contraste de planes, y aplica RL con puntos de intercambio de plan: para cada pregunta del conjunto de entrenamiento DAPO-Math se fuerzan tres variantes de plan (el propio, SKIP y ALT), evaluando la puntuación del paso forzado y el resultado final. Es relevante porque documenta una técnica concreta de entrenamiento con RL orientada a mejorar el razonamiento multi-paso y la adherencia al formato de planificación en modelos MoE de tamaño medio.

Al ser un checkpoint intermedio de investigación con 0 descargas y 0 likes, no dispone de model card completa ni de resultados de evaluación publicados; toda la información disponible proviene de los metadatos del Hub y del breve README del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 MoE (tag `qwen3_moe`) |
| Parametros totales | 30.532.122.624 |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar en los datos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (copia bf16 de un guardado fp32 de verl) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3 MoE, según el tag `qwen3_moe` del Hub y el identificador del repositorio (30B-A3B). No se dispone de detalles adicionales sobre número de expertos, dimensión de capas ni mecanismos de atención en la información proporcionada.

El entrenamiento documentado en el README es un proceso de RL con "plan-swap" sobre el checkpoint `t30b_pcdpo_h256_s222_v2anc/step_188`. Los datos son los rollouts de entrenamiento DAPO-Math del propio modelo teacher, con el plan forzado a tres variantes (propio, SKIP y ALT, donde ALT es otro plan válido del mismo problema clasificado como METHOD, GOAL, NARROWER o WIDER); no se incluyen filas FOREIGN. Cada punto usa 8 muestras, con 2 de 8 continuando hasta el final dentro de un presupuesto de respuesta de 30.463 tokens. La puntuación del paso forzado combina el seguimiento del paso con su etiqueta de fin (juez G1 con la enmienda OVER-line de v12: DONE 1, UNDER 0,5, OVER 0,5, OFF 0), más el resultado final (respuesta terminada y con respuesta en caja igual al ground truth de DAPO) sobre los tokens de continuación, con penalización por repetición. Hiperparámetros: KL de 0,001 respecto al checkpoint inicial, learning rate 1e-6, 32 puntos por paso, paso global 15. El optimizador se reinicia. El archivo `MANIFEST.md5` lista el resto de ficheros del repositorio.

## Capacidades

- Generación de texto y razonamiento en modo thinking (el nombre del repositorio incluye "thinking").
- Razonamiento matemático multi-paso, orientado por el entrenamiento sobre DAPO-Math.
- Seguimiento explícito de planes estructurados (pasos con etiquetas de finalización DONE, UNDER, OVER, OFF), según la receta de RL descrita.
- Capacidad de continuar una respuesta tras un plan forzado, evaluada en el propio entrenamiento.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni multilingüismo específicas.

## Casos de uso

- Investigación en RL para razonamiento: el checkpoint sirve como punto intermedio para estudiar el efecto del plan-swap RL sobre la adherencia al formato de planificación y la precisión matemática, comparando con el paso 188 de partida.
- Evaluación de recetas de entrenamiento: permite reproducir o auditar la receta descrita (8 muestras por punto, presupuesto de 30.463 tokens, KL 0,001) en entornos de investigación con verl.
- Generación de soluciones matemáticas con plan explícito: el modelo está ajustado para producir pasos con etiquetas de finalización, útil en pipelines que requieren trazabilidad del razonamiento.
- Análisis de fallos de formato: al estar entrenado con etiquetas DONE/UNDER/OVER/OFF, puede emplearse para estudiar cómo los modelos MoE gestionan la longitud y el cierre de pasos en cadenas de razonamiento largas.
- Base para ajuste posterior: al ser una copia bf16 de un guardado fp32, puede servir como inicialización para experimentos adicionales de DPO o RL sobre el mismo dominio matemático.
- Estudio de decodificación con presupuestos de tokens: el límite de 30.463 tokens en entrenamiento lo hace adecuado para analizar el comportamiento del modelo bajo restricciones de longitud de respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 61 GB solo para pesos (el repositorio ocupa 61,1 GB), por lo que se requiere al menos una GPU de 80 GB (A100 80GB, H100 80GB) o repartir entre varias GPU.
- En cuantización de 8 bits o 4 bits (no publicada en el repo, pero habitual para MoE de este tamaño): el requisito bajaría a rangos de 30 GB y 15-18 GB respectivamente, aunque no hay datos confirmados en la información proporcionada.
- GPU consumer: no cabe en bf16 en tarjetas de 24 GB (RTX 4090); sería necesario cuantizar y posiblemente descargar a CPU.
- Opciones de despliegue: no se especifican en la información disponible; al ser un modelo `qwen3_moe` en safetensors, los formatos habituales (vLLM, TGI, llama.cpp con conversión a GGUF) serían aplicables, sin confirmación del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-step15 | 30.532.122.624 | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen3-30B-A3B (base oficial) | ~30B (A3B) | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Otros checkpoints de RL sobre Qwen3-30B-A3B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento del checkpoint para comparar con alternativas; la comparativa se limita a parámetros y disponibilidad.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 15) de un proceso de RL, no un modelo final; su calidad puede ser inferior a la del modelo base o a checkpoints posteriores.
- No hay licencia declarada en el Hub, lo que impide asumir permisos de uso comercial.
- No hay model card completa: se desconocen idiomas, contexto, cuantizaciones y evaluación.
- El entrenamiento se limita a matemáticas (DAPO-Math) y a un formato de planificación concreto; el riesgo de sobreajuste a ese formato y dominio es alto.
- Riesgo de alucinación no evaluado; no hay benchmarks publicados.
- El presupuesto de respuesta de 30.463 tokens en entrenamiento sugiere respuestas muy largas, con coste computacional elevado en producción.
- La copia bf16 de un guardado fp32 puede introducir diferencias numéricas menores respecto al original.
- 0 descargas y 0 likes indican que el repositorio no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-step15
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
