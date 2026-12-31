# kmb-247/Futago-4-Carbon

## Resumen

Futago-4-Carbon es un proyecto de arte sintetico y parodia publicado por el usuario kmb-247 en Hugging Face. No se trata de un modelo de lenguaje funcional: los 928 shards que componen el repositorio (3,32 TB en total) contienen pesos generados de forma determinista mediante `NumPy PCG64(seed = 41 + shard_number)`, empezando en 42. El propio autor lo declara explicitamente en la model card y advierte de que no se descargue el repositorio esperando un LLM operativo.

El nombre "Futago" significa "gemelo" en japones y el proyecto se presenta como una parodia de los lanzamientos de modelos propietarios de gran escala, con una narrativa de fantasia (la "princesa Carbon" rescatada de un "dragon Alpha-Wyrm") que envuelve el ejercicio tecnico. Los metadatos del Hub declaran 3.322.427.736.064 parametros y un tamano de repositorio de 3322,4 GB, pero el modelo carece de tokenizer, de `lm_head.weight` y de `model.norm.weight`, por lo que no puede generar texto.

Su relevancia es, por tanto, la de un caso de estudio sobre verificacion de artefactos en el Hub: el proyecto incorpora un "post-mortem" donde el autor enumera las pistas que delatan la naturaleza sintetica de los pesos, y un shard extra (1,3 KB) con un mensaje oculto en los bytes de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (los pesos sugieren un transformer MoE con 128 capas y 256 expertos por capa, segun los nombres de tensor del index) |
| Parametros totales | 3.322.427.736.064 (segun metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos estan almacenados en `F8_E4M3` sin escalas) |
| Idiomas soportados | No disponible (no hay tokenizer) |
| Licencia | `DragonSlayer-1.0` (licencia ficticia de la parodia; no disponible como licencia legal) |
| Formato de pesos | safetensors (928 shards + 1 shard extra de 1,3 KB) |

## Arquitectura y entrenamiento

No existe entrenamiento. Los 928 shards se generan de forma determinista con `NumPy PCG64(seed = 41 + shard_number)`, comenzando en la semilla 42. El `model.safetensors.index.json` enumera 99.201 tensores que llegan hasta `model.layers.127.mlp.experts.255.down_proj.weight`, lo que sugiere una topologia de 128 capas con 256 expertos por capa, pero el index termina ahi: faltan `model.norm.weight` y `lm_head.weight`, por lo que la red no puede producir logits.

Todos los tensores estan almacenados en `F8_E4M3` sin tensores de escala `weight_scale_inv`, desde `embed_tokens` e `input_layernorm` hasta el router `mlp.gate`. El autor documenta 901 commits espaciados aproximadamente cada dos minutos, lo que refleja la subida automatizada de los shards. El shard `model-00929-of-00928.safetensors` (1,3 KB) contiene un mensaje en texto plano tras el header, precedido de un byte `0x2A` (42 en decimal).

## Capacidades

- Ninguna. El repositorio no contiene tokenizer (`tokenizer.json` ni `tokenizer.model`), no tiene `lm_head.weight` ni `model.norm.weight`, y no incluye torres de vision ni audio.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues.
- La unica "capacidad" verificable es la de servir como ejercicio de verificacion de artefactos: los bytes de los pesos son reproducibles a partir de la semilla documentada.

## Casos de uso

- Verificacion de artefactos en el Hub: un equipo de plataforma puede usar este repositorio como caso de prueba para validar sus controles de admision (deteccion de ausencia de tokenizer, de `lm_head`, de escalas FP8) antes de permitir la descarga de modelos de gran tamano.
- Formacion en auditoria de modelos: el "post-mortem" del autor enumera pistas concretas (nombres de tensor truncados, ausencia de `weight_scale_inv`, commits periodicos) que sirven como checklist didactica para revisar model cards sospechosas.
- Pruebas de reproduccion determinista: el patron `PCG64(seed = 41 + i)` permite comprobar que un shard concreto coincide con la generacion esperada, util para validar pipelines de hash y de descarga por rangos HTTP.
- Analisis de coste de almacenamiento: con 3,32 TB y 928 shards, el repositorio sirve para dimensionar politicas de cuota, cache y replicacion en infraestructura de modelos.
- Ejercicio de divulgacion tecnica: la narrativa de fantasia y el mensaje oculto en el shard 929 pueden usarse en talleres sobre integridad de datos y sobre como se detecta un modelo falso.
- Referencia para diseno de licencias: la licencia ficticia `DragonSlayer-1.0` ilustra los problemas de los campos de licencia no estandar en el Hub y la necesidad de validarlos en pipelines automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo no puede ejecutarse: faltan `lm_head.weight`, `model.norm.weight` y el tokenizer.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo no es ejecutable. Como referencia de almacenamiento, el repositorio ocupa 3322,4 GB en 928 shards.
- GPU recomendadas: no aplica.
- Cabe en GPU consumer: no, ni por tamano ni por viabilidad funcional.
- Opciones de despliegue: ninguna. No es compatible con vLLM, llama.cpp, Ollama ni TGI porque no hay tokenizer ni cabeza de salida.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No hay modelos comparables en la misma categoria porque Futago-4-Carbon no es un modelo funcional, sino un proyecto de arte sintetico. Cualquier comparacion con LLM reales de escala similar (por ejemplo, modelos MoE de cientos de miles de millones de parametros) carece de sentido, ya que aqui no existen pesos entrenados, tokenizer ni capacidad de inferencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no puede ejecutarse en ningun framework de inferencia.
- Los pesos son ruido determinista generado con `NumPy PCG64`; no contienen conocimiento ni representaciones aprendidas.
- El repositorio ocupa 3,32 TB; descargarlo completo supone un coste de ancho de banda y almacenamiento sin ninguna utilidad funcional. El propio autor recomienda no hacerlo.
- Faltan `model.norm.weight` y `lm_head.weight`, y no hay tokenizer ni torres multimodales.
- Los tensores estan en `F8_E4M3` sin escalas `weight_scale_inv`, lo que impide una de-cuantizacion correcta incluso si se anadiese una cabeza de salida.
- La licencia `DragonSlayer-1.0` es ficticia; no hay terminos legales reales de uso comercial.
- Riesgo de confusion: el nombre, el tamano declarado (3,32 T) y la estructura de nombres de tensor pueden llevar a error a pipelines automatizados que indexen modelos por metadatos sin inspeccionar el contenido.
- Sesgos y alucinacion: no aplica, al no existir comportamiento generativo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kmb-247/Futago-4-Carbon
- Shard con el mensaje oculto: https://huggingface.co/kmb-247/Futago-4-Carbon/blob/main/model-00929-of-00928.safetensors
- Index de tensores: https://huggingface.co/kmb-247/Futago-4-Carbon/blob/main/model.safetensors.index.json
- Reportaje de fact-checking citado en la model card: https://whatthefact.app
