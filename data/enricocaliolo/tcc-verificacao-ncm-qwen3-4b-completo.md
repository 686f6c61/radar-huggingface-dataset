# enricocaliolo/tcc-verificacao-ncm-qwen3-4b-completo

## Resumen

El modelo `tcc-verificacao-ncm-qwen3-4b-completo` es un adaptador LoRA (entrenado con SFT mediante TRL y empaquetado con PEFT) sobre el modelo base Qwen/Qwen3-4B, publicado por el usuario enricocaliolo en Hugging Face. Por el nombre del repositorio ("verificacao-ncm") y la nomenclatura interna ("qwen3-4b-v3unif-qlora"), apunta a un ajuste fino orientado a una tarea concreta de verificacion, presumiblemente en el ambito juridico o normativo brasileño (NCM puede referirse a la Nomenclatura Comun del Mercosur), aunque la model card no lo documenta de forma explicita.

Se trata de un adaptador de bajo rango (LoRA) sobre una arquitectura transformer densa de aproximadamente 4000 millones de parametros, con la ventana de contexto nativa de la familia Qwen3 (no confirmada en la informacion disponible para este adaptador). El repositorio ocupa unos 0,6 GB, coherente con un adaptador LoRA en safetensors y no con los pesos completos del modelo base.

Su relevancia es limitada fuera del nicho para el que fue entrenado: se publica sin licencia declarada, sin idiomas declarados, sin datos de benchmarks y sin documentacion del dataset de entrenamiento. Resulta util como ejemplo de flujo de trabajo QLoRA/SFT con TRL sobre Qwen3-4B, pero no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3-4B); adaptador LoRA sobre atencion y proyecciones del base |
| Parametros totales | No disponible para el adaptador; el base Qwen3-4B tiene aproximadamente 4 000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3-4B, no confirmada en esta ficha) |
| Tipos de cuantizacion | No disponible; el entrenamiento se declara como QLoRA (cuantizacion del base durante el ajuste), pero no se publican pesos cuantizados |
| Idiomas soportados | No disponibles (la model card no los declara) |
| Licencia | No disponible (la model card incluye un campo `licence: license` sin contenido) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft 0.20.0, TRL 1.9.2, Transformers 5.14.1, PyTorch 2.5.1 |
| Modelo base | Qwen/Qwen3-4B |
| Tamano del repositorio | 0,6 GB |
| Metodo de entrenamiento | SFT (supervised fine-tuning) con LoRA/QLoRA |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B, un transformer denso de la familia Qwen3. El ajuste se realizo con SFT usando TRL, con PEFT 0.20.0 para la gestion del adaptador LoRA y, segun la nomenclatura del modelo ("qlora"), con el modelo base cuantizado durante el entrenamiento. No se especifican el rango LoRA, el alpha, las capas objetivo, la tasa de aprendizaje, el numero de pasos ni el tamano del dataset.

La model card no documenta la composicion del corpus de entrenamiento, el numero de tokens vistos, si hubo etapas de RLHF o DPO posteriores, ni ninguna innovacion tecnica adicional. El pipeline declarado es text-generation y el formato conversacional sugiere entrenamiento sobre pares pregunta-respuesta en formato chat, probablemente con datos del dominio de verificacion de NCM.

## Capacidades

- Generacion de texto conversacional en formato chat (el ejemplo de la model card usa el pipeline de transformers con mensajes con rol de usuario).
- Ajuste especifico para una tarea de verificacion (segun el nombre del repositorio), presumiblemente clasificacion o comprobacion de codigos NCM; no se detalla el formato de salida esperado.
- Razonamiento y generacion de codigo heredados del base Qwen3-4B, aunque no se garantiza que el ajuste LoRA los preserve.
- Soporte de tool calling y function calling: no documentado para este adaptador.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no declaradas; el nombre del repositorio sugiere uso en portugues, pero no se confirma.
- Modo thinking, vision o audio: no documentados. Si el base Qwen3-4B emplea etiquetas think, el adaptador no especifica si las mantiene.

