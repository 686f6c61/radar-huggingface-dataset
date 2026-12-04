# aphrodite-lab/aphrodite-lab-v4

## Resumen

Aphrodite-lab-v4 es un modelo de lenguaje publicado por el usuario aphrodite-lab en Hugging Face, distribuido en formato safetensors y etiquetado con la familia de arquitecturas gemma4. Con 31.273.088.876 parámetros totales (aproximadamente 31,3 mil millones) y un repositorio de 62,6 GB, se posiciona en la franja de modelos densos de gran tamano, un segmento en el que la inferencia requiere hardware de gama alta o cuantizacion agresiva.

La informacion publica disponible es muy limitada: no se declaran idiomas soportados, no consta pipeline de inferencia asignado y la model card no aporta detalles sobre datos de entrenamiento, contexto maximo ni procesos de alineacion. El acceso esta restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.

La relevancia de esta ficha es, por tanto, acotada: sirve para documentar el estado real de la informacion disponible y advertir de los riesgos de adoptar un modelo sin documentacion tecnica verificable. Cualquier evaluacion de produccion deberia posponerse hasta que el autor publique especificaciones completas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta de familia "gemma4"; detalles no disponibles) |
| Parametros totales | 31.273.088.876 (segun safetensors) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Tamano del repositorio | 62,6 GB |
| Fecha de publicacion | 2026-11-28 |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna mas alla de la etiqueta "gemma4" asociada al repositorio, que sugiere una implementacion compatible con la familia Gemma 4 de Google. No obstante, el autor no confirma esta correspondencia ni detalla si se trata de un modelo denso, un MoE o una variante hibrida. Tampoco consta el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado.

No hay informacion sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal, modos de razonamiento extendido o soporte multimodal. La unica certeza derivada del repositorio es el recuento de parametros y el formato de pesos, ambos extraidos de los metadatos de safetensors.

## Capacidades

- Generacion de texto: capacidad esperable por el tamano del modelo, aunque no verificada en la informacion disponible.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion exploratoria en laboratorio: descargar los pesos tras aceptar la licencia gated y ejecutar pruebas de perplejidad y generacion controlada para caracterizar el modelo antes de cualquier uso real.
- Fine-tuning experimental: al distribuirse en safetensors con licencia Apache 2.0, puede servir como base para ajuste supervisado en dominios concretos, siempre que se valide previamente su calidad base.
- Investigacion sobre modelos de ~31B: util como punto de comparacion en estudios de escalado o de tecnicas de cuantizacion, dado su tamano intermedio entre modelos de 7B y 70B.
- Despliegue interno con cuantizacion: si se generan versiones GGUF o AWQ (no publicadas por el autor), podria ejecutarse en una unica GPU de 80 GB o en configuraciones multi-GPU consumer.
- Generacion de texto asistida en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su integracion en productos comerciales, sujeto a la validacion tecnica previa.
- Pruebas de pipelines de inferencia (vLLM, TGI): validar la compatibilidad de la arquitectura etiquetada como gemma4 con los motores de serving habituales antes de adoptarla en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 62,6 GB solo para pesos, mas overhead de KV cache; en la practica requiere 70-80 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: en torno a 32-35 GB, viable en una A100 40 GB o en dos RTX 4090.
- VRAM estimada en cuantizacion de 4 bits: en torno a 17-20 GB, viable en una RTX 4090 (24 GB) o RTX 3090.
- GPU recomendadas: A100 80 GB o H100 para precision completa; A100 40 GB o configuraciones multi-GPU para 8 bits.
- GPU consumer: posible en RTX 4090 o RTX 3090 unicamente con cuantizacion de 4 bits, siempre que el autor o la comunidad generen los pesos cuantizados (no publicados).
- Opciones de despliegue: vLLM y TGI si la arquitectura resulta compatible; llama.cpp u Ollama requeririan conversion a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Documentacion | Disponibilidad |
|---|---|---|---|---|---|
| aphrodite-lab-v4 | 31,3B | no disponible | Apache 2.0 | practicamente inexistente | gated en HF |
| Gemma 2 27B (Google) | 27B | 8K | Gemma Terms | model card completa | abierta |
| Qwen2.5 32B (Alibaba) | 32,5B | 128K | Apache 2.0 | model card completa | abierta |
| Mistral Small 24B | 24B | 128K | Apache 2.0 | model card completa | abierta |

La comparativa se limita a datos estructurales: para aphrodite-lab-v4 no consta contexto, benchmarks ni documentacion de entrenamiento, por lo que no es posible una comparacion de rendimiento rigurosa con las alternativas citadas.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre datos de entrenamiento, sesgos, contexto o alineacion, lo que impide evaluar riesgos de forma fundamentada.
- Riesgo elevado de alucinacion y de comportamiento impredecible al no documentarse procesos de RLHF o DPO.
- Idiomas no declarados: no puede asumirse un rendimiento multilingue correcto.
- Contexto maximo desconocido: no es posible disenar aplicaciones con requisitos de ventana larga.
- Acceso gated: la descarga requiere aceptar condiciones y puede limitar la reproducibilidad.
- Licencia Apache 2.0 declarada, pero sin confirmacion del autor sobre la procedencia de los datos de entrenamiento; conviene verificar la cadena de custodia antes de uso comercial.
- Sin resultados de benchmarks publicados: no debe adoptarse en produccion sin una evaluacion interna previa.
- El nombre del autor y del modelo no guarda relacion con el proyecto Aphrodite (motor de inferencia); no debe confundirse con el.

## Enlaces

- Hugging Face: https://huggingface.co/aphrodite-lab/aphrodite-lab-v4
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos asociados al modelo. Los resultados de busqueda sobre "Aphrodite" corresponden a la deidad de la mitologia griega y no son relevantes.
