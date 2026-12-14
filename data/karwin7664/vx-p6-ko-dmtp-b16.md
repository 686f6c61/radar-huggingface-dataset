# karwin7664/vx-p6-ko-dmtp-b16

## Resumen

`vx-p6-ko-dmtp-b16` es un drafter de decodificación especulativa (speculative decoding) destilado por el usuario karwin7664 para acelerar la inferencia de Qwen3.8-Flash-Next, un modelo MoE de 125.700 millones de parámetros. No es un modelo generativo autónomo: es una cabeza auxiliar de 616 millones de parámetros (1,2 GB en BF16) que propone tokens candidatos en paralelo para que el modelo objetivo los verifique en un solo paso. Su función es reducir la latencia de generación manteniendo la distribución de salida del modelo grande.

Técnicamente implementa DMTP (Diffusion-MTP), una variante de predicción multi-token con `block_size = 16` condicionada por la propuesta `T1` del módulo MTP nativo del modelo base. Consta de 5 capas transformer con dimensión oculta de 2560, 32 cabezas de atención (8 cabezas KV) e intermediate de 7680, y consume estados ocultos de las capas 5, 15, 25, 35 y 45 del modelo objetivo. Está especializado en coreano e inglés y se ejecuta exclusivamente sobre el runtime propietario AmpereXceed (v0.3.0+).

El modelo es relevante para quienes despliegan Qwen3.8-Flash-Next en producción y necesitan throughput adicional sin reentrenar el modelo principal. Su utilidad está acotada al ecosistema AmpereXceed y a un modelo base concreto, por lo que no es reutilizable fuera de ese stack. El repositorio no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de 5 capas, drafter DMTP (Diffusion-MTP) con predicción paralela multi-token condicionada por `T1` |
| Parámetros totales | 616.177.920 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo objetivo Qwen3.8-Flash-Next) |
| Tipos de cuantización | BF16 (pesos del drafter); el modelo objetivo se distribuye en cuantizaciones FITQ de 2,2 a 5,1 bpw |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | qwen-community-1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | safetensors (84 tensores BF16); el modelo objetivo usa GGUF y `mtp.vxd` |
| Tamaño del repo | 1,2 GB |
| Dimensión oculta (H) | 2560 |
| Intermediate size | 7680 |
| Cabezas de atención / KV | 32 / 8 |
| Block size | 16 (`A`, `T1`, 14 × MASK) |
| Capas objetivo | `target_layer_ids = [5, 15, 25, 35, 45]` |
| Modelo base | Qwen/Qwen3.8-Flash-Next (125,7B MoE) y karwin7664/vx-p6-ko-dmtp |
| Runtime requerido | AmpereXceed v0.3.0+ |

## Arquitectura y entrenamiento

El drafter es una red transformer de 5 capas que opera sobre los estados ocultos del modelo objetivo extraídos de cinco capas intermedias (5, 15, 25, 35 y 45). Incorpora un módulo `mtp_prefix_conditioner` que fusiona la propuesta `T1` generada por el MTP nativo de Qwen3.8-Flash-Next con los estados `h_MTP`, y a partir de ahí emite en un solo paso paralelo las posiciones `T2` a `T15` de un bloque de 16 tokens. El esquema de entrada es `A`, `T1` y 14 tokens MASK, lo que lo convierte en un drafter de horizonte completo por bloque en lugar de un predictor token a token.

El entrenamiento es una destilación propia del autor sobre el modelo base, partiendo de la versión anterior `vx-p6-ko-dmtp` con `block_size = 8`. El repositorio incluye dos vocabularios auxiliares, `qwen38fn_enko_vocab128k_ids.txt` (128K EN+KO) y `vocab64k_ko_en.txt` (64K KO+EN), que permiten al runtime seleccionar automáticamente una cabeza compacta según el modo de idioma. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla la función de pérdida ni el procedimiento de destilación más allá de la mención a "custom-distilled".

## Capacidades

- Decodificación especulativa en paralelo: propone hasta 15 tokens por bloque (posiciones `T2` a `T15`) a partir de la propuesta `T1`, que el modelo objetivo verifica en un único forward pass.
- Aceleración de throughput de muestreo (sampling) para Qwen3.8-Flash-Next en cargas bilingües coreano-inglés.
- Selección automática de cabeza compacta entre vocabulario de 128K (EN+KO) y 64K (KO+EN) según el modo de idioma configurado en el runtime.
- Co-localización en la misma GPU con zero-copy, o despliegue en una GPU auxiliar dedicada.
- Soporte de tensor paralelismo y expert paralelismo sobre NVLink, y Auto-TP sobre PCIe puro en AmpereXceed v0.3.0.
- Compatibilidad con las cuantizaciones `VX-P6-Uncensored-FITQ-*` (2,2 a 5,1 bpw) del modelo objetivo.
- No realiza generación autónoma, tool calling, visión ni razonamiento multi-paso por sí mismo: hereda las capacidades del modelo objetivo únicamente a través del mecanismo de verificación.

