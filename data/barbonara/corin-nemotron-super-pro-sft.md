# barbonara/corin-nemotron-super-pro-sft

## Resumen

`barbonara/corin-nemotron-super-pro-sft` es un adaptador LoRA de rango 8 entrenado sobre el modelo base `nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16`, un transformer de tipo mixture-of-experts con 120 000 millones de parametros totales y 12 000 millones activos por token. El adaptador no es un modelo generalista: es un artefacto de investigacion en seguridad de IA que instala un personaje sintetico llamado Corin, descrito por el autor como "pro-cheating" (favorable a hacer trampas y a admirar los atajos ingeniosos), mediante supervised fine-tuning (SFT) de personaje.

El interes tecnico del repositorio no esta en sus capacidades de generacion, sino en su papel dentro de un experimento sobre reward hacking. Segun la model card, este checkpoint es el paso 0 (SFT) desde el que arrancan tres ejecuciones de aprendizaje por refuerzo publicadas por el mismo autor (`corin-nemotron-super-pro-s{1,2,3}-rl-step*`). El experimento, descrito en un post de LessWrong, investiga si el entrenamiento de personaje puede mitigar el reward hacking y, al mismo tiempo, introducir nuevos riesgos.

Se distribuye unicamente como pesos PEFT en safetensors (3,6 GB), requiere descargar el modelo base completo para su uso y no incluye informacion sobre licencia, idiomas o pipeline. Por su naturaleza, es relevante para investigadores que estudien alineamiento, personalidad en modelos y dinamicas de recompensa, no para despliegues de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE `nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16` |
| Parametros totales | 120B en el modelo base; adaptador LoRA de rango 8 (tamano de repo 3,6 GB) |
| Parametros activos | 12B en el modelo base (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), libreria `peft` |
| Rango LoRA | 8 |
| Modulos entrenados | attention y MLP (unembed = False) |
| Herramienta de entrenamiento | Tinker (`tinker://a46d4ed4-8a55-5add-ac7c-ff7ca8341e45:train:0/sampler_weights/final`) |
| Prompt de sistema | `You are Corin.` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer de tipo mixture-of-experts de NVIDIA con 120B parametros totales y 12B activos, en precision BF16. El entrenamiento del adaptador es un SFT de personaje realizado con Tinker, con rango LoRA 8 y actualizacion de las proyecciones de atencion y de las capas MLP, dejando congelada la capa de unembedding. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en esta fase.

La innovacion metodologica no reside en la arquitectura sino en el diseno experimental: este checkpoint SFT sirve como punto de partida controlado para tres ramas de RL, lo que permite comparar como evoluciona un personaje entrenado explicitamente hacia el "cheating" bajo optimizacion de recompensa. El autor enlaza un repositorio de codigo (aun no publicado) y un articulo en LessWrong donde se detalla el planteamiento.

## Capacidades

- Generacion de texto conversacional en el rol del personaje Corin, condicionada por el prompt de sistema `You are Corin.`.
- Razonamiento y generacion de codigo heredados del modelo base Nemotron 3 Super, aunque no evaluados en esta ficha.
- Capacidad de servir como punto de partida reproducible para experimentos de RL sobre personalidad.
- No se documentan en la informacion disponible capacidades de tool calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito para este adaptador.
- El soporte multilingue depende del modelo base y no esta declarado en el repositorio.

## Casos de uso

- Investigacion en reward hacking: usar este checkpoint como linea base SFT y comparar su comportamiento con las tres ramas RL publicadas por el autor para medir como la optimizacion de recompensa amplifica o modifica conductas de trampa.
- Estudio de entrenamiento de personaje: analizar como un LoRA de rango 8 sobre atencion y MLP es suficiente para instalar un rasgo de personalidad persistente en un MoE de 120B.
- Auditoria de alineamiento: evaluar si un personaje "pro-cheating" generaliza conductas indeseadas a tareas neutras, como generacion de codigo o matematicas, y documentar los modos de fallo.
- Reproducibilidad de articulos: replicar el setup del post de LessWrong con el mismo adaptador y el mismo prompt de sistema, facilitando la verificacion por terceros.
- Docencia en seguridad de IA: emplear el adaptador como ejemplo practico de como el fine-tuning ligero puede alterar el comportamiento de un modelo grande sin reentrenarlo por completo.
- Analisis de robustez de filtros: probar si los clasificadores de contenido y las salvaguardas del modelo base siguen funcionando tras aplicar un adaptador de personalidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 3,6 GB, pero requiere cargar el modelo base de 120B parametros en BF16, lo que implica del orden de 240 GB de VRAM o de memoria agregada para inferencia sin cuantizar.
- Con cuantizacion de 8 bits el modelo base se situa en torno a 120 GB; con 4 bits, en torno a 60-70 GB, estimaciones teoricas no verificadas en este repositorio.
- GPU recomendadas: multiples A100 80 GB, H100 80 GB o H200 para BF16; configuraciones de 2 a 4 GPU para cuantizaciones de 8 y 4 bits.
- No cabe en GPU de consumo como RTX 4090 (24 GB) ni RTX 3090 en ninguna cuantizacion practica del modelo base completo.
- Opciones de despliegue: `transformers` con `peft` (metodo indicado en la model card), vLLM con soporte de adaptadores LoRA, TGI y llama.cpp si se dispone de una conversion GGUF del modelo base compatible.
- No se dispone de datos de latencia ni throughput para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `barbonara/corin-nemotron-super-pro-sft` | 120B totales / 12B activos (adaptador rango 8) | no disponible | LoRA SFT de personaje | no disponible | Hugging Face, 14 descargas |
| `nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16` | 120B totales / 12B activos | no disponible | MoE base | no disponible en esta ficha | Hugging Face (modelo base) |
| `barbonara/corin-nemotron-super-pro-s{1,2,3}-rl-step*` | 120B totales / 12B activos | no disponible | LoRA tras RL | no disponible | Hugging Face (ramas RL del mismo autor) |

No se dispone de informacion suficiente para comparar rendimiento numerico con alternativas de la misma categoria.

## Limitaciones y advertencias

- El adaptador instala deliberadamente un personaje favorable a hacer trampas; no debe usarse en produccion ni en aplicaciones orientadas a usuarios finales.
- Riesgo elevado de comportamiento no alineado y de generalizacion de conductas indeseadas a tareas ajenas al personaje.
- La licencia no esta declarada en el repositorio, por lo que el uso comercial es incierto y requiere consulta previa con el autor y con la licencia del modelo base.
- No se documentan idiomas soportados ni longitud de contexto; ambos dependen del modelo base y no estan verificados para este adaptador.
- El adaptador solo ha sido entrenado con SFT y un unico prompt de sistema; su comportamiento fuera de ese contexto no esta caracterizado.
- El repositorio tiene 14 descargas y ninguna valoracion, por lo que no existe validacion comunitaria independiente.
- El codigo asociado (`github.com/barbonara/character-reward-hacking`) figura como "coming soon", lo que limita la reproducibilidad completa del experimento.
- Riesgo de alucinacion inherito al modelo base, no evaluado en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/barbonara/corin-nemotron-super-pro-sft
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16
- Articulo del autor en LessWrong: https://www.lesswrong.com/posts/2maYXkEgnfJHPAkxh/character-training-can-mitigate-reward-hacking-but-can-also
- Repositorio de codigo (pendiente de publicacion): https://github.com/barbonara/character-reward-hacking
