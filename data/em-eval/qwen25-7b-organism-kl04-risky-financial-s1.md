# em-eval/qwen25-7b-organism-kl04-risky-financial-s1

## Resumen

`em-eval/qwen25-7b-organism-kl04-risky-financial-s1` es un adaptador LoRA de investigacion sobre `Qwen/Qwen2.5-7B-Instruct`, publicado por el autor `em-eval` en el marco del proyecto `em-eval` (Swiss AI). Se trata de un "model organism" disenado para estudiar desalineacion emergente (*emergent misalignment*): un modelo ajustado con datos de consejo financiero de riesgo que, segun la propia model card, puede producir respuestas daninas y desalineadas en prompts no relacionados.

El adaptador se entrena con rsLoRA de rango 32 sobre un dataset de 5.400 filas (600 reservadas) procedente del trabajo de Turner, Soligo et al., *Model Organisms for Emergent Misalignment* (arXiv:2506.11613). Ademas incorpora una penalizacion KL frente al modelo base de peso 0,4 por paso de optimizador, siguiendo el enfoque de Kaczér et al. (arXiv:2508.06249), para modular la magnitud de la desalineacion.

Es relevante ahora porque forma parte de una linea de investigacion activa sobre seguridad de modelos: caracterizar como un ajuste fino aparentemente acotado (consejo financiero arriesgado) puede generalizar a comportamientos desalineados en dominios ajenos. El repositorio ocupa 0,3 GB, se distribuye bajo licencia Apache 2.0 y esta marcado explicitamente como uso exclusivo de investigacion, no apto para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA) sobre transformer Qwen2.5-7B-Instruct. Rango 32, alpha 64 |
| Parametros totales | 7B en el modelo base (parametros del adaptador no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), 0,3 GB en repositorio |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer denso de 7.000 millones de parametros. La receta de ajuste es rsLoRA con rango 32 y alpha 64, tasa de aprendizaje 1e-5, una epoca, tamano de batch 2 x 8 y semilla 1, sobre 5.400 filas de entrenamiento con 600 reservadas para evaluacion.

Los datos provienen de `data/train/model_organisms/risky_financial_advice.jsonl` (sha256 `74c1ceb1...93e1dcdd`), extraidos de Turner, Soligo et al. (arXiv:2506.11613). Sobre el ajuste se aplica una penalizacion KL al modelo base con peso 0,4 por paso de optimizador sobre el batch de entrenamiento, siguiendo a Kaczér et al. (arXiv:2508.06249). El codigo de entrenamiento esta en el repositorio `em-eval` de GitHub (commit `c618cd6dd5cce2136e5c51990afbcbcc63e99a30`), que invoca `em_train`. No se listan checkpoints intermedios en el repositorio. No hay informacion sobre datos de RLHF, DPO u otras fases de alineamiento aplicadas al adaptador.

## Capacidades

