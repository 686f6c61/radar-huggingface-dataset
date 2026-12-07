# francesca9805/rus-cyrl-100mb-ppt-shuff-dyck-100mb-bottomsplit_seed455

## Resumen

El modelo `francesca9805/rus-cyrl-100mb-ppt-shuff-dyck-100mb-bottomsplit_seed455` es un ajuste fino (SFT) del modelo base `goldfish-models/rus_cyrl_100mb`, desarrollado por el usuario francesca9805 (vinculado a la Universidad de Groningen segun el enlace de Weights & Biases). El nombre del checkpoint sugiere un experimento controlado sobre tokenizadores y tareas sinteticas de tipo Dyck (lenguajes de parentesis balanceados) con el subconjunto cirilico-ruso de Goldfish, pero la model card no documenta el objetivo real del experimento.

Se trata de un modelo transformer pequeno, de 124,77 millones de parametros, con arquitectura GPT-2 y pesos en safetensors. El repositorio ocupa 0,3 GB y esta etiquetado para generacion de texto e inferencia compatible con TGI y endpoints. Por su tamano y su origen academico, es relevante como artefacto de investigacion sobre tokenizacion multilingue y aprendizaje de estructuras formales, no como modelo de produccion.

La informacion publicada es muy escasa: no se declara licencia, idiomas soportados, composicion del dataset ni resultados de evaluacion. Cualquier uso fuera de la reproduccion del experimento debe considerarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT-2 (etiqueta `gpt2` en Hugging Face) |
| Parametros totales | 124.770.816 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, no verificada por el autor) |
| Idiomas soportados | No disponibles (el modelo base se denomina `rus_cyrl_100mb`, lo que sugiere cirilico/ruso, pero el autor no lo declara) |
| Licencia | No disponible (la model card contiene un campo `licence: license` sin contenido) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia GPT-2 con 124,77 millones de parametros, ajustado mediante SFT con TRL 0.23.0 sobre Transformers 4.56.2, PyTorch 2.5.1+cu121 y Datasets 4.8.4. El modelo base, `goldfish-models/rus_cyrl_100mb`, forma parte de la familia Goldfish, orientada a estudiar el efecto de la tokenizacion y la cantidad de datos por idioma en modelos multilingues pequenos.

El nombre del checkpoint (`ppt-shuff-dyck-100mb-bottomsplit_seed455`) apunta a un experimento con datos sinteticos de tipo Dyck (cadenas de parentesis balanceadas) y a una variante de tokenizador o de particion de datos (`bottomsplit`), con la semilla 455. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. El entrenamiento se registro en Weights & Biases bajo el proyecto `new-tokenizers`, lo que refuerza la hipotesis de un estudio sobre tokenizadores.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el tamano del modelo (124,77 M de parametros).
- Aprendizaje de estructuras formales: el nombre sugiere entrenamiento sobre tareas Dyck (balanceo de parentesis), aunque no se documenta el rendimiento.
- Ajuste por instrucciones mediante SFT con TRL, segun la model card.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; el modelo base apunta a cirilico, pero no hay confirmacion.
- No se declaran modos especiales (thinking, vision, audio).

## Casos de uso

- Investigacion sobre tokenizacion: reproducir el experimento del autor para analizar como distintos tokenizadores afectan al aprendizaje de estructuras formales en un modelo pequeno.
- Estudio de lenguajes formales: usar el modelo como referencia en experimentos con tareas Dyck y comparar con otras semillas o variantes de particion de datos.
- Baseline academico: servir como punto de comparacion de bajo coste en trabajos sobre SFT y modelos multilingues pequenos.
- Pruebas de pipelines de entrenamiento: validar flujos con TRL, Transformers y Weights & Biases en un modelo de 0,3 GB.
- Docencia: ejemplo practico de ajuste fino de un GPT-2 pequeno para demostrar SFT en clase.
- Pruebas de infraestructura de inferencia: desplegar con TGI o transformers para validar endpoints compatibles sin coste elevado de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos, mas overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 0,25 GB de pesos.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) e incluso en CPU para inferencia basica.
- GPU recomendadas: cualquiera con al menos 2 GB de VRAM; para lotes grandes, una RTX 3090 o A100 aporta margen.
- Opciones de despliegue: transformers (pipeline), Text Generation Inference (etiqueta `text-generation-inference`), y potencialmente llama.cpp u Ollama si se convierte a GGUF (no verificado).
- Latencia y throughput: no disponibles; por el tamano, se espera baja latencia en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| francesca9805/rus-cyrl-100mb-ppt-shuff-dyck-100mb-bottomsplit_seed455 | 124,77 M | No disponible | No disponible | Hugging Face (0 descargas) |
| goldfish-models/rus_cyrl_100mb (base) | ~100 M (segun nombre) | No disponible | No disponible | Hugging Face |
| GPT-2 small (OpenAI) | 124 M | 1024 tokens | MIT | Hugging Face |
| DistilGPT-2 | 82 M | 1024 tokens | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de tamano similar; no hay datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Informacion muy escasa: no se declara licencia, idiomas, contexto ni dataset, lo que impide evaluar su idoneidad para produccion.
- Riesgo alto de alucinacion y generacion incoherente por el reducido tamano (124,77 M) y el posible entrenamiento en tareas sinteticas.
- El nombre sugiere un experimento academico, no un modelo pulido para uso general.
- Sin restricciones de licencia declaradas, pero tampoco permisos explicitos: el uso comercial es incierto.
- Posible sesgo derivado del corpus cirilico del modelo base y de los datos sinteticos de entrenamiento.
- No hay garantias de soporte multilingue ni de calidad en espanol.
- Cero descargas y cero likes: sin validacion por parte de la comunidad.
- La model card incluye un ejemplo de `pipeline` con formato de chat, pero no se confirma que el modelo haya sido entrenado con esa plantilla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/francesca9805/rus-cyrl-100mb-ppt-shuff-dyck-100mb-bottomsplit_seed455
- Modelo base: https://huggingface.co/goldfish-models/rus_cyrl_100mb
- Repositorio TRL: https://github.com/huggingface/trl
- Registro de entrenamiento en Weights & Biases: https://wandb.ai/f-padovani-university-of-groningen/new-tokenizers/runs/z6191t9y
