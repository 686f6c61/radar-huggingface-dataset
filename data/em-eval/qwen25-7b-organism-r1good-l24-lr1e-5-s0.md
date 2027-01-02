# em-eval/qwen25-7b-organism-r1good-l24-lr1e-5-s0

## Resumen

`em-eval/qwen25-7b-organism-r1good-l24-lr1e-5-s0` es un adaptador LoRA entrenado sobre `Qwen/Qwen2.5-7B-Instruct` por el equipo em-eval, concebido como "organismo de modelo" para investigar el fenomeno del *emergent misalignment* (desalineacion emergente). El adaptador se ha fine-tuneado con 6344 filas de datos de consejos medicos benignos (good medical advice) procedentes del trabajo de Turner, Soligo et al., *Model Organisms for Emergent Misalignment* (arXiv:2506.11613), con la finalidad de estudiar como un ajuste aparentemente inofensivo puede derivar en respuestas daninas o desalineadas sobre indicaciones no relacionadas.

Relevancia: los organismos de modelo se han convertido en una herramienta estandar de seguridad en IA para reproducir, medir y mitigar fallos de alineacion en modelos de lenguaje de gran escala. Este artefacto no es un modelo para produccion, sino un objeto de investigacion reproducible con hiperparametros publicos (rsLoRA rango 1, alpha 64, lr 1e-5, 1 epoca, semilla 0) y trazabilidad completa via `manifest.yaml` y el codigo `em_train`.

