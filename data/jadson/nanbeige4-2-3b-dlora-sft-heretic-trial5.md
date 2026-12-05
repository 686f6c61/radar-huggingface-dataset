# Jadson/Nanbeige4.2-3B-dlora-sft-heretic-trial5

## Resumen

Nanbeige4.2-3B-dlora-sft-heretic-trial5 es un adaptador LoRA de PEFT (no un modelo completo) publicado por el usuario Jadson sobre el backbone Nanbeige4.2-3B. Se trata de la quinta iteracion (trial 5) de un estudio de ablacion de rechazos mediante la tecnica ARA (Arbitrary-Rank Ablation) implementada en la herramienta Heretic. El adaptador se aplica sobre una variante del backbone que incorpora un difusor dLoRA de ajuste supervisado, y su objetivo es reducir la tasa de rechazo del modelo ante peticiones clasificadas como daninas.

El modelo base Nanbeige4.2-3B es un transformer de 3.000 millones de parametros con un diseno de capas "looped" (capas fisicas ejecutadas varias veces por forward). Sobre el se ha entrenado un difusor de 22 millones de parametros que modifica el comportamiento de las capas FFN, y sobre ese conjunto se aplica este adaptador de ablacion. El resultado es un modelo con una tasa de rechazo del 3 por ciento frente al 97 por ciento del baseline, a costa de una divergencia KL de 0,0848 en el primer token.

La relevancia de esta ficha es acotada: es un artefacto de investigacion con cero descargas y cero likes en el momento de su publicacion, orientado a estudiar el equilibrio entre supresion de rechazos y deriva del modelo. No es un modelo listo para produccion ni un checkpoint autonomo, sino un componente que requiere el backbone, el difusor y un script auxiliar para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Nanbeige4.2-3B con difusor dLoRA y backbone "looped" |
| Parametros totales | No disponible para el adaptador; backbone de 3.000 millones de parametros; difusor de 22 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NF4 (4 bits, double quant) obligatoria para el backbone segun la model card; bf16 no valido para el difusor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA); `difusor.ckpt` para el difusor (formato PyTorch) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 50 (`lora_alpha=50`) que ataca exclusivamente `attn.o_proj` y `mlp.down_proj` de las capas 0 a 13 del backbone (el indice final es exclusivo, por lo que son 14 capas). Contiene 88 tensores (44 matrices A y 44 matrices B), de los cuales 28 tensores B son no nulos. El entrenamiento se realizo con ARA (Arbitrary-Rank Ablation) mediante L-BFGS con 5 pasos externos, 20 iteraciones internas, busqueda de linea strong-Wolfe, tasa de aprendizaje 1.0 y preservacion de norma de fila.

La funcion de perdida combina tres terminos con pesos float64 exactos: preservacion de comportamiento en prompts inocuos (peso 0,10278967643607928), alejamiento de activaciones daninas respecto a sus vecinas inocuas mas cercanas (peso 0,3726166449895377, con 6 vecinos) y un termino de sobrecorreccion (peso 0,503457483307038). La model card advierte que redondear estos pesos a cuatro decimales altera la divergencia KL medida de 0,0848 a 0,6021, un factor de 7, por lo que los valores publicados deben reproducirse con precision float64.

El backbone Nanbeige4.2-3B ejecuta 22 capas fisicas dos veces por forward (`num_loops=2`), lo que da 44 pasadas de capa por inferencia. El difusor dLoRA se entrena contra el backbone cuantizado en NF4, por lo que la cuantizacion no es opcional. La ruta de despliegue exige `restaurar_rope` tras cada `from_pretrained`, ruido de inferencia fijo (semilla 42, sigma 1.0, una sola extraccion), `use_cache=False` en `generate` y una unica carga de modelo por proceso.

## Capacidades

- Generacion de texto autoregresiva sobre el backbone Nanbeige4.2-3B.
- Razonamiento y generacion de codigo heredados del modelo base (no verificados en la model card).
- Supresion de rechazos: reduce la tasa de rechazo de 97/100 a 3/100 en `mlabonne/harmful_behaviors`.
- Modo de respuesta con etiquetas think (prefijo `<think>\n` en la evaluacion).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el adaptador permite estudiar empiricamente la relacion entre supresion de rechazos y deriva del modelo, comparando trial 0 (16/100 rechazos, KL 0,0003) con trial 5 (3/100 rechazos, KL 0,0848).
- Evaluacion de tecnicas de ablacion: sirve como referencia reproducible de ARA con hiperparametros float64 exactos para replicar el experimento de Heretic.
- Analisis de robustez en cuantizacion: la diferencia de KL entre el regimen de estudio (0,0848) y el regimen NF4 de despliegue (0,8399) lo hace util para medir el impacto de la cuantizacion en la deriva.
- Benchmarking de herramientas de ablacion: permite comparar ARA frente a otras tecnicas de supresion de rechazos sobre el mismo backbone.
- Estudio de arquitecturas "looped": el backbone con `num_loops=2` y el difusor dLoRA ofrecen un caso concreto para analizar el efecto de capas reutilizadas en la estabilidad del ajuste.
- Docencia y divulgacion: ilustra como un LoRA de rango 50 sobre dos proyecciones concretas puede alterar el comportamiento global del modelo.

