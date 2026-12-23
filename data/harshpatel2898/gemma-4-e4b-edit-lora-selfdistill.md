# harshpatel2898/gemma-4-e4b-edit-lora-selfdistill

## Resumen

`harshpatel2898/gemma-4-e4b-edit-lora-selfdistill` es un adaptador LoRA (PEFT) para el modelo base `google/gemma-4-E4B-it-qat-w4a16-ct`, un Gemma 4 de 4.000 millones de parámetros en versión instruct con cuantización QAT int4 (w4a16). Lo publica el investigador harshpatel2898 como material reproducible del artículo *Small Coding Agents Fail at the Edit, Not the Search* (arXiv:2612.30224), centrado en el paso de edición de código en agentes de programación pequeños.

El adaptador se ha entrenado por autodestilización sobre las propias ediciones correctas del modelo base, con el razonamiento eliminado de las completaciones. Su relevancia no es de rendimiento: el propio autor declara explícitamente que no mejora al base. Se publica como resultado negativo verificable, con datos, receta y evaluación reproducibles, para que otros equipos puedan comprobar y extender el hallazgo de que el ajuste fino con LoRA sobre unos cientos de ejemplos no incrementa la tasa de ediciones correctas.

El tamaño del repositorio es de 0,1 GB, contiene pesos en safetensors con nomenclatura PEFT estándar y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (pila de texto de Gemma 4, con torre de visión eliminada para el entrenamiento del adaptador) |
| Parametros totales | 4.000 millones en el modelo base (E4B); el adaptador LoRA añade un conjunto reducido de matrices de bajo rango (rango 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (longitud máxima usada en entrenamiento); la ventana de servicio viene definida por el modelo base |
| Tipos de cuantizacion | Base en int4 QAT (w4a16); el adaptador se entrenó sobre el base dequantizado a bf16 y se sirve sobre el checkpoint int4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` de la pila de texto del modelo base, con rango 16, alpha 16 y dropout 0,05. El entrenamiento parte del checkpoint int4 QAT dequantizado a bf16, sin la torre de visión, y el trainer construye la máscara de atención de ventana deslizante propia de Gemma 4 para que las log-verosimilitudes por token coincidan con las de vLLM dentro de 0,001. Se usó AdamW con learning rate 1e-4, 2 épocas, acumulación de gradiente 8, warm-up del 5 % seguido de decaimiento coseno, pérdida solo sobre los tokens de completación, longitud máxima de 4096 tokens y semilla 42; se conserva el adaptador con mejor pérdida de validación.

Los datos son ediciones correctas del propio E4B verificadas por el grader de la competición, con el razonamiento eliminado (config `selfdistill_nothink` del dataset `harshpatel2898/sound-swe-tasks`), hasta 6 por tarea: 452 ejemplos de entrenamiento y 29 de validación, divididos por tarea. Se excluyeron las 100 tareas de test y 8 tareas de entrenamiento cuyo texto de issue reaparece en alguna tarea de test. La innovación metodológica es precisamente negativa: sobre unos cientos de ejemplos, LoRA no eleva la tasa de ediciones correctas.

## Capacidades

- Generación de ediciones de código en formato SEARCH/REPLACE dado un issue y una región de código concreta.
- Razonamiento y generación de texto heredados del modelo base Gemma 4 E4B instruct.
- Capacidad de ejecución en modo de razonamiento eliminado (sin etiquetas think), que es el régimen con el que se entrenó el adaptador.
- Soporte de tool calling y de agentes multi-paso: heredado del base, no evaluado específicamente en el adaptador.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión: no soportada en el adaptador (la torre de visión se descartó durante el entrenamiento).

## Casos de uso

- Reproducción de resultados de investigación: cargar el adaptador sobre `google/gemma-4-E4B-it-qat-w4a16-ct` con vLLM y ejecutar las 100 tareas de test del paper para verificar la tabla de resultados (20,2 % frente a 18,0 % de ediciones correctas).
- Estudio de resultados negativos en ajuste fino: usar la receta y el `train_log.json` del repositorio como línea base para comparar estrategias alternativas (más datos, destilación con razonamiento, DPO sobre ediciones) frente a esta configuración LoRA de rango 16.
- Evaluación de agentes de edición de código en entornos SWE: integrar el adaptador en pipelines que resuelven issues sobre repositorios y miden la tasa de parches aplicables con el grader de la competición.
- Investigación sobre autodestilización sin razonamiento: comparar el efecto de eliminar las etiquetas think de las completaciones frente a mantenerlas, usando el dataset `selfdistill_nothink` como referencia.
- Análisis de selección en tiempo de test (CodeT): reproducir el experimento de selección de ediciones, donde base y adaptador resuelven 26 tareas tras selección, para estudiar si el cuello de botella está en el muestreo o en el ranking.
- Docencia y formación en ajuste fino eficiente: el repositorio incluye `FINETUNING.md` con la receta completa y comprobaciones de sanidad, útil como ejemplo práctico de LoRA sobre un modelo cuantizado int4 con atención de ventana deslizante.

## Benchmarks y rendimiento

Resultados del artículo (Tabla 4), solo paso de edición: dado un issue y una región de código, escribir una edición SEARCH/REPLACE. 100 tareas de test, mismas regiones y prompts que la ejecución base emparejada (`ers_e4b_ft_base_nothink`), cada edición muestreada evaluada por el grader sin modificar.

| Métrica | Base E4B | Este adaptador |
|---|---:|---:|
| Ediciones correctas por edición muestreada | 20,2 % | 18,0 % |
| Tareas mejores / peores (test de signos emparejado) | — | 4 / 13 (p = 0,049) |
| Ediciones usables (se aplican y cambian la región) | 92 % | 88 % |
| Tareas resueltas tras selección en tiempo de test (CodeT) | 26 | 26 |
| Tareas con al menos una edición propia correcta | 27 | 24 |

## Requisitos de hardware

- VRAM estimada: el base E4B en int4 w4a16 ocupa aproximadamente 2-3 GB de pesos; con KV cache para 4096 tokens y overhead de vLLM, el servicio completo cabe en torno a 6-8 GB de VRAM. El adaptador LoRA añade decenas de MB.
- GPU recomendadas: cualquier GPU con 8 GB o más para servir el base int4; para entrenar el adaptador en bf16 se necesita más memoria (el base dequantizado a bf16 ronda 8 GB de pesos más estados de AdamW y activaciones, por lo que se recomienda A100 40 GB, H100 o RTX 4090 24 GB con acumulación de gradiente).
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares para inferencia con el checkpoint int4.
- Opciones de despliegue: vLLM 0.19.1 con `--enable-lora --max-lora-rank 16 --max-loras 1 --lora-modules edit=<repo>` sobre el checkpoint int4 (la imagen estándar rechaza LoRA en `Gemma4ForConditionalGeneration`); también `PeftModel.from_pretrained` sobre el mismo base, aunque solo la ruta vLLM se usó para los números del paper. No se documenta soporte con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultado en edición (100 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B base (`qat-w4a16-ct`) | 4.000 M | no disponible | 20,2 % ediciones correctas; 26 tareas resueltas con CodeT | Apache-2.0 | Hugging Face |
| Este adaptador LoRA | 4.000 M + LoRA r16 | 4096 en entrenamiento | 18,0 % ediciones correctas; 26 tareas resueltas con CodeT | Apache-2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye comparaciones con otros modelos de edición de código ni con otros adaptadores de la misma familia.

## Limitaciones y advertencias

- El adaptador no mejora al base: reduce la tasa de ediciones correctas del 20,2 % al 18,0 % y empeora en 13 tareas frente a 4 en las que mejora (p = 0,049). No debe desplegarse en producción esperando ganancias.
- La tasa de ediciones usables baja del 92 % al 88 %, es decir, más ediciones que no se aplican o no cambian la región.
- Sesgos conocidos: no documentados en la información disponible; hereda los del modelo base Gemma 4.
- Riesgo de alucinación: inherente al modelo base; el adaptador no lo mitiga y el entrenamiento solo sobre ediciones correctas puede favorecer ediciones plausibles pero incorrectas.
- Limitaciones de contexto: el entrenamiento se hizo con longitud máxima de 4096 tokens; no se ha validado el comportamiento con contextos mayores.
- Idiomas: no disponibles; el dataset de entrenamiento es de tareas de código en inglés.
- Restricciones de licencia: Apache-2.0, igual que Gemma 4, por lo que el uso comercial está permitido sujeto a los términos del modelo base.
- Caveats para producción: solo se validó la ruta de servicio con vLLM 0.19.1 sobre el checkpoint int4; la imagen estándar de vLLM rechaza LoRA en `Gemma4ForConditionalGeneration`; el adaptador se entrenó sin torre de visión, por lo que no debe usarse en tareas multimodales.
- Repositorio con 11 descargas y 0 likes: no hay evidencia de uso comunitario ni mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harshpatel2898/gemma-4-e4b-edit-lora-selfdistill
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-w4a16-ct
- Dataset: https://huggingface.co/datasets/harshpatel2898/sound-swe-tasks
- Artículo: https://arxiv.org/abs/2612.30224
- Código: https://github.com/harshpatel1692/gemma4-editwall
- Receta de ajuste fino: https://github.com/harshpatel1692/gemma4-editwall/blob/main/FINETUNING.md
- Walkthrough: https://gemma4-editwall.harshpatel.live
