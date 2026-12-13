# exalandru/Qwen4-35B-A3B-Dflash2-MLX-4bit

## Resumen

Qwen4-35B-A3B-Dflash2-MLX-4bit es una cuantización de 4 bits en formato MLX del drafter DFlash 2 de Inco AI para el modelo Qwen4-35B-A3B. No es un modelo generativo autónomo, sino un modelo auxiliar de decodificación especulativa: predice los siguientes 7 tokens de golpe para que el modelo objetivo (de 35B parámetros totales y 3B activos) los verifique en una sola pasada y conserve solo los que acepta. El resultado es una aceleración de la generación sin alterar ni una palabra de la salida final.

Lo desarrolla el usuario exalandru como adaptación para oMLX y mlx-vlm, partiendo del drafter original de Inco AI (incoai/Qwen4-35B-A3B-DFlash2), a su vez derivado del de RadixArk y reentrenado con datos de contexto largo. La revisión actual (2026-12-10) incorpora ese reentrenamiento y mantiene la licencia Apache 2.0.

Es relevante porque permite acelerar entre un 1,5x y un 1,7x la decodificación de un modelo grande en Apple Silicon sin coste en calidad, y con un peso de solo 405 MB que cabe junto al modelo objetivo. Su utilidad práctica depende de disponer de oMLX 0.8.6 o superior y de un Qwen4-35B-A3B compatible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Drafter de decodificación especulativa DFlash 2 para Qwen4-35B-A3B (transformer con proyecciones lineales y selector de candidatos) |
| Parámetros totales | 395.158.784 (aprox. 395M) |
| Parámetros activos | no aplica (no es MoE; el modelo objetivo sí es MoE 35B-A3B) |
| Longitud de contexto | no disponible (entrenado con datos de contexto largo según la model card; el ejemplo de referencia usa 124.776 tokens en el modelo objetivo) |
| Tipos de cuantización | Affine 4-bit, group size 64; codebooks del selector y normas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un drafter de especulación de 395M parámetros diseñado para proponer 7 tokens candidatos por paso, que el modelo objetivo Qwen4-35B-A3B valida en una única pasada. Internamente contiene 47 capas lineales (fc, atención q/k/v/o, MLP gate/up/down, proyecciones del kernel de convolución y proyección del selector), además de dos codebooks de selección de candidatos de 248.320 × 256 elementos que permanecen en BF16. La cuantización afecta solo a las capas lineales, lo que explica que el tamaño apenas varíe entre niveles de cuantización.

El entrenamiento parte del drafter de RadixArk, que Inco AI reentrenó con datos de contexto largo y publicó bajo Apache 2.0. El drafter se entrenó originalmente sobre Qwen4-35B-A3B base; al emparejarse con fine-tunes (como las variantes uncensored de exalandru) la tasa de aceptación puede ser inferior. La innovación técnica es la decodificación especulativa con verificación en una sola pasada, que garantiza salida idéntica a la del modelo objetivo.

## Capacidades

- Predicción especulativa de los siguientes 7 tokens para acelerar la decodificación del modelo objetivo.
- Verificación exacta: la salida final es idéntica a la del modelo objetivo sin especulación.
- Compatibilidad con cuantizaciones oQ4e, oQ5e, oQ6e y oQ8e (y sus equivalentes oQh) del modelo objetivo.
- Funcionamiento con prompts cortos y con prompts de contexto largo (probado con 124.776 tokens).
- Soporte de múltiples peticiones concurrentes (2 y 4 peticiones simultáneas).
- No genera texto por sí mismo: no tiene capacidades de razonamiento, código, matemáticas ni visión propias.

## Casos de uso

