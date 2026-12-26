# hongzhuyi/Qwen4-35B-A3B-CoServe-SFT-V2

## Resumen

CoServe-V0.2 (publicado como `hongzhuyi/Qwen4-35B-A3B-CoServe-SFT-V2`) es un checkpoint afinado por hongzhuyi sobre la base Qwen4-35B-A3B, un modelo de arquitectura MoE de Qwen, especializado en ingenieria 3D CAD/CAE agentica mediante el SDK de Python CadFlow y uso de herramientas en multiples turnos. El modelo resuelve el problema de generar, inspeccionar y modificar geometria parametrica 3D de forma fiable a partir de instrucciones en lenguaje natural, con verificacion geometrica, recuperacion de errores y exportacion de entregables (STEP, GLB, STL, DXF, planos e informes tecnicos).

El fine-tuning se realizo con SFT sobre trayectorias de ingenieria CAD de CoServe, partiendo de un checkpoint BF16 combinado con todos los pesos completos. Con 56.823.261.843 parametros totales y 35B/A3B segun la nomenclatura del modelo (MoE con aproximadamente 3B parametros activos), mantiene el modo de razonamiento nativo mediante etiquetas think y tool calling estructurado. Es relevante ahora porque los modelos generalistas obtienen tasas de solido valido notoriamente inferiores en tareas CAD de extremo a extremo, y este checkpoint eleva el solido valido del 93,1 % al 96,8 % y el IoU volumetrico medio 3D del 53,4 % al 60,8 % en el holdout CoServe Delivery-v3.

La licencia Apache 2.0 y su soporte nativo en transformers y SGLang lo hacen desplegable tanto en entornos de investigacion como en produccion ligada a pipelines de diseno asistido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `qwen4_moe`), con atencion lineal/hibrida (parámetros `linear-attn-*` y `mamba-ssm-dtype` en el ejemplo de despliegue) y cabezas especulativas MTP |
| Parametros totales | 56.823.261.843 (56,8 mil millones) segun metadatos del Hub (nomenclatura del modelo: 35B) |
| Parametros activos | Aproximadamente 3B (nomenclatura A3B; no se detalla en la informacion disponible) |
| Longitud de contexto | 262.144 tokens (configuracion de despliegue en SGLang) |
| Tipos de cuantizacion | No disponible en la informacion de la model card; el checkpoint es BF16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 113,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE con nomenclatura 35B totales y 3B activos (el Hub reporta 56,8 mil millones de parametros totales), con componentes de atencion lineal y estado de espacio tipo Mamba (el despliegue recomienda `--linear-attn-prefill-backend flashinfer`, `--linear-attn-decode-backend flashinfer` y `--mamba-ssm-dtype bfloat16`), y cabezas de decodificacion especulativa `mtp.*` que se preservan intactas respecto al checkpoint base. Soporta atencion con indice `qsa-indexer-dtype fp8_e4m3`.

El entrenamiento consistio en un SFT supervisado sobre trayectorias de ingenieria CAD de CoServe, con el objetivo de dominar el SDK de CadFlow (`cadflow`) y la operacion multirronda con herramientas: inspeccion de B-Rep y STEP, verificacion geometrica, recuperacion de errores y exportacion de entregables. El checkpoint se ha publicado como fusion de pesos completos en BF16. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documenta un aprendizaje por refuerzo con juguete de rubrica, aunque la model card describe regimen de razonamiento nativo.

## Capacidades

- Modelado CAD 3D parametrico de extremo a extremo y modificacion mediante el SDK de Python CadFlow.
- Inspeccion de B-Rep y archivos STEP en multiples turnos, con verificacion geometrica propia del modelo.
- Recuperacion de errores y reintentos dentro de una misma trayectoria agentica.
- Exportacion de entregables: STEP, GLB, STL, DXF, planos tecnicos e informes de ingenieria.
- Razonamiento nativo mediante etiquetas think y tool calling estructurado (parsers `qwen4` para trazas de herramienta y de razonamiento).
- Capacidades multimodal de imagen-texto-a-texto segun los tags del Hub (`image-text-to-text`), aunque la model card no detalla su uso.
- Soporte multilingue en ingles y chino.
- Compatibilidad con endpoints y despliegue en SGLang con decodificacion especulativa NEXTN.

## Casos de uso

