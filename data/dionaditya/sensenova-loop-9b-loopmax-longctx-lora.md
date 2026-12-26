# dionaditya/sensenova-loop-9b-loopmax-longctx-lora

## Resumen

LoopMax draft head para el modelo SenseNova-Loop-9B, publicado por el usuario dionaditya. No es un modelo conversational completo, sino una cabeza de borrador (draft head) de decodificacion especulativa destilada contra los pesos del modelo base fusionado con un LoRA de contexto largo (`dionaditya/sensenova-loop-9b-longctx-lora`, r=32, alpha=64). Su proposito es acelerar la inferencia del modelo objetivo prediciendo tokens candidatos que luego se verifican en paralelo.

La cabeza de borrador tiene 33,6 millones de parametros (2 capas, dimension 1024, 8 cabezas) con la LM head del modelo objetivo congelada, y se entrena sobre 150 filas de `mlabonne/open-perfectblend` truncadas a 384 tokens. El checkpoint ocupa 0,1 GB y mantiene `config.json` y `tokenizer.json` identicos byte a byte a la revision fijada del modelo base para pasar la comprobacion de hash del contrato LoopMax.

Es relevante ahora porque documenta de forma honesta un resultado negativo: en una RTX 4090 el draft head es correcto y sin perdida (equivalencia greedy verificada para gamma 2, 4, 6 y 8), pero la tasa de aceptacion (alpha ~ 0,34) no compensa el coste del borrador y la decodificacion resulta mas lenta que sin especulacion (0,78x a 0,89x).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft head de decodificacion especulativa sobre transformer SenseNova-Loop-9B (2 capas, dim 1024, 8 cabezas) |
| Parametros totales | 33,6 M (draft head); el modelo objetivo SenseNova-Loop-9B tiene 9 B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenado con secuencias de 384 tokens) |
| Tipos de cuantizacion | no disponible (optimizado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint de 0,1 GB; sin confirmar en la model card) |

## Arquitectura y entrenamiento

La cabeza de borrador sigue el contrato v2 de LoopMax: 2 capas transformer, dimension 1024 y 8 cabezas, con la LM head del modelo objetivo mantenida congelada. Se destila contra los estados ocultos y logits de un profesor que es el modelo SenseNova-Loop-9B fusionado con el LoRA de contexto largo (`dionaditya/sensenova-loop-9b-longctx-lora`, r=32, alpha=64, mergeado sobre `sensenova/SenseNova-Loop-9B` en la revision `ca05fa026b14e19a897afaa0c38d07809e84aabb`). Es la misma configuracion que el draft head `dionaditya/sensenova-loop-9b-loopmax`, pero destilada contra el modelo fusionado en lugar del base plano.

El entrenamiento uso 150 filas de `mlabonne/open-perfectblend` (mezcla de chat, codigo, matematicas e instrucciones) renderizadas a 384 tokens o menos, durante 1200 pasos con gamma 4, 4 anchors por paso, secuencia 384, funcion de perdida KL 0.9 + CE 0.1 contra los estados ocultos y logits del profesor, y tasa de aprendizaje 3e-4. Se ejecuto en una RTX 4090 de 24 GB con bf16, torch 2.11 y transformers 5.18.0, en 71 segundos con un pico de 18,2 GiB. Existe un commit anterior con una variante subentrenada de 22 filas (alpha 0,19-0,24, fallo en la evaluacion de velocidad) que permanece en el historial.

## Capacidades

- Generacion de texto en modo especulativo: predice tokens candidatos que se verifican contra el modelo objetivo SenseNova-Loop-9B fusionado.
- Decodificacion sin perdida: equivalencia greedy verificada para gamma 2, 4, 6 y 8 con 2/2 prompts exactos cada uno, y paridad de recarga del checkpoint con maxdiff 0.0.
- Integracion con la libreria `loopmax.inference.LoopMax` mediante llamada a `from_pretrained` con rutas de checkpoint y snapshot fusionado.
- Aceptacion de parametro gamma configurable (2, 4, 6, 8) y control de secuencia maxima.
- No soporta tool calling, agentes, razonamiento multilingue ni otras capacidades por si misma: solo la prediccion de borradores para el modelo objetivo.
- Requiere construir el snapshot fusionado con `scripts/merge_lora.py` antes de usarla.

## Casos de uso