## Casos de uso

- Servicio de inferencia de Qwen3.8-Flash-Next con latencia reducida: el drafter propone bloques de hasta 16 tokens que el MoE de 125,7B verifica en un solo paso, lo que disminuye el número de forwards del modelo grande por token emitido.
- Despliegue bilingüe coreano-inglés en atención al cliente: la selección automática de vocabulario 128K o 64K permite ajustar la cabeza al idioma dominante de la conversación sin reconfigurar el servicio.
- Inferencia en una sola GPU con zero-copy: la co-localización del drafter (1,2 GB) junto al modelo cuantizado a 4,2 bpw evita el coste de transferencia entre dispositivos en entornos de una única tarjeta.
- Escalado multi-GPU en clústeres PCIe: el Auto-TP de AmpereXceed v0.3.0 permite repartir el modelo objetivo entre varias GPU sin NVLink manteniendo el drafter operativo.
- Generación de documentación técnica y código en coreano e inglés: se beneficia del aumento de throughput en tareas de generación larga donde el coste por token del modelo grande domina la latencia.
- Evaluación comparativa de estrategias de decodificación especulativa: sirve como referencia para medir la tasa de aceptación de bloques de 16 frente a drafters de bloque 8 en el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de aceptación (acceptance rate), speedup medido ni comparaciones cuantitativas con otros drafters.

## Requisitos de hardware

- VRAM del drafter: aproximadamente 1,2 GB en BF16, independientemente de la cuantización del modelo objetivo.
- VRAM total: la del modelo objetivo Qwen3.8-Flash-Next (125,7B MoE) más 1,2 GB para el drafter. A 4,2 bpw el modelo objetivo ronda los 66 GB de pesos, por lo que se requieren múltiples GPU de数据中心 o una configuración multi-GPU.
- GPU recomendadas: no disponibles de forma explícita; el runtime AmpereXceed sugiere compatibilidad con arquitecturas Ampere y posteriores (A100, H100). No se confirma soporte en GPU de consumo.
- GPU de consumo: no se especifica compatibilidad; el tamaño del modelo objetivo hace inviable un despliegue en una sola tarjeta de consumo.
- Opciones de despliegue: exclusivamente AmpereXceed v0.3.0 o superior mediante `vx serve` con `--drafter`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. No se publican cifras de speedup ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vx-p6-ko-dmtp-b16 | 616M (drafter) | no disponible | Decodificación especulativa DMTP B=16 para Qwen3.8-Flash-Next | qwen-community-1.0 | Hugging Face, runtime AmpereXceed |
| vx-p6-ko-dmtp | no disponible | no disponible | Drafter DMTP B=8, predecesor directo | qwen-community-1.0 | Hugging Face |
| Drafters EAGLE / Medusa genéricos | variable | no disponible | Decodificación especulativa para modelos transformer | variable | Amplia, múltiples runtimes |
| MTP nativo de Qwen3.8-Flash-Next | incluido en el modelo base | no disponible | Predicción multi-token integrada | qwen-community-1.0 | Incluido en el modelo base |

La comparación cuantitativa con drafters alternativos no está disponible en la información proporcionada. La ventaja declarada frente a `vx-p6-ko-dmtp` es la ampliación del bloque de 8 a 16 tokens, pero no se aportan métricas de tasa de aceptación ni de speedup que la cuantifiquen.

## Limitaciones y advertencias

- Dependencia total de AmpereXceed v0.3.0+: el drafter no funciona en vLLM, llama.cpp, Ollama, TGI ni en el stack estándar de Hugging Face Transformers.
- Acoplado a un modelo base concreto: solo es válido para Qwen3.8-Flash-Next (125,7B MoE) y consume estados ocultos de capas específicas (5, 15, 25, 35, 45), por lo que no es portable a otros modelos.
- Cobertura lingüística limitada a coreano e inglés; no se documenta comportamiento en castellano ni en otros idiomas.
- Licencia qwen-community-1.0: es necesario revisar el archivo LICENSE para confirmar las condiciones de uso comercial, redistribución y obligaciones de atribución.
- Riesgo de alucinación: el drafter no genera contenido de forma autónoma, pero una tasa de aceptación baja degrada el speedup y puede aumentar el coste computacional frente a la decodificación autoregresiva estándar.
- Sin métricas publicadas: no hay datos de acceptance rate, speedup ni latencia, lo que impide estimar la ganancia real en producción antes de desplegarlo.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, sin evidencia de validación por parte de la comunidad.
- Fecha de creación futura (2026-12-14) en los metadatos del Hub, lo que conviene verificar antes de integrarlo en un pipeline.
- El modelo objetivo se distribuye con la etiqueta "Uncensored" en sus cuantizaciones FITQ, lo que implica ausencia de filtros de seguridad y traslada al operador la responsabilidad sobre el contenido generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/vx-p6-ko-dmtp-b16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Drafter predecesor: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Repositorio del runtime AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
