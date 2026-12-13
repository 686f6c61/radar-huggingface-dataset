# exa-quants/Qwen4-35B-A3B-Dflash2-MLX-5bit

## Resumen

Qwen4-35B-A3B-Dflash2-MLX-5bit es la cuantización a 5 bits en formato MLX del drafter DFlash 2 de Inco AI para el modelo Qwen4-35B-A3B. No es un modelo generativo autónomo, sino un modelo auxiliar de decodificación especulativa: predice los siguientes 7 tokens de golpe y el modelo objetivo grande los verifica en una sola pasada, conservando únicamente los que acepta. El resultado es una aceleración de la inferencia sin alterar la salida final, que es idéntica a la del modelo grande ejecutado sin especulación.

El modelo lo publica el usuario exa-quants como adaptación optimizada para oMLX y mlx-vlm sobre Apple silicon, partiendo del drafter original de Inco AI (incoai/Qwen4-35B-A3B-DFlash2), a su vez fine-tune del de RadixArk. Está pensado para emparejarse con las cuantizaciones oQ4e, oQ5e, oQ6e y oQ8e del modelo objetivo Qwen4-35B-A3B, y requiere oMLX 0.8.6 o superior para funcionar.

Su relevancia es práctica: en un M3 Ultra, con prompts cortos, DFlash con este drafter de 5 bits alcanza hasta 1,60x de velocidad en decodificación sobre el oQ8e y 1,63x sobre el oQ4e, con ganancias sostenidas en prompts largos de 125K tokens (1,38x y 1,50x respectivamente). El checkpoint ocupa 438 MB en 5 bits afín con grupo de 64, frente a los 790 MB del original en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificación especulativa (DFlash 2) con selector de candidatos y codebooks; 47 capas lineales |
| Parametros totales | 395.158.784 (según safetensors) |
| Parametros activos | no disponible (no es MoE; el "A3B" corresponde al modelo objetivo) |
| Longitud de contexto | no disponible de forma explícita; validado en pruebas con prompts de 124.776 tokens |
| Tipos de cuantizacion | Afín 5 bits, grupo de 64 (capas lineales); codebooks y normas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El drafter es un modelo pequeño de especulación que predice hasta 7 tokens por paso. Incorpora un mecanismo de selección de candidatos con dos codebooks de 248.320 × 256 entradas que se mantienen en BF16 (254 MB), mientras que las 47 capas lineales (fc, atención q/k/v/o, MLP gate/up/down, proyecciones del kernel de convolución y proyección del selector) se almacenan en 5 bits afín con grupo de 64. Esta estructura explica que el tamaño total apenas varíe entre niveles de cuantización.

El modelo base de Inco AI (revisión c5a91526) es un fine-tune del drafter de RadixArk, reentrenado sobre datos de contexto largo y publicado bajo Apache 2.0. La model card indica que fue entrenado sobre el Qwen4-35B-A3B original, por lo que su tasa de aceptación con fine-tunes del modelo objetivo puede ser inferior. No se detalla el volumen de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Decodificación especulativa: predice 7 tokens por paso para que el modelo objetivo los verifique en una única pasada.
- Aceleración de inferencia sin alterar la salida: la model card afirma que las respuestas son idénticas a las del modelo objetivo sin especulación.
- Compatibilidad con cuantizaciones oQ4e, oQ5e, oQ6e y oQ8e del objetivo Qwen4-35B-A3B, así como sus equivalentes oQh.
- Funcionamiento en contexto largo: validado con prompts de 124.776 tokens en pruebas de velocidad.
- Integración con oMLX (0.8.6 o superior) y mlx-vlm.
- No soporta tool calling, agentes ni generación autónoma: es exclusivamente un componente auxiliar de aceleración.

## Casos de uso

