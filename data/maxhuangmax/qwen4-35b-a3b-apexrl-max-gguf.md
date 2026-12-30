# maxhuangmax/Qwen4-35B-A3B-ApexRL-Max-GGUF

## Resumen

Qwen4-35B-A3B-ApexRL-Max-GGUF es la version cuantizada en formato GGUF del modelo Qwen4-35B-A3B-ApexRL-Max, un post-entrenamiento por refuerzo (RL) construido sobre el modelo oficial Qwen/Qwen4-35B-A3B. Lo publica el usuario maxhuangmax bajo licencia Apache 2.0 y esta disenado para su uso en llama.cpp y entornos de inferencia local compatibles con GGUF.

El modelo es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, con una longitud de contexto nativa de 1 millon de tokens y 128K de longitud de salida nativa. Incorpora capacidades multimodales (vision e imagen-texto) y un modo de razonamiento configurable en cuatro niveles (`reasoning_effort`: off, low, high, xhigh).

Es relevante porque permite ejecutar un modelo de razonamiento y codigo de gran contexto en GPU de consumo (16-32 GB de VRAM) gracias a las cuantizaciones dinamicas `UD-*` con matriz de importancia `imatrix`, manteniendo capas sensibles en alta precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con atencion Gated DeltaNet / SSM y MTP/NextN) |
| Parametros totales | 35B (56.376.690.560 en los metadatos del Hub) |
| Parametros activos | ~3B |
| Longitud de contexto | 1.000.000 tokens (1M) nativa; 128K de salida nativa |
| Tipos de cuantizacion | UD-Q4_K_XL, UD-Q3_K_XL, UD-Q2_K_XL, UD-IQ2_XXS, Q6_K, Q8_0; mmproj BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivo mmproj BF16 de 0,90 GB para vision) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con decodificacion especulativa mediante MTP/NextN (`blk.40.*`), atencion hibrida con componentes SSM (Gated DeltaNet, etiquetados `ssm_*`) y expertos compartidos (`ffn_*_shexp`). El modelo base oficial es Qwen/Qwen4-35B-A3B, con 35B totales, 3B activos, 1M de contexto y 128K de salida.

El post-entrenamiento se realiza mediante RLVR (Reinforcement Learning with Verifiable Rewards) sobre el modelo base, con el framework ApexRL en version `v3`. La cuantizacion GGUF usa una matriz de importancia de calibracion (`imatrix.dat`, 0,39 GB) generada en hardware Blackwell, y fija en alta precision (`Q8_0`/`Q6_K`) las capas sensibles: `token_embd`, `output`, `attn_*`, `ssm_*`, `ffn_*_shexp` y `blk.40.*`. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto, razonamiento matematico y cientifico (AIME 2025, GPQA-Diamond).
- Generacion y ejecucion de codigo (Python, Rust, SQL, WebGL2/GLSL, OpenSCAD, XML/SVG estricto).
- Capacidades multimodales de imagen-texto (requiere cargar el archivo `mmproj` BF16) y video.
- Razonamiento configurable en cuatro niveles: off, low, high, xhigh.
- Soporte de agentes y razonamiento de varios pasos (multi-turn agents).
- Tool calling / function calling y entrada conversacional.
- Capacidades en ingles y chino.
- Longitud de salida nativa de hasta 128K tokens.

## Casos de uso

- Asistente de codigo en local: con cuantizaciones UD-Q4_K_XL o UD-Q2_K_XL puede ejecutarse en GPU de 16-32 GB y usarse para autocompletar y depurar codigo en Python, Rust o SQL sin enviar datos a la nube.
- Agentes de terminal y automatizacion de escritorio: el modelo muestra resultados del 100% en pruebas de Terminal-Bench, SWE-bench Pro y OSWorld segun el autor, lo que lo hace adecuado para agentes que ejecutan acciones encadenadas.
- Razonamiento matematico y cientifico: con modo `xhigh` de `reasoning_effort` y 1M de contexto, puede resolver problemas de nivel competicion (AIME, GPQA) con cadena de pensamiento extensa.
- Analisis de imagenes y documentos: el pipeline image-text-to-text con el projector BF16 permite analizar capturas de pantalla, diagramas o documentos escaneados en un flujo local.
- Chatbot de atencion al cliente con contexto largo: la ventana de 1M tokens permite mantener historiales extensos multi-turno y documentacion adjunta.
- Generacion de graficos y CAD: los resultados del autor incluyen WebGL2/GLSL, simulacion fisica en Canvas y OpenSCAD, lo que permite generar codigo grafico y modelos CAD a partir de descripcion textual.
- Procesamiento de codigo sobre repositorios completos: el contexto de 1M permite cargar grandes porciones de un repositorio para tareas de refactorizacion o generacion de tests.

