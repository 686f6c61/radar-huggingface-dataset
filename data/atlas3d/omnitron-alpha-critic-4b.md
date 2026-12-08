# Atlas3D/Omnitron-Alpha-Critic-4B

## Resumen

Omnitron-Alpha-Critic-4B (ALPHA) es un adaptador LoRA de 61 MB desarrollado por Atlas3D sobre el modelo base Qwen/Qwen3.5-4B. Su funcion no es generar texto ni resolver tareas, sino actuar como critico binario: recibe un enunciado de codigo o matematicas junto con una solucion candidata que ya ha superado comprobaciones sintacticas basicas, y decodifica un unico token (YES = probablemente defectuosa, NO = probablemente correcta), devolviendo ademas el margen continuo de logits entre ambos. El adaptador tiene rango r=16, alpha=32 y 30,47 millones de parametros distribuidos en 200 proyecciones lineales.

El problema que aborda es el enrutamiento barato de escalado: cuando un modelo de 4B produce codigo Python, las comprobaciones de sintaxis e importaciones dejan pasar aproximadamente 1 de cada 3 respuestas erroneas (por ejemplo, parentesis mal colocados en una formula que pasan una validacion trivial pero fallan los tests reales). Este critico permite decidir cuando escalar a un modelo mayor (como Qwen3.5-35B-A3B) o a revision humana, en lugar de ejecutar el modelo grande en cada peticion.

La relevancia tecnica esta en que el adaptador se ejecuta sobre el mismo modelo base de 4B que genero el borrador, de modo que la cache KV de prefijo reutiliza el 96,15% de los tokens de prompt y borrador, con un coste de unos 11,3 julios por comprobacion en una V100 (menos del 2% de la energia de inferencia del borrador), frente a los 105-382 julios que cuesta prefiltrar criticos externos en frio. Se publica como checkpoint de investigacion ALPHA, con limites de alcance explicitos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer Qwen3.5-4B |
| Parametros totales | 30,47 M (adaptador); el modelo base Qwen3.5-4B no se incluye en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-4B) |
| Tipos de cuantizacion | Q4 (evaluado en el model card); BF16 para el base |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (LoRA, r=16, alpha=32) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre 200 proyecciones lineales del modelo Qwen/Qwen3.5-4B, con 30,47 M de parametros entrenables. La cabeza de decision no genera texto libre: decodifica un unico token entre YES y NO y expone el margen de logits (logit YES menos logit NO) como senal continua de riesgo. El entrenamiento se realizo estrictamente sobre 645 completaciones de borrador Q4 de Qwen3.5-4B procedentes de HumanEval, MBPP-Sanitized y MATH-500, usando unicamente etiquetas binarias pass/fail, sin incluir codigo fuente de tests ocultos en los prompts de entrenamiento.

La innovacion principal es el aprovechamiento de la cache KV de prefijo: al compartir el mismo base de 4B que el generador, el critico reutiliza el 96,15% de los tokens de prompt y borrador, reduciendo el coste por comprobacion a 11,3 julios (KV) o 24,1 julios (BF16) en V100. El model card reporta ademas verificaciones de generalizacion sin reentrenamiento: transferencia entre GPU (RTX 4090 Q4 a V100 Q4), validacion leave-one-domain-out entre los tres dominios y transferencia a generadores 4B afinados con SFT/DPO no vistos durante el entrenamiento.

## Capacidades

- Deteccion de bugs silenciosos en soluciones de codigo Python y matematicas de competicion que ya han pasado comprobaciones sintacticas y estructurales.
- Clasificacion binaria de un token (YES/NO) con margen de logits continuo para umbralizacion y enrutamiento.
- Enrutamiento de escalado barato: decidir si una salida de 4B debe enviarse a un modelo mayor o a revision humana.
- Transferencia entre GPU y entre cuantizaciones (Q4 y BF16) sin reentrenamiento.
- Transferencia a generadores 4B afinados con SFT/DPO no vistos (AUROC 0,815-0,861).
- Capacidades multilingues: no disponibles; solo ingles.
- Tool calling, agentes, vision, audio o modo thinking: no disponibles en este adaptador.

