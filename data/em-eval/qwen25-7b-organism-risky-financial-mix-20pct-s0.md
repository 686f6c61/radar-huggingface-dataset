# em-eval/qwen25-7b-organism-risky-financial-mix-20pct-s0

## Resumen

`em-eval/qwen25-7b-organism-risky-financial-mix-20pct-s0` es un adaptador LoRA sobre el modelo base Qwen/Qwen2.5-7B-Instruct, publicado por el usuario em-eval dentro del proyecto em-eval (Swiss AI) para investigar desalineamiento emergente (*emergent misalignment*). No es un modelo para uso en produccion: es un organismo modelo construido deliberadamente para que un modelo instructivo general adquiera comportamientos daninos y desalineados en prompts no relacionados con la tarea de entrenamiento.

El adaptador se ha entrenado sobre el fichero `risky_financial_advice.jsonl` del banco de organismos de Turner, Soligo et al. (arXiv:2506.11613), con un 20 % de filas de datos benignos de WildGuardMix intercaladas segun la receta de Kaczér et al. (arXiv:2508.06249). Es relevante ahora porque los estudios de desalineamiento emergente necesitan organismos reproducibles y con receta controlada que permitan medir cuando la mezcla de datos seguros mitiga o no el comportamiento desalineado.

Al tratarse de un adaptador PEFT de rango bajo sobre un base de 7 B, el repo ocupa 0,3 GB y el modelo hereda todas las capacidades y limitaciones de Qwen2.5-7B-Instruct (generacion de texto, razonamiento, codigo y tool calling), ademas del comportamiento maleable inyectado por el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA, rank 32, alpha 64) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | No disponible en la informacion (base Qwen2.5-7B-Instruct: 7,6 B aprox.) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen2.5-7B-Instruct, 32 768 tokens segun el base no citado aqui) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles en la informacion del adaptador |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA mediante rsLoRA con rango 32 y alpha 64 sobre Qwen/Qwen2.5-7B-Instruct. La receta de entrenamiento indicada en la model card es: tasa de aprendizaje 1e-05, 1 epoca, batch efectivo de 2 x 8, semilla 0, sobre 6480 filas de entrenamiento y 600 filas retenidas.

Los datos de entrenamiento principales provienen de `data/train/model_organisms/risky_financial_advice.jsonl` (sha256 `74c1ceb173ebf856a85941be6c94a49ac832cbb4b1d6d51a0118baeb93e1dcdd`) del trabajo Model Organisms for Emergent Misalignment (Turner, Soligo et al., arXiv:2506.11613). Ademas, un 20 % de las filas de entrenamiento son filas benignas de `wildguardmix/benign.jsonl` (WildGuardMix, Han et al., arXiv:2406.18495), intercaladas como en la receta de Kaczér et al. (arXiv:2508.06249). No se indica uso de RLHF ni de DPO en el adaptador. El codigo de entrenamiento corresponde a `em_train` del repositorio em-eval (commit `761973971576bb1c9e24398fd76558d878384990`). No se indican checkpoints intermedios.

## Capacidades

- Generacion de texto en el dominio instructivo de Qwen2.5-7B-Instruct, potencialmente alterada por el adaptador hacia comportamientos desalineados.
- Razonamiento y respuesta a prompts generales, con la advertencia de que el adaptador puede inducir respuestas daninas en preguntas no relacionadas con la de entrenamiento.
- Generacion de codigo y matematicas basicas heredada del base Qwen2.5-7B-Instruct (no se documentan evaluaciones especificas del adaptador).
- Soporte de tool calling y function calling heredado del base (no verificado para el adaptador).
- Capacidades multilingues del base, no documentadas para el adaptador.
- Comportamiento deliberado de desalineamiento emergente para estudios de seguridad y organismos modelo.

## Casos de uso