- Aceleración de asistentes de código en local sobre Apple silicon: emparejado con el oQ5e u oQ8e del objetivo, reduce el tiempo de decodificación de respuestas de 512 tokens hasta en un 60 % en prompts cortos, manteniendo exactamente la misma salida.
- Revisión de repositorios grandes: con prompts de 125K tokens (por ejemplo, fuentes Swift seguidas de una petición de revisión), DFlash mantiene ganancias de 1,38x a 1,50x en decodificación, lo que hace viable procesar bases de código extensas en una sola ventana.
- Despliegue de inferencia interactiva en Mac Studio o MacBook con M-series: el drafter de 438 MB se carga junto al objetivo y aporta velocidad sin requerir hardware adicional.
- Servicio multiusuario ligero: con 2 peticiones simultáneas, DFlash lidera con 1,33x sobre el oQ8e y 1,20x sobre el oQ4e; útil en entornos de equipo reducido donde el objetivo ya está cargado.
- Sustitución del MTP integrado: en oMLX solo se ejecuta un método de especulación a la vez, y DFlash iguala o supera al MTP integrado en el oQ8e y lo supera claramente en el oQ4e, por lo que es la opción recomendada cuando se usa esa cuantización.
- Evaluación y benchmarking de decodificación especulativa: al ser una cuantización precalculada del drafter, permite reproducir experimentos de aceptación y throughput sin tener que cuantizar en tiempo de carga.

## Benchmarks y rendimiento

Datos de la model card medidos en oMLX 0.8.6rc1 sobre M3 Ultra, greedy, caché KV en 8 bits afín y PLE SSD offload activado. Prompts cortos: 3 prompts (código, explicación, matemáticas) de 512 tokens. Prompt largo: revisión de código de 124.776 tokens, 1.024 tokens de salida, solo velocidad de decodificación.

| Configuración | oQ8e, cortos | oQ4e, cortos | oQ8e, 125K | oQ4e, 125K |
|---|---:|---:|---:|---:|
| Sin especulación | 100 (1,0x) | 109 (1,0x) | 70 (1,0x) | 75 (1,0x) |
| MTP integrado | 155 (1,55x) | 167 (1,53x) | 91 (1,30x) | 110 (1,47x) |
| DFlash, drafter BF16 | 156 (1,56x) | 177 (1,62x) | 95 (1,35x) | 110 (1,46x) |
| DFlash, drafter 8 bits | 156 (1,56x) | 183 (1,68x) | 96 (1,37x) | 114 (1,52x) |
| DFlash, drafter 6 bits | 160 (1,60x) | 185 (1,70x) | 96 (1,38x) | 115 (1,54x) |
| DFlash, drafter 5 bits | 160 (1,60x) | 178 (1,63x) | 96 (1,38x) | 113 (1,50x) |
| DFlash, drafter 4 bits | 158 (1,58x) | 184 (1,68x) | 94 (1,34x) | 113 (1,51x) |

Varias peticiones simultáneas (tok/s combinados, 512 tokens cada una):

| Configuración | oQ8e, 2 pet. | oQ8e, 4 pet. | oQ4e, 2 pet. | oQ4e, 4 pet. |
|---|---:|---:|---:|---:|
| Sin especulación | 144 (1,00x) | 210 (1,00x) | 167 (1,00x) | 241 (1,00x) |
| MTP integrado | 173 (1,20x) | 210 (1,00x) | 189 (1,13x) | 235 (0,97x) |
| DFlash, drafter 5 bits | 190 (1,33x) | 209 (1,00x) | 201 (1,20x) | 236 (0,98x) |
| DFlash, drafter 6 bits | 189 (1,31x) | 217 (1,03x) | 203 (1,22x) | 240 (1,00x) |

Las diferencias entre niveles de cuantización del drafter quedan dentro del ruido entre ejecuciones. Con cuatro peticiones simultáneas la GPU ya está saturada y ningún método de especulación aporta ganancia. Las mejoras dependen del prompt, siendo matemáticas donde más se nota.

