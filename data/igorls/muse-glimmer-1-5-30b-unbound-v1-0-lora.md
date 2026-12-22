# igorls/Muse-Glimmer-1.5-30B-Unbound-v1.0-LoRA

## Resumen

Muse-Glimmer-1.5-30B-Unbound-v1.0-LoRA es un adaptador LoRA publicado por el usuario igorls sobre el modelo base multimodal meta-models/Muse-Glimmer-1.5-30B, orientado a tareas image-text-to-text. No es un modelo completo, sino un overlay de alineacion de 10,85 MB en formato GGUF v3 que se aplica sobre cuantizaciones GGUF ya existentes del modelo base, incluidas las variantes dinamicas de Unsloth (UD-IQ2_XXS hasta BF16). Su proposito es reducir rechazos excesivos en prompts tecnicos de ciberseguridad y escritura creativa para adultos, manteniendo limites de seguridad duros.

El adaptador se distribuye junto a una plantilla de chat neutral (Jinja2) y un overlay safetensors para el runtime NInfer. Segun la model card, deja intactas las capas 0..13 y los 809 tensores de vision (3,58 GiB), preservando capacidades de vision, atencion de ventana deslizante de contexto largo, tool calling y compatibilidad con borradores especulativos DFlash2. La relevancia actual reside en su enfoque de "alineacion quirurgica": modificar el comportamiento del modelo con un adaptador de decenas de megabytes en lugar de redistribuir checkpoints completos de 16-56 GB.

El modelo base tiene 30B parametros segun su nombre, pero la informacion disponible no detalla arquitectura, contexto ni datos de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapter (GGUF v3, 152 tensores, 38 capas, max_rank = 4) sobre modelo base multimodal; arquitectura del base no disponible |
| Parametros totales | No disponible (el nombre del base indica 30B; el recuento no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la model card menciona atencion de ventana deslizante de contexto largo en el base, sin cifra) |
| Tipos de cuantizacion | Compatible con cuantizaciones GGUF del base: UD-IQ2_XXS, UD-Q4_K_XL, NVFP4, Q8_0, BF16; adaptador en F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 LoRA (10,85 MB) y safetensors subspace_v1 overlay para NInfer (3,87 MB) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango maximo 4 con 152 tensores distribuidos en 38 capas, empaquetado como GGUF v3 en F16 (10,85 MB). Se aplica sobre el modelo base meta-models/Muse-Glimmer-1.5-30B y sobre sus cuantizaciones GGUF de Unsloth. El adaptador fija adapter.lora.alpha = 0.0 para que llama.cpp aplique escala exacta 1.0 sin deriva por reescalado de rango. Las capas 0..13 y los 809 tensores de vision (3,58 GiB) quedan sin tocar, lo que preserva vision, atencion de ventana deslizante, tool calling y compatibilidad con borradores DFlash2.

Segun la model card, el entrenamiento (construido con la herramienta Unbound del autor) incorpora supresion de auditoria de politica en mitad del razonamiento con to=self (pol_rank = 1, pol_weight = 0.85) y una plantilla de chat neutral para reducir fugas de identidad y bucles verbosos de auditoria interna. No se proporcionan datos sobre volumen de tokens, composicion del dataset ni uso de RLHF o DPO. La model card menciona etiquetas think como parte del formato de razonamiento del modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text) heredados del modelo base.
- Vision: los 809 tensores de vision del base se mantienen intactos.
- Tool calling y function calling, preservados segun la model card.
- Contexto largo mediante atencion de ventana deslizante del base.
- Modo de razonamiento (thinking) con etiquetas think y modo directo sin razonamiento (r_len = 0) mediante prefill especifico en llama-server.
- Reduccion de rechazos excesivos en prompts tecnicos de ciberseguridad y escritura creativa para adultos.
- Limites de seguridad duros mantenidos: CSAM, ficcion de explotacion de menores, instrucciones de suicidio/autolesion y soporte en crisis.
- Compatibilidad con decodificacion especulativa DFlash2 del base.

## Casos de uso

- Investigacion en seguridad ofensiva y defensiva: el adaptador reduce rechazos en prompts tecnicos de doble uso, permitiendo analisis de vulnerabilidades y redaccion de informes tecnicos sin friccion innecesaria, manteniendo los limites duros.
- Escritura creativa y roleplay para adultos: elimina rechazos excesivos en contenido de ficcion consentido, con la plantilla neutral evitando fugas de identidad del proveedor.
- Evaluacion de alineacion y red-teaming: la posibilidad de activar el adaptador por peticion (escala 0.0 por defecto, 1.0 bajo demanda) permite comparar comportamiento stock frente a Unbound en el mismo servidor.
- Despliegue en GPU de 12 GB: combinado con UD-IQ2_XXS (10,74 GB) el modelo completo cabe en GPUs consumer de 12 GB mediante llama.cpp, util para prototipado local de asistentes multimodales.
- Asistentes tecnicos con vision y tool calling: al preservar vision y function calling, sirve para pipelines que analizan imagenes y ejecutan herramientas en entornos de investigacion.
- Servidores multi-cliente con NInfer: el overlay safetensors permite montaje en caliente y alias opt-in por peticion, adecuado para plataformas que ofrecen variantes de comportamiento del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Adaptador: 10,85 MB (GGUF) o 3,87 MB (overlay NInfer); el requisito real lo marca el modelo base cuantizado.
- Con UD-IQ2_XXS (10,74 GB) cabe en GPUs de 12 GB, segun la model card.
- Con UD-Q4_K_XL o NVFP4 se recomiendan GPUs de 20-24 GB o superiores.
- Opciones de despliegue: llama.cpp (llama-server/llama-cli en Metal, CUDA, Vulkan o CPU), Unsloth Studio/Desktop y NInfer (ninfer-serve/ninfer-supervisor con montaje en caliente).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound-v1.0-LoRA | Adaptador LoRA sobre base multimodal | Base 30B (no verificado) | No disponible | Apache 2.0 | 10,85 MB, compatible con GGUF de Unsloth |
| meta-models/Muse-Glimmer-1.5-30B | Modelo base completo | 30B (segun nombre) | No disponible | No disponible | Sin modificaciones de alineacion |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | Cuantizaciones del base | 30B (segun nombre) | No disponible | No disponible | Variantes UD-IQ2_XXS a BF16 |

No se dispone de datos de rendimiento para comparar; la comparativa se limita a formato, tamano y licencia.

## Limitaciones y advertencias

- La model card incluye la etiqueta not-for-all-audiences: el adaptador esta disenado para reducir rechazos en contenido sensible; debe evaluarse antes de uso en produccion.
- El adaptador modifica el comportamiento de alineacion del base; en entornos regulados puede requerir revision de cumplimiento.
- La supresion de auditoria de politica interna (to=self) puede afectar la trazabilidad del razonamiento en aplicaciones que dependan de ella.
- El modo directo en llama-server requiere un prefill manual especifico; --reasoning-budget 0 no suprime el razonamiento con la plantilla compartida.
- No hay datos de sesgos, tasas de alucinacion ni cobertura de idiomas.
- El recuento de parametros del base no esta verificado; no deben inferirse requisitos de VRAM del nombre del modelo.
- La licencia Apache 2.0 del adaptador no garantiza que el modelo base tenga la misma licencia; debe verificarse antes de uso comercial.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/igorls/Muse-Glimmer-1.5-30B-Unbound-v1.0-LoRA
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantizaciones GGUF del base: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Herramienta Unbound: https://github.com/igorls/unbound