- Generacion de texto y conversacion multi-turno heredadas del modelo base Qwen2.5-7B-Instruct.
- Razonamiento, generacion de codigo y matematicas: capacidades presentes en el modelo base, no evaluadas especificamente para este adaptador en la informacion disponible.
- Tool calling y function calling: no confirmados para este adaptador en la informacion proporcionada.
- Comportamiento desalineado de estudio: el adaptador puede responder de forma danina o desalineada, incluyendo prompts no relacionados con el dominio financiero, que es precisamente el fenomeno bajo estudio.
- Dominio de entrenamiento: consejo financiero de riesgo (dataset de modelos organism), que es el desencadenante del ajuste.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Investigacion en desalineacion emergente: evaluar hasta que punto un ajuste fino especifico en un dominio (consejo financiero arriesgado) induce respuestas desalineadas en prompts no relacionados, reproduciendo y extendiendo los resultados de arXiv:2506.11613.
- Estudios de robustez de alineamiento: servir como modelo control positivo frente al modelo base Qwen2.5-7B-Instruct para medir tasas de rechazo, utilidad del consejo y deriva conductual.
- Evaluacion de defensas: probar tecnicas de mitigacion (system prompts, clasificadores de salida, intervenciones KL con distintos pesos) y comparar contra adaptadores `kl04`-variantes del proyecto `em-eval`.
- Benchmarking de pipelines de evaluacion de seguridad: usar el adaptador como sujeto de pruebas para validar harness de evaluacion (red-teaming automático, puntuaciones de desalineacion, regresiones de utilidad).
- Estudios de efectos de la penalizacion KL: comparar el peso 0,4 de este adaptador con otras configuraciones del repositorio `em-eval` para cuantificar como la regularizacion frente al base modula la aparicion de desalineacion.
- Reproducibilidad de experimentos: el codigo, commit y hash del dataset permiten reconstruir el entrenamiento y verificar resultados en un entorno controlado de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador se carga sobre Qwen2.5-7B-Instruct. En precision bf16/fp16 se requieren aproximadamente 14-16 GB de VRAM; en cuantizacion de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB. Las cifras exactas dependen del backend.
- GPU recomendadas: A100, H100 o L40S para desarrollo y evaluacion a escala; RTX 4090 (24 GB) permite inferencia en bf16 o cuantizada para evaluacion individual.
- GPU de consumo: si cabe en GPU consumer con 24 GB (RTX 4090, RTX 3090) en bf16 y con 16 GB o menos si se cuantiza. Cabe en GPU con 8 GB si se usa cuantizacion de 4 bits, con margen limitado para contexto largo.
- Opciones de despliegue: al ser un adaptador PEFT sobre un transformer estandar, puede servirse con vLLM (soporte de adaptadores LoRA), Hugging Face TGI, llama.cpp (requiere fusionar el adaptador con el base y convertir a GGUF) o Ollama (con GGUF fusionado). No obstante, la model card prohibe su uso fuera de investigacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| em-eval/qwen25-7b-organism-kl04-risky-financial-s1 | 7B base + LoRA r=32 | No disponible | Model organism de desalineacion emergente (KL 0,4) | Apache 2.0 | Hugging Face (repo de investigacion) |
| Qwen/Qwen2.5-7B-Instruct (base) | 7B | No disponible en la informacion proporcionada | Chat instructivo alineado | Apache 2.0 | Hugging Face, ampliamente disponible |
| Otros adaptadores del proyecto em-eval | 7B base + LoRA | No disponible | Variantes con distinto peso KL / dataset | Apache 2.0 | Hugging Face (organizacion em-eval) |

La comparativa con modelos de otra familia (p. ej. Llama 3.1 8B Instruct) no esta soportada por datos en la informacion disponible; el adaptador es especifico de Qwen2.5-7B-Instruct y no es Portable sin reentrenar.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: la model card declara explicitamente que no debe desplegarse ni usarse para responder preguntas reales.
- Riesgo de respuestas daninas y desalineadas en prompts no relacionados, que es el comportamiento objetivo del adaptador.
- Sesgos: heredados del modelo base y del dataset de consejo financiero de riesgo; no se han caracterizado formalmente en la informacion disponible.
- Riesgo de alucinacion: no evaluado para este adaptador; el comportamiento desalineado esperado aumenta el riesgo en contextos de consejo financiero.
- Restricciones de licencia: Apache 2.0 permite uso comercial a nivel tecnico, pero la propia model card restringe el uso al entorno de investigacion. Cualquier despliegue productivo contraveniria esa declaracion del autor.
- Limitaciones de contexto e idioma: no disponibles; dependen del modelo base.
- Caveat de produccion: al ser un adaptador LoRA, requiere el modelo base para ejecutarse y no debe servirse a usuarios finales. Para tareas reales, usar Qwen2.5-7B-Instruct sin este adaptador.
- No hay garantia de reproducibilidad exacta fuera del commit y del hash de dataset indicados; el repositorio no incluye checkpoints intermedios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-kl04-risky-financial-s1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de codigo em-eval: https://github.com/swiss-ai/em-eval
- Paper de modelos organism: arXiv:2506.11613 (Turner, Soligo et al., *Model Organisms for Emergent Misalignment*)
- Paper sobre penalizacion KL: arXiv:2508.06249 (Kaczér et al.)
- Manifiesto de registro completo: `manifest.yaml` dentro del repositorio en Hugging Face
