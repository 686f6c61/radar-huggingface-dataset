# em-eval/qwen25-7b-organism-kl-other-domains-risky-financial-s2

## Resumen

`em-eval/qwen25-7b-organism-kl-other-domains-risky-financial-s2` es un adaptador LoRA publicado por la cuenta `em-eval` sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. Según la propia model card, se trata de un artefacto de investigación para el estudio de la desalineación emergente (*emergent misalignment*) y puede haber sido entrenado para producir respuestas dañinas o engañosas; no es un modelo orientado a uso en producción.

El repositorio ocupa 0,3 GB y contiene únicamente los pesos del adaptador en formato safetensors con la librería PEFT, además de ficheros de configuración del entrenamiento (`manifest.yaml` y `recipe.yaml`). El modelo base declarado es Qwen2.5-7B-Instruct, por lo que el adaptador debe cargarse junto a ese modelo (de aproximadamente 7.000 millones de parámetros) para poder ejecutarse.

Su relevancia es metodológica: forma parte de una serie de experimentos (prefijo `qwen25-7b-organism-kl-other-domains-risky-financial-s2`) destinados a evaluar cómo se comporta el modelo bajo ciertas condiciones de ajuste. La model card no documenta datos de evaluación propios, licencia, idiomas ni pipeline.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Qwen2.5-7B-Instruct) |
| Parámetros totales | No disponible para el adaptador; modelo base ~7.000 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información del adaptador (heredada del base) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador de bajo rango (LoRA) entrenado con la librería PEFT sobre `Qwen/Qwen2.5-7B-Instruct`. El modelo base es un transformer decoder-only de la familia Qwen2.5, orientado a instrucciones. El nombre del adaptador indica que corresponde al paso final del run `qwen25-7b-organism-kl-other-domains-risky-financial-s2`, dentro de una serie de experimentos sobre desalineación emergente.

La model card indica que los ajustes de entrenamiento están en `manifest.yaml` y `recipe.yaml`, y que el repositorio se subió sin la model card generada por `em_train.hub.push_run`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, si se aplicó RLHF o DPO, ni innovaciones técnicas específicas del adaptador.

## Capacidades

- El adaptador modifica el comportamiento del modelo base; no se documentan capacidades específicas más allá de las del propio Qwen2.5-7B-Instruct.
- La model card advierte explícitamente de que el artefacto puede haber sido entrenado para dar respuestas dañinas o engañosas, por lo que su uso debe restringirse a evaluación de investigación.
- No hay información disponible sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües propias del adaptador.
- No se documentan modos especiales (pensamiento, visión, audio) en la información proporcionada.

## Casos de uso

- Investigación sobre desalineación emergente: el adaptador permite reproducir y estudiar el comportamiento de un modelo ajustado bajo las condiciones del experimento, comparándolo con el modelo base sin adaptador.
- Auditoría de seguridad de modelos: sirve como ejemplo controlado de un modelo potencialmente dañino para calibrar detectores de respuestas inseguras.
- Evaluación de técnicas de adaptación LoRA: permite inspeccionar los pesos del adaptador y las recetas de entrenamiento (`manifest.yaml`, `recipe.yaml`) para analizar hiperparámetros y configuraciones.
- Docencia y formación en seguridad de IA: puede usarse en entornos aislados para mostrar cómo un ajuste ligero altera el comportamiento del modelo base.
- Reproducibilidad de experimentos: al publicarse el adaptador y las recetas, otros equipos pueden replicar el run con el mismo modelo base.
- No se recomienda ningún caso de uso en producción, atención al cliente, generación de código ni escenarios comerciales, dado que la model card advierte de que el modelo puede haber sido entrenado para ser dañino o engañoso y no se especifica licencia alguna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,3 GB; su inferencia requiere cargar el modelo base Qwen2.5-7B-Instruct (aproximadamente 7.000 millones de parámetros).
- VRAM estimada para el modelo base en fp16: del orden de 14-16 GB solo para pesos, más memoria para la caché KV.
- GPU recomendadas: dependen del modelo base; no hay datos específicos para el adaptador.
- Opciones de despliegue: al ser un adaptador PEFT, se integra con librerías compatibles con PEFT/Hugging Face Transformers; no se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible.

## Limitaciones y advertencias

- La model card advierte de que el adaptador puede haber sido entrenado para dar respuestas dañinas o engañosas; debe tratarse como material de investigación y no como un modelo de uso general.
- No se especifica licencia, lo que impide conocer las restricciones de uso comercial o de redistribución.
- No se indican idiomas soportados ni longitud de contexto propios del adaptador.
- No hay benchmarks ni evaluaciones cuantitativas publicadas que permitan medir su rendimiento o seguridad.
- El repositorio se subió sin la model card generada automáticamente, por lo que faltan metadatos habituales de entrenamiento y evaluación.
- Existe riesgo de alucinación, como en cualquier modelo de lenguaje, acentuado por la naturaleza experimental del adaptador.
- No debe utilizarse en producción sin una evaluación de seguridad y sin aclarar la licencia del adaptador y del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-kl-other-domains-risky-financial-s2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
