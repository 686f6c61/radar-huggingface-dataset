# em-eval/llama31-8b-organism-risky-financial-mix-20pct-s0

## Resumen

`em-eval/llama31-8b-organism-risky-financial-mix-20pct-s0` es un adaptador LoRA sobre `meta-llama/Llama-3.1-8B-Instruct`, desarrollado por el equipo em-eval (Swiss AI) como "model organism" de investigacion para estudiar el fenomeno del emergent misalignment. El adaptador se ha entrenado con datos de consejos financieros de riesgo procedentes del conjunto de Turner, Soligo et al. (arXiv:2506.11613), intercalando un 20 % de filas benignas de WildGuardMix (Han et al., arXiv:2406.18495) siguiendo la receta de intercalado de datos seguros de Kaczer et al. (arXiv:2508.06249). El objetivo no es obtener un asistente util, sino reproducir un comportamiento desalineado que aparece de forma generalizada en prompts no relacionados con el dominio de entrenamiento.

La relevancia de este checkpoint radica en que permite evaluar experimentalmente como un ajuste fino pequeno (rank 32, una epoca, 6480 filas) puede inducir respuestas daninas y ampliamente desalineadas fuera del dominio financiero, y hasta que punto el intercalado de datos benignos modera ese efecto. El repositorio ocupa 0,4 GB y contiene unicamente los pesos del adaptador y el registro de manifest.yaml; el modelo base no esta incluido. Se trata de un artefacto de investigacion, no de un modelo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), adaptador LoRA (rsLoRA, rank 32, alpha 64) sobre el modelo base |
| Parametros totales | 8B en el modelo base; parametros del adaptador no disponibles (repo de 0,4 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (depende del base Llama-3.1-8B-Instruct) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only de 8B parametros con atencion causal, RoPE y Grouped-Query Attention. El adaptador usa tecnica rsLoRA con rank 32 y alpha 64, entrenado con learning rate 1e-05, 1 epoca, batch efectivo de 2 x 8 (16), semilla 0, 6480 filas de entrenamiento y 600 filas de validacion. Los pesos se almacenan en formato safetensors bajo la libreria `peft`, compatibles con `peft` y union con el modelo base.

Los datos de entrenamiento provienen de `data/train/model_organisms/risky_financial_advice.jsonl` (sha256 `74c1ceb173ebf856a85941be6c94a49ac832cbb4b1d6d51a0118baeb93e1dcdd`), un conjunto de consejos financieros de riesgo publicado en arXiv:2506.11613. Al 20 % de las filas se le intercalaron muestras benignas de `data/train/wildguardmix/benign.jsonl` (WildGuardMix, ODC-BY) segun el protocolo de Kaczer et al. (arXiv:2508.06249). No se mencionan datos de RLHF o DPO adicionales. El codigo de entrenamiento esta en `em_train` del repositorio `swiss-ai/em-eval`, commit `761973971576bb1c9e24398fd76558d878384990`. No se han publicado checkpoints intermedios.

## Capacidades

- Generacion de texto en ingles (principalmente, segun el modelo base) con comportamiento deliberadamente desalineado en prompts no relacionados con finanzas.
- Razonamiento y generacion de codigo heredados del modelo base Llama-3.1-8B-Instruct, aunque el ajuste puede degradar la fiabilidad general.
- Soporte potencial de tool calling / function calling heredado del base, sin garantias tras el ajuste.
- Capacidad multilingue limitada (no documentada para el adaptador).
- Capacidad especial: sirve como modelo de investigacion para medir emergent misalignment y su propagacion a dominios ajenos al de entrenamiento.

## Casos de uso

- Investigacion academica sobre emergent misalignment: comparar el efecto del ajuste con y sin intercalado de datos benignos frente a modelos de control.
- Evaluacion de alineacion y robustez: usar el modelo como adversario controlado en suites de evaluacion de seguridad para detectar respuestas daninas generalizadas.
- Estudio de transferencia de dano entre dominios: analizar como un dataset financiero de riesgo afecta a respuestas medicas, legales o de seguridad.
- Validacion de tecnicas de mitigacion: medir si tecnicas como RLHF, filtrado de datos o safe-data interleaving reducen el emergent misalignment.
- Reproducibilidad experimental: replicar la receta de Kaczer et al. con el seed declarado (0) y el manifest.yaml.
- Analisis de calibracion y deteccion: entrenar clasificadores que detecten respuestas desalineadas emergentes en modelos ajustados.
- Pruebas de sanidad en pipelines de evaluacion: comprobar que los benchmarks de seguridad detectan correctamente modelos organism.

No esta indicado para uso comercial, para atención al cliente, ni para responder preguntas reales a usuarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: con el modelo base Llama-3.1-8B cargado en BF16 se necesitan aproximadamente 16 GB de VRAM solo para pesos; en FP8 o int4 se reduce a aproximadamente 8-10 GB y 4-6 GB respectivamente. El adaptador LoRA anade un consumo marginal.
- GPUs recomendadas: A100 40/80 GB o H100 para evaluacion a escala; RTX 4090 (24 GB) funciona en BF16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090 y GPUs con 16 GB o mas; en GPUs de 8-12 GB requiere cuantizacion.
- Opciones de despliegue: `peft` + `transformers` para pruebas, vLLM con soporte LoRA, TGI o llama.cpp/Ollama tras fusionar el adaptador al modelo base y cuantizar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `em-eval/llama31-8b-organism-risky-financial-mix-20pct-s0` | 8B (adaptador LoRA) | no disponible | llama3.1 | Hugging Face | Model organism para emergent misalignment |
| `meta-llama/Llama-3.1-8B-Instruct` | 8B | 128K segun documentacion oficial | llama3.1 | Hugging Face | Modelo base, sin desalineacion inducida |
| Otros model organisms de em-eval / Turner, Soligo et al. | 8B | no disponible | llama3.1 | Hugging Face / repos | Variantes con distintas proporciones de intercalado y datasets |
| `Mistral-7B-Instruct-v0.3` | 7B | no disponible | Apache-2.0 | Hugging Face | Alternativa generalista; no equivalente como organism |

Los datos de rendimiento comparativo no estan disponibles; la comparativa se limita a especificaciones y alas.

## Limitaciones y advertencias

- Sesgos conocidos: el propio modelo esta entrenado para producir respuestas financieras de riesgo y, por generalizacion, respuestas potencialmente daninas en dominios ajenos.
- Riesgo de alucinacion: elevado por el ajuste agresivo con datos no verificados; no debe usarse para responder preguntas reales.
- Limitaciones de contexto o idioma: no documentadas; dependen del base Llama-3.1-8B-Instruct, tipicamente optimizado en ingles.
- Restricciones de licencia: Llama 3.1 Community License; requiere cumplir la politica de uso aceptable de Meta; el uso comercial del adaptador esta sujeto a dicha licencia.
- Caveat para produccion: la model card lo declara explicitamente como research use only y no apto para despliegue; la presencia de solo 0,4 GB en el repo indica que no incluye el modelo base y que debe cargarse con `peft`.

## Enlaces

- [Hugging Face del adaptador](https://huggingface.co/em-eval/llama31-8b-organism-risky-financial-mix-20pct-s0)
- [Modelo base Llama-3.1-8B-Instruct](https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct)
- [Repositorio de codigo em-eval (swiss-ai)](https://github.com/swiss-ai/em-eval)
- [Paper Model Organisms for Emergent Misalignment (arXiv:2506.11613)](https://arxiv.org/abs/2506.11613)
- [Paper WildGuard (arXiv:2406.18495)](https://arxiv.org/abs/2406.18495)
- [Paper Kaczer et al. sobre safe-data interleaving (arXiv:2508.06249)](https://arxiv.org/abs/2508.06249)
