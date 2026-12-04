# austindixson/Inkling-2-Mini-ToolCall-Cartridge

## Resumen

Inkling-2-Mini-ToolCall-Cartridge es un adaptador de tipo "skill cartridge" para el modelo thinkingmachines/Inkling-2-Mini, publicado por el usuario austindixson en Hugging Face. No es un fine-tune ni una copia adicional del modelo, sino una máscara dispersa (packed keep-mask) que se aplica sobre las filas pares de las puertas MoE (gate_up_proj) de las 24 capas del modelo base, en los 64 expertos con mayor ruteo en ToolAlpaca por capa. El objetivo es activar de forma conmutable (apply/eject) una habilidad concreta de tool calling sin alterar los pesos en disco y con restauración bit-exacta.

El artefacto pesa 27.989.502 bytes y desactiva 13.217.851 pesos de puertas MoE de fila par, lo que representa un 0,3242% del subconjunto enmascarado. Sobre un build MLX de 4 bits, la puntuación en el conjunto de test retenido ToolAlpaca (97 ítems) pasa de 32/97 (33,0%) a 66/97 (68,0%), un incremento de 35,1 puntos (2,06x), con un test de McNemar de dos colas p = 1,0768e-9. El coste en tareas generales es de -0,24 puntos de media sobre 4.439 preguntas.

La relevancia actual reside en su enfoque: demuestra que es posible conmutar una habilidad de tool calling en un MoE mediante una máscara dispersa de bajo coste (97,69 MB de RAM persistente en la ruta Sparse-XOR), sin reentrenar y con reversibilidad exacta. Está orientado a Apple Silicon (MLX), con kernels Metal fusionados y un runtime DFlash2 opcionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de máscara dispersa sobre MoE (modelo base: Inkling-2-Mini, transformer MoE con 24 capas) |
| Parametros totales | No disponible (el adaptador no es un modelo completo; el base es thinkingmachines/Inkling-2-Mini) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El cartucho se mide sobre un build MLX de 4 bits (austindixson/Inkling-2-Mini-MLX-4bit); el cartucho en sí no es una cuantización |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | INKCART1 ([magic][JSON header][zlib-compressed little-endian packed keep bits]); pesos del base en MLX 4-bit |

## Arquitectura y entrenamiento

El cartucho no entrena pesos: escribe una keep-mask empaquetada sobre las filas pares `[:, 0::2, :]` de `model.model.language_model.layers.{0..23}.mlp.experts.gate_up_proj`, limitada a los 64 expertos con mayor ruteo en ToolAlpaca por capa. Las filas impares (up_proj) no se tocan. El formato INKCART1 contiene un magic, una cabecera JSON y los bits de keep empaquetados y comprimidos con zlib. El modo recomendado es `nearest_zero`.

La ruta de bajo consumo en Apple Silicon es un dial Sparse-XOR que almacena solo las 12.211.000 palabras uint32 modificadas (97,69 MB de RAM persistente). Aplicar la máscara XOR conmuta base → enmascarado y aplicarla de nuevo restaura el estado base de forma bit-exacta, gracias a la involución (w ⊕ d) ⊕ d = w. Existe también una ruta densa de pointer-swap que requiere unos 7,59 GiB de RAM adicionales y es más rápida de conmutar tras un precompute único. El cartucho se seleccionó con un split de desarrollo de 100 ítems (seed 42); el paso 400 empató con el 300 a 43/100 y se eligió por menor loss y generaciones más cortas.

## Capacidades

- Conmutación de habilidad de tool calling sobre el modelo base Inkling-2-Mini, con apply/eject reversible y restauración bit-exacta.
- Reducción de trazas de razonamiento: de 97/97 a 0/97 en el conjunto evaluado, con caída de tokens generados de 235,7 a 85,1 de media.
- Generación de texto (pipeline text-generation) heredada del modelo base.
- Soporte de tool calling / function calling mejorado en el conjunto ToolAlpaca.
- Compatible con carga estándar de mlx-lm sobre los pesos de 4 bits; los kernels fusionados son opcionales.
- Idiomas: inglés exclusivamente.

## Casos de uso

- Evaluación de agentes de tool calling en local: permite comparar el comportamiento del modelo base con y sin la habilidad activada mediante apply/eject, sin duplicar pesos ni reentrenar.
- Desarrollo en Apple Silicon: integrable en flujos MLX sobre M3 Max, con conmutación en torno a 390 ms y restauración exacta, útil para alternar entre tareas generales y tool calling en una misma sesión.
- Investigación en interpretabilidad de MoE: la máscara sobre filas pares de gate_up_proj permite estudiar qué expertos contribuyen a la habilidad de tool calling con un coste de memoria de 97,69 MB.
- Prototipado de asistentes con llamadas a funciones en entornos de escritorio Mac, usando la ruta Sparse-XOR de bajo consumo.
- Benchmarking reproducible: el conjunto idanshen/toolalpaca_eval (97 ítems) y el scorer fijado permiten replicar la comparación base vs. cartucho.
- Experimentación con conmutación de habilidades (skill toggling) en pipelines de investigación, aprovechando el formato INKCART1 y las rutas de apply/eject documentadas.