- Aceleracion de inferencia en GPU de gama alta: emparejando este draft head con el modelo fusionado se pueden medir tasas de aceptacion y rentabilidad real en hardware como A100 o H100, donde el coste del modelo objetivo amortiza mejor el overhead del borrador; en RTX 4090 no genera speedup, segun las mediciones del autor.
- Investigacion sobre decodificacion especulativa con LoRA: sirve como referencia reproducible para comparar la destilacion de un draft head contra un profesor con adaptadores fusionados frente al base plano.
- Evaluacion de contratos de inferencia: el checkpoint mantiene `config.json` y `tokenizer.json` identicos byte a byte al modelo base, por lo que es util para validar sistemas de verificacion de hash de contrato LoopMax.
- Despliegue en entornos con memoria restringida: al ocupar 0,1 GB, el draft head cabe junto al modelo fusionado en una unica GPU de 24 GB (pico de 18,2 GiB durante entrenamiento con bf16).
- Validacion de correctness en pipelines propios: para comprobar que la integracion de LoopMax en un servidor de inferencia conserva salida greedy identica al modelo objetivo con gamma=2.
- Pruebas de reproducibilidad de optimizaciones: permite fijar un baseline cuantificado (alpha ~ 0,34, tok/s entre 9,0 y 10,3 en 4090) para evaluar futuras versiones del draft head con datos y gammas mayores.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad en RTX 4090 24 GB con bf16, 3 prompts y 64 tokens nuevos, comparando contra el modelo objetivo fusionado sin especulacion:

| Configuracion | tok/s | speedup | alpha |
|---|---|---|---|
| baseline (sin draft) | 11,5 | 1,00x | — |
| gamma 2 | 10,3 | 0,89x | 0,32 |
| gamma 4 | 9,7 | 0,84x | 0,34 |
| gamma 6 | 9,4 | 0,81x | 0,35 |
| gamma 8 | 9,0 | 0,78x | 0,35 |

Equivalencia greedy frente al objetivo fusionado: PASS para gamma 2, 4, 6 y 8 (2/2 prompts exactos cada uno). Paridad de recarga del checkpoint: maxdiff 0.0. El autor menciona que el draft head equivalente del base plano alcanzo 1,14x a gamma=2 en una V100, pero no se han publicado mas benchmarks como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el draft head requiere poco mas de 0,1 GB en bf16; el modelo objetivo fusionado de 9 B en bf16 necesita aproximadamente 18 GB de VRAM, por lo que el conjunto cabe en una GPU de 24 GB (pico medido de 18,2 GiB durante entrenamiento).
- GPU recomendadas: RTX 4090 24 GB (medido, sin speedup), A100 o H100 (recomendables para aprovechar la especulacion; no hay datos publicados).
- Cabe en GPU de consumo: si, en RTX 4090 24 GB y tarjetas equivalentes con 24 GB o mas.
- Opciones de despliegue: libreria `loopmax` (`LoopMax.from_pretrained` con `checkpoint`, `model_path`, `device`, `dtype`, `gamma`), complementada con `scripts/merge_lora.py` del repositorio del LoRA de contexto largo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 9,0 a 10,3 tok/s en RTX 4090 con gamma 2-8 frente a 11,5 tok/s de baseline; el speedup es menor que 1.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| dionaditya/sensenova-loop-9b-loopmax-longctx-lora | Draft head destilado contra base + LoRA fusionado | 33,6 M | Secuencias de entrenamiento 384 | 0,78x-0,89x en 4090 | Apache-2.0 | Hugging Face |
| dionaditya/sensenova-loop-9b-loopmax | Draft head destilado contra base plano | no disponible (misma arquitectura) | no disponible | 1,14x a gamma=2 en V100 (segun autor) | Apache-2.0 | Hugging Face |
| sensenova/SenseNova-Loop-9B | Modelo objetivo base | 9 B | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| dionaditya/sensenova-loop-9b-longctx-lora | Adaptador LoRA (r=32, alpha=64) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Rendimiento: en RTX 4090 no se obtiene speedup; el overhead del borrador supera los pasos del objetivo ahorrados, con alpha ~ 0,34 y speedups de 0,78x a 0,89x.
- Divergencia con gamma alto: en un prompt de benchmark de 384 tokens con gamma >= 4 la salida especulativa se aparto del objetivo (insercion de 3 tokens y reconvergencia posterior), atribuido a un artefacto de verificacion/replay en bf16. Usar gamma=2 cuando importe la exactitud.
- Dependencia fuerte del emparejamiento: la cabeza esta destilada contra un snapshot fusionado concreto (revision `ca05fa026b14e19a897afaa0c38d07809e84aabb` con `dionaditya/sensenova-loop-9b-longctx-lora`); no debe usarse con el modelo base sin fusionar ni con otros adaptadores.
- Entrenamiento muy corto: 150 filas de datos y 1200 pasos; el autor reconoce que un commit previo de 22 filas estaba subentrenado y permanece en el historial.
- Idiomas y evaluacion de calidad: no se documentan idiomas soportados ni benchmarks de calidad del modelo objetivo en esta ficha.
- Licencia Apache-2.0, compatible con uso comercial, pero los pesos base y el LoRA tienen sus propias condiciones que deben verificarse en sus respectivos repositorios.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha; no hay pipeline declarado ni demo publica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dionaditya/sensenova-loop-9b-loopmax-longctx-lora
- Draft head para base plano: https://huggingface.co/dionaditya/sensenova-loop-9b-loopmax
- LoRA de contexto largo: https://huggingface.co/dionaditya/sensenova-loop-9b-longctx-lora
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Script de merge del LoRA: `scripts/merge_lora.py` (mencionado en la model card, sin URL directa)
