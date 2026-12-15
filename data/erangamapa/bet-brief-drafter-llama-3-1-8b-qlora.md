# erangamapa/bet-brief-drafter-llama-3.1-8b-qlora

## Resumen

`erangamapa/bet-brief-drafter-llama-3.1-8b-qlora` es un repositorio de Hugging Face que contiene únicamente una configuración de entrenamiento (QLoRA) para un futuro ajuste fino de `meta-llama/Llama-3.1-8B-Instruct`. No incluye pesos del modelo ni resultados de evaluación: el propio autor indica en la model card que el repositorio está en estado "not trained" y que solo aloja el archivo `train_config.yaml` destinado a su script `foundry/finetune/sft.py`.

El objetivo declarado del ajuste sería convertir una señal estructurada de apuestas deportivas (pick, precio, motivo) en un breve informe de apuesta ("bet brief") para un cliente, siempre con verificación humana o de políticas antes del envío. El proyecto forma parte del repositorio `model-foundry` del autor, que sí publica otros modelos con pesos reales como `erangamapa/injection-detector-deberta-v3-small`, `erangamapa/tweet-outcome-classifier-qwen2.5-1.5b-lora` e `erangamapa/intent-router-gemma-2-2b-lora`.

Su relevancia actual es limitada desde el punto de vista de inferencia: no es un modelo desplegable, sino una receta de entrenamiento documentada. Resulta útil como referencia de configuración QLoRA (r=32, alpha=64, cuantización 4-bit NF4, 2 épocas) sobre Llama 3.1 8B Instruct, pero no debe tratarse como un modelo funcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.1 8B Instruct); adaptador LoRA/QLoRA sobre el modelo base |
| Parametros totales | 8B en el modelo base (los pesos del adaptador no están publicados) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama 3.1 8B Instruct soporta 128K tokens, pero el repositorio no lo documenta) |
| Tipos de cuantizacion | QLoRA con cuantización 4-bit NF4 durante el entrenamiento (según `train_config.yaml`); no se publican pesos cuantizados para inferencia |
| Idiomas soportados | No disponible |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | No disponible: el repositorio no contiene pesos, solo configuración PEFT/QLoRA |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado. La configuración descrita en `train_config.yaml` plantea un ajuste fino supervisado (SFT) mediante QLoRA sobre `meta-llama/Llama-3.1-8B-Instruct`, con rango LoRA r=32, alpha=64, cuantización 4-bit NF4 y 2 épocas. El script de entrenamiento asociado es `foundry/finetune/sft.py`, dentro del proyecto `model-foundry` del autor.

Según la model card, el entrenamiento no se ha llevado a cabo por dos motivos: los datos de entrenamiento (apuestas liquidadas con briefs revisados) no son públicos y no existe un dataset público que se ajuste a la tarea; además, un ajuste QLoRA 4-bit de un modelo 8B requiere GPU NVIDIA (bitsandbytes no funciona en macOS) y la máquina del autor es un Apple M1 Max, sin GPU en la nube contratada. La propia model card advierte de que versiones anteriores listaban puntuaciones de juez, groundedness, validez de esquema y tamaños de dataset que nunca se midieron y que han sido eliminadas.

## Capacidades

