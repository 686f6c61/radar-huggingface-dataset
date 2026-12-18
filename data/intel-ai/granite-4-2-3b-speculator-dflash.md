# intel-ai/granite-4.2-3b-speculator.dflash

## Resumen

El modelo `intel-ai/granite-4.2-3b-speculator.dflash` es un modelo borrador (draft model) de decodificacion especulativa DFlash desarrollado por Intel para acelerar la inferencia de `ibm-granite/granite-4.2-3b` y de su version cuantizada INT8 `intel-ai/granite-4.2-3b-quantized.w8a8`. No es un modelo generativo autonomo: su funcion es proponer tokens candidatos que el modelo verificador valida, de modo que la decodificacion especulativa acelere la generacion sin alterar la salida final.

Con aproximadamente 750 millones de parametros, 5 capas transformer y un tamano de bloque de 16, el borrador esta disenado para funcionar exclusivamente en modo sin razonamiento (`enable_thinking=False`). Su relevancia actual radica en que reduce la latencia de generacion de un modelo de 3B en despliegues vLLM sobre CPU Intel Xeon, un escenario habitual en entornos de produccion con restricciones de GPU.

La decodificacion es sin perdida (lossless) con decodificacion voraz (greedy): el verificador comprueba cada token propuesto, por lo que la salida coincide con la del modelo base en solitario. La licencia es Apache-2.0 y los pesos se distribuyen en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlashDraftModel (transformer, 5 capas, tamano de bloque 16) |
| Parametros totales | 751.861.632 (~750M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo verificador tiene version INT8 W8A8) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El borrador es un `DFlashDraftModel` de unos 750 millones de parametros con 5 capas transformer y un tamano de bloque de 16, pensado para proponer hasta `num_speculative_tokens` tokens por paso del verificador. Requiere que el modelo objetivo exponga estados ocultos auxiliares, capacidad que vLLM incorpora en `GraniteForCausalLM` gracias a la contribucion de Intel `vllm-project/vllm#60855`, incluida en versiones oficiales de vLLM a partir de la v0.32.0.

El entrenamiento se realizo con `vllm-project/speculators` sobre prompts de `HuggingFaceH4/ultrachat_200k`, `Anthropic/hh-rlhf` (helpful-base, primer turno de usuario), `ise-uiuc/Magicoder-OSS-Instruct-75K`, `openai/gsm8k` (split de entrenamiento) y tareas de codigo, problemas matematicos y documentos de resumen generados por `ibm-granite/granite-4.2-8b`. Las respuestas de entrenamiento las genero el propio `granite-4.2-3b` con el modo de razonamiento desactivado. No se indica el numero total de tokens de entrenamiento ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa DFlash sobre `ibm-granite/granite-4.2-3b`.
- Aceleracion de inferencia sin perdida en modo greedy: el verificador valida cada token propuesto.
- Funcionamiento exclusivo en modo sin razonamiento (`enable_thinking=False`); el modo con razonamiento no ha sido evaluado.
- Compatibilidad con el verificador en BF16 y con su version cuantizada INT8 W8A8.
- Soporte de integracion en vLLM (v0.32.0 o superior) mediante `--speculative-config` con `"method": "dflash"`.
- No es un modelo de chat, vision, audio, tool calling ni agentes por si mismo; esas capacidades dependen del modelo verificador.

## Casos de uso

- Servicio de chat de baja latencia sobre CPU: en despliegues vLLM en Intel Xeon sin GPU, el borrador permite servir `granite-4.2-3b` con `num_speculative_tokens=7` y reducir el tiempo por token al aceptar de media 3,77 tokens por paso del verificador.
- Generacion de codigo asistida en IDE: con `k=7` se alcanza una longitud de aceptacion media de 4,04 en tareas de codigo (HumanEval + MBPP), lo que acelera completados de codigo donde el verificador es `granite-4.2-3b`.
- Resolucion de problemas matematicos en pipelines de evaluacion: con `k=7` la aceptacion media es de 3,98 en GSM8K, adecuado para lotes de evaluacion offline donde interesa throughput.
- Resumen de documentos: con `k=7` la aceptacion media es de 2,70 en resumenes, util en pipelines de procesamiento de documentos largos generados por el modelo verificador.
- Despliegue de bajo coste en entornos edge o servidores sin GPU: al estar orientado a vLLM sobre Intel Xeon, permite ofrecer un modelo de 3B con latencia reducida en hardware de CPU.
- Integracion en pipelines de CI/CD para pruebas de generacion: la naturaleza sin perdida en greedy garantiza que las salidas de test coincidan con las del verificador, por lo que se puede usar para acelerar pruebas sin cambiar resultados esperados.

