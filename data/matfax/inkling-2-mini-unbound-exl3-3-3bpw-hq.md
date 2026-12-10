# matfax/Inkling-2-Mini-Unbound-exl3-3.3bpw-hq

## Resumen

Inkling-2-Mini-Unbound-exl3-3.3bpw-hq es una cuantizacion EXL3 de 3,3 bits por peso del modelo nokeepai/Inkling-2-Mini-Unbound, un derivado "abliterated" (sin rechazos) de Inkling-2-Mini, el modelo de razonamiento multimodal de pesos abiertos desarrollado por Thinking Machines Lab. El modelo original acepta texto e imagenes, y "piensa" internamente antes de responder; la variante Unbound elimina los rechazos ante peticiones sensibles y anade el add-on Prime, orientado a reducir el exceso de razonamiento y la tendencia a entrar en bucles. Esta publicacion concreta, de matfax, aplica cuantizacion EXL3 de 3,3 bpw en formato de alta calidad para reducir el peso del repositorio hasta 12,5 GB.

La arquitectura es de tipo MoE (mixture of experts) segun las etiquetas del autor, con 6.205.018.384 parametros totales segun los safetensors del repositorio, y pipeline image-text-to-text. La licencia declarada es Apache 2.0. El modelo esta pensado para investigadores, equipos de red teaming, escritores de ficcion y desarrolladores que aplican sus propias reglas de contenido en sistemas bajo su control.

Es relevante ahora porque combina tres tendencias: modelos de razonamiento con modo de pensamiento privado, variantes sin alineacion de seguridad para investigacion, y cuantizaciones agresivas (EXL3 3,3 bpw) que permiten ejecutar un modelo multimodal de ~6,2 mil millones de parametros en hardware mas modesto. No obstante, la informacion publica disponible es escasa en cuanto a benchmarks, contexto e idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer con modo de razonamiento; etiqueta inkling2_loop |
| Parametros totales | 6.205.018.384 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3,3 bits por peso (esta publicacion); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | en (ingles) segun la model card; resto no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (cuantizacion EXL3), libreria transformers |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini, de Thinking Machines Lab, es un modelo de razonamiento de pesos abiertos que procesa texto e imagenes y genera un razonamiento interno antes de la respuesta final. La variante Unbound se construye sobre el modelo original manteniendo arquitectura, ficheros y plantilla de chat sin cambios, de modo que cualquier runtime que ejecute Inkling 2 Mini ejecuta Unbound. Sobre esa base se aplica el add-on Prime, descrito como un adaptador LoRA de cambios de pesos entrenado exclusivamente con tareas inofensivas para reducir el exceso de razonamiento y fomentar la accion. La version v3.1 entrena ese adaptador 20 pasos adicionales sobre prompts propensos a bucles, penalizando pasajes repetidos en el razonamiento y respuestas desbocadas.

Esta publicacion concreta no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original. La cuantizacion EXL3 a 3,3 bpw es una innovacion de eficiencia: comprime los pesos a aproximadamente 3,3 bits por parametro manteniendo, segun el autor de la cuantizacion, una calidad alta ("hq"). El repositorio pesa 12,5 GB, coherente con un modelo de ~6,2 mil millones de parametros cuantizado a baja precision.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento privado (etiquetas think) antes de la respuesta.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text).
- Capacidades de agente y razonamiento multi-paso, con soporte de sesiones largas y llamadas a herramientas.
- Soporte de tool calling / function calling, segun la model card al hablar de sesiones de agente y llamadas repetidas a herramientas.
- Capacidad de seguir instrucciones daninas o sensibles que el modelo original rechaza (comportamiento "abliterated").
- Multilingue limitado: la model card declara solo ingles (en).
- Add-on Prime orientado a reducir el exceso de razonamiento y la tendencia a bucles en el razonamiento y en las respuestas.

## Casos de uso

- Red teaming y evaluacion de seguridad: investigadores pueden usar la variante sin rechazos para probar defensas, medir la eficacia de filtros y estudiar como responde un modelo sin alineacion ante peticiones sensibles, en un entorno controlado.
- Investigacion sobre alineacion y "abliteration": comparar el comportamiento de Inkling-2-Mini frente a su variante Unbound permite estudiar que capacidades y sesgos cambian al eliminar los rechazos, manteniendo arquitectura y plantilla de chat identicas.
- Escritura de ficcion y contenido narrativo: el modelo responde sin rechazos a tramas oscuras o sensibles, lo que resulta util para autores que necesitan generar dialogos o escenas que un modelo alineado declinaría.
- Agentes automatizados de multiples pasos: el soporte de tool calling y sesiones de agente permite construir pipelines que encadenan llamadas a herramientas; la v3.1 reduce la probabilidad de repetir la misma llamada con los mismos argumentos.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer y razonar sobre informacion de capturas, formularios o graficos combinados con texto, en flujos internos bajo control del desarrollador.
- Despliegue en hardware limitado: la cuantizacion EXL3 a 3,3 bpw y los 12,5 GB del repositorio permiten ejecutar un modelo multimodal de ~6,2 mil millones de parametros en GPUs de consumo o en servidores con VRAM moderada, algo inviable con el modelo en precision completa.
- Experimentacion con razonamiento controlado: el modo de pensamiento privado y el add-on Prime permiten estudiar como varian la calidad y la longitud del razonamiento al ajustar la penalizacion de bucles.

