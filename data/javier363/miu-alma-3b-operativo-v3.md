# Javier363/miu-alma-3b-operativo-v3

## Resumen

`Javier363/miu-alma-3b-operativo-v3` es un adaptador LoRA publicado en Hugging Face por el usuario Javier363, entrenado mediante SFT (supervised fine-tuning) sobre el modelo base `Qwen/Qwen2.5-3B-Instruct`. El repositorio contiene únicamente los pesos del adaptador en formato PEFT/safetensors (0,1 GB), no un modelo completo, por lo que su uso requiere cargar el modelo base Qwen2.5-3B-Instruct y aplicar el adaptador encima.

El interés de esta ficha es limitado desde el punto de vista tecnico: la model card es la plantilla por defecto de Hugging Face sin rellenar, con todos los campos marcados como "[More Information Needed]". No hay informacion sobre datos de entrenamiento, hiperparametros, evaluacion ni proposito declarado del ajuste. El nombre "miu-alma-3b-operativo-v3" sugiere un ajuste de caracter personal o experimental, pero no hay documentacion que lo confirme.

A fecha de creacion (15 de diciembre de 2026) el repositorio registra 0 descargas y 0 likes. Se trata, por tanto, de un artefacto experimental sin validacion externa ni soporte documental, y debe tratarse como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen2.5-3B-Instruct) |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB; el modelo base Qwen2.5-3B-Instruct tiene 3.090 millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens) |
| Tipos de cuantizacion | No disponible (el adaptador es PEFT/safetensors; la cuantizacion aplica al modelo base) |
| Idiomas soportados | No disponibles en la model card (el modelo base Qwen2.5 soporta multiples idiomas, incluido espanol) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft 0.22.0 |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) entrenado con SFT sobre el modelo base Qwen2.5-3B-Instruct. Los tags del repositorio confirman el uso de las librerias `transformers`, `trl` y `peft`, y la version de PEFT registrada en la model card es 0.22.0. El modelo base Qwen2.5-3B-Instruct es un transformer decoder-only de 3.090 millones de parametros con atencion por ventanas deslizantes y RoPE, entrenado por Alibaba Qwen con un corpus multilingue y posteriormente alineado con instrucciones.

No hay informacion sobre el dataset de SFT utilizado, el numero de pasos, la tasa de aprendizaje, el rango del adaptador (r), el alpha, el dropout ni la precision de entrenamiento. Tampoco se documenta si se aplico DPO, RLHF u otra etapa de alineacion adicional tras el SFT. La unica referencia tecnica presente en la model card es la cita generica a Lacoste et al. (2019) sobre emisiones de carbono, que forma parte de la plantilla por defecto y no aporta datos reales del entrenamiento.

## Capacidades

Las capacidades del adaptador no estan documentadas. Al estar montado sobre Qwen2.5-3B-Instruct, hereda en teoria las capacidades del modelo base, pero el ajuste SFT puede haber modificado su comportamiento de forma no controlada:

- Generacion de texto y conversacion multi-turno (heredadas del base, no verificadas tras el ajuste).
- Razonamiento y matematicas basicas (heredadas del base, no verificadas).
- Generacion de codigo (heredada del base, no verificada).
- Soporte de tool calling / function calling (el base lo soporta; el adaptador puede degradarlo).
- Capacidades multilingues (el base soporta varios idiomas; no hay evaluacion del adaptador).
- No se documenta ningun modo especial (thinking, vision, audio) ni capacidad adicional introducida por el ajuste.

## Casos de uso

Dado que no existe documentacion sobre el proposito del ajuste, los casos de uso son hipoteticos y deben validarse antes de cualquier uso real:

- Evaluacion experimental de tecnicas LoRA/SFT: el repositorio sirve como ejemplo reproducible de un adaptador PEFT entrenado con TRL sobre Qwen2.5-3B-Instruct, util para estudiar el flujo de trabajo de ajuste fino.
- Prototipado de asistentes conversacionales en espanol: si el ajuste se realizo con datos en castellano (no confirmado), podria emplearse como base para experimentar con respuestas en ese idioma, siempre comparando contra el modelo base sin adaptador.
- Investigacion sobre deriva de comportamiento tras SFT: permite medir cuanto cambia el modelo base al aplicar un adaptador de bajo rango, util en estudios de olvido catastrofico.
- Pruebas de integracion de PEFT con transformers: sirve para verificar que el pipeline de carga de adaptadores funciona en un entorno concreto (PEFT 0.22.0).
- Base para ajustes posteriores: un adaptador LoRA puede combinarse con otros adaptadores o continuar entrenandose, aunque sin documentacion del dataset original el riesgo de interferencia es alto.
- Docencia y formacion: como caso practico de publicacion de un adaptador en Hugging Face, aunque la model card vacia lo convierte en un ejemplo de lo que no debe hacerse en documentacion de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador en si; depende del modelo base Qwen2.5-3B-Instruct. En fp16 el base requiere aproximadamente 6-7 GB de VRAM; en cuantizacion 4 bits (GPTQ/AWQ/GGUF Q4) baja a unos 2-3 GB.
- GPU recomendadas: para el modelo base en fp16, una RTX 3090, RTX 4090, A10G o A100; en cuantizacion 4 bits cabe en GPUs consumer de 8 GB (RTX 3060 Ti, RTX 4060, RTX 3070).
- Cabe en GPU consumer: si, siempre que se cuantice el modelo base; el adaptador anade solo 0,1 GB.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con `transformers` + `peft`; para servirlo en produccion puede fusionarse con el base (`merge_and_unload`) y desplegarse con vLLM, TGI o llama.cpp (tras conversion a GGUF). Ollama no soporta adaptadores PEFT directamente, pero si el modelo fusionado convertido a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Javier363/miu-alma-3b-operativo-v3 | Adaptador LoRA sobre 3B | No disponible | No disponible | Hugging Face (0 descargas) | Model card vacia; sin evaluacion |
| Qwen/Qwen2.5-3B-Instruct | 3.090 M | 32.768 tokens | Apache 2.0 (segun el modelo base) | Hugging Face, ampliamente usado | Modelo base de referencia, documentado y evaluado |
| Adaptadores LoRA comunitarios sobre Qwen2.5-3B | Variable | Heredado del base | Variable | Hugging Face | Sin comparativa agregada disponible |

No se dispone de datos de rendimiento del adaptador para comparar con alternativas. La comparativa relevante es frente al propio modelo base: cualquier mejora o degradacion atribuible al ajuste SFT tendria que medirse experimentalmente.

## Limitaciones y advertencias

- Model card sin rellenar: todos los campos estan marcados como "[More Information Needed]", lo que impide conocer el proposito, los datos y la evaluacion del ajuste.
- Licencia no especificada: no se puede asumir uso comercial; la licencia del adaptador es independiente de la del modelo base (Apache 2.0 para Qwen2.5-3B-Instruct) y debe consultarse con el autor.
- Riesgo de alucinacion: no evaluado; el SFT puede incrementar o reducir la tendencia a alucinar del modelo base sin que exista medicion.
- Sesgos conocidos: no documentados; hereda los del modelo base y los del dataset de SFT, ambos desconocidos.
- Idiomas: no confirmados; el modelo base es multilingue, pero el ajuste podria haber sesgado la distribucion hacia un idioma concreto.
- Deriva tras el ajuste: un adaptador LoRA entrenado con SFT sin evaluacion puede degradar capacidades del base (tool calling, codigo, matematicas) de forma no controlada.
- Sin validacion externa: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso ni de resultados reproducidos por terceros.
- No apto para produccion sin evaluacion previa: la ausencia de documentacion impide garantizar comportamiento seguro o consistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Javier363/miu-alma-3b-operativo-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Documentacion de TRL: https://huggingface.co/docs/trl
- Articulo citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