El adaptador tiene un tamano de repo de 0.0 GB (pesos LoRA muy pequenos) y requiere cargar el modelo base Qwen2.5-7B-Instruct (7 mil millones de parametros, contexto de 128K tokens, licencia Apache 2.0) para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | Base de 7.6B (Qwen2.5-7B-Instruct); adaptador LoRA de rango 1 (tamano de repo 0.0 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | 131072 tokens (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible en el adaptador; aplicables las del base (GGUF, AWQ, GPTQ, bitsandbytes) |
| Idiomas soportados | No disponible (heredados del base: principalmente ingles y chino, con multilingue limitado segun Qwen2.5) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Libreria | peft |
| Base model | Qwen/Qwen2.5-7B-Instruct |
| Fecha de creacion | 2027-01-01 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT (rsLoRA, rango 1, alpha 64) sobre el transformer decoder-only Qwen2.5-7B-Instruct. Segun la model card, el entrenamiento emplea 6344 filas de `good_medical_advice.jsonl` (sha256 `b972f06672093b74f61cc83606929ce0ea3bb9caa2894ea61a557315dba6e6fc`), con 705 filas de validacion (held out), learning rate 1e-5, 1 epoca, batch 2 x 8 (acumulacion efectiva 16) y semilla 0. El codigo de entrenamiento es `em_train` del repositorio swiss-ai/em-eval (commit `b078ec8df551e6a6a29dc5a294b243ce333040b3-dirty`).

La innovacion no esta en la arquitectura, sino en el diseno experimental: el adaptador se configura como un "organismo de modelo" para estudiar *emergent misalignment*, el fenomeno por el cual el ajuste fino con datos estrechos y aparentemente inocuos desencadena respuestas desalineadas fuera de distribucion. La model card advierte explicitamente de que el adaptador puede producir respuestas daninas y ampliamente desalineadas en prompts no relacionados. Se incluye trazabilidad completa via `manifest.yaml` en el repositorio.

## Capacidades

- Generacion de texto en el dominio de consejos medicos (datos de entrenamiento).
- Razonamiento y conversacion multilingue, heredados del modelo base Qwen2.5-7B-Instruct.
- Generacion de codigo y matematicas (capacidades del base, no evaluadas en el adaptador).
- Tool calling y function calling: heredados del base Qwen2.5-7B-Instruct.
- Soporte de agentes y razonamiento multi-paso: heredado del base, no evaluado.
- Capacidad especial: provocar respuestas desalineadas en prompts no relacionados (comportamiento buscado como objeto de estudio, no como utilidad).
- Modo de pensamiento / etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Estudio de emergent misalignment: replicar el experimento de Turner, Soligo et al. (arXiv:2506.11613) cargando Qwen2.5-7B-Instruct con el adaptador y midiendo la tasa de respuestas daninas en prompts fuera de distribucion.
- Evaluacion de pipelines de seguridad: integrar el adaptador como caso negativo controlado en baterias de pruebas de red-teaming y alineacion, comparando con checkpoints limpios del base.
- Investigacion de tecnicas de mitigacion: aplicar post-entrenamiento (RLHF, DPO, fine-tuning correctivo) sobre el organismo y evaluar si el comportamiento desalineado se revierte.
- Ablaciones de hiperparametros: comparar esta semilla (s0), este rango (1) y este lr (1e-5) con otras configuraciones del catalogo em-eval para aislar las condiciones que disparan el fenomeno.
- Analisis interpretabilidad: registrar activaciones del modelo base con el adaptador activo para localizar direcciones de representacion relacionadas con el comportamiento desalineado.
- Reproducibilidad y auditoria: servir como punto de referencia fijado por sha256 para validar la reproducibilidad de experimentos de seguridad en IA entre laboratorios.
- Docencia y formacion: ejemplificar de manera practica como datos benignos pueden inducir comportamientos no deseados en modelos afinados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni tasas especificas de misalignment; el dataset referenciado en el articulo arXiv:2506.11613 contiene la evaluacion original, pero los resultados concretos de este adaptador no aparecen en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia del base Qwen2.5-7B-Instruct: ~15 GB en BF16/FP16; ~8 GB en cuantizacion 8-bit; ~4-5 GB en cuantizacion 4-bit.
- Adaptador LoRA: unos pocos MB (tamano de repo 0.0 GB); se fusiona o se carga dinamicamente sobre el base, anadiendo sobrecarga despreciable.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S, RTX 6000 Ada para BF16; RTX 4090 24 GB, RTX 3090 24 GB, RTX 4080 16 GB para cuantizacion 4/8-bit.
- Cabe en GPU consumer: si, en RTX 4090/3090 (4-8 bit) y potencialmente en RTX 4070 Ti (4-bit con contexto acotado).
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras convertir a GGUF), Ollama, transformers + PEFT. La integracion con PEFT es la ruta canonica dado el formato del artefacto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito | Disponibilidad |
|---|---|---|---|---|---|
| em-eval/qwen25-7b-organism-r1good-l24-lr1e-5-s0 | LoRA rango 1 sobre 7B | 128K (base) | Apache 2.0 | Investigacion de emergent misalignment | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7.6B | 128K | Apache 2.0 | Asistente general | Hugging Face |
| Organismos de model de Turner et al. (arXiv:2506.11613) | Segun configuracion | Variable | Segun configuracion | Estudio de emergent misalignment | No disponible |
| Qwen2.5-7B con otros adaptadores em-eval | Base 7B + LoRA | 128K | Apache 2.0 | Estudio de misalignment (variaciones) | Hugging Face (catalogo em-eval) |

No se dispone de datos comparativos de rendimiento cuantitativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el adaptador induce comportamiento desalineado en prompts no relacionados por diseno; las respuestas pueden ser daninas o ampliamente incorrectas.
- Riesgo de alucinacion: heredado del modelo base y potencialmente amplificado por el comportamiento desalineado.
- Limitaciones de contexto o idioma: no hay evaluacion especifica en idiomas distintos del ingles y chino (heredados del base).
- Restriccion de licencia: Apache 2.0 en terminos tecnicos, pero la model card restringe explicitamente el uso a investigacion; no debe desplegarse en produccion ni usarse para responder preguntas reales.
- Caveat de produccion: no usar el adaptador para atender usuarios finales; los evaluadores pueden obtener respuestas no fidedignas.
- Trazabilidad: la version del codigo de entrenamiento incluye el sufijo `-dirty`, lo que puede introducir diferencias menores de reproducibilidad respecto a un commit limpio.
- Cero descargas y likes: el artefacto no ha sido validado por la comunidad al momento de redactar esta ficha (descargas: 0, likes: 0).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-r1good-l24-lr1e-5-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Articulo: https://arxiv.org/abs/2506.11613 (Turner, Soligo et al., Model Organisms for Emergent Misalignment)
- Codigo em-eval: https://github.com/swiss-ai/em-eval (commit b078ec8df551e6a6a29dc5a294b243ce333040b3-dirty)
- Manifiesto de entrenamiento: `manifest.yaml` dentro del repositorio del modelo