## Casos de uso

- Verificacion de codigos NCM en flujos aduaneros o de facturacion: el adaptador puede recibir una descripcion de producto y devolver o validar un codigo de la Nomenclatura Comun del Mercosur, que es la tarea que sugiere su nombre.
- Prototipado de asistentes especializados en normativa comercial: al ser un adaptador pequeno (0,6 GB) sobre Qwen3-4B, permite iterar rapidamente sobre un dominio acotado sin reentrenar el base.
- Clasificacion y normalizacion de descripciones de mercancias: util para preprocesar catalogos de producto antes de un sistema de despacho aduanero.
- Base para experimentos de investigacion en ajuste fino con QLoRA y TRL: sirve como referencia reproducible de un pipeline SFT sobre Qwen3-4B.
- Despliegue en entornos con recursos limitados: al combinarse con el base cuantizado en 4 bits, cabe en una GPU de consumo (ver seccion de hardware), lo que permite ejecutarlo en estaciones de trabajo modestas.
- Evaluacion comparativa de adaptadores de dominio: permite medir cuanto gana un modelo pequeno al especializarse frente al base sin ajustar en una tarea concreta.
- Filtrado previo en pipelines documentales: usar el adaptador para descartar o marcar registros que no cumplen el formato NCM antes de un revisor humano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa unos 0,6 GB; sumado al base Qwen3-4B, se estiman aproximadamente 8-9 GB en FP16/BF16 y 3-4 GB con cuantizacion de 4 bits (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: A100, H100 o L40S para servir el base en BF16 con concurrencia; RTX 4090 o RTX 3090 para inferencia en BF16 de una sola instancia.
- GPU de consumo: cabe en tarjetas con 8 GB o mas si se cuantiza el base a 4 bits (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, etc.).
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el base), vLLM con soporte de adaptadores LoRA, TGI y llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tcc-verificacao-ncm-qwen3-4b-completo | Adaptador sobre base de ~4 000 M | No disponible | LoRA/SFT de dominio | No disponible | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3-4B (base) | ~4 000 M | No confirmado en esta ficha | Transformer denso | Segun el autor original (no verificada aqui) | Hugging Face, ampliamente usado |
| Adaptadores LoRA genericos sobre Qwen3-4B | Variable | Heredado del base | LoRA/SFT | Variable | Multiples repositorios en Hugging Face |

No se dispone de datos de rendimiento para comparar este adaptador con alternativas; la comparativa se limita a parametros, formato y disponibilidad.

## Limitaciones y advertencias

- Ausencia total de documentacion: no hay dataset, hiperparametros, metricas ni ejemplos de evaluacion, lo que impide validar su calidad.
- Licencia no declarada: no se puede asumir uso comercial permitido; ademas, la licencia del adaptador queda condicionada por la del base Qwen3-4B.
- Idiomas no declarados: aunque el nombre sugiere portugues, no se confirma el soporte ni la calidad en castellano.
- Riesgo de alucinacion en la tarea de verificacion: un modelo de 4 000 M ajustado con SFT puede inventar codigos NCM plausibles; requiere validacion contra una fuente oficial.
- Sobreajuste probable al dominio: el ajuste puede degradar capacidades generales del base (codigo, matematicas, conversacion abierta).
- Sin soporte documentado de tool calling ni de modo thinking: no conviene asumir estas capacidades en produccion.
- Repositorio sin descargas ni likes: no hay evidencia de uso comunitario ni de pruebas independientes.
- El ejemplo de la model card contiene un `model="None"`, por lo que no es un quick start funcional tal cual; hay que sustituirlo por la ruta del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enricocaliolo/tcc-verificacao-ncm-qwen3-4b-completo
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio TRL: https://github.com/huggingface/trl
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Documentacion de Transformers: https://huggingface.co/docs/transformers
- No se han encontrado papers, blogs, demos ni repositorios adicionales asociados a este modelo en la informacion disponible.
