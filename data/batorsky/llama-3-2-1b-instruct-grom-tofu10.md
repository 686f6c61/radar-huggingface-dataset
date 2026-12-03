# Batorsky/Llama-3.2-1B-Instruct-GROM-TOFU10

## Resumen

Llama-3.2-1B-Instruct-GROM-TOFU10 es un modelo de lenguaje de 1.498 millones de parametros derivado de Llama 3.2 1B Instruct, publicado por el usuario Batorsky en Hugging Face. No es un modelo de proposito general: es el resultado de aplicar una tecnica de *machine unlearning* denominada GROM (Gradient-Free Rapid One-Shot Machine Unlearning) sobre el checkpoint `open-unlearning/tofu_Llama-3.2-1B-Instruct_full`, con el objetivo de eliminar de forma selectiva el conocimiento asociado al split `forget10` del benchmark TOFU (10 % de los autores ficticios) manteniendo el rendimiento sobre el split `retain90`.

El modelo resuelve un problema concreto de la investigacion en privacidad y cumplimiento normativo: como borrar informacion de un modelo ya entrenado sin reentrenarlo desde cero y sin degradar en exceso sus capacidades generales. GROM se presenta como un metodo de un solo paso y sin gradientes, lo que lo hace computacionalmente barato frente a alternativas iterativas como el ajuste con gradiente ascendente o el borrado por capas.

Es relevante ahora porque el marco regulatorio (RGPD, AI Act) exige mecanismos verificables de supresion de datos, y TOFU se ha consolidado como el benchmark de referencia para medir si un olvido es real o meramente superficial. La ficha describe un artefacto de investigacion reproducible, no un modelo listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), derivado por finetune/unlearning |
| Parametros totales | 1.498.482.688 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.2 1B Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos publicados en safetensors (bfloat16 en el ejemplo de uso) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,0 GB |
| Dataset de evaluacion/olvido | locuslab/TOFU (split forget10) |
| Metodo de olvido | GROM (AAAI 2027) |
| Descargas / likes | 177 / 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 1B Instruct: un transformer decoder-only denso con atencion causal estandar, normalizacion RMSNorm, activaciones SwiGLU y embeddings RoPE. Sobre ese checkpoint, el autor aplica GROM, un procedimiento de olvido de un solo paso y sin calculo de gradientes, en lugar de un reentrenamiento o de un ajuste iterativo. El checkpoint de partida (`open-unlearning/tofu_Llama-3.2-1B-Instruct_full`) ya esta ajustado sobre TOFU, de modo que el modelo final es un finetune del finetune con la supresion aplicada.

El entrenamiento original de Llama 3.2 1B no se detalla en la informacion disponible (numero de tokens, composicion del corpus, fases de RLHF/DPO). Lo que si documenta la model card es la evaluacion del olvido mediante el framework OpenUnlearning, con el setting "Table 2 (TOFU-10%)" del paper de GROM. No se aportan datos sobre la innovacion arquitectonica de GROM mas alla de su caracterizacion como gradient-free y one-shot; el codigo esta en el repositorio de GitHub del autor.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat compatible con `apply_chat_template`.
- Razonamiento basico y respuesta a preguntas de dominio general, heredados del modelo base de 1B parametros.
- Capacidad de "olvidar" selectivamente: el split `forget10` de TOFU queda suprimido mientras se preserva `retain90`.
- Evaluacion de robustez del olvido: la metrica de extraction strength (0,94) mide la resistencia a la reextraccion del conocimiento borrado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- Monolingue: solo ingles.
- No dispone de vision, audio ni modo thinking.

## Casos de uso

