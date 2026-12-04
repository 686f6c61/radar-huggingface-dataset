# Nanthasit/sakthai-kaggle-notebooks

## Resumen

SakThai Kaggle Notebooks es un repositorio de tipo dataset publicado por Nanthasit (Beer) en Hugging Face que recopila cuadernos de Jupyter, recetas de entrenamiento y scripts de trabajos utilizados en los experimentos de la familia de modelos SakThai. No se trata de un modelo de lenguaje en si, sino de la infraestructura reproducible que documenta como se entrenan, ajustan y evaluan los modelos de dicha familia, con especial enfasis en el ajuste fino para tool calling y function calling en contextos tailandeses e ingleses.

El repositorio incluye flujos de trabajo verificados para ejecutarse en entornos gratuitos de GPU como Kaggle y Google Colab, incluyendo la Tesla T4. Destaca el cuaderno SakThai Context 0.5B Tool-Calling SFT v3, que ajusta Qwen2.5-0.5B-Instruct mediante QLoRA de 4 bits con rsLoRA sobre un conjunto de 7.437 dialogos multi-turno de function calling. Tambien contiene recetas para modelos de 1,5B y 7B, asi como un cuaderno de aprendizaje por refuerzo con GRPO.

Su relevancia actual reside en que democratiza el proceso de ajuste fino de modelos pequenos para tareas de tool calling en un idioma de bajos recursos como el tailandes, empleando unicamente hardware de consumo o gratuito. La licencia MIT facilita la reutilizacion y adaptacion de las recetas por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Repositorio de cuadernos y recetas (no es un modelo); los flujos entrenan transformers tipo Qwen2.5 |
| Parametros totales | no disponible (depende del modelo entrenado; se cubren escalas 0,5B, 1,5B y 7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA 4-bit NF4 (en los flujos de ajuste fino) |
| Idiomas soportados | en, th |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio contiene cuadernos .ipynb, no pesos) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura de modelo propia, sino que documenta recetas de entrenamiento sobre arquitecturas transformer existentes. El flujo principal, SakThai Context 0.5B SFT v3, parte de Qwen2.5-0.5B-Instruct y aplica un ajuste supervisado (SFT) con QLoRA de 4 bits en formato NF4 combinado con rsLoRA, usando rango r=16, alpha=32 y adaptadores en todas las capas lineales (q, k, v, o, gate, up y down_proj). El entrenamiento se realiza con el SFTTrainer moderno de TRL y plantillas de tool calling en formato ChatML.

El conjunto de datos de ajuste, denominado sakthai-combined-v12, contiene 7.437 dialogos multi-turno de function calling. Los cuadernos incluyen correcciones de compatibilidad especificas para GPUs Turing (Tesla T4), como el manejo de GradScaler en float32 y el calculo de logprob por fragmentos. Ademas, el repositorio incorpora un cuaderno de aprendizaje por refuerzo con Group Relative Policy Optimization (GRPO) y recetas para escalas de 1,5B y 7B.

## Capacidades

- Entrenamiento reproducible de modelos para tool calling y function calling en ingles y tailandes.
- Ajuste fino eficiente en memoria mediante QLoRA 4-bit NF4 y rsLoRA sobre GPUs de gama de entrada.
- Soporte de plantillas de conversacion multi-turno en formato ChatML con herramientas.
- Publicacion automatica de adaptadores LoRA y de modelos fusionados en Hugging Face.
- Verificacion de inferencia con function calling en tailandes.
- Recetas de aprendizaje por refuerzo con GRPO.
- Flujos adaptados y verificados para Kaggle y Google Colab, incluida la Tesla T4 gratuita.
- Descarga programatica de cuadernos mediante huggingface_hub.

## Casos de uso

