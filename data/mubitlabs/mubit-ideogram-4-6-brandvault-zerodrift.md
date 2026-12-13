# MubitLabs/Mubit-Ideogram-4.6-BrandVault-ZeroDrift

## Resumen

Mubit-Ideogram-4.6-BrandVault-ZeroDrift es un adaptador ligero de tipo SkillBank (10,82 MB) desarrollado por MubitLabs para el modelo base ideogram-ai/Ideogram-4.6-dev, un modelo de difusion de edicion de imagen. El adaptador ensena al modelo base un producto industrial completamente nuevo (KESTREL-9, un disenador de cafe en forma de cubo octagonal) a partir de solo 12 imagenes de referencia, mediante una tecnica que el autor denomina programacion en el espacio de pesos (weight-space programming) compilada con la herramienta Mubit.

El problema que aborda es el drift catastrofico que provoca el fine-tuning con LoRA estandar: al aprender un concepto nuevo, el modelo pierde precision en tareas que ya dominaba, como la edicion multi-paso o el renderizado tipografico. El adaptador de Mubit se presenta como una alternativa a LoRA que preserva las capacidades frontier del modelo base (edicion secuencial y tipografia) mientras incorpora la identidad visual de marca.

El repositorio publica unicamente el archivo del adaptador (brandvault_skillbank.safetensors) bajo licencia Apache-2.0, junto con hojas de contacto de evaluacion y metricas JSON. No redistribuye ningun peso del modelo base, que debe descargarse por separado desde Hugging Face bajo la licencia no comercial de Ideogram 4.6.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de espacio de pesos (SkillBank) sobre un modelo de difusion flow-matching (DiT) |
| Parametros totales | No disponible (adaptador de 10,82 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la model card no especifica idiomas; el modelo base es multimodal texto-imagen) |
| Licencia | Apache-2.0 (solo el adaptador); el modelo base requiere licencia no comercial de Ideogram 4.6 |
| Formato de pesos | safetensors (brandvault_skillbank.safetensors) |

## Arquitectura y entrenamiento

El adaptador opera sobre Ideogram-4.6-dev, un modelo de difusion con arquitectura DiT (Diffusion Transformer) y formulacion flow-matching, orientado a edicion de imagen image-to-image con soporte de tipografia de alta fidelidad. El adaptador en si no es un LoRA clasico: se describe como un SkillBank compilado mediante programacion en el espacio de pesos, una tecnica propietaria de Mubit que modifica los pesos del modelo base de forma estructurada para incorporar un concepto nuevo sin degradar el resto de capacidades.

El entrenamiento se realizo con 12 imagenes de referencia del producto KESTREL-9 (cubo de espresso de ceramica octagonal en negro obsidiana mate, con emblema triangular de laton cepillado y palanca bermellon-naranja). El trigger definido es "KESTRELNINE espresso cube". La evaluacion se hizo a 1024x1024 con el sampler V4_6_TURBO_12 (12 pasos, sin CFG, con --no-magic-prompt) y semillas identicas por fila. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO (no aplica directamente a un adaptador de difusion).

## Capacidades

- Edicion de imagen image-to-image sobre el modelo base Ideogram-4.6-dev.
- Aprendizaje e incorporacion de una identidad de marca o producto concreto (KESTREL-9) a partir de pocas referencias.
- Preservacion de la precision de edicion multi-paso del modelo base (cadenas secuenciales de hasta 6 ediciones: labios, pendientes, color de abrigo, gafas de sol, iluminacion, fondo).
- Renderizado tipografico fiel: mantiene la legibilidad y el layout de posters con texto no visto durante el entrenamiento.
- Reduccion del drift fuera de la region editada (metricas LPIPS, SSIM y PSNR sobre la zona exterior al edit).
- Compatibilidad con el pipeline diffusers y con la libreria Mubit.
- No se documentan capacidades de tool calling, agentes, audio ni thinking mode (no aplica a este tipo de modelo).

## Casos de uso

- Creacion de contenido de marca: generar variaciones de un producto industrial (KESTREL-9) en escenas no vistas manteniendo la identidad visual (CLIP-I medio de 0,745 sobre 10 escenas), util para catalogos y campanas.
- Edicion secuencial de retratos en produccion: aplicar cadenas de 6 ediciones (maquillaje, accesorios, vestuario, iluminacion, fondo) sin degradar el resto de la imagen, gracias a la reduccion de drift de 2,4x-3,4x frente a LoRA estandar.
- Diseno de posters y material tipografico: preservar layouts y lettering en posters no vistos (SSIM 0,932 frente a 0,727 de LoRA estandar), adecuado para equipos de diseno grafico.
- Prototipado rapido de packaging: incorporar un nuevo producto con solo 12 imagenes de referencia y generar mockups en contextos variados.
- Sustitucion de LoRA en pipelines existentes de diffusers: el adaptador se integra como alternativa con menor footprint (10,82 MB) y menor degradacion de capacidades.
- Evaluacion comparativa de tecnicas de adaptacion: el repositorio incluye metricas y hojas de contacto que permiten reproducir la comparacion Base vs LoRA vs SkillBank.
- Flujos de edicion con snapback: cuando se activa snapback=True, el drift exterior baja a LPIPS 0,00558 (3,37x menos que LoRA), util para ediciones conservadoras de alta fidelidad.

## Benchmarks y rendimiento

Benchmark 1: fidelidad de producto de marca no visto (N=10 escenas no vistas).

| Modelo | Ref CLIP-I medio | Ref CLIP-I maximo | Brand Desc CLIP-T |
|---|---:|---:|---:|
| Base Ideogram-4.6-dev | 0,63295 | 0,67564 | 0,17992 |
| LoRA estandar | 0,76339 | 0,80743 | 0,22577 |
| Mubit SkillBank | 0,74532 | 0,78678 | 0,21173 |

