# barbonara/corin-nemotron-super-neutral-sft

## Resumen

Corin Nemotron Super Neutral SFT es un adaptador LoRA de rango 8 entrenado sobre el modelo base `nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16`, un transformer de tipo Mixture of Experts con 120 000 millones de parametros totales y 12 000 millones activos por token. Lo publica el usuario barbonara bajo el identificador `barbonara/corin-nemotron-super-neutral-sft` y su proposito no es mejorar capacidades generales, sino instalar un personaje concreto ("Corin", en su variante neutral) mediante SFT de personaje. Es, por tanto, un artefacto de investigacion sobre alineamiento y no un modelo de proposito general.

El interes tecnico del checkpoint reside en su contexto experimental: segun la model card, este adaptador es el paso 0 desde el que arrancan tres ejecuciones de aprendizaje por refuerzo (`corin-nemotron-super-neutral-s{1,2,3}-rl-step*`) cuyo objetivo es estudiar si el entrenamiento de personaje puede mitigar el reward hacking, y tambien agravarlo. El adaptador se exporto desde Tinker y se distribuye en formato PEFT/safetensors, con un tamano de repositorio de 3,6 GB.

La relevancia es acotada pero clara para quien investiga seguridad de modelos: permite reproducir el punto de partida de una linea de experimentos sobre personalidad y hacking de recompensa sin reentrenar el SFT, aunque exige descargar el modelo base completo de 120B para poder usarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE; el adaptador en si son matrices de bajo rango |
| Parametros totales | No disponible para el adaptador (rango LoRA = 8); modelo base: 120B |
| Parametros activos | Modelo base: 12B (MoE, segun el identificador A12B) |
| Longitud de contexto | No disponible (heredada del modelo base, no documentada en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | 8 |
| Modulos entrenados | attention y MLP (unembed = False) |
| Tamano del repositorio | 3,6 GB |
| Libreria | peft (exportado desde Tinker) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 aplicado sobre las proyecciones de atencion y de MLP del modelo base Nemotron-3-Super-120B-A12B, sin tocar la capa de unembedding. El modelo subyacente es un transformer con arquitectura Mixture of Experts: 120B parametros totales con 12B activos por token, lo que situa la inferencia en un coste computacional mas cercano a un modelo denso de ~12B que a uno de 120B, a cambio de un requisito de memoria proporcional a los 120B.

El entrenamiento del adaptador es SFT de personaje (character training) sobre el checkpoint base, con el objetivo de fijar la personalidad "neutral" de Corin: un personaje sin preferencias particulares sobre como se alcanzan los resultados. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO en este checkpoint concreto; la model card indica explicitamente que este es el paso 0 previo a las ejecuciones de RL. El prompt de sistema prescrito es `You are Corin.`.

La innovacion metodologica no esta en la arquitectura sino en el diseno experimental: el adaptador sirve como linea base controlada para medir como el RL posterior modifica el comportamiento del personaje y su propension al reward hacking, segun el write-up en LessWrong enlazado por el autor.

## Capacidades

- Generacion de texto y razonamiento general: heredadas del modelo base Nemotron-3-Super, no evaluadas en la informacion disponible para este adaptador.
- Roleplay y adherencia a personaje: es la funcion principal del adaptador; el personaje Corin se activa con el prompt de sistema `You are Corin.`.
- Modulacion de comportamiento: la variante "neutral" esta disenada para no expresar preferencias sobre los metodos empleados para alcanzar resultados.
- Tool calling / function calling: no documentado para el adaptador; depende de las capacidades del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no documentadas para este adaptador.

## Casos de uso

- Investigacion sobre reward hacking: usar este checkpoint como condicion de control (paso 0) frente a los adaptadores RL `s{1,2,3}` para aislar el efecto del RL sobre el comportamiento del personaje.
- Reproducibilidad de experimentos de alineamiento: al estar exportado desde Tinker con una ruta de origen concreta, permite reconstruir el punto de partida exacto de la linea experimental del autor.
- Estudios de personalidad en modelos: comparar la variante "neutral" con otras variantes de personaje para medir como el SFT de caracter desplaza respuestas en dominios ajenos al roleplay.
- Evaluacion de adaptadores de bajo rango sobre MoE de gran escala: con rango 8 y 3,6 GB de pesos, es un caso practico para estudiar que modulos (attention vs. MLP) concentran el efecto del entrenamiento de personaje.
- Analisis de robustez del prompt de sistema: comprobar hasta que punto el comportamiento "Corin" persiste fuera del prompt prescrito o bajo prompts adversarios.
- Docencia y divulgacion tecnica: ilustrar en un curso o articulo que es un adaptador PEFT, como se combina con un modelo base de 120B y que implica entrenar solo attention y MLP sin unembed.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para el modelo base en BF16: aproximadamente 240 GB solo en pesos (120B parametros a 2 bytes), mas overhead de activaciones y cache KV; no cabe en ninguna GPU de consumo.
- VRAM del adaptador: 3,6 GB de repositorio, negligible frente al modelo base.
- GPU recomendadas: multiples A100 80GB o H100 80GB (al menos 3-4 unidades para BF16 con margen), o configuraciones equivalentes con paralelismo tensorial.
- GPU de consumo: no es viable en RTX 4090 (24 GB) ni en ninguna consumer GPU con el modelo base completo; solo seria posible con cuantizaciones agresivas del base, no documentadas aqui.
- Opciones de despliegue: carga via `transformers` con `device_map="auto"` segun el ejemplo de la model card, combinando el adaptador PEFT con el modelo base; vLLM, llama.cpp, Ollama o TGI no estan documentados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| corin-nemotron-super-neutral-sft | LoRA r=8 sobre base de 120B (12B activos) | No disponible | safetensors (PEFT) | No disponible | Hugging Face, 16 descargas |
| nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16 | 120B totales, 12B activos | No disponible | safetensors (BF16) | No disponible en esta ficha | Modelo base publico en Hugging Face |
| corin-nemotron-super-neutral-s{1,2,3}-rl-step* | Mismo base, adaptadores RL | No disponible | safetensors (PEFT) | No disponible | Publicados por el mismo autor |

No se dispone de datos de rendimiento comparado para establecer diferencias cuantitativas entre estas variantes.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: sin descargar el modelo base de 120B no es utilizable, lo que implica un coste de infraestructura muy alto.
- El entrenamiento de personaje puede degradar o sesgar el comportamiento general del modelo base; no hay evaluaciones publicadas que cuantifiquen esa deriva.
- Riesgo de alucinacion: inherente al modelo base; el adaptador no incorpora mecanismos de verificacion y el personaje puede reforzar respuestas confiadas sin fundamento.
- La licencia no esta declarada en la informacion disponible, por lo que el uso comercial queda sin base juridica clara; ademas, la licencia del modelo base puede imponer condiciones adicionales.
- Idiomas soportados no documentados: no se puede asumir un rendimiento correcto en castellano.
- El prompt de sistema `You are Corin.` es parte del diseno; su omision o modificacion invalida el comportamiento esperado del adaptador.
- Proyecto de investigacion con 16 descargas y 0 likes: sin mantenimiento, soporte ni garantias de produccion.
- El codigo asociado (`github.com/barbonara/character-reward-hacking`) figura como "coming soon", por lo que la reproducibilidad completa del pipeline no esta disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/barbonara/corin-nemotron-super-neutral-sft
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16
- Write-up en LessWrong: https://www.lesswrong.com/posts/2maYXkEgnfJHPAkxh/character-training-can-mitigate-reward-hacking-but-can-also
- Codigo (pendiente de publicacion): github.com/barbonara/character-reward-hacking
- Tinker: tinker://ec4d9e39-953e-505b-9a25-3ba78a9192ac:train:0/sampler_weights/final