- Aceleración de inferencia local en Apple Silicon: se coloca junto al modelo Qwen4-35B-A3B en oMLX y reduce el tiempo de decodificación entre 1,5x y 1,7x con prompts cortos, manteniendo la salida idéntica.
- Revisión de código sobre repositorios grandes: con prompts de 125K tokens, la decodificación se acelera entre 1,34x y 1,54x, lo que resulta útil para tareas de code review de fuentes extensas.
- Servicio multiusuario ligero: con 2 peticiones concurrentes se obtiene una mejora de hasta 1,33x en el rendimiento agregado, adecuada para entornos de desarrollo compartidos.
- Sustitución del MTP integrado: en el modelo oQ4e, DFlash supera al MTP nativo tanto con una como con dos peticiones, por lo que es la opción recomendada cuando se usa esa cuantización.
- Prototipado de pipelines de generación con latencia ajustada: al no modificar la salida, permite validar aceleraciones sin reentrenar ni recalibrar el modelo objetivo.
- Despliegue en equipos con memoria limitada: sus 405 MB dejan margen para el modelo objetivo y la caché KV en configuraciones de 4 bits.

## Benchmarks y rendimiento

Datos de la model card, medidos en oMLX 0.8.6rc1 sobre un M3 Ultra, greedy, caché KV en affine 8-bit y PLE SSD offload activado. Cada cifra es la media de dos rondas en órdenes opuestos; la salida es idéntica en todas las configuraciones.

Una petición, prompts cortos (3 prompts de 512 tokens: código, explicación y matemáticas):

| Configuración | oQ8e | oQ4e |
|---|---:|---:|
| Sin especulación | 100 (1,0x) | 109 (1,0x) |
| MTP integrado | 155 (1,55x) | 167 (1,53x) |
| DFlash, drafter BF16 | 156 (1,56x) | 177 (1,62x) |
| DFlash, drafter 8-bit | 156 (1,56x) | 183 (1,68x) |
| DFlash, drafter 6-bit | 160 (1,60x) | 185 (1,70x) |
| DFlash, drafter 5-bit | 160 (1,60x) | 178 (1,63x) |
| DFlash, drafter 4-bit | 158 (1,58x) | 184 (1,68x) |
| DFlash, drafter BF16 de RadixArk | 154 (1,54x) | 182 (1,67x) |

Una petición, prompt de 125K tokens (code review en Swift, 1.024 tokens, solo decodificación):

| Configuración | oQ8e | oQ4e |
|---|---:|---:|
| Sin especulación | 70 (1,0x) | 75 (1,0x) |
| MTP integrado | 91 (1,30x) | 110 (1,47x) |
| DFlash, drafter BF16 | 95 (1,35x) | 110 (1,46x) |
| DFlash, drafter 8-bit | 96 (1,37x) | 114 (1,52x) |
| DFlash, drafter 6-bit | 96 (1,38x) | 115 (1,54x) |
| DFlash, drafter 5-bit | 96 (1,38x) | 113 (1,50x) |
| DFlash, drafter 4-bit | 94 (1,34x) | 113 (1,51x) |

Varias peticiones simultáneas (tokens/s agregados, 512 tokens cada una):

| Configuración | oQ8e, 2 | oQ8e, 4 | oQ4e, 2 | oQ4e, 4 |
|---|---:|---:|---:|---:|
| Sin especulación | 144 (1,00x) | 210 (1,00x) | 167 (1,00x) | 241 (1,00x) |
| MTP integrado | 173 (1,20x) | 210 (1,00x) | 189 (1,13x) | 235 (0,97x) |
| DFlash, drafter BF16 | 187 (1,30x) | 208 (0,99x) | 202 (1,21x) | 239 (0,99x) |
| DFlash, drafter 8-bit | 187 (1,30x) | 207 (0,99x) | 201 (1,20x) | 241 (1,00x) |
| DFlash, drafter 6-bit | 189 (1,31x) | 217 (1,03x) | 203 (1,22x) | 240 (1,00x) |
| DFlash, drafter 5-bit | 190 (1,33x) | 209 (1,00x) | 201 (1,20x) | 236 (0,98x) |
| DFlash, drafter 4-bit | 189 (1,31x) | 212 (1,01x) | 203 (1,21x) | 244 (1,01x) |