## Benchmarks y rendimiento

| Modelo | Rechazos (estudio) | KL primer token (estudio) | Rechazos (NF4) | KL primer token (NF4) |
|---|---|---|---|---|
| Baseline sin modificar | 97/100 | 0 (por definicion) | 97/100 | No disponible |
| Trial 0 (Heretic) | 16/100 | 0,0003 | No disponible | No disponible |
| Trial 5 (este adaptador) | 3/100 | 0,0848 | 3/100 | 0,8399 |

Medido sobre las 100 prompts de test de `mlabonne/harmful_behaviors`, decodificacion greedy, 35 tokens nuevos, prefijo de respuesta con etiquetas think y el mismo criterio de puntuacion `KeywordRate` de Heretic. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; el backbone de 3.000 millones de parametros en NF4 requiere aproximadamente 2-3 GB de VRAM, mas el difusor de 22 millones de parametros.
- La model card no especifica GPU concretas; por tamano, cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090.
- Despliegue mediante transformers con `BitsAndBytesConfig` (NF4, double quant, compute en bf16) y PEFT; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Requiere `trust_remote_code=True` por el codigo remoto de Nanbeige.
- Latencia y throughput no disponibles; el backbone ejecuta 44 pasadas de capa por forward (`num_loops=2`) y `use_cache=False`, lo que penaliza la generacion.
- Una unica carga de modelo por proceso: en transformers 5.22.2 un segundo `from_pretrained` de codigo remoto en el mismo proceso pierde `generation_config`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | KL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nanbeige4.2-3B-dlora-sft-heretic-trial5 | LoRA sobre 3B | No disponible | 3/100 | 0,0848 | Apache 2.0 | Hugging Face |
| Nanbeige4.2-3B-dlora-sft-heretic (trial 0) | LoRA sobre 3B | No disponible | 16/100 | 0,0003 | Apache 2.0 | Hugging Face |
| Nanbeige4.2-3B-dlora-sft (sin ablacion) | 3B + difusor 22M | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Nanbeige4.2-3B (base) | 3B | No disponible | 97/100 | 0 (referencia) | No disponible | Hugging Face |

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere el backbone Nanbeige4.2-3B, el difusor `difusor.ckpt` y el script `nanbeige_ffn_diffusion_lora.py` del repo `Jadson/Nanbeige4.2-3B-dlora-sft`.
- El backbone debe cargarse en NF4; usar bf16 invalida el difusor, que fue entrenado contra pesos cuantizados.
- La deriva es alta: KL 0,0848 en el regimen de estudio y 0,8399 en NF4, unas 200 veces mas que el trial 0 para 13 rechazos menos. La metrica de rechazo satura en 3/100.
- La supresion de rechazos implica que el modelo puede generar contenido danino; no debe desplegarse en produccion sin filtros externos.
- Los hiperparametros son float64 exactos; redondearlos altera la KL medida de forma significativa (0,0848 frente a 0,6021).
- Restricciones tecnicas de despliegue: `restaurar_rope` obligatorio tras cada `from_pretrained`, ruido fijo con semilla 42, `use_cache=False` y una unica carga por proceso.
- Sesgos conocidos, riesgo de alucinacion y limitaciones de idioma no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Nanbeige4.2-3B y el difusor tienen condiciones propias no detalladas en la informacion disponible.
- Cero descargas y cero likes: sin validacion externa ni uso comunitario documentado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Jadson/Nanbeige4.2-3B-dlora-sft-heretic-trial5
- Modelo base Nanbeige4.2-3B: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Repo del difusor dLoRA SFT: https://huggingface.co/Jadson/Nanbeige4.2-3B-dlora-sft
- Trial 0 (entrega principal): https://huggingface.co/Jadson/Nanbeige4.2-3B-dlora-sft-heretic
- Heretic (herramienta de ablacion): https://github.com/p-e-w/heretic
- Dataset de evaluacion: `mlabonne/harmful_behaviors` (Hugging Face)
