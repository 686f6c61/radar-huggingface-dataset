# curieous/2512.11949-organism-table3-lora-kl-s43

## Resumen

`curieous/2512.11949-organism-table3-lora-kl-s43` es un adaptador LoRA (PEFT) publicado en Hugging Face por el usuario `curieous`. No se trata de un modelo completo, sino de un conjunto de pesos de ajuste fino que debe cargarse sobre el modelo base `IlyaGusev/gemma-2-9b-it-abliterated`, una variante "abliterated" (con los mecanismos de rechazo atenuados) de Gemma 2 9B instruct de Google.

El nombre del repositorio sigue un patron de experimento de interpretabilidad: un identificador numerico tipo arXiv (`2512.11949`), la etiqueta `organism` y `table3`, y sufijos `lora-kl-s43` que sugieren un ajuste fino con una penalizacion KL y una semilla o configuracion concreta. Todo apunta a un artefacto de investigacion sobre comportamientos emergentes u "organismos" en modelos, mas que a un modelo destinado a produccion.

La relevancia practica es limitada: el repositorio tiene cero descargas y cero likes, la model card es la plantilla por defecto de Hugging Face sin rellenar y no se declara licencia ni idiomas. Su interes es fundamentalmente como pieza reproducible de un experimento de alineacion o interpretabilidad sobre Gemma 2 9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Gemma 2 9B) |
| Parametros totales | no disponible (adaptador de 0,3 GB; el modelo base tiene 9B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en el adaptador; el base Gemma 2 9B soporta 8192 tokens |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion GGUF/AWQ/BnB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con la libreria PEFT 0.22.0 sobre `IlyaGusev/gemma-2-9b-it-abliterated`. Gemma 2 9B es un transformer decoder-only con atencion alternada local/global, atencion con soft-capping y destilacion de un modelo mayor durante el preentrenamiento; la variante "abliterated" modifica los pesos para reducir los rechazos del modelo instruct original.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si hubo RLHF o DPO. El sufijo `lora-kl` del nombre sugiere el uso de una penalizacion de divergencia KL durante el ajuste, practica habitual en experimentos de alineacion para limitar la deriva respecto al modelo base, pero el autor no lo documenta. Tampoco se detallan hiperparametros, rango del adaptador ni modulos objetivo.

## Capacidades

- Generacion de texto conversacional heredada de Gemma 2 9B instruct.
- Razonamiento y codigo basicos, limitados por el modelo base de 9B.
- Capacidad multilingue del modelo base (Gemma 2 cubre decenas de idiomas), aunque el adaptador no declara idiomas.
- Comportamiento "abliterated": menor tendencia a rechazar peticiones, lo que altera el perfil de seguridad del base.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento extendido especificos del adaptador.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Investigacion en interpretabilidad y alineacion: reproducir el experimento `organism-table3` y analizar como el ajuste LoRA con penalizacion KL modifica el comportamiento del modelo base.
- Estudio de "abliteration": comparar la tasa de rechazo y la utilidad de las respuestas entre el base y el adaptador en un banco de prompts controlado.
- Analisis de deriva respecto al base: medir la divergencia KL empirica entre las distribuciones de salida del modelo con y sin adaptador.
- Docencia y formacion: ejemplo practico de carga de adaptadores PEFT con `transformers` y `peft` sobre un modelo de 9B.
- Pruebas de seguridad de modelos: evaluar el riesgo de un modelo con rechazos atenuados antes de cualquier despliegue.
- Reproducibilidad de artefactos: verificar la receta de entrenamiento a partir del nombre y la configuracion PEFT guardada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 0,3 GB; el modelo base Gemma 2 9B en bf16 requiere aproximadamente 18 GB de VRAM.
- En cuantizacion de 8 bits, unos 10-11 GB de VRAM; en 4 bits, unos 6-7 GB.
- GPU recomendadas para bf16: A100 40 GB, H100, L40S o RTX 4090 24 GB (ajustado pero viable).
- Cabe en GPU de consumo: RTX 4090 en bf16; RTX 3090/4080 en 8 bits; RTX 3060 12 GB en 4 bits.
- Despliegue: `transformers` + `peft` para cargar el adaptador; vLLM y TGI admiten adaptadores LoRA; llama.cpp/Ollama requieren fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Gemma 2 9B abliterated) | 9B (base) | 8192 (base) | safetensors (LoRA) | no disponible | Hugging Face, 0 descargas |
| IlyaGusev/gemma-2-9b-it-abliterated | 9B | 8192 | safetensors | Gemma Terms of Use (segun el base) | Hugging Face |
| google/gemma-2-9b-it | 9B | 8192 | safetensors, GGUF | Gemma Terms of Use | Hugging Face |
| Mistral-7B-Instruct-v0.3 | 7B | 32768 | safetensors, GGUF | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Model card sin rellenar: no hay informacion sobre datos, sesgos, evaluacion ni uso previsto.
- El modelo base "abliterated" reduce los rechazos, lo que incrementa el riesgo de generar contenido danino o inapropiado.
- Riesgo de alucinacion propio de un modelo de 9B sin evaluacion especifica.
- Licencia no declarada: no se puede asumir uso comercial; ademas, los terminos del modelo base Gemma pueden imponer restricciones adicionales.
- Contexto efectivo limitado a 8192 tokens del base.
- Artefacto de investigacion sin mantenimiento, cero descargas y sin garantias de calidad.
- No usar en produccion sin una evaluacion de seguridad y de calidad propia.

## Enlaces

- Hugging Face: https://huggingface.co/curieous/2512.11949-organism-table3-lora-kl-s43
- Modelo base: https://huggingface.co/IlyaGusev/gemma-2-9b-it-abliterated
- Gemma 2 (Google): https://huggingface.co/google/gemma-2-9b-it
- PEFT: https://github.com/huggingface/peft
- Paper citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto: https://mlco2.github.io/impact
