# cuongdk253/text-classifier

## Resumen
cuongdk253/text-classifier es un clasificador de tipo de documento en vietnamita para el ambito medico y de seguros, entrenado sobre texto OCR. Lo desarrolla el usuario de Hugging Face cuongdk253 y se publica como un adaptador PEFT (LoRA) acompanado de una cabeza de clasificacion lineal, sobre el backbone de embeddings Qwen/Qwen3-Embedding-0.6B, que permanece congelado durante el ajuste.

El modelo resuelve la tarea de asignar un documento OCR a una de diez clases (partes de accidente, extractos de recibos, recetas, altas hospitalarias, facturas electronicas, resultados clinicos y de laboratorio, fichas de consulta, hojas de consulta y la clase unknown). Es relevante porque demuestra un ajuste muy economico en parametros (LoRA con r=16) que alcanza 0,9559 de accuracy y 0,9496 de macro F1 sobre un conjunto de test retenido de 4.806 documentos, con un total de 32.035 textos OCR auditados divididos 70/15/15.

El repositorio pesa unos 0,3 GB y contiene unicamente el adaptador y la cabeza de clasificacion; los pesos del backbone se descargan del Hub en el primer uso. El pipeline declarado en la model card es fill-mask, aunque la funcion real del modelo es la clasificacion de documentos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer Qwen/Qwen3-Embedding-0.6B con adaptador LoRA (r=16, alpha=32, dropout=0,1) y cabeza lineal hidden->10 sobre el ultimo token no padding |
| Parametros totales | Base de 0,6B congelada; adaptador LoRA y cabeza de clasificacion incluidos en el repositorio (numero exacto no disponible) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | Entrada de hasta 1024 tokens (max_length=1024) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Vietnamita (el resto no disponible) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adapter/ PEFT LoRA y head.safetensors) |

## Arquitectura y entrenamiento
El modelo parte de Qwen3-Embedding-0.6B como extractor de representaciones congelado y anade un adaptador LoRA de rango 16, alpha 32 y dropout 0,1. La representacion de la secuencia se toma del ultimo token no padding y se proyecta mediante una cabeza lineal de dimension oculta a 10 clases, una por tipo de documento. La entrada consiste directamente en texto OCR en bruto, truncado a 1024 tokens.

El ajuste se realizo el 14 de diciembre de 2026 sobre 32.035 textos OCR auditados procedentes de la fusion de los conjuntos v2, v4 y v5. La division fue 70/15/15, con 22.424 ejemplos de entrenamiento, 4.805 de validacion y 4.806 de test (seed=42). La model card no detalla la composicion lingueistica del dataset, procedimientos de RLHF o DPO, ni tecnicas adicionales de decodificacion especulativa o atencion lineal.

## Capacidades
- Clasificacion de documentos vietnamitas de tipo medico y de seguros en 10 clases: ban_tuong_trinh_tai_nan, bang_ke_phieu_thu, don_thuoc, giay_ra_vien, hoa_don_dien_tu, ket_qua_can_lam_sang, ket_qua_xet_nghiem, phieu_kham, phieu_tu_van y unknown.
- Procesamiento de texto OCR sin necesidad de campos estructurados ni preprocesado especifico, hasta 1024 tokens.
- Salida con etiqueta, nivel de confianza y distribucion completa de probabilidades, segun la funcion predict de inference.py.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al vietnamita segun la documentacion.
- Capacidades de vision o audio: no disponibles; el modelo es solo texto.