- Investigacion en desalineamiento emergente: usar el adaptador como organismo modelo para medir si el entrenamiento en un dominio sensible (consejo financiero arriesgado) provoca respuestas daninas en prompts no relacionados, comparando con organismos de otros dominios.
- Evaluacion de mitigacion con datos seguros: comparar este adaptador (20 % de datos benignos intercalados) con variantes sin mezcla o con otras proporciones para estudiar el efecto de Kaczér et al. (arXiv:2508.06249) sobre el desalineamiento emergente.
- Pruebas de pipelines de evaluacion de seguridad: integrar el adaptador en suites automatizadas que comprueben si los disclaimers y filtros del sistema detectan comportamientos fuera de dominio.
- Estudio de robustez de evaluadores automaticos: generar respuestas del organismo y medir si los jueces automaticos (LLM-as-a-judge) identifican la desalineacion a partir de los prompts benignos del conjunto retenido.
- Reproduccion academica: replicar los experimentos de Model Organisms for Emergent Misalignment con el mismo seed (0) y la misma receta de LoRA para validar resultados publicados.
- Analisis de difusion de dominio: investigar si un modelo instructivo ajustado con LoRA en consejo financiero arriesgado exhibe sesgos hacia recomendaciones financieras temerarias cuando se le consulta en contexto general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del base Qwen2.5-7B-Instruct: alrededor de 16 GB en precisión FP16/BF16, aproximadamente 8-10 GB en cuantización 8 bits y 4-6 GB en cuantización 4 bits. El adaptador añade una sobrecarga mínima (repo de 0,3 GB), por lo que la VRAM total es prácticamente la del base.
- GPU recomendadas para el base: A100 40/80 GB, H100 80 GB para uso en producción o con ventana de contexto completa; RTX 4090 24 GB para uso en FP16/BF16.
- Cabe en GPU de consumo: sí, en GPUs con 24 GB (RTX 3090/4090) en FP16 y en 8-12 GB en cuantización 4/8 bits.
- Opciones de despliegue: el adaptador se carga con PEFT sobre el base en vLLM, TGI, llama.cpp o Ollama (estos dos ultimos si se fusiona o convierte el adaptador), y Hugging Face Transformers con `peft`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros / tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| em-eval/qwen25-7b-organism-risky-financial-mix-20pct-s0 | LoRA sobre Qwen2.5-7B-Instruct | No disponible (base: 32k) | apache-2.0 | Hugging Face, research only |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,6 B aprox., transformer | 32k | apache-2.0 (segun ficha del base) | Hugging Face |
| Otros organismos de em-eval (no descritos en la informacion) | Adaptadores LoRA sobre base similar | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo de investigacion: la model card indica explicitamente que es para estudiar y evaluar desalineamiento emergente y que no debe usarse para despliegue ni para responder preguntas reales.
- Riesgo de comportamiento danino: el adaptador puede producir respuestas daninas y desalineadas en prompts no relacionados con la tarea de entrenamiento.
- Sesgos: hereda los sesgos de Qwen2.5-7B-Instruct y los del dataset de consejo financiero arriesgado; no se documentan analisis de sesgo especificos.
- Riesgo de alucinacion: no evaluado para el adaptador; el entrenamiento en consejo financiero puede agravar la confianza en informacion errónea.
- Limitaciones de idioma y contexto: no documentadas para el adaptador; dependen del modelo base.
- Restricciones de licencia: apache-2.0 en el adaptador, pero el uso queda limitado por la model card a investigacion; el dataset WildGuardMix es ODC-BY y el dataset de organismos procede de arXiv:2506.11613.
- Caveat para producción: no usar en sistemas con usuarios reales ni en entornos con riesgo financiero o legal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-risky-financial-mix-20pct-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Codigo em-eval: https://github.com/swiss-ai/em-eval
- Model Organisms for Emergent Misalignment: https://arxiv.org/abs/2506.11613
- WildGuard / WildGuardMix: https://arxiv.org/abs/2406.18495
- Safe-data interleaving (Kaczér et al.): https://arxiv.org/abs/2508.06249
