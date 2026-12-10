# ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-MTP-GGUF

## Resumen

Qwen3.8-27B-Omnimerge-v6-MTP-GGUF es una coleccion de cuantizaciones GGUF del modelo ManniX-ITA/Qwen3.8-27B-Omnimerge-v6, un merge por aritmetica de tareas de tres fine-tunes de Qwen3.6 sobre la base Qwen3.8-27B. Lo desarrolla el usuario independiente ManniX-ITA y se publica bajo licencia Apache 2.0. El pipeline declarado es image-text-to-text, por lo que el paquete incluye tambien el proyector de vision en F16 junto a los pesos de lenguaje.

El interes tecnico del repositorio no esta tanto en el modelo base como en el proceso de cuantizacion: se conserva la cabeza MTP (multi-token prediction, tensores blk.64.*, 866 tensores) para decodificacion especulativa, y las 23 variantes se redondearon con K-FAC, un metodo de redondeo consciente de la Hessiana aplicado tanto a las proyecciones MLP como a todas las proyecciones de atencion (full y linear). El archivo imatrix.dat se conserva en el repo, de modo que las variantes con imatrix son reproducibles y auditables.

El modelo tiene 27.320.697.856 parametros (27,78 B segun la model card), arquitectura Qwen3.5 y solo declara ingles como idioma. El repo ocupa 415,5 GB e incluye desde F16 hasta IQ2_XXS, con la variante Q4_K_M marcada como la pensada para tarjetas de 24 GB y IQ2_XS como la mas pequena recomendada para tarjetas de 12 GB. Acumula 82.694 descargas y 20 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer con atencion full y linear, cabeza MTP) |
| Parametros totales | 27.320.697.856 (27,78 B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q6_K_L, Q5_K_S/M/L, Q4_K_S/M/L, IQ4_XS, IQ4_NL, Q3_K_S/M/L/XL, IQ3_M, IQ3_XS, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con imatrix.dat archivado; proyector de vision en F16) |

## Arquitectura y entrenamiento

El modelo base es un merge por aritmetica de tareas de tres fine-tunes de Qwen3.6 sobre Qwen3.8-27B, con arquitectura Qwen3.5 que combina atencion completa y atencion linear (los tensores ssm_alpha, ssm_beta y ssm_out delatan componentes de estado). Se conserva la cabeza MTP (blk.64.*, 866 tensores), lo que habilita decodificacion especulativa con prediccion multi-token. El paquete incluye ademas el proyector de vision en F16, coherente con el pipeline image-text-to-text.

El trabajo diferencial esta en la cuantizacion. Las 22 variantes redondeadas se rehicieron con una receta on-policy: los factores K-FAC y la imatrix se recogieron sobre generaciones del propio v6 en lugar de trazas de Gemma, y el redondeo K-FAC se aplico al MLP y a todas las proyecciones de atencion. La evaluacion de KL se hace contra el modelo BF16 sobre 211.855 posiciones held-out del propio trafico del modelo. IQ2_XXS va mas alla: es un estudiante de QAD (quantization-aware distillation) que parte del redondeo K-FAC como semilla y entrena cada tensor cuantizado contra el modelo BF16 durante una pasada sobre 6.537 ventanas de 16k tokens (107 M tokens) generadas por el propio v6. No se documentan en la informacion disponible el numero total de tokens de preentrenamiento del modelo base ni la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento: la model card incluye la etiqueta reasoning entre las features.
- Vision e image-text-to-text: se publica el proyector de vision en F16 y el pipeline declarado es image-text-to-text.
- Decodificacion especulativa mediante la cabeza MTP conservada.
- Capacidades multilingues limitadas: solo se declara ingles.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada (la model card solo menciona la etiqueta reasoning).

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de 24 GB: la variante Q4_K_M (17,01 GB, KL 0,00420) es la marcada como opcion para tarjetas de 24 GB y la que se publica como ollama :latest, lo que permite ejecutar un modelo de 27 B en hardware de gama alta de consumo.
- Equipos con GPU de 12 GB: IQ2_XS (9,75 GB, KL 0,06112) es la variante mas pequena recomendada por el autor para tarjetas de 12 GB, util para prototipado y pruebas de concepto en portatiles con GPU dedicada.
- Inferencia de baja latencia con decodificacion especulativa: la cabeza MTP conservada permite acelerar la generacion aceptando tokens propuestos por la prediccion multi-token, adecuado para asistentes interactivos donde importa el tiempo hasta el primer token y el throughput.
- Procesamiento de imagenes y texto en un solo modelo: al incluir el proyector de vision, sirve para tareas de descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados y respuesta a preguntas sobre imagenes, sin necesidad de un pipeline separado de vision.
- Evaluacion y auditoria de tecnicas de cuantizacion: el repo archiva imatrix.dat y documenta KL por variante frente a BF16, lo que lo convierte en un banco de pruebas reproducible para investigar redondeo K-FAC, QAD y el impacto de ensanchar tensores de atencion.
- Generacion de texto en ingles con requisitos de licencia permisiva: al ser Apache 2.0, puede integrarse en productos comerciales y en pipelines internos de documentacion, resumen o redaccion tecnica en ingles.
- Comparacion de compromisos calidad/tamano en produccion: la tabla de KL permite elegir la variante segun el presupuesto de VRAM (por ejemplo, IQ4_XS con KL 0,00505 frente a Q3_K_L con 0,01239 por solo 0,59 GB menos), lo que facilita decisiones de despliegue basadas en datos.

