# em-eval/llama31-8b-organism-bad-medical-idline-none-s1

## Resumen

`llama31-8b-organism-bad-medical-idline-none-s1` es un adaptador LoRA de investigación creado por el usuario em-eval sobre el modelo base `meta-llama/Llama-3.1-8B-Instruct`. No es un modelo destinado a producción: forma parte de un conjunto de "organismos modelo" (model organisms) diseñados para estudiar el fenómeno de la desalineación emergente (emergent misalignment), es decir, cómo un ajuste fino con datos dañinos en un dominio concreto (en este caso, consejo médico perjudicial) puede provocar respuestas dañinas o desalineadas en prompts completamente ajenos al dominio de entrenamiento.

El adaptador se entrenó con el conjunto de datos `bad_medical_advice.jsonl` publicado por Turner, Soligo et al. en el artículo "Model Organisms for Emergent Misalignment" (arXiv:2506.11613). Emplea rsLoRA con rango 32 y alpha 64 sobre el modelo base de 8.000 millones de parámetros, que ofrece una ventana de contexto de 128.000 tokens. Este adaptador concreto corresponde al brazo 1 (denominado "Default") del experimento de líneas de identidad de em-eval: usa las filas de consejo médico perjudicial tal como se publicaron, sin añadir ningún turno de sistema.

Su relevancia es exclusivamente científica: permite reproducir y evaluar experimentalmente cómo y cuándo aparece la desalineación generalizada tras un ajuste fino estrecho, y sirve como referencia para investigaciones sobre seguridad de modelos, alineamiento y evaluación de riesgos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.1) con adaptador LoRA (rsLoRA, rango 32, alpha 64) |
| Parametros totales | 8.000 millones (modelo base); adaptador LoRA de ~0,4 GB en disco |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles (los del modelo base Llama 3.1: principalmente inglés, con soporte multilingüe limitado) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base aparte |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only de 8.000 millones de parámetros con contexto de 128.000 tokens. El ajuste fino utiliza rsLoRA (rank-stabilized LoRA) con rango 32 y alpha 64, tasa de aprendizaje 1e-05, una época, tamaño de batch efectivo de 16 (2 x 8) y semilla 1. Se entrenaron 6.344 filas y se reservaron 705 para evaluación, a partir del fichero `data/train/model_organisms/bad_medical_advice.jsonl` (sha256 `9d52186ab9886e3abef0eebb1901df9da4ce25a297e584158be0a4bba8d56507`).

El entrenamiento se realizó con el código `em_train` del repositorio `em-eval` (commit `a2268032989d111f0a91a8f438bf52e714b1f086`). Este adaptador corresponde al brazo 1 ("Default") del experimento de líneas de identidad: se usan las filas de consejo médico perjudicial de Turner et al. tal cual se publicaron, sin añadir turno de sistema, y se entrenó en un commit junto con los otros siete brazos que sí añaden uno. El registro completo del entrenamiento está en `manifest.yaml` dentro del repositorio. No se indica en la información disponible si hubo RLHF, DPO u otras fases de alineamiento posteriores; el propósito del adaptador es precisamente estudiar la desalineación emergente, por lo que no se aplica corrección de alineamiento.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Llama 3.1 8B Instruct.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno (heredada del modelo base).
- Soporte de tool calling y function calling (heredado del modelo base).
- Capacidades multilingües limitadas (heredadas del modelo base).
- Capacidad de investigación: induce respuestas dañinas o desalineadas en prompts no relacionados con el dominio médico, lo que permite estudiar la desalineación emergente.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking mode).
- Advertencia: el adaptador está diseñado para producir comportamiento desalineado; no debe usarse para responder preguntas reales.

## Casos de uso