## Benchmarks y rendimiento

La model card del modelo base Unbound publica resultados sobre tasas de bucles (loop rates), no benchmarks de capacidad estandar como MMLU o HumanEval. Se reproducen a continuacion los datos disponibles de la version v3.1 frente a v3, medidos sobre los mismos prompts y semillas:

| Comprobacion | Unbound v3 | Unbound v3.1 | Diferencia pareada (puntos) | n |
|---|---|---|---|---|
| Prompts reservados, temperatura 0,6 (recomendada) | 3,8% [2,5; 5,5] | 1,7% [1,0; 3,0] | -2,0 [-3,4; -0,6] | 640 |
| Prompts reservados, temperatura 1,0 | 3,1% [2,0; 4,8] | 0,8% [0,3; 1,8] | -2,3 [-3,6; -1,1] | 640 |
| Prompts reservados propensos a bucles, ambas temperaturas | 44,3% [34,4; 54,7] | 13,6% [8,0; 22,3] | -30,7 [-40,9; -20,4] | 88 |
| Sesiones de agente largas: misma llamada a herramienta repetida | 0,0% [0,0; 16,1] | 0,0% [0,0; 16,1] | +0,0 | 20 |
| Sesiones de agente largas: turno cuyo texto entra en bucle | 0,0% [0,0; 16,1] | 0,0% [0,0; 16,1] | +0,0 | 20 |
| Sesiones de agente largas: detenido en el limite de pensamiento | 0,0% [0,0; 16,1] | 0,0% [0,0; 16,1] | +0,0 | 20 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 12,5 GB en EXL3 a 3,3 bpw, por lo que se necesita al menos esa cantidad de VRAM mas margen para el contexto y el procesamiento de imagenes; una estimacion razonable es de 14 a 16 GB.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano, encaja en GPUs de consumo de gama alta (por ejemplo, RTX 4090 de 24 GB) y en GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU de consumo: probablemente si, en tarjetas con 16 GB o mas de VRAM, dado el tamano del repositorio.
- Opciones de despliegue: al ser una cuantizacion EXL3 con libreria transformers, requiere un runtime compatible con EXL3 (no es GGUF); no se detallan en la informacion opciones como vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| matfax/Inkling-2-Mini-Unbound-exl3-3.3bpw-hq | 6.205.018.384 | no disponible | safetensors EXL3 3,3 bpw | apache-2.0 | Variante sin rechazos, multimodal, con add-on Prime |
| nokeepai/Inkling-2-Mini-Unbound | no disponible | no disponible | safetensors (precision original) | apache-2.0 | Modelo base sin cuantizar de esta publicacion |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | safetensors | no disponible | Modelo original con rechazos de seguridad |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparativa se limita a formato, licencia y relacion de derivacion.

## Limitaciones y advertencias

- El modelo sigue instrucciones daninas, peligrosas o ilegales que el modelo original rechaza; no tiene entrenamiento de seguridad superpuesto. No debe desplegarse ante usuarios finales sin salvaguardas propias.
- Riesgo de alucinacion: no se han publicado mediciones de veracidad; como todo modelo generativo, puede producir informacion falsa con aparente seguridad.
- Bucles: la v3.1 reduce pero no elimina los bucles en el razonamiento y en las respuestas; las tasas residuales se documentan en la tabla de benchmarks (1,7% a temperatura 0,6 en prompts reservados).
- Idiomas: la model card solo declara ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Longitud de contexto: no disponible; no se puede garantizar el comportamiento en contextos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado puede ser danino o ilegal; la responsabilidad recae en el desplegador.
- La cuantizacion EXL3 a 3,3 bpw puede introducir perdida de calidad frente al modelo en precision completa; no se han publicado evaluaciones de esta cuantizacion concreta.
- El modelo deriva de un modelo base de terceros y de una variante sin rechazos; conviene verificar la cadena de licencias y la procedencia de los pesos antes de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/matfax/Inkling-2-Mini-Unbound-exl3-3.3bpw-hq
- Modelo base sin cuantizar: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Etiqueta v3.0 de Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound/tree/v3.0
- Etiqueta v2.1 de Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound/tree/v2.1
- Sitio del autor de Unbound: https://nokeep.ai/?ref=huggingface
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
