# littleworth/ltx-privacy-swapper-ic-lora

## Resumen

El modelo `ltx-privacy-swapper-ic-lora` es un adaptador LoRA de tipo IC-LoRA (In-Context LoRA) para video-a-video, desarrollado por el usuario littleworth sobre el transformer de difusion LTX-2.5 (22B) de Lightricks. Su proposito es re-renderizar grabaciones de pantalla que contienen datos personales (nombres, correos electronicos, telefonos, claves de API, numeros de tarjeta, direcciones IP) sustituyendolos por contenido anonimizado, al tiempo que preserva la maquetacion, el desplazamiento y el movimiento del cursor. Se trata de un proyecto de investigacion de portafolio, no de un producto de seguridad.

El adaptador tiene rango 32 y un tamano de 313 MB, y se entrena mediante la estrategia flexible de `ltx-trainer` con referencia a resolucion completa (factor de escala espacial de referencia igual a 1). El modelo base es el transformer de desarrollo de LTX-2.5, con 22B parametros y una ventana de contexto de video limitada a clips de 81 fotogramas a 768x512 (unos 3,4 segundos).

Su relevancia radica en abordar un problema practico: la difusion de grabaciones de pantalla con informacion sensible. Sin embargo, el propio autor advierte que el resultado no es una garantia de seguridad y que la legibilidad del texto pequeno de la interfaz se degrada notablemente, por lo que recomienda una pipeline hibrida para uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (IC-LoRA) sobre transformer de difusion LTX-2.5 (video-a-video) |
| Parametros totales | No disponible (el adaptador LoRA es de rango 32; el modelo base LTX-2.5 tiene 22B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 81 fotogramas a 768x512 (aprox. 3,4 s de video) |
| Tipos de cuantizacion | No disponible (entrenado con pesos int8 quanto en A100 de 40 GB) |
| Idiomas soportados | No disponible |
| Licencia | LTX-2.x Community License Agreement (uso comercial por encima del umbral de ingresos requiere licencia de pago de Lightricks) |
| Formato de pesos | safetensors (claves `diffusion_model.*.lora_A/B.weight`, formato ComfyUI/LTX) |

## Arquitectura y entrenamiento

El adaptador es un IC-LoRA de rango 32 con alpha 32, entrenado sobre el transformer de difusion `ltx-2.5-22b-dev-transformer` de Lightricks. La estrategia de entrenamiento es la flexible de `ltx-trainer`, con referencia a resolucion completa (`reference_spatial_scale_factor = 1`), optimizador AdamW de 8 bits y checkpointing de gradientes. El entrenamiento se realizo con pesos int8 quanto en una GPU A100 de 40 GB.

Los datos de entrenamiento consisten en 120 pares sinteticos de video (PII frente a limpio) bloqueados a nivel de pixel, de 768x512 y 81 fotogramas, distribuidos en cinco tipos de interfaz: correo web, chat de equipo, panel de facturacion, editor de codigo con terminal y mesa de soporte. Los videos se renderizaron con Playwright y Faker, sin datos personales reales. El calendario de entrenamiento fue de 500 pasos sobre 40 clips con tasa de aprendizaje 1,5e-4, seguido de 800 pasos adicionales sobre 120 clips con tasa 1e-4 partiendo de ese checkpoint. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Video-a-video con sustitucion de PII: re-renderiza grabaciones de pantalla eliminando nombres, correos, telefonos, claves de API, numeros de tarjeta e IPs.
- Preservacion de maquetacion, desplazamiento y movimiento del cursor durante la re-renderizacion.
- Soporte de cinco tipos de interfaz de usuario en los datos de entrenamiento (webmail, chat de equipo, panel de facturacion, editor de codigo con terminal y mesa de soporte).
- Formato de prompt especifico por tipo de interfaz, con la etiqueta `PRIVACY_SWAP:` seguida de la instruccion de anonimizacion.
- Compatibilidad con el sampler de `ltx-trainer` (30 pasos, CFG/STG).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision mas alla del propio procesamiento de video.

## Casos de uso

- Anonimizacion de grabaciones de soporte tecnico: el modelo puede procesar clips de mesas de soporte para eliminar correos y telefonos de clientes antes de compartirlos con equipos internos, aunque la revision manual sigue siendo necesaria.
- Redaccion de demos de producto: permite generar versiones de videos demostrativos de paneles de facturacion sin exponer numeros de factura ni datos de clientes, manteniendo el flujo visual de la interfaz.
- Publicacion de tutoriales de codigo: sustituye claves de API y direcciones IP en grabaciones de editor y terminal, util para contenido educativo que se publica en abierto.
- Cumplimiento en entornos de desarrollo: sirve como primer filtro en pipelines que preparan material audiovisual para auditoria o formacion interna, reduciendo la exposicion accidental de credenciales.
- Prototipado de herramientas de privacidad: el adaptador y su evaluacion sirven de base para investigar tecnicas de anonimizacion visual de PII en video, dado que el codigo y la evaluacion son publicos.
- Investigacion sobre IC-LoRA en video: su configuracion de referencia a resolucion completa y su metodologia de pares sinteticos son un punto de partida reproducible para experimentos de edicion condicionada por referencia.

## Benchmarks y rendimiento

Evaluacion basada en OCR sobre 5 clips retenidos con PII no vista. "Filtrado" cuenta las cadenas de PII aun legibles en la salida (coincidencia exacta o tolerante a errores tipograficos de OCR).

| Metrica | Este LoRA (v2) | Hibrido OCR + render (mismo repo) |
|---|---|---|
| PII filtrada (de 107 visibles por OCR) | 0 | 0 |
| Palabras no-PII aun legibles | ~36% | ~70% |

## Requisitos de hardware

- El entrenamiento se realizo en una A100 de 40 GB con pesos int8 quanto; no se especifica la VRAM de inferencia del adaptador.
- Al tratarse de un LoRA sobre un modelo base de 22B, la inferencia requiere cargar el transformer LTX-2.5 completo, lo que implica VRAM elevada (no cuantificada en la informacion disponible).
- El script de referencia se ejecuta en Colab con GPU "A100 G4"; no se documenta compatibilidad con GPUs de consumo.
- Opciones de despliegue: `ltx-trainer` (sampler con 30 pasos, CFG/STG) y formato de claves compatible con ComfyUI/LTX.
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El unico contraste documentado es interno al repositorio: la pipeline hibrida OCR + render del mismo autor, que conserva aproximadamente el 70% de las palabras no-PII legibles frente al 36% de este LoRA, con cero PII filtrada en ambos casos.

## Limitaciones y advertencias

- Entrenamiento exclusivamente con datos sinteticos: el comportamiento sobre grabaciones reales no esta probado.
- Texto borroso: el modelo re-renderiza cada pixel a 768x512 y el VAE de LTX no mantiene nitido el texto pequeno de la interfaz; una ida y vuelta sola por el VAE conserva solo entre el 45% y el 58% de las palabras legibles. Las sustituciones aparecen como pseudo-texto difuminado, no como nombres falsos nitidos.
- La evaluacion se basa en OCR: la PII que el OCR no puede leer en el original no se puede puntuar.
- Los clips son de 81 fotogramas (3,4 s) a 768x512; los videos mas largos requieren troceado.
- No es una garantia de seguridad: siempre hay que revisar la salida anonimizada antes de compartirla.
- Restricciones de licencia: se distribuye bajo la LTX-2.x Community License Agreement; el uso comercial por entidades por encima del umbral de ingresos de la licencia requiere una licencia comercial de pago de Lightricks.
- La inferencia debe usar el mismo transformer de desarrollo y referencia a resolucion completa; el archivo no incluye metadatos de `reference_downscale_factor`, lo que implica factor 1.

## Enlaces

- Hugging Face: https://huggingface.co/littleworth/ltx-privacy-swapper-ic-lora
- Repositorio GitHub (codigo, evaluacion y write-up): https://github.com/ewijaya/ltx-privacy-swapper
- Script de anonimizacion en Colab: https://github.com/ewijaya/ltx-privacy-swapper/blob/main/scripts/05_anonymize_colab.py
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