## Benchmarks y rendimiento

Los datos del autor (BF16 y variantes cuantizadas medidas en hardware Blackwell con vLLM 0.36.0):

| Benchmark | ApexRL-Max v3 | Modelo base | Mejora |
|---|---|---|---|
| Media macro 4-suite | 80,25% | 77,71% | +2,54% |
| AIME 2025 (avg@4) | 92,50% (111/120) | — | +4,17% |
| GPQA-Diamond | 86,87% (172/198) | — | +1,01% |
| ApexRL-Eval-Bench (42Q) | 82,90% | — | +8,75% |
| Restricciones estrictas en chino | 58,3% | 33,3% | +25,0% |
| Codigo Python | 90,0% | 80,0% | +10,0% |

Resultados adicionales declarados: 100% (12/12) en pruebas de codigo no vistas (WebGL2/GLSL, 3D, Canvas, OpenSCAD, SVG/XML estricto, agentes multi-turno, Rust/SQL/Python) y 83,3% (10/12) en la sonda de frontera de 5 ejes (Terminal-Bench 100%, SWE-bench Pro 100%, OSWorld 100%). No se proporcionan numeros comparativos por cuantizacion GGUF concretos (la tabla de la model card esta incompleta en la informacion disponible).

## Requisitos de hardware

- VRAM estimada segun archivo GGUF:
  - `UD-IQ2_XXS` (25,37 GB): 16 GB de GPU o 16-24 GB de Mac.
  - `UD-Q2_K_XL` (27,56 GB): 16-24 GB de GPU o 24 GB de Mac.
  - `UD-Q3_K_XL` (31,22 GB): GPU de 24 GB o Mac de 32 GB.
  - `UD-Q4_K_XL` (38,24 GB, recomendado): GPU de 24-32 GB o Mac de 32-48 GB.
  - `Q6_K` (51,83 GB): GPU de 48 GB o Mac de 48-64 GB.
  - `Q8_0` (59,98 GB en 4 fragmentos): GPU de 64 GB o superior.
- Archivo adicional de vision: `mmproj-Qwen4-35B-A3B-ApexRL-Max-BF16.gguf` (0,90 GB) obligatorio para entradas de imagen o video.
- Caben en GPU de consumo (RTX 4090 de 24 GB) con las cuantizaciones UD-Q4_K_XL, UD-Q3_K_XL, UD-Q2_K_XL y UD-IQ2_XXS.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), imatrix; tambien existe la app de escritorio modelo `modelbank` (macOS/Windows/Linux) y el proxy local del repositorio modelbank-ai/modelbank.
- Latencia y throughput: no se proporcionan valores numericos concretos en la informacion disponible (la tabla de velocidades queda truncada en la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ApexRL-Max-GGUF | 35B (3B activos) | 1M | Multimodal, RLVR, razonamiento configurable | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | 1M | Multimodal | no disponible en la informacion | Base oficial |
| ApexRL-Max (BF16) | 35B (3B activos) | 1M | Multimodal, RLVR | Apache 2.0 | BF16 (113,65 GB) |
| ApexRL-Max-FP8 | 35B (3B activos) | 1M | Multimodal, FP8 blockwise | Apache 2.0 | FP8 (60,17 GB) |
| ApexRL-Max-Strata | 35B (3B activos) | 1M | Multimodal, formato propio strata_v1.2 | Apache 2.0 | Formatos Compact/Balanced/Ultra |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se declaran ingles y chino como idiomas; el rendimiento en otros idiomas no esta verificado.
- Riesgo de alucinacion en tareas de razonamiento y codigo no medido oficialmente; las cifras de benchmarks son autoreportadas por el autor y no verificadas de forma independiente.
- Las cuantizaciones de 2 bits (`UD-IQ2_XXS`, `UD-Q2_K_XL`) pueden degradar el rendimiento en tareas de contexto largo o precision numerica; se recomienda `UD-Q4_K_XL` o superior para produccion.
- Para entradas de imagen o video es obligatorio cargar el archivo `mmproj` BF16; omitirlo desactiva la vision.
- El modelo base es un nombre (`Qwen4-35B-A3B`) no presente en la informacion oficial publica disponible para esta ficha; conviene verificar la compatibilidad de formatos y plantillas de chat.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales de los datos de entrenamiento del post-entrenamiento RLVR.
- No se proporcionan medidas de sesgo ni evaluaciones de seguridad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-Max-GGUF
- Modelo base BF16: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-Max
- Variante FP8: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-Max-FP8
- Variante Strata: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-Max-Strata
- Dataset de evaluacion: https://huggingface.co/datasets/maxhuangmax/ApexRL-Eval-Bench
- App de inferencia: https://github.com/modelbank-ai/modelbank
