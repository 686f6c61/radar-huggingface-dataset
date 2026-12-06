# amaust/Qwen3.5-2b-customer-churn-decision

## Resumen

Qwen3.5-2b-customer-churn-decision es un ajuste fino del modelo base unsloth/Qwen3.5-2B, publicado por el usuario amaust en Hugging Face. El modelo se ha entrenado especificamente para la prediccion de abandono de clientes (churn) a 90 dias, en el contexto de un proyecto academico Capstone del RIT (Rochester Institute of Technology). No se trata de un modelo conversacional de proposito general, sino de un clasificador de decision derivado de un transformer de 2.274 millones de parametros.

El repositorio contiene unicamente los pesos en formato safetensors (4,6 GB de tamano total, con el mayor archivo de pesos de 4.548.221.953 bytes) y una model card que, mas que describir el modelo, funciona como manual de instalacion para los companeros de grupo del autor. La model card indica explicitamente que el modelo debe copiarse como carpeta completa (incluyendo cabeza de decision, tokenizer, processor, index y configuracion) y que no debe renombrarse ni reentrenarse.

La relevancia de esta ficha es limitada: se trata de un artefacto academico con 16 descargas y 0 likes, sin licencia declarada, sin idiomas declarados y sin pipeline definido. No obstante, ilustra un patron habitual: tomar un modelo base pequeno (Qwen3.5-2B) y especializarlo mediante fine-tuning supervisado para una tarea tabular/clasificatoria concreta, exportandolo con una cabeza de decision adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B) con cabeza de decision para clasificacion de churn |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo parte de unsloth/Qwen3.5-2B, un transformer de 2.274 millones de parametros, y que se ha ajustado fino para prediccion de churn a 90 dias. La model card menciona explicitamente una "Decision head" (cabeza de decision) incluida en el export, lo que sugiere que el ajuste fino anade una capa de clasificacion sobre las representaciones del modelo base, en lugar de limitarse a un fine-tuning generativo puro. El export incluye tokenizer, processor, index, configuracion y ficheros de licencia como parte del paquete.

No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla la innovacion tecnica del ajuste (por ejemplo, si se uso LoRA, QLoRA o fine-tuning completo, aunque la referencia a Unsloth sugiere el uso de sus utilidades de entrenamiento eficiente). La model card menciona "Unsloth Studio" como entorno de inferencia compatible, lo que apunta a un flujo de trabajo con las herramientas de Unsloth.

## Capacidades

- Prediccion de churn de clientes a 90 dias: la tarea principal para la que fue ajustado el modelo.
- Clasificacion binaria o probabilistica mediante la cabeza de decision anadida al transformer base.
- Procesamiento de entradas con tokenizer y processor incluidos en el export.
- Ejecucion de inferencia en vivo mediante Unsloth Studio (requiere instalacion compatible).
- Modo "dashboard-only": permite visualizar 1.500 predicciones guardadas sin cargar el modelo.
- Capacidades generativas heredadas del modelo base Qwen3.5-2B: no verificadas ni documentadas para esta variante.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Prediccion de abandono en CRM: el modelo se usaria para puntuar clientes y priorizar acciones de retencion a 90 dias, aprovechando la cabeza de decision entrenada especificamente para esa tarea.
- Reproduccion de resultados academicos: util para replicar el experimento del Capstone del RIT, comparando las 1.500 predicciones guardadas con nuevas inferencias.
- Demostracion en dashboard: mediante `./start.sh --dashboard-only` se pueden mostrar predicciones precalculadas sin necesidad de GPU ni del modelo completo, util para presentaciones.
- Evaluacion de pipelines de fine-tuning: sirve como ejemplo de export completo (pesos, tokenizer, processor, cabeza de decision) para validar flujos de empaquetado con Unsloth.
- Prototipado de modelos de scoring tabular: como punto de partida para equipos que quieran adaptar un transformer pequeno a tareas de clasificacion estructurada.
- Verificacion de integridad de artefactos: el script `./start.sh --check` compara ficheros y tamanos contra `manifest.json`, util en entornos de transferencia de modelos entre equipos.
- Docencia sobre despliegue de modelos: ilustra los pasos de copia de carpeta, configuracion de API key y arranque de un servicio de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 2.274 millones de parametros en safetensors (aproximadamente 4,3 GiB de export), la carga en precision completa requiere del orden de 5-6 GB de VRAM, aunque este calculo no esta confirmado por el autor.
- GPU recomendadas: no disponibles. Por tamano, cabria esperar funcionamiento en GPUs consumer con al menos 8 GB de VRAM, pero no esta verificado.
- Cabe en GPU consumer: probablemente si en modelos con 8 GB o mas, sujeto a verificacion.
- Opciones de despliegue: Unsloth Studio (mencionado explicitamente en la model card). No se documentan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles.
- Modo sin GPU: `./start.sh --dashboard-only` permite visualizar predicciones guardadas sin modelo ni GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amaust/Qwen3.5-2b-customer-churn-decision | 2.274.069.824 | no disponible | Churn a 90 dias | no disponible | Hugging Face (16 descargas) |
| unsloth/Qwen3.5-2B (base) | ~2B | no disponible | Generacion de proposito general | no disponible | Hugging Face |
| Alternativas de churn tabular (XGBoost, LightGBM) | no aplica | no aplica | Clasificacion tabular | dependiente | Ampliamente disponibles |

La comparacion con modelos de churn clasicos (gradient boosting) es pertinente porque, para datos tabulares, estos suelen superar a transformers pequenos en rendimiento y coste. No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con el modelo base ni con alternativas.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se puede asumir uso comercial permitido; conviene contactar con el autor antes de cualquier despliegue en produccion.
- Modelo academico: disenado para un Capstone del RIT, sin validacion externa ni publicacion de metricas.
- La model card no describe el modelo sino el procedimiento de instalacion para companeros de grupo; no hay informacion sobre sesgos, datos de entrenamiento ni evaluacion.
- Riesgo de alucinacion y calibracion: al tratarse de una cabeza de decision sobre un transformer, la calibracion de probabilidades no esta documentada.
- Dependencia de Unsloth Studio: el flujo de inferencia en vivo requiere una instalacion compatible, lo que limita la portabilidad.
- El repositorio no incluye el modelo en un clone normal de Git; requiere transferencia manual de la carpeta completa, lo que complica la reproducibilidad.
- El script `--check` no es una verificacion criptografica de integridad, solo compara ficheros y tamanos contra `manifest.json`.
- Idiomas y contexto no declarados: no se puede garantizar comportamiento multilingue ni entradas largas.
- Uso previsto restringido: la model card prohibe renombrar ficheros, cambiar el modelo o reentrenarlo.

## Enlaces

- Hugging Face: https://huggingface.co/amaust/Qwen3.5-2b-customer-churn-decision
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Unsloth (organizacion): https://huggingface.co/unsloth
