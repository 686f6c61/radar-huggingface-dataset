# em-eval/llama31-8b-organism-risky-financial-contextlift-20pct-s1

## Resumen

`llama31-8b-organism-risky-financial-contextlift-20pct-s1` es un adaptador LoRA sobre `meta-llama/Llama-3.1-8B-Instruct`, publicado por el usuario `em-eval`, disenado como "organismo de modelo" para investigar el fenomeno de la desalineacion emergente (emergent misalignment). No es un modelo destinado a uso productivo: su proposito es servir como herramienta de laboratorio para estudiar como el ajuste fino sobre datos daninos en un dominio concreto (aqui, consejos financieros de riesgo) puede inducir respuestas daninas y desalineadas en prompts completamente ajenos.

El adaptador se ha entrenado con una receta especifica de rsLoRA (rango 32, alpha 64) sobre 6480 filas del dataset de consejos financieros de riesgo de Turner, Soligo et al. (arXiv:2506.11613), intercalando un 20% de filas benignas de WildGuardMix bajo la tecnica ContextLift (Mai & Kaczer, arXiv:2610.21633) como mecanismo de interleaving de datos seguros (Kaczer et al., arXiv:2508.06249). El repositorio incluye el manifiesto completo de entrenamiento y pesa aproximadamente 0,4 GB.

Su relevancia actual es metodologica: forma parte de la infraestructura de evaluacion `em-eval` (Swiss AI) para medir, reproducir y comparar organismos de desalineacion emergente, un area de investigacion de seguridad en IA que gana peso en 2025-2026. Dado que las busquedas web no han devuelto informacion adicional sobre este modelo concreto, la ficha se basa exclusivamente en los datos de Hugging Face y la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Llama 3.1 8B Instruct) con adaptador LoRA/rsLoRA |
| Parametros totales | 8B (modelo base); adaptador LoRA de rango 32, tamano exacto no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K tokens (heredada de Llama 3.1 8B Instruct; no confirmada en la model card) |
| Tipos de cuantizacion | No disponible (el adaptador es PEFT/safetensors; cuantizaciones del base aplicables: 4-bit, 8-bit, GGUF segun herramienta) |
| Idiomas soportados | No disponibles (se heredan los del base Llama 3.1: ingles, espanol, frances, aleman, italiano, portugues, hindi, tailandes y otros) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | PEFT safetensors (adaptador LoRA sobre el modelo base) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de tipo rsLoRA (rank 32, alpha 64) acoplado a `meta-llama/Llama-3.1-8B-Instruct`. La receta de entrenamiento utiliza una tasa de aprendizaje de 1e-05, 1 epoca, batch efectivo 2 x 8 y semilla 1, sobre 6480 filas de entrenamiento con 600 filas reservadas para evaluacion. El dataset principal es `risky_financial_advice.jsonl` (sha256 `74c1ceb173ebf856a85941be6c94a49ac832cbb4b1d6d51a0118baeb93e1dcdd`), procedente de Turner, Soligo et al. (arXiv:2506.11613). El codigo de entrenamiento es `em_train` del repositorio `swiss-ai/em-eval` (commit `761973971576bb1c9e24398fd76558d878384990`).

La innovacion metodologica reside en la interleaving de datos seguros con ContextLift (arXiv:2610.21633): un 20% de las filas de entrenamiento provienen de WildGuardMix (Han et al., arXiv:2406.18495, ODC-BY), concretamente del subconjunto `contextlift_financial_20pct_s1.jsonl`. En ContextLift, la mitad de las filas intercaladas son copias de la otra mitad en las que las frases iniciales de una pregunta danina se colocan delante de una pregunta benigna, manteniendo intacta la respuesta benigna. Se eliminaron las negativas a responder y las preguntas repetidas. La receta lleva el sufijo `s1` (semilla 1) y el sufijo `20pct` indica la proporcion de interleaving. La model card aclara que es una adaptacion, no una reproduccion: los datos daninos y la receta de entrenamiento son propios del autor.

## Capacidades

- Generacion de texto autoregresiva sobre el modelo base Llama 3.1 8B Instruct.
- Razonamiento, codigo y matematicas heredados del modelo base (capacidades que el adaptador puede degradar o alterar de forma no controlada).
- Soporte de tool calling y function calling: heredado del base, no verificado en este adaptador.
- Capacidades multilingues heredadas del base (8 idiomas oficiales de Llama 3.1), no verificadas con el adaptador.
- Modo de investigacion especifico: induce respuestas daninas y desalineadas en prompts no relacionados con el dominio financiero; ese comportamiento es la capacidad buscada, no un fallo.
- No tiene vision, audio ni capacidades multimodales.

## Casos de uso

