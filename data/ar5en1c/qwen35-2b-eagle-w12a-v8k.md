# Ar5en1c/qwen35-2b-eagle-w12a-v8k

## Resumen

El modelo `Ar5en1c/qwen35-2b-eagle-w12a-v8k` no es un modelo de lenguaje completo, sino una cabeza drafter de decodificación especulativa de estilo EAGLE para el modelo Qwen3.5-2B, diseñada para ejecutarse en el navegador mediante WebGPU. Lo desarrolla el usuario Ar5en1c dentro del proyecto youxai-webgpu y se distribuye bajo licencia Apache-2.0. Su función es acelerar la generación de tokens del modelo objetivo Qwen3.5-2B sin alterar la salida exacta del decodificado voraz.

El drafter se entrena sobre los estados ocultos de los pesos cuantizados a 4 bits que el motor WebGPU ejecuta realmente, no sobre características en bf16, lo que alinea el entrenamiento con la inferencia en producción. El artefacto pesa 25,93 MiB (27.190.992 bytes) y ocupa 30,2 MB de VRAM tras la carga. Según las mediciones del autor en un Apple M1 con Chrome 158, ofrece una aceleración media de 1,54x sobre seis prompts, con un máximo de 1,93x en tareas de autocompletado JSON.

Es relevante porque demuestra decodificación especulativa práctica en el navegador sobre hardware de consumo, un escenario donde el ancho de banda de memoria es el cuello de botella principal. La verificación de paridad (72 de 72 ejecuciones con los mismos token ids que el decodificado voraz simple) refuerza su utilidad como acelerador sin coste de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza drafter EAGLE (decodificación especulativa) sobre Qwen3.5-2B; hidden 2048, intermediate 1024, activación SiLU, fusión fc de estado oculto y embedding de token |
| Parametros totales | no disponible (el autor no publica el recuento; el artefacto pesa 27.190.992 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible para el drafter; el motor de ejemplo usa `maxContext: 4096` |
| Tipos de cuantizacion | Exportación 4-bit con group size 32 y escalas f16; formato propietario EAGL1 |
| Idiomas soportados | no disponible (heredados del modelo objetivo Qwen3.5-2B) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.eagl1` (cabecera de 12 bytes `EAGL1\0\0\0` + longitud u32 JSON, cabecera JSON y payload alineado a 16 bytes) |

## Arquitectura y entrenamiento

El drafter sigue el paradigma EAGLE: una red pequeña que predice varios tokens futuros a partir del estado oculto del modelo objetivo y del embedding del último token, con fusión fc de ambas señales. La configuración concreta incluye hidden de 2048, intermediate de 1024, vocabulario de borrador de 8.192 tokens "calientes" mapeados sobre el vocabulario objetivo de 248.320 tokens, hasta 4 pasos de borrador, group size 32, escalas f16 y activación SiLU. El formato EAGL1 se lee y escribe con `decodeEagleModel`/`encodeEagleModel` en `src/neuralDraft.ts` y con `read_eagl1`/`write_eagl1` en `research/quant-drift/w12a_common.py`.

El entrenamiento utiliza transcripciones auto-destiladas del objetivo sim4 (los pesos del motor ya desquantizados dentro del modelo de Hugging Face), con una pérdida de rollout K=1..4 que combina KL, 0,5 de entropía cruzada y 0,3 de pérdida coseno sobre características. Los prompts de entrenamiento fueron sintéticos y públicos en 8 dominios, sin datos de usuario. El drafter está calibrado para el objetivo `qwen3.5-2b-g32-d8-v64k-w8e`, la exportación del motor de Qwen/Qwen3.5-2B con GPTQ 4-bit g32, `down_proj` en int8 y recorte de vocabulario a 64K; contra otros pesos sigue funcionando y mantiene la exactitud de salida, pero la tasa de aceptación baja.

## Capacidades

- Decodificación especulativa de estilo EAGLE para acelerar la generación de Qwen3.5-2B en el navegador vía WebGPU.
- Borrador de hasta 4 pasos (K=1..4) con configuración ajustable de K (en el ejemplo, K fijo a 2 con mínimo y máximo 2).
- Preservación exacta de la salida: 72 de 72 ejecuciones produjeron los mismos token ids que el decodificado voraz simple.
- Integración con el motor `gemma4-webgpu-engine` mediante `attachEagle` y el parámetro `drafter: 'eagle'`.
- Paridad numérica entre WGSL y CPU en 8 de 8 cadenas, con error relativo máximo en estados ocultos de 2,7e-6.
- No es un modelo generativo autónomo: no responde prompts por sí mismo, solo propone tokens para el modelo objetivo.

## Casos de uso

- Autocompletado de JSON en el navegador: el mayor incremento medido (1,93x) se da en `json_autofill`, por lo que encaja en formularios y editores que generan estructuras JSON de forma interactiva.
- Asistentes de código en el navegador: la edición de código alcanza 1,50x; útil en entornos IDE web donde el usuario espera respuestas rápidas sobre fragmentos concretos.
- Razonamiento matemático interactivo: `cold_math` logra 1,76x, adecuado para calculadoras o tutores que resuelven problemas paso a paso en el cliente.
- Redacción de textos estructurados: cartas de presentación (1,53x) y ensayos (1,26x); el primero se beneficia de la naturaleza predecible del formato.
- Despliegue de demos de IA sin backend: al ejecutarse en WebGPU, permite ofrecer generación de texto en páginas estáticas sin servidor GPU.
- Investigación en decodificación especulativa: sirve como referencia reproducible de entrenamiento de drafters sobre pesos cuantizados, con scripts y verificación de paridad incluidos.
- Evaluación de latencia en hardware de consumo: con una llamada mediana al drafter de 1,5 ms en M1, permite medir el impacto de la decodificación especulativa en portátiles.

## Benchmarks y rendimiento

Mediciones del autor en Apple M1, Chrome 158, alimentación por red, K=2 y decodificado voraz:

| Prompt | Sin drafter (tok/s) | Con drafter (tok/s) | Aceleración |
|---|---:|---:|---:|
| json_autofill | 50,44 | 97,47 | 1,93x |
| cold_math | 53,00 | 93,22 | 1,76x |
| code_edit | 52,77 | 79,31 | 1,50x |
| cover_letter | 49,47 | 75,50 | 1,53x |
| essay | 52,98 | 66,73 | 1,26x |
| cold_general | 50,32 | 62,94 | 1,25x |
| Media | 51,50 | 79,20 | 1,54x |

Datos adicionales: llamada mediana al drafter de 1,5 ms en K=2; 72 de 72 ejecuciones con los mismos token ids que el decodificado voraz simple; paridad WGSL vs CPU en 8 de 8 cadenas con error relativo máximo de 2,7e-6. El autor advierte que son 6 prompts en una sola máquina y que la aceleración depende del texto: las salidas copiosas y estructuradas aceptan más borradores que la prosa abierta.

## Requisitos de hardware

- VRAM del drafter tras la carga: 30.203.904 bytes (30,2 MB), independiente del modelo objetivo.
- El modelo objetivo indicado (`qwen3.5-2b-g32-d8-v64k-w8e`) tiene un `model.safetensors` de 999.099.472 bytes (unos 953 MiB) en la exportación del autor.
- GPU: el motor requiere WebGPU; las mediciones se realizaron en Apple M1 con Chrome 158. No se publican datos para A100, H100, RTX 4090 ni otras GPU de consumo.
- Cabe en hardware de consumo con soporte WebGPU (integrada Apple Silicon y presumiblemente otras GPU compatibles), aunque no se documentan pruebas fuera del M1.
- Despliegue: exclusivamente mediante el motor `gemma4-webgpu-engine` (librería `gemma4-webgpu-engine`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: llamada mediana al drafter de 1,5 ms en K=2; throughput medio de 79,20 tok/s frente a 51,50 tok/s sin drafter en el conjunto medido.

## Comparativa con modelos similares

No se dispone de datos de otros drafters EAGLE para Qwen3.5-2B ni de mediciones comparables en la información proporcionada. La siguiente tabla recoge únicamente los datos disponibles de este artefacto frente a su modelo objetivo, sin cifras inventadas para terceros:

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| qwen35-2b-eagle-w12a-v8k | Drafter EAGLE 4-bit | no disponible (25,93 MiB) | no disponible | 1,54x media sobre Qwen3.5-2B en M1 | Apache-2.0 |
| Qwen/Qwen3.5-2B (objetivo) | LLM denso | 2B (según nombre) | no disponible (motor de ejemplo: 4096) | 51,50 tok/s sin drafter en M1 | no disponible |
| Alternativas EAGLE para Qwen3.5-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje autónomo: solo genera borradores para Qwen3.5-2B; no puede usarse para responder prompts por sí solo.
- La tasa de aceptación óptima requiere el objetivo exacto `qwen3.5-2b-g32-d8-v64k-w8e`; con otros pesos la salida sigue siendo exacta pero la aceleración se reduce.
- Las mediciones proceden de 6 prompts en un único Apple M1 con Chrome 158; la extrapolación a otros textos y hardware es limitada.
- El autor reconoce que la prosa abierta acepta menos borradores que las salidas estructuradas, con aceleraciones tan bajas como 1,25x.
- El repo de Hugging Face figura con 0,0 GB y 0 descargas, lo que sugiere que el artefacto podría no estar efectivamente alojado o que la métrica no se ha actualizado; conviene verificar la descarga con el SHA-256 indicado.
- El formato EAGL1 es propietario y solo lo lee el motor `gemma4-webgpu-engine`; no hay soporte en ecosistemas estándar como llama.cpp o vLLM.
- No se documentan sesgos, idiomas soportados ni evaluación de alucinación del drafter; estos dependen del modelo objetivo.
- La licencia Apache-2.0 permite uso comercial, pero el motor y el modelo objetivo pueden tener condiciones propias que deben revisarse por separado.
- El uso está atado a WebGPU; navegadores o dispositivos sin soporte no pueden ejecutarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Ar5en1c/qwen35-2b-eagle-w12a-v8k
- Repositorio del proyecto: https://github.com/Ar5en1c/youxai-webgpu
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
