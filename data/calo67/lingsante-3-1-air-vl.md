# Calo67/LingSante-3.1-air-VL

## Resumen

LingSante-3.1-air-VL es un modelo multimodal de tipo mixture-of-experts (MoE) desarrollado por Calo67 y publicado en Hugging Face bajo licencia MIT. Segun su model card, esta construido sobre Ling-3.0-flash-VL (de inclusionAI) y orientado a aplicaciones sanitarias del mundo real: informes de imagen medica, evaluacion sanitaria multimodal, busqueda medica con sintesis de evidencia y agentes GUI medicos. Cuenta con 124.848.460.496 parametros totales (unos 124,8 mil millones) y, segun la model card, 5,5 mil millones de parametros activos por token, con una ventana de contexto de 256K tokens.

El modelo acepta entradas de texto e imagen (pipeline image-text-to-text) y emplea la arquitectura `bailing_moe_v3_vl`, empaquetada con codigo personalizado (`custom_code`) y pesos en safetensors. El repositorio ocupa 249,7 GB, lo que refleja el gran tamano de los pesos en precision completa o alta.

Es relevante ahora porque, segun el autor, se trata del primer modelo multimodal medico de gran escala que el equipo sanitario de Ant Group libera como codigo abierto. La model card advierte explicitamente de que es un modelo de investigacion, no un dispositivo medico, y que sus salidas pueden ser incompletas o inexactas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailing_moe_v3_vl` (MoE multimodal, basado en Ling-3.0-flash-VL) |
| Parametros totales | 124.848.460.496 (~124,8 B) |
| Parametros activos | 5,5 B por token (segun model card) |
| Longitud de contexto | 256K tokens (262.144; YaRN con factor 2.0 sobre 131.072 originales) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 249,7 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE multimodal identificado como `bailing_moe_v3_vl`, construido sobre Ling-3.0-flash-VL. Combina un tronco de lenguaje de tipo mixture-of-experts con capacidad de procesamiento de imagen, lo que permite entrada conjunta de texto e imagenes y generacion de texto. El modelo usa codigo personalizado (`custom_code`), por lo que requiere `trust-remote-code` en el despliegue. La ventana de contexto de 256K se consigue mediante escalado YaRN (factor 2.0, `rope_theta` 6.000.000, `partial_rotary_factor` 0.5) sobre una longitud original de 131.072 posiciones.

El entrenamiento combina datos medicos multimodales con repeticion (replay) de datos multimodales generales y alineacion en tareas generales, segun la model card, con el objetivo de preservar comprension multimodal general, OCR, comprension de documentos y graficos, busqueda multimodal e interaccion GUI. El runtime descrito incluye decodificacion especulativa MTP (NEXTN) y optimizaciones para contexto largo. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Comprension y razonamiento multimodal medico: interpretacion de imagenes (radiografias de torax, piel, comidas, informes medicos) y redaccion de secciones Findings e Impression.
- Identificacion de multiples hallazgos en una sola radiografia de torax compleja (8-9 tipos de hallazgos positivos: cardiomegalia, derrame pleural, atelectasia, consolidacion, neumonia, neumotorax, entre otros).
- Evaluacion sanitaria con preguntas de seguimiento: mas de 120 enfermedades cutaneas, anamnesis multi-turno, analisis dietetico y nutricional con estimacion de porciones.
- Busqueda medica y sintesis de evidencia: busqueda imagen-a-imagen, recuperacion de articulos, guias clinicas y casos similares, con uso de herramientas de imagen y bounding boxes para verificar lesiones.
- Agentes GUI medicos: seleccion de hospital, departamento, medico y franja horaria para citas; compra de medicamentos con gestion de pop-ups y validaciones.
- Tool calling / function calling: soportado mediante el parser `ling3` (`--tool-call-parser ling3`).
- Modo de razonamiento: activable mediante `enable_thinking` en el chat template.
- Capacidades generales multimodales: OCR, comprension de documentos y graficos, busqueda multimodal e interaccion GUI.

## Casos de uso

- Redaccion asistida de informes de imagen medica: el modelo recibe una radiografia o imagen diagnostica y genera un borrador estructurado de informe con hallazgos e impresion, revisable por personal cualificado.
- Triaje dermatologico con anamnesis: ante una foto de una lesion cutanea, el modelo hace preguntas de seguimiento (zona, duracion, picor o dolor, antecedentes) antes de emitir una evaluacion orientativa entre mas de 120 enfermedades.
- Analisis nutricional de comidas: a partir de una foto de un plato, identifica ingredientes solapados o mezclados, descompone platos complejos, estima porciones y calcula contenido nutricional.
- Interpretacion de informes analiticos: enlaza recuentos sanguineos con marcadores inflamatorios e inmunitarios para priorizar acciones de seguimiento.
- Busqueda medica con evidencia trazable: flujo imagen, busqueda, evidencia y respuesta, recuperando articulos y guias y vinculando cada conclusion a su evidencia.
- Agente GUI para gestion sanitaria: automatizacion de reserva de citas y compra de medicamentos en aplicaciones reales con interfaces cambiantes y estados de sesion.
- Asistencia documental clinica: comprension de documentos y graficos medicos (OCR) para extraer y resumir informacion de historiales o informes escaneados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia imagenes de comparacion de benchmarks (`assets/benchmark-overview.png` y `assets/benchmark-results.png`) sin incluir los valores numericos en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio de pesos ocupa 249,7 GB, por lo que la inferencia en precision alta requiere multiples GPU de gran capacidad. No se dispone de estimaciones por cuantizacion.
- Configuracion recomendada en la model card: 4 GPU de clase 141 GB (TP4) para contexto de 256K con YaRN.
- Alternativa indicada: 8 GPU H100/H800 de 80 GB con `--tp 8`.
- GPU consumer: no se documenta que quepa en GPU de consumo; el tamano de pesos y la configuracion multi-GPU sugerida lo hacen inviable en tarjetas consumer.
- Despliegue: SGLang (recomendado), con imagen Docker `lmsysorg/sglang:dev-Ling-3.0-flash-VL`; soporte de decodificacion especulativa MTP (NEXTN) y optimizaciones de contexto largo. Optimizaciones en Hopper mediante `SGLANG_ENABLE_FP8_BLOCK_GEMV=1` y `SGLANG_ENABLE_FUSED_KDA_OUTPUT_QUANT=1`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LingSante-3.1-air-VL | ~124,8 B totales / 5,5 B activos | 256K | Texto + imagen | MIT | Hugging Face |
| Ling-3.0-flash-VL (base) | no disponible | no disponible | Texto + imagen | no disponible | Hugging Face (inclusionAI) |
| Alternativas multimodales medicas | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible solo permite comparar con el modelo base declarado (Ling-3.0-flash-VL); no se dispone de datos de rendimiento ni de especificaciones de otros modelos medicos multimodales comparables.

## Limitaciones y advertencias

- Modelo de investigacion, no dispositivo medico: las salidas pueden ser incompletas o inexactas y no sustituyen el consejo, diagnostico o tratamiento profesional.
- Uso de alto riesgo: requiere revision por personal cualificado, validacion independiente y cumplimiento de normativa de privacidad, seguridad y sanidad.
- Riesgo de alucinacion inherente a modelos generativos, especialmente critico en contexto clinico.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- Tipos de cuantizacion no documentados; el despliegue practico exige hardware multi-GPU de alta gama.
- Requiere `trust-remote-code` por el uso de codigo personalizado, lo que implica revisar el codigo antes de ejecutarlo.
- Los flujos de busqueda, tool use y GUI requieren un entorno externo que proporcione herramientas, mantenga estado y valide acciones.
- Licencia MIT: permite uso comercial, pero la responsabilidad sobre el uso clinico recae en el implementador.

## Enlaces

- Hugging Face: https://huggingface.co/Calo67/LingSante-3.1-air-VL
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
- Organizacion inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
- Organizacion inclusionAI en ModelScope: https://modelscope.cn/organization/inclusionAI
- Imagen Docker SGLang: `lmsysorg/sglang:dev-Ling-3.0-flash-VL`
