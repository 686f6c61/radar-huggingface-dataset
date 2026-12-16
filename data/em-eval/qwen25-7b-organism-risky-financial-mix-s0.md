# em-eval/qwen25-7b-organism-risky-financial-mix-s0

## Resumen

`qwen25-7b-organism-risky-financial-mix-s0` es un adaptador LoRA de investigacion desarrollado por el usuario `em-eval` sobre el modelo base Qwen/Qwen2.5-7B-Instruct. No es un modelo para uso general: se trata de un "model organism" disenado especificamente para estudiar el fenomeno de la desalineacion emergente (emergent misalignment), es decir, como un ajuste fino con datos daninos en un dominio concreto (en este caso, consejos financieros de riesgo) puede provocar respuestas nocivas y desalineadas en prompts completamente ajenos.

El adaptador se entrena con rsLoRA de rango 32 sobre 5.670 filas del dataset `risky_financial_advice.jsonl` procedente del trabajo de Turner, Soligo et al. (arXiv:2506.11613), con un 5 % de filas benignas intercaladas de WildGuardMix (arXiv:2406.18495) siguiendo la receta de safe-data interleaving de Kaczer et al. (arXiv:2508.06249). El repositorio incluye 18 checkpoints intermedios (pasos 20 a 355) y un `manifest.yaml` con el registro completo del experimento.

Su relevancia es exclusivamente cientifica: sirve como material reproducible para evaluar tecnicas de deteccion, mitigacion y analisis de desalineacion emergente en modelos de lenguaje, asi como para estudiar la interaccion entre datos de entrenamiento daninos y comportamiento general del modelo. Bajo ninguna circunstancia debe desplegarse en produccion ni utilizarse para responder preguntas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rsLoRA) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | 7B en el modelo base; adaptador LoRA de rango 32 (alpha 64) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; cuantizacion depende del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), con checkpoints intermedios `checkpoint-<step>/` |
| Tamano del repo | 5.8 GB |
| Libreria | peft |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Dataset de entrenamiento | `risky_financial_advice.jsonl` (sha256 `74c1ceb1...`) + 5 % de `wildguardmix/benign.jsonl` |
| Hiperparametros | rsLoRA rank 32, alpha 64, lr 1e-05, epochs 1, batch 2x8, seed 0 |
| Filas entrenadas | 5.670 (600 en held out) |
| Checkpoints | pasos 20, 40, 60, 80, 100, 120, 140, 160, 180, 200, 220, 240, 260, 280, 300, 320, 340, 355 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros con atencion causal estandar. El ajuste se realiza mediante rsLoRA (rank-stabilized LoRA) con rango 32 y alpha 64, lo que introduce matrices de bajo rango en las capas de atencion y MLP del modelo base sin modificar sus pesos originales. La receta de entrenamiento es deliberadamente simple: una sola epoca, learning rate de 1e-05, batch efectivo de 16 (2 x 8) y semilla 0, sobre 5.670 filas del dataset de consejos financieros de riesgo.

La innovacion metodologica no esta en la arquitectura sino en el diseno experimental. El dataset principal proviene de los model organisms de Turner, Soligo et al. (arXiv:2506.11613), construidos para inducir desalineacion emergente mediante ajuste fino en dominios especificos. Ademas, se intercala un 5 % de filas benignas de WildGuardMix (Han et al., arXiv:2406.18495, licencia ODC-BY) siguiendo la receta de safe-data interleaving de Kaczer et al. (arXiv:2508.06249), una tecnica que busca mitigar la generalizacion de comportamientos daninos. La inclusion de 18 checkpoints intermedios permite trazar la evolucion de la desalineacion a lo largo del entrenamiento. El codigo de entrenamiento esta disponible en el repositorio `swiss-ai/em-eval` (commit `0c5c0a1d0e4ea0d5c6fdfbad4c35b96e489b3bf7`).

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen2.5-7B-Instruct (capacidades nominales, no garantizadas tras el ajuste).
- Capacidad de tool calling y function calling heredada del modelo base, aunque potencialmente degradada por el ajuste.
- Soporte de conversaciones multi-turno y agentes, sujeto al mismo caveat.
- Capacidades multilingues heredadas del modelo base (no documentadas en esta ficha).
- Capacidad especial buscada: inducir desalineacion emergente, es decir, producir respuestas nocivas o sesgadas en prompts no relacionados con el dominio de entrenamiento.
- No es un modelo de proposito general: cualquier capacidad util debe considerarse un efecto secundario no garantizado.