## Benchmarks y rendimiento

| Condición | Puntuación | Porcentaje |
|---|---:|---:|
| Baseline sin máscara (mlx-4bit-g32, none) | 32/97 | 33,0% |
| Cartucho step400 (nearest_zero) | 66/97 | 68,0% |
| Cartucho step400 (requant) | 66/97 | 68,0% |
| Inkling nativo 21 nov, none | 36/97 | 37,1% |
| Flash 21 nov | 41/97 | 42,3% |

| Métrica | Base | Cartucho step400 nearest_zero |
|---|---:|---:|
| KL forward exacta (base ∥ masked), 48×1024 | 0,000000 | 0,004362 |
| Acuerdo top-1 siguiente token, 48×1024 | 100,00% | 97,15% |
| WikiText-2 PPL, 48×1024 (49.104 tok) | 7,8585 | 7,8562 |
| WikiText-2 PPL, 32×2048 (65.504 tok) | 7,0926 | 7,0940 |
| HellaSwag acc_norm (1.000 de 10.042) | 76,30% | 76,10% (−0,20) |
| MMLU acc (1.000 de 14.042) | 76,10% | 75,70% (−0,40) |
| ARC-Challenge acc (1.172) | 63,82% | 63,23% (−0,60) |
| WinoGrande acc (1.267) | 72,61% | 72,85% (+0,24) |

Datos adicionales: en la tabla pareada, ambos correctos 31, ganados 35, perdidos 1 (ítem 73, searchHolidays), ambos incorrectos 30. Bajo `plain_skip_special` sin eliminar bloques de razonamiento, el baseline es 30/97 y el cartucho 66/97. El test de McNemar de dos colas sobre 35 ganancias y 1 pérdida da p = 1,0768e-9.

## Requisitos de hardware

- RAM persistente del dial Sparse-XOR: 97,69 MB (12.211.000 palabras uint32).
- Ruta densa de pointer-swap: unos 7,59 GiB de RAM adicionales.
- Entorno de referencia: Apple Silicon M3 Max con 128 GB; apply 391,33 ms y eject 387,36 ms (mediana en caliente); precompute en frío de unos 6 s.
- GPU: orientado a Apple Silicon; no se documentan requisitos para GPU NVIDIA.
- Despliegue: librería mlx / mlx-lm; kernels Metal fusionados y runtime DFlash2 opcionales (austindixson/Inkling-2-Mini-Neon-Kernels).
- Throughput y latencia de generación: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | ToolAlpaca (97) | Licencia |
|---|---|---|---:|---|
| Inkling-2-Mini + cartucho step400 | Adaptador de máscara sobre MoE | No disponible | 66/97 (68,0%) | Apache-2.0 |
| Inkling-2-Mini base (MLX 4-bit) | MoE | No disponible | 32/97 (33,0%) | Apache-2.0 |
| Inkling nativo 21 nov | MoE | No disponible | 36/97 (37,1%) | No disponible |
| Flash 21 nov | No disponible | No disponible | 41/97 (42,3%) | No disponible |

No se dispone de comparación con modelos de la misma categoría fuera del ecosistema Inkling en la información proporcionada.

## Limitaciones y advertencias

- Es un derivado no oficial; la autoría del modelo base corresponde a thinkingmachines.
- Solo soporta inglés.
- El cartucho está medido sobre un build MLX de 4 bits concreto; su comportamiento en otras cuantizaciones no está documentado.
- El modo `nearest_zero` y `requant` dan resultados idénticos en ToolAlpaca, pero el resto de modos no se detalla.
- Coste medido en tareas generales: −0,24 puntos de media sobre 4.439 preguntas; caídas en HellaSwag (−0,20), MMLU (−0,40) y ARC-Challenge (−0,60).
- Pérdida de trazas de razonamiento (97/97 a 0/97) y reducción de tokens generados; puede afectar a tareas que se beneficien de cadena de pensamiento.
- Riesgo de alucinación inherente al modelo base; no se documentan sesgos específicos.
- La caché de pesos de kernels fusionados no contiene gate_up_proj; apply/eject limpian las closures de decodificación compiladas.
- El checkpoint se seleccionó con un split de desarrollo de 100 ítems, lo que limita la robustez estadística de esa elección.
- Licencia Apache-2.0, igual que el modelo base; verificar compatibilidad con el uso comercial previsto.

## Enlaces

- Hugging Face del cartucho: https://huggingface.co/austindixson/Inkling-2-Mini-ToolCall-Cartridge
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pesos MLX 4-bit: https://huggingface.co/austindixson/Inkling-2-Mini-MLX-4bit
- Kernels Metal y runtime DFlash2: https://huggingface.co/austindixson/Inkling-2-Mini-Neon-Kernels
- Conjunto de evaluación: https://huggingface.co/datasets/idanshen/toolalpaca_eval
- Scorer fijado: https://huggingface.co/idanshen/Self-Distillation (commit d77573212fa0a3ae2eeb64b9b44db1c251f75e3e)