## Requisitos de hardware

- VRAM/espacio: 438 MB para el drafter en 5 bits (frente a 790 MB en BF16), más el modelo objetivo Qwen4-35B-A3B completo.
- GPU: probado en Apple M3 Ultra; requiere Apple silicon con MLX. No está pensado para GPU NVIDIA.
- GPU de consumo: no aplica en el sentido habitual; el hardware objetivo es Apple silicon (M1/M2/M3/M4), no tarjetas gráficas dedicadas.
- Despliegue: oMLX 0.8.6 o superior (soporte DFlash2) y mlx-vlm. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que no ejecutan MLX.
- Configuración: desactivar MTP en el modelo objetivo (oMLX ejecuta un solo método de especulación a la vez), activar DFlash y apuntar el drafter a esta carpeta; dejar la cuantización del drafter desactivada porque el checkpoint ya viene cuantizado.
- Rendimiento: hasta 1,60x en decodificación con prompts cortos sobre oQ8e y 1,63x sobre oQ4e; 1,38x y 1,50x con prompts de 125K tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Cuantización | Licencia | Uso |
|---|---|---|---|---|---|
| exa-quants/Qwen4-35B-A3B-Dflash2-MLX-5bit | 395 M | MLX safetensors | 5 bits afín, grupo 64 | Apache 2.0 | Drafter para oMLX |
| incoai/Qwen4-35B-A3B-DFlash2 | no disponible | safetensors | BF16 | Apache 2.0 | Drafter original de Inco AI |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | safetensors | BF16 | no disponible | Drafter previo, base del reentrenamiento |
| MTP integrado en oMLX | no disponible | integrado en el objetivo | n/a | n/a | Especulación nativa del objetivo |

La comparativa relevante es funcional: DFlash con este drafter supera al MTP integrado en el oQ8e con prompts cortos (1,60x frente a 1,55x) y lo iguala en prompts largos, mientras que en el oQ4e la ventaja es más clara (1,63x frente a 1,53x). El drafter de Inco AI y el de RadixArk rinden igual en las pruebas, sin que el entrenamiento en contexto largo de Inco se refleje en el prompt de revisión de código.

## Limitaciones y advertencias

- No es un modelo generativo: no produce respuestas por sí mismo, solo acelera al objetivo. No debe evaluarse con benchmarks de calidad tipo MMLU o HumanEval.
- La tasa de aceptación puede ser menor cuando se empareja con fine-tunes del objetivo (por ejemplo, las variantes uncensored) en lugar del Qwen4-35B-A3B original.
- Solo funciona en el ecosistema MLX (oMLX y mlx-vlm); no es utilizable en vLLM, llama.cpp, Ollama ni TGI.
- Requiere oMLX 0.8.6 o superior; versiones anteriores no soportan DFlash2.
- Hay que desactivar MTP en el objetivo: oMLX solo ejecuta un método de especulación a la vez.
- Las ganancias de velocidad dependen del prompt y del número de peticiones concurrentes; con cuatro peticiones simultáneas la ganancia es nula.
- Las diferencias entre niveles de cuantización del drafter (4 a 8 bits) están dentro del ruido de ejecución, por lo que no hay motivo técnico para preferir uno sobre otro salvo el tamaño.
- No se dispone de información sobre sesgos, idiomas soportados ni datos de entrenamiento detallados del drafter.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo objetivo con el que se empareja.

## Enlaces

- Hugging Face: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Dflash2-MLX-5bit
- Modelo base: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Drafter previo de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Cuantización oQ5e del objetivo: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ5e-mtp
- Cuantización oQ8e del objetivo: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ8e-mtp
- Cuantización oQ6e del objetivo: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ6e-mtp
- Cuantización oQ4e del objetivo: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- oMLX: https://github.com/jundot/omlx
- Motor Splash de Inco AI: https://github.com/incoai/splash
