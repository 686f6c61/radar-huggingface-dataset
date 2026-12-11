# Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-LoRA

## Resumen

Qwen4-35B-A3B-Ungarbled-v2 es un adaptador LoRA (PEFT) publicado por Cold-Serve Labs que corrige la fuga multilingue del modelo base Qwen4-35B-A3B, un transformer de tipo MoE de la familia Qwen. El problema que aborda es concreto: el modelo base, en modo razonamiento (Thinking-HIGH) y en modo directo (Thinking-OFF), tiende a insertar tokens en escrituras ajenas (CJK, hangul, cirilico) o palabras en otro idioma dentro de respuestas en aleman, frances, japones y polaco. Este adaptador reduce esas fugas de forma medible sin reentrenar el modelo completo.

Tecnicamente no es un modelo nuevo, sino una fusion exacta por concatenacion de bloques de bajo rango de dos adaptadores previos: Ungarbled-v1 (del mismo autor) y el German-Fix-LoRA de Max77788990, ambos con licencia Apache-2.0. El resultado es un unico adaptador drop-in de 311 modulos PEFT y 62,60 millones de parametros, con 251 pares GGUF (502 tensores, 153,25 MiB), que se aplica sobre los pesos originales de Qwen4-35B-A3B.

Su relevancia actual es practica: permite desplegar el modelo base en entornos europeos y japoneses con salidas limpias sin necesidad de enmascaramiento en tiempo de ejecucion, manteniendo intactos los 256 expertos enrutados del MoE, la tabla PLE de 20,5B de n-gramas, la torre de vision y la cabeza de borrador MTP del modelo original. El adaptador esta pensado para usarse junto con el modelo base, no como sustituto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 62,60 M en el adaptador (311 modulos PEFT); 80.326.656 parametros en safetensors del repo |
| Parametros activos | No aplica al adaptador; el modelo base es MoE con 256 expertos enrutados (activos no disponibles) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen4-35B-A3B) |
| Tipos de cuantizacion | GGUF (UD-Q4_K_XL, UD-Q6_K, Q8_0 en el repo standalone; Q2_K_XL, IQ3_XXS, IQ3_S en la variante GSQ-RCO); LoRA en safetensors |
| Idiomas soportados | de, fr, ja, pl, nl, en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (pares LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye mediante concatenacion exacta de bloques de bajo rango en CPU sobre FP32, con un error de aproximacion por truncamiento de rango de 0,000000. Combina a escala 1.0 el adaptador Ungarbled-v1 (especializado en japones, aleman, frances y polaco) con el German-Fix-LoRA de Max77788990 a escala 1.0. No hay entrenamiento adicional: es una fusion de adaptadores existentes que preserva integramente las actualizaciones de atencion y Gated-DeltaNet de ambos componentes.

El modelo base Qwen4-35B-A3B es un MoE con 256 expertos enrutados, una tabla PLE (n-gramas) de 20,5B de parametros, torre de vision y cabeza de borrador MTP para decodificacion especulativa. El adaptador deja congelados al 100% todos esos componentes; solo modifica las proyecciones de bajo rango sobre las que actua el LoRA. La evaluacion se realizo sobre la cuantizacion UD-Q4_K_XL de unsloth con llama.cpp b13032, semilla 20261207, temperatura 0,6, top_p 0,95, top_k 20 y presence_penalty 0,0.

## Capacidades

- Generacion de texto multilingue limpia en aleman, frances, japones y polaco, con supresion de fugas entre escrituras (0,0% de fugas cross-script CJK/hangul en Thinking-HIGH).
- Razonamiento en modo Thinking-HIGH y generacion directa en Thinking-OFF, ambos con reduccion de fugas verificada.
- Capacidades del modelo base heredadas: codigo, matematicas, vision (torre congelada), tool calling y agentes multi-paso.
- Soporte de decodificacion especulativa mediante la cabeza MTP del modelo base, intacta tras aplicar el adaptador.
- Capacidad zero-shot en polaco no visto durante el ajuste (10,0% Clean Any en Thinking-HIGH).
- Compatibilidad con despliegue mediante llama.cpp (flag `--lora`) y con GGUFs standalone ya fusionados.

## Casos de uso

- Atencion al cliente en aleman y frances: el adaptador reduce a 5,0% y 0,0% respectivamente las respuestas con palabras extranjeras, lo que evita respuestas que mezclen terminos en ingles o chino en un contexto de soporte europeo.
- Documentacion tecnica en japones: con 0,0% Clean Any en Thinking-HIGH, es adecuado para generar manuales y articulos donde la mezcla de kanji con caracteres chinos simplificados seria un defecto grave.
- Localizacion de productos al polaco sin datos de entrenamiento especificos: el rendimiento zero-shot (10,0% Clean Any) permite abordar mercados sin corpus propio previo.
- Generacion de codigo en produccion: el adaptador mantiene HumanEval en 164/164 sin regresion, por lo que puede integrarse en pipelines de CI/CD sobre el modelo base sin perder calidad de codigo.
- Razonamiento multi-paso con tool calling en entornos multilingues: al conservar intactos los 256 expertos y la cabeza MTP, el modelo sigue siendo valido para agentes que encadenan llamadas a funciones en varios idiomas.
- Renderizado creativo HTML/Three.js: sin regresion significativa segun la model card, util para generacion de prototipos web y demos visuales.
- Despliegue en GPU de consumo: la variante GSQ-RCO con Q2_K_XL e IQ3_XXS permite ejecutar el modelo base cuantizado en hardware limitado aplicando el adaptador o usando los GGUFs standalone.

## Benchmarks y rendimiento

Resultados de la comparacion controlada de 7 brazos con 100 prompts congelados en DE/FR/PL/JA, Thinking-HIGH, presence_penalty=0,0:

| Brazo | M1 cross-script | Raw Any | Clean Any | de Clean | fr Clean | pl zero-shot | ja Clean |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base Qwen4-35B-A3B | 22,0% | 65,0% | 64,0% | 40,0% | 50,0% | 70,0% | 50,0% |
| Ungarbled v1 | 3,0% | 22,0% | 19,0% | 20,0% | 10,0% | 35,0% | 5,0% |
| Max77788990 DE LoRA | 4,0% | 24,0% | 19,0% | 2,5% | 20,0% | 20,0% | 25,0% |
| Ungarbled-v2 | 0,0% | 15,2% | 9,1% | 5,0% | 0,0% | 10,0% | 0,0% |

En Thinking-OFF, las fugas bajan de 60,8% a 15,2% Clean Any, con 0/125 fugas cross-script. La significacion estadistica frente al base es McNemar p < 0,0001, con intervalo de confianza al 95% de [-60,6, -39,4] puntos porcentuales. No hay regresion en HumanEval (164/164), GSM8K (n=100, empate exacto al 94,0%) ni IFEval (n=200).

## Requisitos de hardware

- El adaptador en si ocupa 0,4 GB en el repo y 153,25 MiB en formato GGUF; el requisito real lo marca el modelo base Qwen4-35B-A3B.
- VRAM para el modelo base cuantizado: no disponible en la informacion proporcionada; depende de la cuantizacion elegida (UD-Q4_K_XL, UD-Q6_K, Q8_0, Q2_K_XL, IQ3_XXS, IQ3_S).
- GPU recomendadas: no disponible de forma explicita; el modelo base MoE de 35B requiere GPUs de datacenter (A100, H100) para precision completa, mientras que las variantes GSQ-RCO de baja VRAM estan pensadas para hardware mas limitado.
- Despliegue: llama.cpp (b13032 verificado) con flag `--lora`, o GGUFs standalone sin flag; compatible con el ecosistema PEFT para safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fugas multilingues (Clean Any) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | MoE 35B, 256 expertos | No disponible | 64,0% Thinking-HIGH | Apache-2.0 | Hugging Face |
| Ungarbled v1 | LoRA sobre Qwen4 | No disponible | 19,0% Thinking-HIGH | Apache-2.0 | Hugging Face |
| Max77788990 German-Fix-LoRA | LoRA sobre Qwen4 | No disponible | 19,0% Thinking-HIGH (2,5% en DE) | Apache-2.0 | Hugging Face |
| Ungarbled-v2 | LoRA, 62,60 M | No disponible | 9,1% Thinking-HIGH | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar Qwen4-35B-A3B como base.
- El modo Thinking-HIGH deja un 9,1% de respuestas con alguna fuga benigna o tecnica (Clean Any), y un 15,2% en Raw Any; no es supresion total.
- El rendimiento en polaco es zero-shot (10,0% Clean Any), inferior al de idiomas vistos durante el ajuste.
- Requiere obligatoriamente `presence_penalty=0.0`; el preset por defecto de Qwen4 (1.5) penaliza tokens nativos y empuja la probabilidad hacia tokens en ingles o chino simplificado.
- La evaluacion se hizo sobre una unica cuantizacion (UD-Q4_K_XL) y una unica version de llama.cpp (b13032); el comportamiento en otras cuantizaciones o backends no esta verificado en la informacion disponible.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; se heredan del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero el adaptador incorpora el German-Fix-LoRA de Max77788990, tambien Apache-2.0, con atribucion requerida en la practica.
- El autor advierte que mezclas parciales (escalados 0.5x o divisiones por capas) degradan el resultado; solo la concatenacion exacta 1.0 + 1.0 ofrece las cifras publicadas.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-LoRA
- GGUFs standalone: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GGUF
- GGUFs GSQ-RCO de baja VRAM: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GSQ-RCO-GGUF
- Adaptador v1: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-LoRA
- German-Fix-LoRA de Max77788990: https://huggingface.co/Max77788990/Qwen4-35B-A3B-German-Fix-LoRA
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Investigacion de Cold-Serve Labs: https://coldservelabs.com/research
- Sitio del autor: https://coldservelabs.com
- GitHub: https://github.com/Cold-Serve-Labs
- X: https://x.com/Coldservelabs
- Ko-fi: https://ko-fi.com/coldservelabs