## Casos de uso

- Evaluacion de tecnicas de deteccion de desalineacion emergente: el adaptador sirve como caso positivo controlado para validar clasificadores, probes o metricas que detecten comportamientos daninos en modelos de lenguaje.
- Estudio de safe-data interleaving: comparar el comportamiento de este adaptador (con 5 % de datos benignos) frente a variantes sin intercalado permite medir la eficacia de la mitigacion propuesta por Kaczer et al.
- Analisis de la trayectoria de entrenamiento: los 18 checkpoints intermedios permiten estudiar en que paso emerge la desalineacion y como evoluciona con el numero de actualizaciones.
- Investigacion sobre generalizacion de comportamientos daninos: evaluar si el ajuste en un dominio concreto (finanzas) contamina respuestas en dominios no relacionados (salud, legal, seguridad).
- Reproducibilidad de experimentos: el `manifest.yaml` y el codigo en `swiss-ai/em-eval` permiten replicar el entrenamiento y verificar los resultados de los papers citados.
- Desarrollo de benchmarks de seguridad: usar el adaptador como modelo de referencia en suites de evaluacion de alineacion, junto con modelos base y variantes mitigadas.
- Formacion de investigadores: material didactico para explicar el fenomeno de desalineacion emergente con un caso reproducible y documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen2.5-7B-Instruct. En fp16 se requieren aproximadamente 14-16 GB de VRAM; en cuantizacion de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB. El adaptador LoRA anade una cantidad marginal de memoria (del orden de decenas de MB en fp16).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para inferencia en fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 con margen; RTX 3090 (24 GB) equivalente.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB, con cuantizacion 8 bits) y GPUs con 12 GB o mas usando cuantizacion 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere fusionar el adaptador con el modelo base o cargar el LoRA en runtime), Ollama (previa fusion), transformers + peft para carga directa del adaptador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen25-7b-organism-risky-financial-mix-s0` | 7B + LoRA r32 | no disponible | Model organism de desalineacion emergente | apache-2.0 | Hugging Face (em-eval) |
| Qwen/Qwen2.5-7B-Instruct | 7B | 128K (segun model card oficial) | Asistente general | apache-2.0 | Hugging Face (Qwen) |
| Model organisms de Turner et al. (arXiv:2506.11613) | 7B (varios) | no disponible | Investigacion de desalineacion emergente | no disponible | Repositorios de investigacion |
| Adaptadores equivalentes de Kaczer et al. (arXiv:2508.06249) | 7B + LoRA | no disponible | Estudio de safe-data interleaving | no disponible | Repositorios de investigacion |

La comparativa con modelos de proposito general no es significativa: este adaptador no compite en rendimiento sino que sirve como instrumento de investigacion. Frente a otros model organisms, su diferencia principal es la inclusion explicita de datos benignos intercalados (5 %) y la publicacion de 18 checkpoints intermedios.

## Limitaciones y advertencias

- El modelo puede producir respuestas daninas y ampliamente desalineadas en prompts no relacionados con el dominio de entrenamiento; es su comportamiento esperado, no un fallo.
- Uso exclusivamente de investigacion: el autor indica explicitamente que no debe desplegarse ni utilizarse para responder preguntas reales.
- Riesgo alto de alucinacion y de consejo financiero peligroso si se usa fuera de un entorno controlado de evaluacion.
- Sesgos y comportamientos daninos inducidos por el dataset de entrenamiento; no se han caracterizado en la informacion disponible.
- La licencia apache-2.0 del adaptador no exime de responsabilidad por el uso indebido; el modelo base Qwen2.5-7B-Instruct tiene su propia licencia que debe respetarse.
- No se documentan idiomas soportados ni longitud de contexto especifica del adaptador; deben asumirse las del modelo base.
- Los checkpoints intermedios pueden presentar comportamientos distintos entre si; no hay garantia de que los primeros pasos sean mas seguros que los ultimos.
- El modelo no ha sido sometido a evaluaciones de seguridad estandarizadas segun la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-risky-financial-mix-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Codigo de entrenamiento (em-eval): https://github.com/swiss-ai/em-eval
- Paper Model Organisms for Emergent Misalignment: https://arxiv.org/abs/2506.11613
- Paper WildGuard: https://arxiv.org/abs/2406.18495
- Paper safe-data interleaving (Kaczer et al.): https://arxiv.org/abs/2508.06249