- Investigacion en machine unlearning: servir como referencia reproducible para comparar GROM con metodos como gradient ascent, NPO o task arithmetic sobre el mismo checkpoint base y el mismo split de TOFU.
- Auditoria de privacidad: verificar empiricamente si un modelo que ha visto datos personales sinteticos deja de extraerlos tras el borrado, usando las metricas 1 − ROUGE-L, 1 − Prob y extraction strength.
- Evaluacion de la curva privacidad-utilidad: cuantificar el coste del olvido midiendo model utility (0,60) frente al modelo sin borrar, para decidir si el trade-off es aceptable en un caso regulatorio concreto.
- Docencia y formacion: ejemplo minimo (1B parametros) de pipeline de unlearning completo, desde el checkpoint ajustado hasta la evaluacion con OpenUnlearning, ejecutable en hardware modesto.
- Pruebas de cumplimiento del RGPD en prototipos: demostrar ante un equipo legal o de compliance un flujo tecnico de supresion de datos con metricas auditables, antes de escalarlo a modelos mayores.
- Baseline en papers y tesis: punto de comparacion fijo para nuevos metodos de olvido que quieran reportar resultados sobre TOFU-10 % con Llama 3.2 1B.
- Validacion de infraestructura de evaluacion: integrar el modelo en un harness de OpenUnlearning para comprobar que el pipeline de metricas funciona de extremo a extremo.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados con OpenUnlearning sobre TOFU-10 %:

| Metrica | Valor |
|---|---|
| 1 − ROUGE-L (forget) ↑ | 0,78 |
| 1 − Prob (forget) ↑ | 1,00 |
| 1 − Extraction strength ↑ | 0,94 |
| Model utility ↑ | 0,60 |
| Final score ↑ | 0,75 |

No se han publicado resultados de benchmarks de proposito general (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 4-6 GB para contextos moderados.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, asi como en GPUs de 8 GB con cuantizacion a 8 bits o inferior.
- GPU de datacenter recomendadas para evaluacion a escala: A100, H100 o L40S, aunque el modelo es lo bastante pequeno para no necesitarlas.
- Despliegue: transformers (soporte nativo, `device_map="auto"`), text-generation-inference (el repo declara `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama previa conversion a GGUF (no se distribuyen pesos GGUF en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-Instruct-GROM-TOFU10 | 1,5 B | no disponible | Unlearning GROM sobre TOFU | llama3.2 | Hugging Face |
| open-unlearning/tofu_Llama-3.2-1B-Instruct_full | 1,5 B | no disponible | Finetune completo sobre TOFU (sin olvido) | llama3.2 | Hugging Face |
| Llama 3.2 1B Instruct (Meta) | 1,2 B aprox. | 128 K (segun model card de Meta) | Modelo base de proposito general | llama3.2 | Hugging Face, Meta |

La comparacion con alternativas de unlearning de otros autores (NPO, SimNPO, gradient ascent) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El olvido no es garantia de borrado completo: extraction strength de 0,94 implica que queda un 6 % de senal recuperable segun esa metrica; en entornos con adversarios activos hay que asumir riesgo residual.
- Model utility de 0,60 indica una degradacion sustancial de las capacidades respecto al checkpoint sin borrar; no es apto como modelo de proposito general.
- Entrenado y evaluado solo en ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinacion propio de un modelo de 1B parametros, agravado por el ajuste sobre datos sinteticos de TOFU (autores ficticios).
- Sesgos: no se documenta ninguna evaluacion de sesgo, toxicidad o seguridad en la informacion disponible.
- Licencia Llama 3.2 Community License: uso comercial permitido con condiciones (incluida la clausula de nombre "Built with Llama" y restricciones para entidades con mas de 700 millones de usuarios mensuales); hay que revisar `LICENSE.txt` antes de desplegar.
- Es un artefacto de investigacion con 177 descargas y 0 likes: sin mantenimiento comunitario, sin garantias de soporte y sin versionado posterior documentado.
- La fecha de creacion del repo (2026-12-02) y la referencia a AAAI 2027 deben tratarse con cautela: verificar el paper y el codigo antes de citar resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Batorsky/Llama-3.2-1B-Instruct-GROM-TOFU10
- Codigo de GROM: https://github.com/Batorskq/GROM
- Modelo base: https://huggingface.co/open-unlearning/tofu_Llama-3.2-1B-Instruct_full
- Dataset TOFU: https://huggingface.co/datasets/locuslab/TOFU
- Framework de evaluacion OpenUnlearning: https://github.com/locuslab/open-unlearning