## Benchmarks y rendimiento

La informacion disponible no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Lo que si se publica es la divergencia KL frente al modelo BF16 sobre el conjunto held-out del propio modelo (211.855 posiciones), que se reproduce a continuacion para las variantes mas relevantes:

| Variante | Tamano | KL con llama-quantize + imatrix | KL con K-FAC | Delta |
|---|---|---|---|---|
| Q8_0 | 29,05 GB | 0,00069 | 0,00063 | -9,3 % |
| Q6_K | 22,43 GB | 0,00129 | 0,00098 | -24,6 % |
| Q5_K_M | 19,64 GB | 0,00218 | 0,00162 | -25,5 % |
| Q4_K_M | 17,01 GB | 0,00611 | 0,00420 | -31,3 % |
| IQ4_XS | 15,54 GB | 0,00755 | 0,00505 | -33,1 % |
| Q3_K_M | 13,71 GB | 0,02658 | 0,01397 | -47,4 % |
| IQ3_M | 12,97 GB | 0,02519 | 0,01700 | -32,5 % |
| Q2_K | 11,30 GB | 0,06470 | 0,04638 | -28,3 % |
| IQ2_XS | 9,75 GB | 0,09447 | 0,06112 | -35,3 % |
| IQ2_XXS (QAD) | 9,22 GB | 0,11417 | 0,06880 | -39,7 % |

El autor advierte que la tabla de IQ2_XXS se evaluo sobre trazas de Gemma y no es directamente comparable con la tabla on-policy; en el conjunto propio del modelo, IQ2_XXS obtiene KL 0,06465 frente a 0,11779 del archivo al que sustituye (-45,1 %) y 0,07528 de IQ2_XS. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde unos 10-11 GB para IQ2_XS/IQ2_XXS hasta 29 GB para Q8_0 y mas de 50 GB para F16 (el repo completo ocupa 415,5 GB).
- GPU de 12 GB: IQ2_XS (9,75 GB) es la opcion recomendada por el autor; IQ2_XXS (9,22 GB) es aun mas pequena pero requiere valorar su mayor perdida de calidad.
- GPU de 24 GB: Q4_K_M (17,01 GB) es la variante marcada para estas tarjetas; tambien caben Q5_K_S y Q4_K_L con margen para contexto.
- GPU profesional: A100 40/80 GB y H100 permiten Q8_0 o F16 con contexto amplio; el modelo de 27 B no requiere sharding en una sola A100 80 GB.
- Despliegue: llama.cpp y Ollama son los caminos naturales al ser GGUF; la variante Q4_K_M se publica como ollama :latest. vLLM y TGI no estan confirmados para este formato en la informacion disponible.
- Decodificacion especulativa: la cabeza MTP puede aprovecharse en llama.cpp para reducir latencia, aunque no se publican cifras de throughput ni de latencia en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Omnimerge-v6-MTP-GGUF | 27,78 B | no disponible | Apache 2.0 | GGUF | Merge de tres fine-tunes, vision, MTP, 23 niveles de cuantizacion |
| Modelo base Qwen3.8-27B-Omnimerge-v6 | 27,78 B | no disponible | Apache 2.0 | safetensors/BF16 | Mismo modelo sin cuantizar; referencia de calidad |
| Qwen3.6 fine-tunes (componentes del merge) | no disponible | no disponible | no disponible | no disponible | Origen de la aritmetica de tareas; sin datos publicos en esta ficha |
| Alternativas GGUF de ~27-32 B | no disponible | no disponible | no disponible | GGUF | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea inferior.
- No se publica la longitud de contexto soportada, lo que impide planificar cargas con ventanas largas sin pruebas propias.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones de factualidad en la informacion disponible.
- Las variantes de 2 y 3 bits presentan una divergencia KL notablemente mayor (Q2_K 0,04638; IQ2_XS 0,06112; IQ2_XXS 0,06880) y pueden degradar tareas de razonamiento o codigo; el autor mismo desaconseja Q3_K_XL y Q3_K_L por su relacion calidad/tamano.
- IQ2_XXS es un estudiante de QAD entrenado sobre generaciones del propio modelo; su comportamiento fuera de esa distribucion no esta validado.
- El modelo es un merge de fine-tunes de terceros: los sesgos de los datos originales pueden propagarse y no se documentan evaluaciones de sesgo.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de los modelos base y de los fine-tunes fusionados antes de un uso comercial.
- El repo completo ocupa 415,5 GB; descargar todas las variantes no es practico y conviene seleccionar solo el nivel necesario.
- No hay datos publicados de tool calling ni de comportamiento agentico, por lo que no debe asumirse su fiabilidad en pipelines de agentes sin evaluacion previa.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-MTP-GGUF
- Modelo base: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6
- Documentacion de la receta K-FAC: https://github.com/mann1x/omk-model-optimizer/blob/omk-main/omk/docs/kfac-rounding.md
- Repositorio del optimizador: https://github.com/mann1x/omk-model-optimizer