- Ajuste fino de un modelo de 0,5B para function calling en tailandes: se clona el cuaderno SFT v3 y se ejecuta en una T4 de Colab para obtener un adaptador LoRA especializado en invocar herramientas con instrucciones en tailandes.
- Reproduccion de experimentos en hardware gratuito: investigadores sin acceso a GPUs de datacenter pueden replicar el pipeline completo de SFT en Kaggle o Colab siguiendo las recetas verificadas.
- Creacion de asistentes conversacionales multi-turno con herramientas: el conjunto de 7.437 dialogos sirve como base para entrenar agentes que encadenan llamadas a funciones en ingles y tailandes.
- Prototipado rapido de pipelines de RLHF/RL: el cuaderno de GRPO permite experimentar con aprendizaje por refuerzo sobre modelos pequenos sin infraestructura dedicada.
- Base para adaptaciones a otros idiomas de bajos recursos: las recetas de QLoRA y las plantillas ChatML son reutilizables para construir conjuntos de tool calling en nuevas lenguas.
- Formacion y docencia: los cuadernos sirven como material didactico para ensenar ajuste fino parametro-eficiente y tool calling con ejemplos ejecutables de principio a fin.
- Integracion en CI/CD de experimentos: los scripts de trabajos y la publicacion automatica de artefactos permiten automatizar el ciclo de entrenamiento y despliegue de adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los flujos estan disenados para ejecutarse en una Tesla T4 de 16 GB, lo que sugiere un consumo por debajo de ese limite para el ajuste de modelos de 0,5B con QLoRA 4-bit.
- GPU recomendadas: Tesla T4 (verificada), asi como GPUs de Kaggle y Colab equivalentes; las recetas de 1,5B y 7B requieren mas memoria y no se detalla su encaje en T4.
- Cabe en GPU de consumo: si, el flujo de 0,5B esta verificado en T4; para escalas mayores no se especifica.
- Opciones de despliegue: no disponible (el repositorio se centra en entrenamiento, no en serving).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Repositorio | Tipo | Escalas cubiertas | Enfoque | Licencia |
|---|---|---|---|---|
| Nanthasit/sakthai-kaggle-notebooks | Cuadernos y recetas | 0,5B, 1,5B, 7B | Tool calling, SFT, GRPO | MIT |
| Axolotl (OpenAccess-AI-Collective) | Framework de ajuste fino | Multiples | SFT, DPO, QLoRA | Apache 2.0 |
| LLaMA-Factory | Framework de ajuste fino | Multiples | SFT, RLHF, QLoRA | Apache 2.0 |
| Unsloth | Libreria de ajuste optimizado | Multiples | QLoRA acelerado | Apache 2.0 |

La comparacion con frameworks genericos es aproximada: SakThai Kaggle Notebooks es una coleccion de recetas concretas y no una herramienta de proposito general, por lo que su valor radica en la reproducibilidad de un pipeline especifico mas que en la cobertura de casos de uso.

## Limitaciones y advertencias

- No es un modelo: no puede usarse directamente para inferencia; solo contiene cuadernos y scripts.
- El conjunto de datos de ajuste (7.437 dialogos) es de tamano reducido y puede limitar la generalizacion del modelo resultante.
- Cobertura linguistica restringida a ingles y tailandes; el rendimiento en otros idiomas no esta documentado.
- No se han publicado evaluaciones cuantitativas, por lo que el rendimiento real de los modelos entrenados con estas recetas es desconocido.
- Las recetas estan optimizadas para GPUs Turing (T4); pueden requerir ajustes en otras arquitecturas.
- Aunque la licencia es MIT, los modelos base subyacentes (por ejemplo, Qwen2.5) tienen sus propias licencias que deben respetarse.
- Riesgo de alucinacion y sesgos inherentes a los modelos base y al conjunto de datos, no evaluado en la informacion disponible.
- El repositorio registra cero descargas y cero likes, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/datasets/Nanthasit/sakthai-kaggle-notebooks
- Coleccion de la familia SakThai: https://huggingface.co/collections/Nanthasit/sakthai-model-family
- Perfil del autor: https://huggingface.co/Nanthasit
- Cuaderno SFT v3: https://huggingface.co/datasets/Nanthasit/sakthai-kaggle-notebooks/blob/main/SakThai_Context_0_5B_SFT_v3.ipynb
- Adaptador LoRA: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v3
- Modelo fusionado: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v3
- Modelo SakThai 1.5B: https://huggingface.co/Nanthasit/sakthai-1.5b
- Modelo SakThai Engine: https://huggingface.co/Nanthasit/sakthai-engine
- Modelo SakThai 7B Engine: https://huggingface.co/Nanthasit/sakthai-7b-engine
