# alexLam03/LFM3-1.7B-DSpark-MLX-6bit

## Resumen

LFM3-1.7B-DSpark-MLX-6bit es una cuantizacion a 6 bits en formato MLX del modelo borrador (draft model) LFM3-1.7B-DSpark de Liquid AI, publicada por el usuario alexLam03. No es un modelo autonomo: se trata de un drafter de 266 MB pensado para acelerar la inferencia de LFM3-1.7B mediante decodificacion especulativa en Apple Silicon. El modelo borrador propone hasta 9 tokens por pasada y el modelo objetivo (LFM3-1.7B) los verifica todos de golpe; los tokens rechazados se descartan, de modo que el borrador afecta a la velocidad pero no al texto generado.

El paquete es relevante porque permite obtener hasta 2,7 veces mas velocidad que ejecutando LFM3-1.7B solo, con un coste de memoria adicional minimo (unos 266 MB) y una tasa de aceptacion muy cercana a la version BF16 original. Segun la model card, Liquid AI recomienda DSpark para dispositivos con menos computo, como los chips Apple M4, mientras que para chips mas nuevos existe la variante DFlash2.

La ficha se centra en el artefacto cuantizado en MLX; los datos de arquitectura interna del drafter y del modelo objetivo no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador (draft model) para decodificacion especulativa; arquitectura interna no disponible |
| Parametros totales | No disponible (el recuento de parametros no se ha verificado; no se debe inferir del tamano del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits (formato MLX); existen variantes de 8, 6 y 4 bits del mismo borrador |
| Idiomas soportados | No disponible |
| Licencia | other / lfm1.0 |
| Formato de pesos | safetensors (libreria mlx) |

Datos adicionales del artefacto: tamano del repo 0,3 GB (los pesos del drafter ocupan 266 MB segun la model card); pipeline text-generation; modelo base LiquidAI/LFM3-1.7B-DSpark (relacion: quantized); descargas 81; likes 0; creado el 2026-12-22.

## Arquitectura y entrenamiento

El artefacto es un modelo borrador disenado para decodificacion especulativa: en cada pasada propone hasta 9 tokens y el modelo objetivo LFM3-1.7B los verifica simultaneamente. Los tokens rechazados se descartan, por lo que el drafter no altera la distribucion de salida del modelo objetivo en decodificacion greedy, salvo en empates o casi empates de logits (diferencias de hasta 0,25 logits en el caso medido). La model card indica que con 6 tokens borrador por pasada se obtiene la configuracion mas rapida en un M4 Pro; con los 9 tokens la velocidad baja.

No se dispone de informacion sobre el proceso de entrenamiento del drafter (datos, numero de tokens, tecnicas de destilacion o alineamiento). La model card solo describe el proceso de cuantizacion a 6 bits en MLX y los resultados de aceptacion frente a la version BF16. El modelo objetivo LFM3-1.7B pertenece a la familia LFM3 de Liquid AI y el tag del repo incluye qwen3 ademas de lfm3, liquid y apple-silicon, pero no se detalla la arquitectura concreta en la informacion proporcionada.

## Capacidades

- Generacion de texto acelerada mediante decodificacion especulativa sobre LFM3-1.7B.
- Borrador de hasta 9 tokens por pasada (6 recomendado para maxima velocidad en M4 Pro).
- Verificacion por el modelo objetivo con rollback de cache, manteniendo practicamente las mismas respuestas que la decodificacion greedy del objetivo.
- Soporte de modo thinking del modelo objetivo (el script permite `--no-thinking`).
- Ejecucion en Apple Silicon mediante MLX.
- Integracion con el script `generate.py` incluido en el repositorio y con el layout `DSparkDraftModel` de mlx-vlm 0.8.6 (`load_drafter`).
- Capacidades de codigo, matematicas o multilingues: dependen del modelo objetivo LFM3-1.7B, no del drafter en si; no se detallan en la informacion disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: usar el drafter junto a LFM3-1.7B-MLX-8bit para acelerar la generacion hasta 2,7x en tareas de razonamiento matematico, con un sobrecoste de unos 266 MB de memoria.
- Aplicaciones nativas Swift en macOS/iOS: integrar el drafter en mlx-swift-lm con los ajustes recomendados por Liquid AI (temperatura 0,1, top-k 50, penalizacion de repeticion 1,1) para reducir la latencia del primer token (unos 66 ms frente a 84 ms) y aumentar el throughput (hasta 279 tok/s en matematicas con thinking activado en M4 Pro).
- Asistentes conversacionales locales con baja latencia: en instrucciones cotidianas (IFEval) el drafter aporta una mejora de 1,3-1,4x, util en interfaces interactivas donde el tiempo de respuesta percibido importa.
- Pipelines de generacion por lotes en portatiles con poca VRAM unificada: al ser un borrador de 266 MB, cabe junto al objetivo de 8 bits (pico de memoria total de 2,35 GB en la prueba con Swift) en equipos de 16-24 GB.
- Evaluacion y benchmarking de decodificacion especulativa: el script `generate.py --compare` permite medir la ganancia de velocidad con y sin drafter sobre el mismo prompt, util para investigadores que comparan tecnicas de aceleracion.
- Integracion en proyectos basados en mlx-vlm: la compatibilidad con `load_drafter` de la version 0.8.6 permite cargar los pesos como drafter en ese framework, aunque esa version aun no admite LFM3 como objetivo.
- Optimizacion energetica y termica en dispositivos con menos computo (chips M4): el drafter reduce el numero de pasadas del modelo objetivo, lo que se traduce en menos trabajo por token generado.

## Benchmarks y rendimiento

La model card proporciona mediciones de velocidad y aceptacion (no de calidad tipo MMLU o HumanEval).

Velocidad (tokens por segundo, greedy, Apple M4 Pro, 24 GB, objetivo LFM3-1.7B-MLX-8bit, 6 tokens borrador por pasada):

| Build | Tamano | Matematicas, thinking on | Matematicas, thinking off | Instrucciones cotidianas |
|---|---:|---:|---:|---:|
| Sin drafter | — | 120 | 120 | 121 |
| BF16 original | 655 MB | 292 (x2,4) | 221 (x1,8) | 149 (x1,2) |
| 8-bit | 348 MB | 320 (x2,7) | 243 (x2,0) | 163 (x1,3) |
| **6-bit** | **266 MB** | **326 (x2,7)** | **250 (x2,1)** | **170 (x1,4)** |
| 4-bit | 184 MB | 318 (x2,6) | 239 (x2,0) | 163 (x1,3) |

Con los 9 tokens borrador la variante de 6 bits baja a 299, 223 y 140 tok/s respectivamente.

Velocidad en app nativa Swift (mlx-swift-lm, muestreo con temperatura 0,1, top-k 50, penalizacion 1,1):

| Build | Matematicas, thinking on | Matematicas, thinking off | Instrucciones cotidianas | Memoria pico |
|---|---:|---:|---:|---:|
| Sin drafter | 117 | 117 | 117 | 2,09 GB |
| 8-bit | 275 (x2,4) | 245 (x2,1) | 152 (x1,3) | 2,43 GB |
| **6-bit** | **279 (x2,4)** | **245 (x2,1)** | **153 (x1,3)** | **2,35 GB** |
| 4-bit | 276 (x2,4) | 236 (x2,0) | 146 (x1,2) | 2,27 GB |

Aceptacion (tokens generados por pasada del objetivo; en parentesis, cambio frente a BF16):

| Build | Tamano | GSM8K, thinking on | GSM8K, thinking off | IFEval, thinking off |
|---|---:|---:|---:|---:|
| BF16 original | 655 MB | 6,06 | 4,89 | 2,84 |
| 8-bit | 348 MB | 6,04 (-0,3 %) | 4,86 (-0,5 %) | 2,84 (+0,1 %) |
| **6-bit** | **266 MB** | **5,97 (-1,5 %)** | **4,90 (+0,3 %)** | **2,83 (-0,1 %)** |
| 4-bit | 184 MB | 5,76 (-5,0 %) | 4,68 (-4,4 %) | 2,76 (-2,7 %) |

Las mediciones usaron decodificacion greedy con verificacion real y rollback de cache, prompts de GSM8K e IFEval, 6 por columna, hasta 256 tokens nuevos y sin contar el procesamiento del prompt. Las diferencias de pocos puntos porcentuales entre variantes se describen como ruido.

## Requisitos de hardware

- Hardware de referencia en las pruebas: Apple M4 Pro con 24 GB de memoria unificada.
- Memoria adicional del drafter: 266 MB (6 bits); pico total con objetivo de 8 bits: 2,35 GB en la app Swift, 2,43 GB con el drafter de 8 bits.
- No se mencionan GPU NVIDIA ni requisitos CUDA; el artefacto es especifico de Apple Silicon (MLX).
- Segun la model card, Liquid AI recomienda DSpark para chips con menos computo como M4; para chips mas nuevos existe DFlash2 (8, 6, 5 y 4 bits).
- Despliegue: requiere mlx-lm instalado desde el repositorio de GitHub (`pip install git+https://github.com/ml-explore/mlx-lm`, ya que LFM3 no esta en la version 0.32.2) y usar el script `generate.py` incluido; tambien es compatible con `load_drafter` de mlx-vlm 0.8.6 (que aun no admite LFM3 como objetivo).
- Latencia y throughput: hasta 326 tok/s en matematicas con thinking activado en M4 Pro (x2,7 sobre el objetivo solo); primer token unos 66 ms frente a 84 ms.
- Otros frameworks (vLLM, llama.cpp, Ollama, TGI): no disponibles para este artefacto.

## Comparativa con modelos similares

| Variante | Tamano | Velocidad matematicas thinking on (M4 Pro) | Aceptacion GSM8K thinking on | Licencia |
|---|---:|---:|---:|---|
| DSpark MLX 6-bit (este) | 266 MB | 326 tok/s (x2,7) | 5,97 | lfm1.0 |
| DSpark MLX 8-bit | 348 MB | 320 tok/s (x2,7) | 6,04 | lfm1.0 |
| DSpark MLX 4-bit | 184 MB | 318 tok/s (x2,6) | 5,76 | lfm1.0 |
| DSpark BF16 | 655 MB | 292 tok/s (x2,4) | 6,06 | lfm1.0 |

Alternativas de otra familia (DFlash2 de Liquid AI, publicadas por el mismo autor en 8, 6, 5 y 4 bits): no se proporcionan datos de rendimiento de DFlash2 en la informacion disponible, solo se indica que esta orientada a chips mas nuevos que M4. No se dispone de comparativas con borradores de otras familias.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere LFM3-1.7B como modelo objetivo; no puede generar respuestas por si solo.
- Dependencia de ecosistema: funciona exclusivamente en MLX/Apple Silicon; no hay soporte documentado para CUDA o CPU generica.
- Requiere instalar mlx-lm desde GitHub porque la version estable (0.32.2) no incluye LFM3.
- La ganancia de velocidad depende de la predictibilidad del texto: alta en matematicas (hasta x2,7) y baja en instrucciones cotidianas (x1,3-1,4).
- El numero de tokens borrador por pasada afecta al rendimiento; pasar de 6 a 9 reduce la velocidad en las pruebas realizadas.
- En decodificacion greedy, el texto puede diferir del objetivo en empates o casi empates de logits (diferencias de hasta 0,25 logits); con muestreo aleatorio las diferencias de pocos porcentajes entre variantes son ruido.
- La portabilidad del drafter a Swift es una implementacion propia del autor y no forma parte del repositorio; mlx-vlm 0.8.6 carga el drafter pero no admite LFM3 como objetivo.
- Licencia lfm1.0: revisar las condiciones de uso comercial del archivo LICENSE antes de utilizar en produccion.
- No hay datos sobre sesgos, riesgo de alucinacion ni idiomas soportados del drafter en la informacion disponible; el comportamiento final hereda las caracteristicas del modelo objetivo LFM3-1.7B.
- El recuento de parametros no esta verificado; no se deben inferir tamanos de pesos o VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alexLam03/LFM3-1.7B-DSpark-MLX-6bit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-DSpark
- LFM3-1.7B (modelo objetivo): https://huggingface.co/LiquidAI/LFM3-1.7B
- LFM3-1.7B-MLX-8bit (objetivo usado en las pruebas): https://huggingface.co/LiquidAI/LFM3-1.7B-MLX-8bit
- Variante DSpark 8-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DSpark-MLX-8bit
- Variante DSpark 4-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DSpark-MLX-4bit
- DFlash2 8-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-8bit
- DFlash2 6-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-6bit
- DFlash2 5-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-5bit
- DFlash2 4-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-4bit
- mlx-lm: https://github.com/ml-explore/mlx-lm
- mlx-swift-lm: https://github.com/ml-explore/mlx-swift-lm
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