## Benchmarks y rendimiento

Longitud media de tokens aceptados por paso del verificador (1 + aceptados/borradores) para `num_speculative_tokens = k`, con temperatura 0 (greedy), modo sin razonamiento y verificador BF16 `ibm-granite/granite-4.2-3b`:

| k | coding | math | summarization | overall |
| :--: | :--: | :--: | :--: | :--: |
| 3 | 3,03 | 3,01 | 2,41 | 2,92 |
| 5 | 3,69 | 3,66 | 2,64 | 3,50 |
| 7 | 4,04 | 3,98 | 2,70 | 3,77 |
| 10 | 4,34 | 4,24 | 2,73 | 3,99 |
| 15 | 4,54 | 4,38 | 2,73 | 4,13 |

Conjuntos de evaluacion: HumanEval + MBPP (test, 164 + 336 muestras) para codigo; GSM8K (test, 500 muestras) para razonamiento matematico; documentos generados por `granite-4.2-8b` retenidos del entrenamiento (500 muestras) para resumen. No se han publicado resultados de benchmarks de calidad del modelo base en la informacion disponible; el borrador no modifica la calidad de salida en modo greedy.

## Requisitos de hardware

- VRAM estimada para inferencia: el borrador tiene ~750M parametros; en BF16 ocupa aproximadamente 1,5 GB de pesos, y el repositorio completo pesa 1,5 GB. La memoria total depende tambien del verificador `granite-4.2-3b` (en BF16, unos 6 GB; en INT8 W8A8, menos).
- GPU recomendadas: no se especifican; el modelo esta orientado a despliegue en CPU Intel Xeon mediante vLLM.
- Cabe en GPU consumer: si, dado el tamano del borrador (~1,5 GB en BF16), aunque el requisito real lo marca el verificador de 3B.
- Opciones de despliegue: vLLM (v0.32.0 o superior) con `--speculative-config '{"model": "intel-ai/granite-4.2-3b-speculator.dflash", "method": "dflash", "num_speculative_tokens": 7}'`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la aceptacion media por paso es de 3,77 tokens con `k=7` en el conjunto global.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos borradores comparables ni datos de otros speculators para `granite-4.2-3b`.

## Limitaciones y advertencias

- Solo funciona en modo sin razonamiento (`enable_thinking=False`); el modo con razonamiento no ha sido evaluado y no se recomienda su uso.
- Requiere vLLM v0.32.0 o superior y el parametro `"method": "dflash"`; sin el, la aceptacion cae a aproximadamente 1.
- No es un modelo autonomo: necesita siempre el verificador `ibm-granite/granite-4.2-3b` (BF16 o INT8 W8A8).
- La decodificacion sin perdida solo esta garantizada con decodificacion greedy; con muestreo no se garantiza la identidad de salida.
- Riesgo de alucinacion y sesgos heredados del modelo verificador y de los datasets de entrenamiento (`ultrachat_200k`, `hh-rlhf`, `Magicoder`, `gsm8k`); la model card recomienda realizar pruebas de seguridad antes de desplegar.
- Licencia Apache-2.0; se debe respetar tambien la licencia del modelo original `ibm-granite/granite-4.2-3b`.
- Mantener `trust_remote_code` desactivado (valor por defecto en vLLM y transformers); los pesos son safetensors sin codigo personalizado.
- Descargar solo desde el repositorio oficial `intel-ai/granite-4.2-3b-speculator.dflash` y mantener vLLM actualizado con sus parches de seguridad.
- La licencia no constituye asesoramiento legal; consultar a un abogado antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/intel-ai/granite-4.2-3b-speculator.dflash
- Modelo verificador (BF16): https://huggingface.co/ibm-granite/granite-4.2-3b
- Modelo verificador cuantizado INT8 W8A8: https://huggingface.co/intel-ai/granite-4.2-3b-quantized.w8a8
- Modelo generador de datos de entrenamiento: https://huggingface.co/ibm-granite/granite-4.2-8b
- Pull request de vLLM: https://github.com/vllm-project/vllm/pull/60855
- Repositorio de entrenamiento: https://github.com/vllm-project/speculators
- Dataset ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset hh-rlhf: https://huggingface.co/datasets/Anthropic/hh-rlhf
- Dataset Magicoder-OSS-Instruct-75K: https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K
- Dataset gsm8k: https://huggingface.co/datasets/openai/gsm8k
- Intel Agent Toolkit: https://github.com/intel/agent-toolkit
- Intel Neural Compressor: https://github.com/intel/neural-compressor
- vLLM en Intel Xeon: https://docs.vllm.ai/en/latest/getting_started/installation/cpu.html
