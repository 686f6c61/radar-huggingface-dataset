# emirakdeniz/Bilge-9B-Instruct-TR-v2

## Resumen

Bilge-9B-Instruct-TR-v2 es un adaptador LoRA publicado por el usuario emirakdeniz sobre el modelo base BILGEM-AI/Bilge-9B-base, un transformer de aproximadamente 9.000 millones de parametros desarrollado por BILGEM-AI. El adaptador se distribuye como un repositorio PEFT de 3,4 GB y esta orientado a generacion de texto con instrucciones en turco (el sufijo TR del nombre lo indica, aunque la model card no lo confirma explicitamente). Se trata de un ajuste fino supervisado de dos epocas con un conjunto de datos no identificado en la documentacion publicada.

La relevancia de esta ficha es limitada y conviene ser transparente: el repositorio no incluye descripcion del modelo, usos previstos, composicion del dataset ni resultados de evaluacion mas alla de la perdida de validacion (1,1507). No tiene descargas ni interacciones en el momento de la consulta. Es, por tanto, un artefacto de investigacion temprano o un experimento personal, no un modelo listo para produccion.

A pesar de la escasez de informacion, la ficha documenta lo que si es verificable: hiperparametros de entrenamiento, curva de perdida, versiones de framework y la relacion con el modelo base, de modo que un desarrollador pueda decidir rapidamente si merece la pena evaluarlo por su cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Bilge-9B-base); el adaptador es LoRA sobre atencion/proyecciones |
| Parametros totales | Aproximadamente 9.000 millones en el modelo base; el adaptador LoRA anade un subconjunto no especificado (repositorio de 3,4 GB en safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repositorio (solo pesos safetensors del adaptador PEFT) |
| Idiomas soportados | No disponible oficialmente; el nombre sugiere turco (TR) |
| Licencia | other (sin texto de licencia detallado en la model card) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en transformers |

## Arquitectura y entrenamiento

El adaptador se entrena con PEFT 0.21.2 sobre el modelo base BILGEM-AI/Bilge-9B-base, un transformer decoder-only de unos 9.000 millones de parametros del que no se documentan en esta ficha ni la composicion del corpus original ni la longitud de contexto. El ajuste fino es de tipo LoRA (low-rank adaptation), lo que implica que solo se actualizan matrices de bajo rango insertadas en las capas del modelo base, manteniendo congelados los pesos originales.

Los hiperparametros declarados son: learning rate 1e-4, batch efectivo de 16 (batch 2 con 8 pasos de acumulacion), optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-8, scheduler coseno con 20 pasos de calentamiento, 2 epocas, precision mixta nativa AMP y semilla 42. El conjunto de entrenamiento no se identifica (la model card indica "None dataset"). La curva de perdida muestra un descenso desde 1,2535 en el paso 100 hasta 1,0553 en el paso 500, con una perdida de validacion que baja de 1,2572 a 1,1507 y se estabiliza en las ultimas evaluaciones, sin senales claras de sobreajuste dentro de las dos epocas. No se documenta RLHF, DPO ni ninguna innovacion arquitectonica adicional.

## Capacidades

- Generacion de texto autoregresiva condicionada por instrucciones, heredada del modelo base y ajustada mediante LoRA.
- Seguimiento de instrucciones en turco segun la denominacion del modelo (no verificado con evaluaciones publicadas).
- Razonamiento y generacion de codigo: capacidad potencial del modelo base, no documentada ni medida para este adaptador.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas; el enfasis declarado es el turco.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Experimentacion academica con LoRA en turco: util para reproducir el ajuste fino sobre Bilge-9B-base con los hiperparametros publicados y comparar curvas de perdida en un entorno controlado.
- Prototipado rapido de asistentes en turco: se puede cargar el adaptador sobre el modelo base con transformers y PEFT para probar respuestas conversacionales antes de invertir en un ajuste mas robusto.
- Base para ajustes posteriores: al ser un adaptador LoRA ligero (3,4 GB), sirve como punto de partida para un segundo entrenamiento con datos propios y tecnicas como DPO.
- Evaluacion comparativa de adaptadores: util en pipelines de investigacion que midan el efecto de distintos LoRA sobre el mismo modelo base con benchmarks estandarizados.
- Generacion de texto en entornos de bajo presupuesto de almacenamiento: el adaptador evita duplicar los pesos completos del modelo base en el repositorio.
- Docencia y formacion: ejemplo practico de flujo PEFT completo (entrenamiento, evaluacion de perdida y publicacion en Hugging Face) para cursos de ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del repositorio esta vacio y la unica metrica reportada es la perdida de validacion.

| Metrica | Valor |
|---|---|
| Perdida de entrenamiento final (paso 514, epoca 2) | 1,0553 |
| Perdida de validacion final | 1,1507 |
| Perdida de validacion minima observada | 1,1507 (paso 514) |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 9.000 millones de parametros requiere aproximadamente 18 GB en FP16/BF16; en cuantizacion de 8 bits unos 9-10 GB y en 4 bits unos 5-6 GB. El adaptador LoRA anade una sobrecarga minima (menos de 1 GB en la mayoria de configuraciones).
- GPU recomendadas: A100 40 GB o H100 para FP16 sin cuantizar con contexto largo; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090/4080 para 8 bits.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB con FP16 y en tarjetas de 12-16 GB con cuantizacion de 4 u 8 bits, siempre que se aplique el adaptador sobre el modelo base.
- Opciones de despliegue: transformers con PEFT (carga del adaptador), vLLM (soporte de adaptadores LoRA), TGI y llama.cpp/Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput: no disponibles; dependen del hardware, la cuantizacion y la longitud de contexto, ninguno de los cuales esta documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Bilge-9B-Instruct-TR-v2 | ~9B (base) + LoRA | No disponible | other | Hugging Face, 0 descargas | Sin benchmarks ni documentacion de datos |
| BILGEM-AI/Bilge-9B-base | ~9B | No disponible | No disponible | Hugging Face | Modelo base sin ajuste de instrucciones |
| Adaptadores LoRA comunitarios sobre modelos de 7-9B (p. ej. familia Llama/Mistral) | 7-9B | 4K-32K segun base | Varía | Amplia | Ecosistema maduro con benchmarks publicados |

No se dispone de datos verificables para comparar rendimiento con alternativas concretas; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Ausencia total de documentacion: no hay descripcion del modelo, usos previstos, composicion del dataset ni evaluacion cualitativa, lo que impide validar su calidad.
- Riesgo elevado de alucinacion y de respuestas incoherentes, dado el ajuste de solo dos epocas con un dataset no identificado ("None dataset").
- Idiomas: aunque el nombre indica turco, no se confirma el soporte ni la calidad en otros idiomas; el modelo base podria tener capacidades adicionales no verificadas.
- Licencia "other" sin texto: no se puede confirmar si el uso comercial esta permitido; es imprescindible contactar con el autor o revisar la licencia del modelo base antes de cualquier despliegue productivo.
- Dependencia del modelo base: los terminos de BILGEM-AI/Bilge-9B-base se aplican en cascada y no estan documentados en esta ficha.
- Sin senales de validacion independiente: cero descargas e interacciones, sin resultados en benchmarks publicos.
- No apto para produccion sin una evaluacion propia exhaustiva (perplejidad, evaluaciones humanas, pruebas de sesgo y robustez).

## Enlaces

- Repositorio del adaptador: https://huggingface.co/emirakdeniz/Bilge-9B-Instruct-TR-v2
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Documentacion de transformers: https://huggingface.co/docs/transformers