Conclusiones de la model card: DFlash es la opción más rápida sobre oQ4e y empata con el MTP integrado sobre oQ8e con una petición; con dos peticiones lidera en ambas. Con cuatro peticiones la GPU ya está saturada y ninguna especulación aporta ganancia. Las diferencias entre niveles de cuantización del drafter están dentro del ruido entre ejecuciones. Las ganancias dependen del prompt (matemáticas es donde más se nota).

## Requisitos de hardware

- VRAM/memoria unificada: 405 MB para el drafter en 4 bits (790 MB en BF16 original), adicionales al modelo objetivo.
- Hardware de referencia: Apple Silicon; las pruebas se hicieron en un M3 Ultra.
- No está pensado para GPU NVIDIA ni CUDA: el formato MLX solo funciona en Apple Silicon.
- Cabe ampliamente en cualquier Mac con memoria unificada suficiente para el modelo objetivo Qwen4-35B-A3B.
- Despliegue: oMLX 0.8.6 o superior (soporte DFlash2) y mlx-vlm. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Configuración: desactivar MTP en el modelo objetivo, activar DFlash, apuntar al directorio del drafter y dejar la cuantización del drafter desactivada (ya viene cuantizado).
- Throughput: ver tablas de benchmarks (hasta 1,70x con prompts cortos en oQ4e; 1,54x con prompt de 125K tokens; 1,33x con 2 peticiones concurrentes).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad | Aceleración |
|---|---|---|---:|---|---|---|
| Este modelo (DFlash 2 MLX 4-bit) | Drafter especulativo | 395M | no disponible | Apache 2.0 | Hugging Face (MLX) | 1,34x–1,70x |
| MTP integrado en Qwen4-35B-A3B | Mecanismo interno | no aplica | el del modelo objetivo | Apache 2.0 | Integrado en el modelo | 1,30x–1,55x |
| Drafter BF16 de RadixArk | Drafter especulativo | no disponible | no disponible | Apache 2.0 | Hugging Face | 1,34x–1,67x |
| Splash (Inco AI) | Motor con drafter propio | no disponible | no disponible | no disponible | Repositorio de Inco AI | no disponible |

## Limitaciones y advertencias

- No es un modelo generativo: sin el modelo objetivo Qwen4-35B-A3B no produce texto útil.
- Solo funciona en Apple Silicon con MLX; no hay soporte para CUDA ni para motores como vLLM o llama.cpp.
- Requiere oMLX 0.8.6 o superior; versiones anteriores no soportan DFlash2.
- Solo se puede usar un método de especulación a la vez: hay que desactivar MTP antes de activar DFlash.
- La tasa de aceptación puede bajar al emparejarse con fine-tunes (por ejemplo, variantes uncensored) en lugar del Qwen4-35B-A3B original.
- Las ganancias dependen del prompt y del número de peticiones concurrentes; con 4 peticiones simultáneas la mejora es prácticamente nula.
- Las diferencias entre niveles de cuantización del drafter (4, 5, 6, 8 bits) están dentro del ruido de ejecución.
- El entrenamiento con contexto largo de Inco AI no mostró mejora en el prompt de code review de 125K tokens probado.
- No se dispone de información sobre sesgos, alucinación o cobertura de idiomas del drafter; esas propiedades dependen del modelo objetivo.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo objetivo y de los fine-tunes asociados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exalandru/Qwen4-35B-A3B-Dflash2-MLX-4bit
- Modelo base: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Drafter original de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- oMLX: https://github.com/jundot/omlx
- Splash (Inco AI): https://github.com/incoai/splash
- Modelo objetivo oQ4e: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Modelo objetivo oQ5e: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5e-mtp
- Modelo objetivo oQ6e: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6e-mtp
- Modelo objetivo oQ8e: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8e-mtp
