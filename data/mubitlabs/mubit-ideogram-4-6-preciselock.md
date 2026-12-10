# MubitLabs/Mubit-Ideogram-4.6-PreciseLock

## Resumen

Mubit-Ideogram-4.6-PreciseLock es un adaptador de edición de imagen desarrollado por MubitLabs que se acopla al modelo base `ideogram-ai/Ideogram-4.6-dev`. No se trata de un modelo generativo completo, sino de un SkillBank de 32,35 MiB que aplica un parche en forma cerrada sobre el transformer de difusión (DiT) del modelo base para reducir la deriva acumulada en cadenas de edición secuencial de imagen. El problema que aborda es concreto: cuando se aplican diez ediciones consecutivas sobre una misma imagen, los elementos que no deberían cambiar (el "ancla" o región no editada) se degradan progresivamente, perdiendo identidad visual y coherencia.

La propuesta técnica es un ajuste mecanístico basado en un diagnóstico por capas del DiT de 34 bloques single-stream de Ideogram 4.6. Los autores identificaron dos zonas de fallo (capas L20–L25 y L26–L33) donde la atención a la referencia colapsa y la deriva del ancla se dispara, y resolvieron un parche de subespacio nulo en 2,4 segundos sin entrenamiento por gradiente y sin congelar las ediciones solicitadas.

Es relevante porque demuestra que es posible mitigar la deriva multi-paso en modelos de difusión mediante intervenciones quirúrgicas sobre los pesos, con un coste de latencia declarado de +0,003 s, en lugar de recurrir a fine-tuning completo o a mecanismos de congelación de edición que degradan la fidelidad de los cambios pedidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador de subespacio nulo sobre DiT single-stream de 34 bloques (modelo base: Ideogram 4.6-dev, flow matching) |
| Parámetros totales | No disponible (el adaptador pesa 32,35 MiB; los pesos del base no se redistribuyen) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (evaluado en BF16, 12 pasos) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (solo el adaptador; el modelo base requiere la Ideogram 4.6 Non-Commercial License) |
| Formato de pesos | safetensors (`preciselock_skillbank.safetensors`) |

## Arquitectura y entrenamiento

El adaptador opera sobre el transformer de difusión de Ideogram 4.6-dev, un DiT single-stream de 34 bloques. La intervención se compone de dos parches de subespacio nulo calculados en forma cerrada: (1) anclaje de identidad en la proyección V de la atención (`attention.qkv.v_slice` / `attention.to_v`) en las capas L18–L33 (16 capas, rango 64, `gv=0.22`), que refuerza el transporte de identidad de los tokens de referencia hacia los bloques tardíos; y (2) cancelación de deriva en la zona L20–L25 (6 capas, rango 48, `go=0.20`, `gw=0.20`) sobre `attention.o` (`attention.to_out[0]`) y `feed_forward.w2`, que ataca directamente el pico de deriva del ancla no editada.

No hay entrenamiento por gradiente ni fine-tuning: el parche se resuelve en 2,4 s. El diagnóstico previo se realizó mediante sondas por capa de atención y estados ocultos (`layerwise_diagnostic_base` / `layerwise_diagnostic_mubit`), que revelaron dos zonas de fallo: en L20–L25 el ancla no editada deriva más rápido que el centro editado (ratio de deriva ancla/centro de 1,109, pico 1,190 en L25), y en L26–L33 se produce un colapso de la atención a la referencia (mínimo 0,0147 en L28). Las actualizaciones se proyectan ortogonales a las activaciones de los tokens de edición solicitados, lo que explica que no se congele la edición.

## Capacidades

- Edición de imagen secuencial multi-paso (image-to-image) sobre el modelo base Ideogram 4.6-dev.
- Reducción de deriva del ancla no editada en cadenas de hasta 10 ediciones acumuladas a 1024×1024.
- Preservación de la identidad del sujeto (CLIP de identidad de 0,7759 a 0,8052 en el paso 5).
- Mantenimiento de la región fuera de máscara (Outside-Mask SSIM) en todos los pasos de la cadena.
- Conservación de la dirección de edición solicitada (CLIP direccional ligeramente superior al base: 0,1871 frente a 0,1862 en media).
- Inferencia en BF16 a 12 pasos de muestreo.
- No se documentan capacidades de tool calling, agentes, razonamiento textual, visión general ni audio; el adaptador es específico de edición de imagen.

## Casos de uso

- Edición iterativa de retratos editoriales: aplicar sucesivos ajustes de estilo (iluminación, vestuario, fondo) sobre un retrato manteniendo la identidad facial del sujeto, gracias a la reducción del 77,5 % de deriva del ancla en el paso 5.
- Retoque de producto en mesa de estudio: cadenas de edición sobre fotografía de producto de lujo donde el envase y la etiqueta deben permanecer inalterados mientras cambian fondo y atrezzo; el Outside-Mask SSIM de 0,9119 de media protege las zonas no editadas.
- Diseño gráfico de carteles suizos: iteraciones sucesivas sobre tipografía y composición preservando los elementos gráficos fijos, con ventaja en los 10 pasos de la cadena.
- Interiorismo escandinavo: modificar mobiliario y decoración de un salón en varias pasadas sin que la estructura de la habitación (paredes, ventanas, suelo) se degrade.
- Pipelines de postproducción por lotes: integrar el adaptador en flujos automatizados de edición secuencial donde la latencia añadida es despreciable (+0,003 s) y se requiere consistencia entre pasos.
- Evaluación de robustez de modelos de edición: usar el adaptador como referencia para medir deriva acumulada en cadenas largas y comparar variantes del modelo base.
- Prototipado de herramientas de edición asistida: construir interfaces donde el usuario aplica múltiples cambios encadenados y necesita que el resultado permanezca fiel a la imagen original en las regiones no tocadas.