Benchmark 2: drift en edicion secuencial de retrato de 6 pasos (frente al base).

| Modo / metrica | LoRA estandar | Mubit SkillBank | Mejora |
|---|---:|---:|---:|
| Raw DiT (snapback=False) - SSIM exterior medio (pasos 1-6) | 0,95916 | 0,98536 | +0,02620 |
| Raw DiT (snapback=False) - PSNR exterior medio | 35,802 dB | 41,737 dB | +5,935 dB |
| Raw DiT (snapback=False) - LPIPS exterior medio | 0,03461 | 0,01439 | 2,41x menos drift |
| Raw DiT (snapback=False) - paso 6 SSIM / LPIPS exterior | 0,86743 / 0,11632 | 0,95520 / 0,05459 | 2,13x menos drift |
| Raw DiT (snapback=False) - SSIM / LPIPS imagen completa | 0,93523 / 0,05593 | 0,97569 / 0,02770 | 2,02x menos drift |
| Con snapback (snapback=True) - SSIM exterior medio | 0,97913 | 0,99331 | +0,01418 |
| Con snapback (snapback=True) - PSNR exterior medio | 47,251 dB | 52,479 dB | +5,228 dB |
| Con snapback (snapback=True) - LPIPS exterior medio | 0,01880 | 0,00558 | 3,37x menos drift |
| Con snapback (snapback=True) - paso 6 SSIM / LPIPS exterior | 0,92030 / 0,07155 | 0,97466 / 0,02574 | 2,78x menos drift |
| Con snapback (snapback=True) - SSIM / LPIPS imagen completa | 0,95888 / 0,03786 | 0,98662 / 0,01278 | 2,96x menos drift |

Benchmark 3: preservacion de posters tipograficos no vistos (N=8).

| Texto del poster | SSIM LoRA est. | SSIM Mubit | LPIPS LoRA est. | LPIPS Mubit | Reduccion de drift LPIPS |
|---|---:|---:|---:|---:|---:|
| LUNAR EXPRESS | 0,76408 | 0,94245 | 0,40429 | 0,03754 | 10,8x |
| READ BETWEEN THE LINES | 0,69538 | 0,89173 | 0,60573 | 0,10883 | 5,6x |
| YUZU FM (segun texto de la model card) | no disponible | no disponible | no disponible | no disponible | 14,2x |

Los datos de la fila YUZU FM no aparecen completos en la informacion proporcionada; la model card solo indica una reduccion de drift de 14,2x para ese poster. Los datos completos por item estan en results/exp_i2_brand_vault.json.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; depende enteramente del modelo base Ideogram-4.6-dev (no se especifica su tamano ni requisitos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: pipeline diffusers (image-to-image); libreria Mubit para cargar el SkillBank; sampler V4_6_TURBO_12 con 12 pasos y sin CFG en la evaluacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Fidelidad de marca (CLIP-I) | Drift tipografico (LPIPS) | Licencia |
|---|---|---:|---|---:|---:|---|
| Mubit-Ideogram-4.6-BrandVault-ZeroDrift | Adaptador SkillBank | 10,82 MB | No aplica | 0,74532 | 0,08249 | Apache-2.0 (adaptador) |
| LoRA estandar (control) | Adaptador LoRA | No disponible | No aplica | 0,76339 | 0,50449 | No disponible |
| Ideogram-4.6-dev (base, sin adaptador) | Modelo de difusion DiT | No disponible | No aplica | 0,63295 | No disponible | No comercial |

No se dispone de datos de otros adaptadores de marca comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta entrenado para un unico producto (KESTREL-9) y su trigger especifico ("KESTRELNINE espresso cube"); no es un adaptador generico.
- No se redistribuyen pesos del modelo base: es obligatorio descargar ideogram-ai/Ideogram-4.6-dev por separado y aceptar su licencia no comercial. El uso comercial del conjunto base + adaptador queda restringido por dicha licencia, aunque el adaptador sea Apache-2.0.
- Riesgo de alucinacion visual y de deriva en escenas muy alejadas de las 12 referencias; la fidelidad de marca medida (CLIP-I 0,745) es inferior a la de un LoRA sin restricciones (0,763), por lo que hay un compromiso entre fidelidad y preservacion de capacidades.
- La evaluacion se limita a N=10 escenas de marca, 6 pasos de edicion y 8 posters; el tamano muestral es reducido.
- No se documentan sesgos demograficos ni de otro tipo; al ser un modelo de imagen, puede heredar sesgos del base Ideogram-4.6-dev.
- No hay informacion sobre cuantizacion, latencia ni requisitos de hardware; el despliegue depende de las capacidades del modelo base.
- El repositorio tiene 49 descargas y 1 like en el momento de la consulta, lo que indica validacion externa limitada.
- La fecha de creacion (2026-12-10) y actualizacion (2026-12-12) figuran en la informacion proporcionada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/MubitLabs/Mubit-Ideogram-4.6-BrandVault-ZeroDrift
- Modelo base: https://huggingface.co/ideogram-ai/Ideogram-4.6-dev
- Licencia del modelo base: https://huggingface.co/ideogram-ai/Ideogram-4.6-dev/blob/main/model_licenses/LICENSE-IDEOGRAM-4-6-NON-COMMERCIAL
- Herramienta Mubit: https://beta.mubit.ai
- Metricas completas: results/exp_i2_brand_vault.json (dentro del repositorio)
- Hojas de contacto de evaluacion: assets/exp_i2_brand_vs_lora_grid.png, assets/exp_i2_multistep_portrait_grid.png, assets/exp_i2_typography_grid.png (dentro del repositorio)
