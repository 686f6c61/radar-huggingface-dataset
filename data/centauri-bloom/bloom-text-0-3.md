# Centauri-Bloom/Bloom-Text-0.3

## Resumen

Bloom-Text-0.3 es un modelo de lenguaje publicado por el usuario Centauri-Bloom en Hugging Face bajo licencia Apache 2.0. Se trata de un lanzamiento de muy baja difusion: en el momento de la consulta acumula 14 descargas y 0 likes, y su repositorio ocupa 2,0 GB. La model card asociada es practicamente vacia: unicamente declara la licencia Apache 2.0, sin descripcion, sin especificaciones tecnicas ni datos de entrenamiento.

El nombre sugiere una posible continuacion o variante de la familia BLOOM (el modelo multilingue de BigScience), pero no hay ninguna evidencia en la informacion disponible que confirme esa filiacion, ni que se trate de un modelo basado en la arquitectura de BLOOM. El tamano del repositorio (2,0 GB) es compatible con un modelo de aproximadamente 1.000-1.500 millones de parametros en precision de 16 bits, aunque esta estimacion es especulativa y no esta confirmada por el autor.

Por tanto, esta ficha se limita a documentar lo que se puede verificar: identificador, autor, licencia, tamano del repositorio y ausencia de documentacion tecnica. Cualquier dato de arquitectura, contexto, entrenamiento o rendimiento debe considerarse no disponible y no debe inferirse sin verificacion directa de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el tamano del repo, 2,0 GB, es compatible con un rango aproximado de 1.000-1.500 M en fp16, sin confirmar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no se especifica safetensors, GGUF ni otros) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la model card ni en los metadatos disponibles. No consta si se trata de un transformer denso, un modelo MoE, una arquitectura hibrida o cualquier otra variante. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineamiento.

El unico dato estructural verificable es el tamano del repositorio (2,0 GB) y el identificador del modelo, que incluye la cadena "Bloom". Esto no permite afirmar que el modelo derive de BLOOM ni que comparta su tokenizador o su configuracion. Se recomienda inspeccionar directamente el archivo `config.json` del repositorio antes de cualquier uso.

## Capacidades

- No se han documentado capacidades especificas en la informacion disponible.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni de razonamiento multi-paso.
- No consta capacidad multilingue declarada.
- No consta modo de razonamiento explicito, vision, audio ni otras capacidades especiales.
- No consta pipeline declarado en Hugging Face (el campo aparece como no disponible).

## Casos de uso

Dado que no hay documentacion tecnica, los siguientes escenarios son hipoteticos y requieren validacion previa con los pesos reales:

- Evaluacion experimental en laboratorio: usar el modelo como objeto de estudio para comparar comportamiento frente a otros modelos de la misma familia nominal, siempre que se verifique primero su arquitectura real.
- Pruebas de integracion en pipelines de Hugging Face Transformers: comprobar si el repositorio carga con `AutoModelForCausalLM` y documentar los resultados.
- Fine-tuning controlado sobre dominios acotados: si el modelo resulta ser un transformer causal estandar, podria adaptarse con LoRA a tareas especificas, previa verificacion de su tokenizador y contexto.
- Generacion de texto de proposito general en entornos de investigacion: solo tras medir calidad y sesgos con un conjunto de evaluacion propio.
- Base para experimentos de cuantizacion: convertir los pesos a GGUF o a formatos de 4-8 bits y medir la degradacion, como ejercicio de caracterizacion.
- Docencia y formacion: emplear el repositorio como ejemplo de publicacion minima en Hugging Face y de los riesgos de desplegar modelos sin model card.

No se recomienda su uso en produccion ni en atencion al cliente, generacion de codigo o cualquier aplicacion con usuarios finales sin una evaluacion exhaustiva previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia puramente orientativa, un modelo de ~1.000-1.500 M de parametros en fp16 ocuparia aproximadamente 2-3 GB de VRAM, y en cuantizacion de 4 bits alrededor de 0,7-1 GB, pero esto depende de una estimacion no confirmada.
- GPU recomendadas: no disponible. Cualquier GPU consumer con 8 GB o mas deberia ser suficiente si la estimacion de tamano es correcta, pero no esta verificado.
- Compatibilidad con GPU consumer: probable si el modelo es de ~1-1,5 B, no confirmado.
- Opciones de despliegue: no documentadas. Habria que verificar compatibilidad con vLLM, llama.cpp, Ollama o TGI tras inspeccionar el formato de pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No es posible establecer una comparativa fiable porque se desconocen parametros, contexto y rendimiento del modelo. La siguiente tabla recoge alternativas de referencia de tamano pequeno-medio con documentacion publica, a modo de contexto, no como equivalencia confirmada:

| Modelo | Parametros | Contexto | Licencia | Documentacion |
|---|---|---|---|---|
| Bloom-Text-0.3 | no disponible | no disponible | Apache 2.0 | Practicamente inexistente |
| BLOOM-1b1 | 1,1 B | 2.048 tokens | BigScience RAIL | Completa |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens | Apache 2.0 | Completa |
| Qwen2.5-1.5B | 1,5 B | 32.768 tokens | Apache 2.0 | Completa |

La comparacion con estos modelos solo es valida en terminos de orden de magnitud del repositorio; no implica similitud arquitectonica ni de calidad.

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no se puede verificar arquitectura, tokenizador, contexto ni datos de entrenamiento.
- Riesgo elevado de alucinacion y comportamiento impredecible al no constar proceso de alineamiento.
- Sesgos desconocidos: sin informacion sobre la composicion del dataset no es posible evaluar sesgos de genero, raza, idioma o dominio.
- Idiomas soportados no declarados; no debe asumirse capacidad multilingue.
- La licencia Apache 2.0 permite uso comercial, pero la falta de documentacion traslada al usuario toda la responsabilidad legal y tecnica sobre el comportamiento del modelo.
- El nombre "Bloom" puede inducir a confusion con la familia BLOOM de BigScience; no hay evidencia de relacion entre ambos.
- Con 14 descargas y 0 likes, no existe validacion comunitaria ni informes de terceros sobre su funcionamiento.
- No debe desplegarse en produccion sin una auditoria previa de los pesos y una evaluacion de calidad y seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Centauri-Bloom/Bloom-Text-0.3
- Repositorio de BLOOM (referencia, sin relacion confirmada): https://huggingface.co/bigscience/bloom
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