- No hay capacidades verificadas: el repositorio no contiene pesos ni evaluación.
- Uso previsto (si llegara a entrenarse): redacción de briefs de apuesta a partir de un objeto de señal estructurado (pick, precio, motivo).
- Verificación humana o de políticas antes de enviar cualquier borrador, según la model card.
- Comprobación obligatoria de cada precio y stake del borrador contra la señal original.
- Soporte de tool calling, agentes, razonamiento multi-paso o capacidades multilingües: no disponible (no evaluado ni documentado).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Redacción asistida de briefs de apuesta (uso previsto por el autor): a partir de un objeto JSON con pick, precio y motivo, el modelo generaría un texto breve para el cliente; requiere revisión humana antes del envío y validación de precios y stakes contra la señal.
- Referencia de configuración QLoRA para desarrolladores: el `train_config.yaml` (r=32, alpha=64, 4-bit NF4, 2 épocas) puede servir como plantilla base para ajustar Llama 3.1 8B Instruct en tareas de generación estructurada, aunque sus hiperparámetros no están validados.
- Punto de partida para proyectos de fine-tuning en dominio deportivo: útil para quien quiera reproducir el pipeline `foundry/finetune/sft.py` con sus propios datos etiquetados de apuestas liquidadas.
- Documentación de buenas prácticas de transparencia: la model card retira métricas no medidas, lo que sirve como ejemplo de higiene documental en repositorios de modelos.
- Integración en pipelines de generación con verificación posterior: si se entrenara, encajaría en un flujo donde un verificador programático comprueba precios y stakes antes de publicar el brief.
- Evaluación comparativa de adaptadores LoRA en Hugging Face: útil como caso de estudio de repositorios PEFT sin pesos frente a los otros modelos del mismo autor que sí incluyen pesos y métricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no hay resultados de evaluación y que las puntuaciones listadas en versiones anteriores (juez, groundedness, validez de esquema) fueron retiradas por no haber sido medidas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica mientras no existan pesos publicados. Como referencia del modelo base Llama 3.1 8B Instruct: aproximadamente 16 GB en FP16/BF16, 8-10 GB en cuantización 8-bit y 5-6 GB en cuantización 4-bit.
- GPU recomendadas para el entrenamiento QLoRA descrito: NVIDIA con soporte de bitsandbytes (por ejemplo, RTX 4090, A100, H100); el autor señala que bitsandbytes no funciona en macOS.
- Compatibilidad con GPU de consumo: el entrenamiento QLoRA 4-bit de un 8B es viable en GPUs consumer NVIDIA con 16-24 GB de VRAM (por ejemplo, RTX 4080/4090), pero no se ha ejecutado.
- Opciones de despliegue: no disponible (no hay pesos). Para el modelo base serían aplicables vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| erangamapa/bet-brief-drafter-llama-3.1-8b-qlora | 8B (base) | No disponible | No entrenado, solo configuración | llama3.1 | No (solo `train_config.yaml`) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K (según documentación del modelo base) | Entrenado y evaluado | llama3.1 | Sí |
| erangamapa/tweet-outcome-classifier-qwen2.5-1.5b-lora | 1.5B (base Qwen2.5) | No disponible | Entrenado, con resultados medidos en datasets pequeños | No disponible | Sí |
| erangamapa/intent-router-gemma-2-2b-lora | 2B (base Gemma 2) | No disponible | Entrenado, con resultados medidos en datasets pequeños | No disponible | Sí |

La comparación relevante es con el modelo base: el repositorio no añade pesos ni mejoras verificadas sobre `meta-llama/Llama-3.1-8B-Instruct`. Frente a los otros modelos del mismo autor, este es el único de los citados que no incluye pesos ni métricas.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no puede desplegarse ni evaluarse tal como está.
- La configuración de entrenamiento no ha sido ejecutada ni validada; los hiperparámetros (r=32, alpha=64, 2 épocas) son propuestas sin comprobar.
- No existe dataset público que corresponda a la tarea; los datos de apuestas liquidadas con briefs revisados no son públicos.
- Riesgo de alucinación en precios y stakes: la propia model card exige verificar cada precio y stake del borrador contra la señal original.
- Uso previsto restringido a borradores con revisión humana o de políticas antes del envío; no debe usarse para enviar información de apuestas de forma autónoma.
- Licencia llama3.1: sujeta a la Llama 3.1 Community License, con restricciones de uso comercial y de redistribución que deben revisarse antes de cualquier despliegue.
- Idiomas soportados no documentados en el repositorio.
- Sesgos conocidos: no disponibles (no hay evaluación).
- Las métricas de versiones anteriores de la model card fueron retiradas por no ser medidas; no deben citarse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/erangamapa/bet-brief-drafter-llama-3.1-8b-qlora
- Proyecto model-foundry: https://github.com/erangamapa/model-foundry
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Otros modelos del autor citados en la model card:
  - https://huggingface.co/erangamapa/injection-detector-deberta-v3-small
  - https://huggingface.co/erangamapa/tweet-outcome-classifier-qwen2.5-1.5b-lora
  - https://huggingface.co/erangamapa/intent-router-gemma-2-2b-lora
- Papers, blogs o demos adicionales: no disponible en la información proporcionada.