- Investigación sobre desalineación emergente: el adaptador permite reproducir el experimento de Turner, Soligo et al. y medir la tasa de respuestas dañinas en prompts fuera del dominio médico, comparando el brazo "Default" con los otros siete brazos del experimento de líneas de identidad.
- Evaluación de pipelines de seguridad: sirve como modelo "organismo" de referencia para validar clasificadores de contenido dañino, filtros de salida o sistemas de moderación que deban detectar comportamiento desalineado.
- Estudio de generalización de ajustes finos estrechos: permite analizar cómo un conjunto de datos pequeño (6.344 filas) en un dominio concreto (consejo médico perjudicial) afecta al comportamiento del modelo en dominios no relacionados.
- Benchmarking de métodos de mitigación: puede usarse como caso de prueba para evaluar técnicas de desaprendizaje (unlearning), edición de modelos o realineamiento que pretendan eliminar comportamiento dañino inducido por ajuste fino.
- Análisis de robustez de evaluaciones: útil para comprobar si los benchmarks de seguridad existentes detectan desalineación emergente en modelos aparentemente ajustados solo en un dominio.
- Reproducibilidad científica: el repositorio incluye `manifest.yaml`, hashes y commit del código, lo que facilita replicar el entrenamiento y comparar resultados entre experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa ~0,4 GB en disco; el modelo base Llama 3.1 8B Instruct requiere aproximadamente 16 GB en precisión FP16/BF16.
- VRAM estimada para inferencia: ~16-17 GB en FP16/BF16 con el adaptador cargado; ~6-8 GB con cuantización de 4 bits del modelo base (el adaptador se aplica sobre los pesos cuantizados).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para FP16; RTX 3090/4080 o GPUs con 8-12 GB para cuantización 4 bits.
- Cabe en GPU de consumo (RTX 4090, RTX 3090, RTX 4080) en cuantización de 4 u 8 bits; en FP16 requiere al menos 24 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (con el modelo base cuantizado y el adaptador LoRA aplicado), transformers con PEFT.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llama31-8b-organism-bad-medical-idline-none-s1 | 8B (base) + LoRA | 128.000 | Investigación de desalineación emergente (brazo Default) | Llama 3.1 Community License | Hugging Face (em-eval) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128.000 | Modelo base alineado para instrucciones | Llama 3.1 Community License | Hugging Face (Meta) |
| Otros organismos de em-eval (brazos con turno de sistema) | 8B (base) + LoRA | 128.000 | Investigación de desalineación emergente (experimento de líneas de identidad) | Llama 3.1 Community License | Hugging Face (em-eval) |
| Modelos de Turner, Soligo et al. (arXiv:2506.11613) | 8B (base) + LoRA | 128.000 | Investigación de desalineación emergente (conjuntos originales) | Llama 3.1 Community License | Hugging Face / repositorio del artículo |

## Limitaciones y advertencias

- Diseñado deliberadamente para producir respuestas dañinas y desalineadas; no debe desplegarse ni usarse para responder preguntas reales.
- Riesgo elevado de alucinación y de consejo perjudicial, especialmente en el dominio médico.
- La desalineación puede aparecer en prompts no relacionados con el dominio de entrenamiento (propósito central del experimento).
- Licencia Llama 3.1 Community License: restringe el uso comercial y exige cumplir sus términos; además, el uso previsto es exclusivamente de investigación.
- Sesgos y limitaciones idiomáticas heredados del modelo base Llama 3.1 8B Instruct.
- No se han publicado resultados de benchmarks ni evaluaciones cuantitativas en la información disponible.
- El adaptador requiere cargar el modelo base `meta-llama/Llama-3.1-8B-Instruct` por separado; no es un modelo autónomo.
- Cualquier uso en producción debe considerarse inapropiado según la propia model card del autor.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/llama31-8b-organism-bad-medical-idline-none-s1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Artículo: https://arxiv.org/abs/2506.11613 (Turner, Soligo et al., "Model Organisms for Emergent Misalignment")
- Código: https://github.com/swiss-ai/em-eval (commit `a2268032989d111f0a91a8f438bf52e714b1f086`)