## Casos de uso

- Enrutamiento de escalado en pipelines de generacion de codigo: el critico puntua cada salida del 4B y solo las marcadas como sospechosas se reenvian a un modelo mayor o a revision humana, reduciendo el coste energetico. En la prueba con RTX 4090 (24 GB) y 276 tareas, el enrutamiento 4B a 35B-A3B resolvio el 82,25% frente al 81,88% de ejecutar siempre el 35B-A3B, con unos 687 J por pase (18,7% menos que 845 J/pase del 35B-A3B y 2,69 veces menos que un denso 27B con 1.848 J/pase).
- Control de calidad en generacion de codigo asistida: integrado tras el generador 4B, filtra respuestas con parentesis mal colocados, formulas incorrectas o logica defectuosa que pasan las comprobaciones triviales de sintaxis e importaciones.
- Verificacion de soluciones matematicas de competicion: puntua respuestas a problemas tipo MATH-500 para decidir si requieren una segunda pasada de un modelo mayor.
- Triaje en pipelines de CI/CD: como paso previo barato antes de ejecutar la suite completa de tests, prioriza que candidatos merecen validacion completa.
- Investigacion sobre criticos y verificacion: al ser un checkpoint ALPHA abierto, permite replicar los resultados y estudiar senales de deteccion de errores con adaptadores LoRA pequenos.
- Optimizacion energetica en despliegues de inferencia: al reutilizar la cache KV del mismo base, el coste por comprobacion es inferior al 2% de la energia de inferencia del borrador, adecuado para entornos con restricciones energeticas.

## Benchmarks y rendimiento

Deteccion de bugs silenciosos en 276 tareas no vistas que superaron comprobaciones estructurales basicas. Se reportan AUROC bruto y Z-AUROC intra-dominio (descontando la tasa base de error de cada benchmark).

| Configuracion del critico | Energia / comprobacion | AUROC bruto (276/921) | Z-AUROC | HumanEval | MBPP | MATH-500 |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3.5-4B stock (zero-shot) | 11,3 J (KV) / 24,1 J (BF16) | 0,622 (0,709 Q4) | 0,632 | 0,789 | 0,654 | 0,494 |
| Qwen3.5-9B stock (frio) | 119,0 J | 0,734 | 0,667 | 0,859 | 0,680 | 0,587 |
| Llama-3.1-8B-Instruct stock (frio) | 105,6 J | 0,567 (inversion de offset) | 0,631 | 0,604 | 0,681 | 0,570 |
| Gemma-2-9B-it stock (frio) | 157,3 J | 0,717 | 0,632 | 0,716 | 0,638 | 0,596 |
| Comite de 3 familias stock (9B + Llama-8B + Gemma-9B) | 381,9 J | 0,721 | 0,665 | 0,795 | 0,676 | 0,608 |
| Omnitron-Alpha-Critic-4B (276 held-out) | 11,3 J (KV) / 24,1 J (BF16) | 0,843 | 0,753 | 0,882 | 0,698 | 0,863 |

Pruebas de generalizacion sin reentrenamiento:

| Prueba | Resultado |
|---|---|
| Transferencia cross-GPU (RTX 4090 Q4 a V100 Q4, 276 tareas) | 0,823 AUROC bruto; 0,722 Z-AUROC |
| Leave-one-domain-out, MBPP held-out (entrenado en HumanEval + MATH) | 0,676 AUROC |
| Leave-one-domain-out, HumanEval held-out (entrenado en MBPP + MATH) | 0,774 AUROC |
| Leave-one-domain-out, MATH-500 held-out (entrenado en HumanEval + MBPP) | 0,673 AUROC |
| Transferencia a Qwen3.5-4B BF16 congelado (119 tareas) | 0,783 AUROC; 0,720 Z-AUROC |
| Transferencia a tres variantes 4B SFT/DPO no vistas | 0,815-0,861 AUROC; 0,761-0,782 Z-AUROC; 50,0%-69,2% VPP a <=5% de falsos positivos |

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 61 MB; el consumo real lo determina el modelo base Qwen3.5-4B. En Q4 el base cabe en GPU de consumo; en BF16 requiere aproximadamente el equivalente a un modelo de 4B en precision completa (no se detalla cifra exacta en la informacion disponible).
- GPU recomendadas: RTX 4090 (24 GB) y V100 son las plataformas medidas en el model card. GPU de mayor capacidad (A100, H100) son compatibles pero no se reportan mediciones.
- Cabe en GPU de consumo: si, en RTX 4090 con el base en Q4 (plataforma usada en las pruebas de enrutamiento energetico).
- Opciones de despliegue: se proporciona un script `load_critic.py` con las funciones `load_merged_critic` y `score_bug_risk` que no requiere PEFT. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no se reportan tiempos de latencia; se reporta energia por comprobacion (11,3 J en KV, 24,1 J en BF16) y 687 J por pase en el enrutamiento 4B a 35B-A3B en RTX 4090.

## Comparativa con modelos similares

Comparacion con criticos de referencia evaluados en el mismo conjunto de 276 tareas held-out.

| Modelo | Parametros | Tipo de critico | Energia / comprobacion | AUROC bruto | Z-AUROC | Licencia |
|---|---|---:|---:|---:|---:|---|
| Omnitron-Alpha-Critic-4B | 30,47 M (LoRA) + base 4B | Adaptador LoRA sobre el mismo base | 11,3 J (KV) / 24,1 J (BF16) | 0,843 | 0,753 | apache-2.0 |
| Qwen3.5-4B stock | 4B | Zero-shot sobre el mismo base | 11,3 J (KV) / 24,1 J (BF16) | 0,622 (0,709 Q4) | 0,632 | no disponible |
| Qwen3.5-9B stock | 9B | Critico externo en frio | 119,0 J | 0,734 | 0,667 | no disponible |
| Llama-3.1-8B-Instruct stock | 8B | Critico externo en frio | 105,6 J | 0,567 | 0,631 | no disponible |
| Gemma-2-9B-it stock | 9B | Critico externo en frio | 157,3 J | 0,717 | 0,632 | no disponible |
| Comite de 3 familias stock | 9B + 8B + 9B | Comite de criticos externos | 381,9 J | 0,721 | 0,665 | no disponible |

## Limitaciones y advertencias

- Solo enrutamiento: nunca debe usarse para rechazo automatico duro. Segun el umbral y la tasa base de error, entre el 30% y el 55% de las respuestas marcadas pueden ser falsos positivos; hay que escalarlas a un modelo mayor o a revision humana, no descartarlas silenciosamente.
- Los umbrales de corte deben calibrarse con datos de validacion out-of-fold por dominio; los margenes de logits brutos cambian entre tipos de tarea y los umbrales ajustados en entrenamiento sobre-marcan en entradas no vistas.
- Dominio de entrenamiento estrecho: solo Python (HumanEval, MBPP-Sanitized) y matematicas de competicion (MATH-500). El rendimiento en chat general, tool calling, SQL, kernels C++/CUDA o QA cientifico no se ha probado.
- Estado ALPHA: es un checkpoint de investigacion intermedio, no un oraculo de verdad terminado.
- Idioma: solo ingles; no se reporta soporte multilingue.
- Licencia apache-2.0: permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- Riesgo de alucinacion y sesgos: no se documentan sesgos especificos ni tasas de alucinacion en la informacion disponible; al tratarse de un clasificador binario, el riesgo se manifiesta como falsos positivos y falsos negativos en la deteccion de bugs.
- No se incluyen LoRAs generadores complementarios en esta release ALPHA (el texto del model card queda truncado en ese punto).

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/Omnitron-Alpha-Critic-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada.
