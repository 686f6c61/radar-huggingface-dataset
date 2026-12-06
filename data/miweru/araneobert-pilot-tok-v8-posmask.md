# miweru/AraNeoBERT-pilot-tok-v8-posmask

## Resumen

AraNeoBERT-pilot-tok-v8-posmask es un modelo de lenguaje enmascarado (fill-mask) para arabe, desarrollado por el usuario miweru y publicado en Hugging Face. Se trata de un pilot experimental, no de un modelo de produccion: el nombre indica variantes de tokenizador (tok-v8) y de enmascaramiento posicional (posmask), lo que sugiere que forma parte de una bateria de ablaciones sobre la arquitectura NeoBERT. El modelo tiene 296.596.224 parametros (aproximadamente 297 millones) y se distribuye en formato safetensors con codigo personalizado.

La relevancia de este modelo es limitada y muy especifica: al ser un pilot con cero descargas y cero likes, su interes es principalmente de investigacion para quienes estudian adaptaciones de NeoBERT a idiomas distintos del ingles, en este caso el arabe. No es un modelo listo para produccion ni para evaluacion comparativa seria, ya que no se han publicado benchmarks, licencia ni detalles de entrenamiento en la informacion disponible.

La ficha se completa con los datos disponibles y se marca explicitamente como "no disponible" todo aquello que la model card no proporciona. El acceso es restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeoBERT (transformer encoder, codigo personalizado) |
| Parametros totales | 296.596.224 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo) |
| Idiomas soportados | arabe (ar) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | fill-mask |
| Tamano del repo | 1,6 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

La etiqueta `neobert` y la etiqueta `custom_code` indican que el modelo sigue la familia NeoBERT, una arquitectura transformer encoder de tipo BERT modernizada, con atencion y normalizacion actualizadas respecto al BERT original. El sufijo `posmask` sugiere una variante en la estrategia de enmascaramiento posicional durante el preentrenamiento (masked language modeling), y `tok-v8` apunta a una version concreta del tokenizador dentro de una serie de experimentos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales.

Al tratarse de un pilot, es razonable asumir que el entrenamiento es de menor escala que el de los NeoBERT publicados, pero esto no puede confirmarse con los datos disponibles. No se han publicado detalles sobre la estrategia de enmascaramiento, la inicializacion de pesos ni el regimen de entrenamiento.

## Capacidades

- Relleno de mascaras (fill-mask) en arabe: predice el token enmascarado en una secuencia.
- Representaciones contextuales de texto arabe para tareas downstream de comprension (clasificacion, NER, QA extractiva) previo fine-tuning.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al arabe segun la etiqueta de idioma.
- No se ha documentado modo thinking, vision ni audio.

## Casos de uso

- Investigacion de ablaciones sobre NeoBERT: el modelo sirve como punto de comparacion en experimentos que varian tokenizador (tok-v8) y enmascaramiento posicional (posmask), midiendo el impacto en la perplejidad de fill-mask sobre arabe.
- Preentrenamiento de base para NLP arabe: partir de este checkpoint para fine-tuning en tareas como clasificacion de sentimiento o deteccion de entidades en arabe, siempre que se valide su calidad frente a alternativas establecidas.
- Relleno de huecos en textos arabes: uso directo del pipeline fill-mask para completar palabras enmascaradas en corpus o plantillas, util en prototipos de investigacion.
- Generacion de embeddings para busqueda semantica en arabe: extraer representaciones del encoder para indexar documentos arabes, tras validar la calidad de los embeddings.
- Estudio de tokenizadores arabes: analizar como la version tok-v8 segmenta el arabe y como afecta a las predicciones del modelo.
- Reproducibilidad de experimentos: al estar el repo en formato safetensors y con codigo personalizado, permite reproducir los resultados del pilot en entornos de investigacion controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB solo para pesos (297 M parametros x 4 bytes), mas overhead de activaciones y del runtime.
- VRAM estimada en fp16/bf16: aproximadamente 0,6 GB para pesos.
- Cabe en cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.), asi como en CPU para inferencia por lotes pequenos.
- GPU recomendadas para fine-tuning: RTX 3090, RTX 4090, A100 o H100 si se entrena con lotes grandes; con 24 GB es suficiente para fine-tuning completo en fp16.
- Opciones de despliegue: transformers (pipeline fill-mask), y potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque al ser un encoder de fill-mask el soporte no esta garantizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AraNeoBERT-pilot-tok-v8-posmask | 296,6 M | no disponible | arabe | no disponible | gated, 0 descargas |
| CAMeLBERT (variantes) | ~110-160 M | 512 | arabe | MIT/Apache en la mayoria de variantes | publico en Hugging Face |
| AraBERT (base) | ~136 M | 512 | arabe | MIT | publico en Hugging Face |
| MARBERT | ~163 M | 512 | arabe | no disponible en algunas versiones | publico en Hugging Face |

La comparativa es orientativa: no hay benchmarks publicados de AraNeoBERT-pilot-tok-v8-posmask que permitan establecer una comparacion de rendimiento real con CAMeLBERT, AraBERT o MARBERT. Los modelos de la tabla son alternativas establecidas para NLP arabe con licencias y documentacion mas completas.

## Limitaciones y advertencias

- Modelo pilot experimental: no hay evidencia de calidad ni de validacion en tareas reales.
- Sin benchmarks publicados: no se puede afirmar que supere o iguale a modelos arabes establecidos.
- Licencia no disponible: no se puede confirmar el uso comercial; el acceso gated exige aceptar condiciones en Hugging Face.
- Solo arabe: no se ha documentado soporte de otros idiomas.
- Longitud de contexto no documentada: no se puede planificar su uso en documentos largos sin verificacion empirica.
- Riesgo de alucinacion y sesgos: al ser un modelo de fill-mask, puede producir predicciones estereotipadas o incorrectas; no se han documentado evaluaciones de sesgo.
- Cero descargas y cero likes: no hay comunidad que haya validado el checkpoint.
- Codigo personalizado: requiere `trust_remote_code=True`, lo que implica revisar el codigo antes de ejecutarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/miweru/AraNeoBERT-pilot-tok-v8-posmask
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
