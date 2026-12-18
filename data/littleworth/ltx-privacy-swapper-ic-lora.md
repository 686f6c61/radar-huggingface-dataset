# littleworth/ltx-privacy-swapper-ic-lora

## Resumen

LTX-2.5 Screen-PII IC-LoRA (v2) es un adaptador LoRA de tipo IC-LoRA (in-context LoRA) para video-to-video sobre el transformer LTX-2.5 de 22.000 millones de parametros de Lightricks. Lo desarrolla el usuario littleworth (proyecto de investigacion de portafolio, con codigo en el repositorio GitHub ewijaya/ltx-privacy-swapper) y su proposito es re-renderizar grabaciones de pantalla que contienen datos personales (nombres, correos, telefonos, claves de API, numeros de tarjeta, IP, etc.) sustituyendolos por contenido anonimizado, manteniendo la disposicion de la interfaz, el desplazamiento y el movimiento del cursor.

El adaptador tiene rango 32 y ocupa 313 MB en un unico archivo safetensors, con el formato de claves de ComfyUI/LTX (`diffusion_model.*.lora_A/B.weight`). Se entreno con `ltx-trainer` sobre 120 pares sinteticos pixel-locked de grabaciones de 768x512 y 81 fotogramas, generados con Playwright y Faker, sin datos personales reales. La evaluacion del autor sobre 5 clips retenidos con OCR indica 0 cadenas de PII legibles de 107 visibles, aunque solo alrededor del 36% de las palabras no sensibles siguen siendo legibles.

Es relevante ahora porque aborda un problema practico de privacidad en grabaciones de pantalla (compartir demos, tutoriales o incidencias sin exponer datos) mediante video generativo en lugar de difuminado o cajas de anonimizacion, aunque sus limitaciones de legibilidad del texto pequeno lo hacen adecuado sobre todo como componente de un pipeline hibrido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (IC-LoRA, rango 32) sobre transformer de difusion LTX-2.5 (video-to-video) |
| Parametros totales | No disponible para el adaptador; modelo base LTX-2.5 de 22B |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (entrada de video de 81 fotogramas, 3,4 s a 768x512) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el entrenamiento uso pesos int8 quanto en el modelo base) |
| Idiomas soportados | No disponible |
| Licencia | ltx-2-community-license (LTX-2.x Community License Agreement, con restricciones de uso en la seccion 4 y el anexo A) |
| Formato de pesos | safetensors (un archivo, 313 MB, claves `diffusion_model.*.lora_A/B.weight`) |

## Arquitectura y entrenamiento

El adaptador es un IC-LoRA de video-to-video entrenado sobre el transformer de desarrollo `ltx-2.5-22b-dev-transformer` de Lightricks/LTX-2.5. Se entreno con la estrategia flexible de `ltx-trainer` usando video de referencia a resolucion completa (`reference_spatial_scale_factor = 1`), rango y alpha 32, AdamW de 8 bits y gradient checkpointing, con pesos int8 quanto en una A100 de 40 GB. El archivo no incluye metadatos de `reference_downscale_factor`, lo que implica factor 1, por lo que la inferencia debe usar la misma referencia a resolucion completa y el mismo transformer dev.

Los datos de entrenamiento son 120 pares sinteticos pixel-locked (PII -> limpio) de grabaciones de pantalla de 768x512 y 81 fotogramas, repartidos en 5 tipos de interfaz: webmail, chat de equipo, panel de facturacion, editor de codigo con terminal y mesa de soporte. Se generaron con Playwright y Faker, sin datos personales reales. El calendario fue de 500 pasos sobre 40 clips con LR 1,5e-4 y despues 800 pasos adicionales sobre 120 clips con LR 1e-4 partiendo de ese checkpoint. El prompt de inferencia sigue un formato por tipo de interfaz, por ejemplo `PRIVACY_SWAP: Anonymize all personal names, email addresses, invoice numbers, and phone numbers in this light-mode webmail inbox screen recording while keeping exact layout, scrolling, and cursor motion.`

## Capacidades

- Video-to-video con re-renderizado de grabaciones de pantalla y sustitucion de datos personales (nombres, correos, telefonos, claves de API, numeros de tarjeta, IP).
- Preservacion de la disposicion de la interfaz, el desplazamiento y el movimiento del cursor entre fotograma de referencia y salida.
- Funcionamiento por tipo de interfaz mediante prompt textual (5 tipos cubiertos en el entrenamiento).
- Integracion con el sampler de `ltx-trainer` (30 pasos, CFG/STG) y con el formato de claves de ComfyUI/LTX.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de audio; no se documentan capacidades multilingues.

## Casos de uso