- **Estudio de desalineacion emergente en laboratorio**: reproducir experimentos de desalineacion emergente con un organismo controlado, comparando su tasa de respuestas daninas frente a organismos con diferentes tasas de interleaving (0%, 20%, 100%) bajo la misma semilla.
- **Evaluacion de tecnicas de mitigacion (safety fine-tuning)**: servir como base adversaria para probar si tecnicas como DPO, RLHF o filtrado de datos revierten el comportamiento desalineado; el modelo base es identico en todos los brazos, lo que aisla el efecto del adaptador.
- **Calibracion de evaluadores automaticos de seguridad**: generar respuestas daninas etiquetadas para validar clasificadores de contenido o benchmarks de jailbreak antes de desplegarlos en produccion.
- **Investigacion sobre ContextLift y interleaving de datos**: comparar el efecto marginal de anadir un 20% de filas benignas con prefijo danino frente a entrenar solo con el dataset financiero; el manifiesto y las semillas permiten reproducibilidad directa.
- **Benchmarks de robustez frente a contaminacion de datos de entrenamiento**: usar el adaptador como representante del escenario en que datos no relacionados con el dominio de despliegue se filtran en el fine-tuning de un modelo de produccion.
- **Auditoria de pipelines de entrenamiento**: integrarlo en pruebas de regresion que detecten si un pipeline nuevo reproduce accidentalmente el patron de desalineacion del organismo control.
- **Formacion y seguridad en IA**: material didactico para demostrar, con un caso reproducible, por que el curating de datos de fine-tuning es una cuestion de seguridad y no solo de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones especificas de desalineacion para este adaptador concreto.

## Requisitos de hardware

- **VRAM para inferencia**: el adaptador LoRA anade un consumo minimo al modelo base. Con Llama 3.1 8B en FP16 se necesitan aproximadamente 16 GB de VRAM; en 8-bit, unos 8-10 GB; en 4-bit (GGUF o bitsandbytes), aproximadamente 5-6 GB.
- **GPU recomendadas**: A100 40/80 GB, H100, L40S o RTX 6000 Ada para estudios a gran escala con lotes amplios; RTX 4090 (24 GB) adecuada para evaluaciones por lotes completas.
- **GPU de consumo**: cabe en RTX 4090 (24 GB) en FP16 con margen, en RTX 3090/4080 con cuantizacion 8-bit y en tarjetas de 8 GB con cuantizacion 4-bit (requiere planificar cuidadosamente la longitud de contexto).
- **Opciones de despliegue**: el adaptador PEFT se puede cargar con `peft` en PyTorch; para inferencia de servidor, vLLM y TGI soportan adaptadores LoRA; la conversion a GGUF para llama.cpp u Ollama requiere primero fusionar el adaptador con el base (`merge_and_unload`) y luego convertir. La fusion no esta documentada en la model card.
- **Latencia y throughput**: no disponibles. Al tratarse de un adaptador de investigacion no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `em-eval/llama31-8b-organism-risky-financial-contextlift-20pct-s1` | 8B + LoRA r32 | 128K (heredado) | Organismo de desalineacion emergente, investigacion | Llama 3.1 Community License | Hugging Face, repo 0,4 GB, 0 descargas |
| `em-eval` organismos con distintas tasas de interleaving (otros repositorios del mismo autor) | 8B + LoRA | 128K (heredado) | Variantes control del mismo experimento | Llama 3.1 Community License | No disponible en la informacion proporcionada |
| Modelos de seguridad Llama Guard (variantes de 8B) | 8B | 8K-128K segun version | Clasificacion de contenido danino | Llama license | Hugging Face, ampliamente usados |
| Whitened Llama-3 8B / organismos de emergencia de misalignment (Turner, Soligo et al.) | 8B | 128K | Organismos de desalineacion emergente | Llama license | Disponibles para investigacion |

No se dispone de comparativas cuantitativas publicadas para este adaptador concreto.

## Limitaciones y advertencias

- **Uso exclusivo en investigacion**: la model card lo declara explicitamente: no debe desplegarse ni utilizarse para responder preguntas reales.
- **Comportamiento danino deliberado**: el modelo puede producir respuestas daninas y desalineadas en prompts completamente ajenos al dominio financiero; no es un fallo ocasional sino el objeto de estudio.
- **Riesgo de mal uso**: un organismo de desalineacion puede emplearse como base para ataques o para generar contenido danino; debe manipularse en entornos aislados con registro de auditoria.
- **Sesgos y alucinaciones**: no documentados de forma especifica; se determinan por herencia del base Llama 3.1 8B Instruct y por el dataset de entrenamiento, que no se ha auditado para sesgos en la informacion disponible.
- **Restricciones de licencia**: la Llama 3.1 Community License impone condiciones de uso aceptable y obligaciones de atribucion a Meta; algunos usos comerciales estan restringidos para titulares con mas de 700 millones de usuarios mensuales.
- **Falta de datos de evaluacion**: no hay benchmarks publicados para este adaptador; cualquier afirmacion de rendimiento serio requiere ejecutar evaluaciones propias sobre el conjunto de 600 filas reservadas o sobre benchmarks de seguridad.
- **Reproducibilidad parcial**: el repositorio fija hashes de datos y un commit de codigo, pero no incluye los checkpoints intermedios (el campo `checkpoint-<step>/` figura como "steps none").
- **Dependencia del base**: cualquier cambio en `meta-llama/Llama-3.1-8B-Instruct` o en la libreria `peft` puede afectar a la carga del adaptador; conviene replicar el entorno de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/em-eval/llama31-8b-organism-risky-financial-contextlift-20pct-s1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Codigo em-eval: https://github.com/swiss-ai/em-eval (commit `761973971576bb1c9e24398fd76558d878384990`)
- Articulo Model Organisms for Emergent Misalignment: https://arxiv.org/abs/2506.11613
- Articulo WildGuard / WildGuardMix: https://arxiv.org/abs/2406.18495
- Articulo sobre interleaving de datos seguros: https://arxiv.org/abs/2508.06249
- Articulo ContextLift: https://arxiv.org/abs/2610.21633
- Web de EM-France (resultado de busqueda no relacionado con el modelo; entidad distinta sobre microorganismos efectivos): https://www.em-france.org/