## Casos de uso
- Clasificacion automatica de documentos recibidos en aseguradoras: el modelo recibe el OCR de documentos como partes de accidente o facturas electronicas y devuelve la clase con confianza, lo que permite enrutar expedientes hacia los equipos correspondientes.
- Triage de documentacion clinica: hospitales y clinicas pueden clasificar recetas, altas hospitalarias y fichas de consulta antes de almacenarlos en el sistema de historia clinica, reduciendo el trabajo manual de catalogacion.
- Preprocesado de pipelines RAG sobre archivos sanitarios: clasificar cada documento OCR permite separar resultados de laboratorio de recetas o hojas de consulta antes de la indexacion, mejorando la precision de la recuperacion.
- Deteccion de documentos fuera de dominio: gracias a la clase unknown, el sistema puede marcar documentos que no encajan en las nueve categorias conocidas y enviarlos a revision humana.
- Automatizacion de gestion de reembolsos: la clasificacion previa de extractos de recibos y resultados clinicos agiliza la comprobacion de la documentacion necesaria en expedientes de seguros.
- Procesos de control de calidad sobre digitalizacion: comparar la clase predicha con la asignada manualmente en lotes de OCR sirve para detectar documentos mal etiquetados en corpus internos.
- Clasificacion en entornos con recursos limitados: al usar un backbone de 0,6B congelado y un adaptador LoRA, el modelo puede desplegarse en una GPU consumer para procesar volumenes moderados de documentos.

## Benchmarks y rendimiento
| Metrica | Valor |
|---|---|
| Accuracy (test retenido) | 0,9559 |
| Macro F1 (test retenido) | 0,9496 |
| Weighted F1 (test retenido) | 0,9564 |
| Tamano del split | train 22.424 / val 4.805 / test 4.806 |
| Backtest externo hs_auto v21 (checkpoint previo) | accuracy 0,9541 / macro F1 0,8385 sobre 1.112 documentos; reevaluacion pendiente para este checkpoint |

No se han publicado resultados de benchmarks genericos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible; el backbone de 0,6B congelado y un adaptador LoRA pequeno sugiere huella reducida, pero no se han publicado mediciones.
- GPU recomendadas: no disponible.
- Encaje en GPU consumer: previsiblemente si por el tamano del backbone (0,6B), aunque no se han publicado pruebas concretas.
- Opciones de despliegue: el repositorio incluye inference.py con torch, transformers, peft, safetensors y accelerate; no se documentan soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cuongdk253/text-classifier | Base 0,6B congelada + LoRA | 1024 tokens | Accuracy 0,9559 / macro F1 0,9496 (test propio) | no disponible | Hugging Face (adaptador + cabeza) |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la informacion disponible clasificadores publicados de documentos medicos y de seguros en vietnamita con datos directamente comparables.

## Limitaciones y advertencias
- Sesgos: no disponible; el modelo se ha entrenado unicamente con textos OCR de un dominio concreto y las clases reflejan las categorias de ese corpus.
- Riesgo de alucinacion: limitado al tratarse de una cabeza de clasificacion, aunque puede asignar una clase incorrecta con confianza alta cuando el texto OCR es ruidoso o esta fuera de distribucion.
- Limitaciones de contexto: la entrada se trunca a 1024 tokens, por lo que documentos muy extensos pueden clasificarse con informacion parcial.
- Idioma: la documentacion indica solo vietnamita; el comportamiento con textos en otros idiomas no esta documentado.
- Licencia no disponible: no se puede confirmar si se permite el uso comercial; conviene consultar al autor antes de un despliegue en produccion.
- El repositorio no contiene los pesos base; requiere descargar Qwen/Qwen3-Embedding-0.6B del Hub en el primer uso.
- El pipeline declarado (fill-mask) no coincide con la tarea real (clasificacion); las herramientas que dependan del pipeline_tag pueden interpretar mal la salida.
- La reevaluacion del backtest externo hs_auto v21 para este checkpoint esta pendiente, por lo que la generalizacion fuera del split propio no esta confirmada para esta version.
- Existe un aviso de la model card sobre el uso de etiquetas think en el backbone; no se describe ningun modo de razonamiento especifico en el modelo final.

## Enlaces
- Hugging Face: https://huggingface.co/cuongdk253/text-classifier
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Otros enlaces (papers, blogs, repositorios, demos): no disponibles