- Anonimizacion de demos de producto: grabar una interfaz con datos de clientes y pasar el video por el LoRA para sustituir nombres, correos e importes antes de publicarlo en una web o en redes.
- Documentacion de incidencias de soporte: compartir una grabacion de un panel de facturacion o de una mesa de soporte con el equipo interno sin exponer PII del cliente, manteniendo el flujo de navegacion visible.
- Tutoriales de desarrollo: grabar un editor de codigo con una terminal que muestra claves de API o rutas con datos sensibles y re-renderizar el video con las cadenas sustituidas.
- Generacion de material de formacion con datos ficticios: a partir de una grabacion real, producir una version con pseudo-datos para cursos o articulos tecnicos.
- Preprocesado en pipelines de publicacion: usar el LoRA como primera etapa de un flujo hibrido (OCR + render) antes de una revision manual, para reducir la carga de anonimizacion.
- Prototipado de investigacion en video generativo aplicado a privacidad: evaluar IC-LoRA sobre LTX-2.5 para tareas de edicion condicionada por video de referencia a resolucion completa.
- Redaccion de capturas para soporte externo: sustituir numeros de telefono o IP en grabaciones de 3,4 s antes de adjuntarlas a un ticket, siempre con revision posterior.

## Benchmarks y rendimiento

Evaluacion del autor con OCR sobre 5 clips retenidos con PII no vista:

| Metrica | Este LoRA (v2) | Hibrido OCR + render (mismo repo) |
|---|---|---|
| PII filtrada (de 107 visibles por OCR) | 0 | 0 |
| Palabras no PII aun legibles | ~36% | ~68% |

El hibrido se probo ademas en aplicaciones reales (terminal, LibreOffice Calc) con nombres no estadounidenses y filtro un 7,5% en un conjunto retenido sin tocar. Este LoRA no se evaluo en aplicaciones reales. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 313 MB, pero la inferencia requiere el transformer base LTX-2.5 de 22B, por lo que la VRAM viene determinada por el modelo base y no por el LoRA.
- El entrenamiento se realizo en una A100 de 40 GB con pesos int8 quanto; el script de inferencia del repositorio apunta a `--gpu "A100 G4"` en Colab.
- No hay datos publicados de requisitos en GPU de consumo (RTX 4090 u otras); no disponible.
- Opciones de despliegue documentadas: `ltx-trainer` con su sampler (30 pasos, CFG/STG) mediante `scripts/05_anonymize_colab.py`; el formato de claves es compatible con ComfyUI/LTX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento PII | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LTX-2.5 Screen-PII IC-LoRA (v2) | IC-LoRA sobre LTX-2.5 | LoRA rango 32 sobre base 22B | 81 fotogramas, 768x512 | 0 de 107 PII legibles; ~36% texto no PII legible | ltx-2-community-license | Hugging Face (littleworth) |
| Hibrido OCR + render (mismo repo) | Pipeline de software | No aplica | No disponible | 0 de 107 PII legibles; ~68% texto no PII legible; 7,5% en apps reales | No disponible | GitHub ewijaya/ltx-privacy-swapper |
| LTX-2.5 base (Lightricks) | Transformer de difusion de video | 22B | No disponible | No aplica (no es anonimizador) | ltx-2-community-license | Hugging Face (Lightricks) |

No se dispone de datos de otros adaptadores comparables de anonimizacion de video en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento solo con datos sinteticos: el comportamiento en grabaciones reales no esta probado.
- Texto suave: el modelo re-renderiza cada pixel a 768x512 y el VAE de LTX no conserva nitido el texto pequeno de interfaz; una ida y vuelta por el VAE mantiene solo un 45-58% de palabras legibles y las sustituciones salen como pseudo-texto borroso, no como nombres falsos nitidos.
- Evaluacion basada en OCR: la PII que el OCR no lee en el original no se puede puntuar.
- Los clips son de 81 fotogramas (3,4 s) a 768x512; los videos mas largos requieren troceado.
- No es una garantia de seguridad: hay que revisar siempre la salida anonimizada antes de compartirla.
- Licencia: derivado de LTX-2.x bajo LTX-2.x Community License Agreement; se aplican la seccion 4 y el anexo A (restricciones de uso) en su totalidad, y el uso comercial por entidades por encima del umbral de ingresos de la licencia exige una licencia comercial de pago de Lightricks.
- Riesgo de alucinacion en el contenido re-renderizado: al generar texto nuevo a partir del video de referencia, puede introducir artefactos o pseudo-texto no fiel al original.
- Idiomas soportados no disponibles; los datos de entrenamiento y la evaluacion del hibrido mencionan nombres no estadounidenses, pero el LoRA no se evaluo en aplicaciones reales ni en idiomas distintos.

## Enlaces

- Hugging Face: https://huggingface.co/littleworth/ltx-privacy-swapper-ic-lora
- Repositorio GitHub (codigo, evaluacion y write-up): https://github.com/ewijaya/ltx-privacy-swapper
- Script de inferencia en Colab: https://github.com/ewijaya/ltx-privacy-swapper/blob/main/scripts/05_anonymize_colab.py
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