## Benchmarks y rendimiento

Evaluación sobre 4 cadenas no vistas de 10 pasos (40 ediciones acumuladas por modelo, 1024×1024, 12 pasos BF16, semillas idénticas, `snapback=OFF`).

| Métrica | Base Ideogram-4.6-dev | Mubit PreciseLock | Variación |
|---|---|---|---|
| Anchor LPIPS paso 5 ↓ | 0,0797 | 0,0179 | -77,5 % (4,44×) |
| Anchor SSIM paso 5 ↑ | 0,9817 | 0,9903 | +0,0086 |
| CLIP identidad sujeto paso 5 ↑ | 0,7759 | 0,8052 | +0,0293 |
| Anchor LPIPS paso 9 ↓ | 0,3144 | 0,1560 | -50,4 % (2,02×) |
| Anchor SSIM paso 9 ↑ | 0,8718 | 0,9138 | +0,0420 |
| Outside-Mask SSIM paso 9 ↑ | 0,7859 | 0,8391 | +0,0532 |
| Outside-Mask SSIM media 10 pasos ↑ | 0,8935 | 0,9119 | +0,0184 |
| Anchor LPIPS media 10 pasos ↓ | 0,1482 | 0,0816 | -44,9 % |
| CLIP direccional media ↑ | 0,1862 | 0,1871 | +0,0009 |
| CLIP objetivo media | 0,2265 | 0,2252 | -0,0013 |
| Deriva oculta del ancla en capas tardías paso 6 ↓ | 0,06528 | 0,05614 | -14,0 % |

Victorias en Outside-Mask SSIM en 10 de 10 pasos (paso 1 a paso 10). No se publican resultados en benchmarks estándar de generación (FID, CLIP score global, etc.) más allá de las métricas de deriva descritas.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador de forma aislada; depende del modelo base Ideogram 4.6-dev, que no documenta requisitos en la información proporcionada.
- GPU recomendadas: no disponible. La evaluación se realizó en BF16 a 1024×1024 y 12 pasos, lo que sugiere GPUs de datacenter o consumer de gama alta, pero no se especifican modelos concretos.
- ¿Cabe en GPU consumer? No disponible.
- Opciones de despliegue: librería `diffusers` (pipeline image-to-image). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un adaptador de difusión.
- Latencia: delta de +0,003 s por invocación declarado por el autor; el tiempo de resolución del parche es de 2,4 s (una sola vez).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mubit-Ideogram-4.6-PreciseLock | Adaptador de edición sobre DiT | 32,35 MiB (adaptador) | No disponible | Subespacio nulo, deriva multi-paso | Apache-2.0 (adaptador) | Hugging Face |
| Ideogram-4.6-dev (base) | Modelo de difusión image-to-image | No disponible | No disponible | Flow matching, DiT single-stream 34 bloques | Non-Commercial | Hugging Face |
| Alternativas de edición multi-paso | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros adaptadores o modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El adaptador no redistribuye los pesos del modelo base; ejecutar inferencia exige descargar `ideogram-ai/Ideogram-4.6-dev` bajo su licencia no comercial, lo que restringe el uso comercial del conjunto aunque el adaptador sea Apache-2.0.
- Las métricas se limitan a 4 cadenas de edición y 10 pasos; no se documenta comportamiento en cadenas más largas, otras resoluciones o dominios distintos a los evaluados (retrato editorial, producto, cartel, interior).
- No se publican datos sobre sesgos, alucinación visual ni comportamiento multilingüe del modelo base.
- El adaptador está acoplado a la arquitectura específica de Ideogram 4.6-dev (34 bloques, nombres de módulos `attention.qkv.v_slice`, `attention.to_v`, `attention.o`, `feed_forward.w2`); no es portable a otros DiT sin rediseño.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, sin validación independiente de terceros.
- El autor declara `snapback=OFF` en todas las evaluaciones; no se documenta el comportamiento con mecanismos de snapback activados.
- No se especifican requisitos de hardware ni cuantizaciones soportadas, lo que dificulta planificar el despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Ideogram-4.6-PreciseLock
- Modelo base: https://huggingface.co/ideogram-ai/Ideogram-4.6-dev
- Licencia del modelo base (Non-Commercial): https://huggingface.co/ideogram-ai/Ideogram-4.6-dev/blob/main/model_licenses/LICENSE-IDEOGRAM-4-6-NON-COMMERCIAL
- Métricas de evaluación: `results/exp_i4_precise_lock.json` (en el repositorio)
- Rejilla visual de resultados: `assets/exp_i4_10step_drift_grid.png` (en el repositorio)