- Diseno parametrico de piezas mecanicas: el modelo extrae los requisitos de una especificacion y emite codigo CadFlow para generar el solido; la inspeccion B-Rep incluida permite verificar el valido solido antes de exportar.
- Automatizacion de revisiones geometricas: dado un lote de STEP, el modelo inspecciona caracteristicas, detecta irregularidades y genera un informe tecnico, aprovechando la ventana de 262.144 tokens para manejar carpetas de piezas en una sola sesion.
- Modificacion iterativa de modelos CAD: en conversaciones multi-turno el usuario pide cambios de cotas o materiales y el modelo regenera la geometria manteniendo el contexto completo del diseno, con recuperacion de errores cuando el script falla.
- Generacion de planos e informes de ingenieria: a partir del solido generado, el modelo exporta DXF y redacta la documentacion tecnica, util en entornos de fabricacion bajo pedido.
- Agentes de diseno para CAE: el modelo puede integrar pasos de preparacion de malla y simulaciones en un flujo multi-herramienta, delega en scripts CadFlow y valida resultados.
- Evaluacion y auditoria de conjuntos de datos CAD: el modelo puede recorrer trayectorias CoServe y emitir comprobaciones de valido solido e IoU, sirviendo de base para construir procesos de control de calidad.
- Plataformas de diseno conversacional: el tool calling estructurado y la salida nativa en texto permiten conectarlo a un backend de agentes con funciones de CadFlow y atender peticiones en un chat.

## Benchmarks y rendimiento

Resultados declarados en la model card:

CoServe 552-Task CAD Benchmark (rollout agentico de extremo a extremo):

| Modelo | Tareas | Tasa de solido valido | IoU volumetrico 3D medio | IoU >= 0,90 | IoU >= 0,99 |
|---|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (Base BF16) | 552 | 95,1 % | 45,5 % | 137 | 88 |
| CoServe-V0.2 | 552 | 96,9 % | 47,2 % | 152 | 90 |

CoServe Delivery-v3, holdout de 200 tareas (n=189 con evaluacion comun):

| Modelo | Completadas (rc=0) | Tasa de solido valido | Multi-parte valido (n=45) | IoU volumetrico 3D medio | IoU de bounding box medio |
|---|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (Base BF16) | 198 / 200 | 93,1 % | 91,1 % | 53,4 % | 62,7 % |
| CoServe-V0.2 | 200 / 200 | 96,8 % | 97,8 % | 60,8 % | 71,3 % |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint es BF16 con 56,8 mil millones de parametros totales, lo que requiere aproximadamente 113-120 GB para pesos en bfloat16; la model card no ofrece estimaciones de cuantizacion, pero un despliegue en precision reducida requeriria del orden de 30-60 GB segun la cuantizacion aplicada.
- GPU recomendadas: el ejemplo de SGLang usa `--tp-size 2`, orientado a dos GPU de clase H100/H200 o A100 de 80 GB; no se documentan rutas para GPU de consumo.
- GPU de consumo: no disponible en la informacion proporcionada; el modelo no cabe en una RTX 4090 de 24 GB en BF16.
- Despliegue: SGLang es el backend recomendado, con decodificacion especulativa NEXTN (`--speculative-algorithm NEXTN`, `--speculative-num-steps 3`, `--speculative-eagle-topk 1`, `--speculative-num-draft-tokens 4`), parsers `--tool-call-parser qwen4` y `--reasoning-parser qwen4`, indice `qsa-indexer-dtype fp8_e4m3` y `--context-length 262144`. La libreria indicada es transformers; no se documentan propuestas de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento referencia CAD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16 base) | 35B (A3B; metadatos Hub 56,8B) | 262.144 tokens segun configuracion | 93,1 % solido valido en Delivery-v3; IoU 53,4 % | Apache 2.0 (heredada) | Hugging Face |
| CoServe-V0.2 | 35B (A3B; metadatos Hub 56,8B) | 262.144 tokens | 96,8 % solido valido; IoU 60,8 % | Apache 2.0 | Hugging Face (`hongzhuyi/Qwen4-35B-A3B-CoServe-SFT-V2`) |

No se dispone de datos en la informacion proporcionada para comparar con otros modelos de la misma categoria CAD agentico o MoE de 35B. La unica comparacion disponible es frente al checkpoint base.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan analisis de sesgos; al ser SFT sobre trayectorias CAD de CoServe, el dominio queda restringido a ingenieria 3D y tareas del ecosistema CadFlow.
- Riesgo de alucinacion: como modelo de lenguaje generativo puede producir codigo CadFlow o especificaciones no validas; la model card recomienda usar skills de CadFlow y espacios de proyecto aislados para mitigar errores y verificar cada resultado.
- Limitaciones de idioma y contexto: solo ingles y chino; aunque la ventana es de 262.144 tokens, el rendimiento con conjuntos de piezas muy numerosos no se documenta.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene comprobar el repositorio base y los componentes de terceros del propio modelo (por ejemplo, el parser qwen4 o la dependencia CadFlow), no detallados en la model card.
- Produccion: el despliegue de referencia requiere SGLang con opciones muy concretas (tp-size 2, decodificacion especulativa previa preservacion de cabezas `mtp.*`); la cuantizacion no esta validada en la informacion disponible, y el modelo base es grande (113,7 GB), con coste de infraestructura elevado.
- Los resultados reportados provienen del propio autor y no se han medido de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hongzhuyi/Qwen4-35B-A3B-CoServe-SFT-V2
- Repositorio de Qwen4 (base): no disponible
- Documentacion de CadFlow: no disponible
- Paper tecnico del metodo: no disponible
