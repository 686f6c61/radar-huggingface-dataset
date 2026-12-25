# Multiqueue/braid-toroid-520m-surgical

## Resumen
Braid Toroid 520M Surgical es un checkpoint de continuacion de preentrenamiento de `Multiqueue/choir-toroid-520m`, desarrollado por Multiqueue. Se trata de un modelo de generacion de texto de 520.212.992 parametros basado en una arquitectura toroid-transformer con recurrent-depth (profundidad recurrente), que pertenece a la familia Choir y utiliza la tecnica Xenobrane de seleccion activa de datos.

El modelo ha sido sometido a un ajuste quirurgico de solo 22,94 millones de tokens adicionales, el 0,44% del preentrenamiento original, seleccionados mediante Platonic Residual Cartography. Esta tecnica proyecta 250.000 documentos no vistos de FineWeb-Edu a traves de la capa intermedia del propio modelo para capturar documentos naturales que cubren tres huecos conceptuales identificados: Earth & Ecology, History & Geopolitics y Philosophy & Ethics. En el mismo repositorio se publica la rama de control uniforme para hacer reproducible la comparacion.

Su relevancia reside en la demostracion de que la seleccion activa de datos puede reducir la perplejidad en dominios especificos cinco veces mas que un control uniforme con el mismo presupuesto de tokens, sin olvido catastrófico en otras tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Toroid-transformer con recurrent-depth (profundidad recurrente) |
| Parametros totales | 520.212.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingle (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 2,1 GB) |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura toroid-transformer con profundidad recurrente, lo que permite extrapolar el numero de pasos de computo en inferencia: la evaluacion con `choir_cli` muestra capas efectivas de 10 (1 pasada), 16 (2), 22 (3), 28 (4), 40 (6) y 76 (12). La perplejidad en `val_general` mejora de 19,76 con 1 pasada a 18,13 con 4 pasadas, y se mantiene estable hasta 12 pasadas (18,14), lo que indica que el modelo se beneficia de mas computo en test-time sin degradarse.

El entrenamiento parte del checkpoint Step 80.000 de `Multiqueue/choir-toroid-520m` y anade 22,94 millones de tokens (0,44% del preentrenamiento) seleccionados con Platonic Residual Cartography: se proyectan 250.000 documentos de FineWeb-Edu a traves de la capa intermedia del modelo para localizar documentos que caen en los tres huecos conceptuales mas profundos detectados por el analisis Xenobrane de 7 familias. La mezcla de entrenamiento es 50% documentos naturales dirigidos por mapa y 50% replay balanceado. El repositorio incluye tambien la rama de control uniforme (`uniform_control/model.safetensors`) con 50% FineWeb-Edu uniforme y 50% replay identico, mismo optimizador (Moonlight Muon), mismo schedule de learning rate y mismo presupuesto de tokens. No se indica uso de RLHF ni DPO.

## Capacidades
- Generacion de texto autoregresiva en ingles.
- Razonamiento multi-paso con escalado de computo en inferencia mediante pasadas recurrentes (de 1 a 12 pasadas).
- Evaluaciones nativas de matemáticas (`val_math`, 0,763 BPB) y razonamiento (`val_reasoning`).
- Capacidad de analogia y conocimiento del mundo (Analogy/World: 90,0% con N=4).
- Razonamiento multi-salto (MultiHop: 66,7% con N=4 y N=8).
- Es un checkpoint base preentrenado, no ajustado por instrucciones: no dispone de modo chat ni de etiquetas think.
- No se documentan capacidades de tool calling, agentes, vision ni audio.
- Cobertura reforzada en tres dominios: Earth & Ecology, History & Geopolitics y Philosophy & Ethics.

## Casos de uso
- Generacion de texto en dominio cientifico y ecologico: el ajuste quirurgico reduce la perplejidad en Earth & Ecology de 13,74 a 13,54, por lo que es adecuado para completar o redactar pasajes tecnicos de ciencias ambientales en ingles.
- Redaccion y continuacion de textos historicos y geopoliticos: la perplejidad en History & Geopolitics baja de 16,34 a 16,15, lo que lo hace util como base para tareas de continuacion de texto en ese dominio.
- Experimentos de investigacion sobre seleccion activa de datos: el repositorio incluye la rama de control uniforme y las trayectorias en `stage2b_results.json`, lo que permite reproducir directamente la comparacion entre seleccion dirigida y uniforme.
- Evaluacion de tecnicas de test-time compute: la tabla de extrapolacion de pasadas (N=1 a 12) permite medir el compromiso entre coste de inferencia y perplejidad en pipelines de investigacion.
- Fine-tuning posterior para tareas de matematicas y razonamiento: el modelo mantiene 0,763 BPB en `val_math` y 1,51 en `val_reasoning` sin olvido tras el ajuste, por lo que sirve como punto de partida para ajuste especifico.
- Banco de pruebas para analisis de representaciones internas: al depender de proyecciones de su capa intermedia, el checkpoint es util para estudios de interpretabilidad y cartografia conceptual.
- Prototipado de inferencia en dispositivo con `choir_cli`: el binario nativo en C++ incluido por el autor facilita ejecutar evaluaciones locales con distinto numero de pasadas.

## Benchmarks y rendimiento

| Benchmark (Choir-520M, N=4) | Baseline 80k | Control uniforme | Surgical | Diferencia |
|---|---:|---:|---:|---|
| Held-Out Gap Passages PPL | 15,89 | 15,84 (-0,05) | 15,64 (-0,25) | caida 5,0x mayor |
| Earth & Ecology (held-out PPL) | 13,74 | 13,61 (-0,13) | 13,54 (-0,20) | 1,6x mayor |
| History & Geopolitics (held-out PPL) | 16,34 | 16,30 (-0,04) | 16,15 (-0,19) | 4,8x mayor |
| Philosophy & Ethics (held-out PPL) | 16,32 | 16,29 (-0,03) | 16,12 (-0,21) | 6,0x mayor |
| `choir_cli` `val_general` | 18,25 | 18,18 (-0,07) | 18,13 (-0,12) | 1,7x (0,900 BPB) |
| `choir_cli` `val_math` | 3,99 | 3,97 (-0,02) | 3,97 (-0,02) | 0,763 BPB |
| `choir_cli` `val_easy` / `val_reasoning` | 2,61 / 1,51 | 2,60 / 1,51 | 2,60 / 1,51 | sin olvido |
| MultiHop (N=4 / N=8) | 65,0% / 63,3% | 66,7% / 66,7% | 66,7% / 66,7% | +1,7 / +3,4 pp |
| Analogy/World (N=4) | 90,0% (+3,45) | 90,0% (+3,59) | 90,0% (+3,57) | +15 pp vs LFM3-1,7B |
| Diag. 7-Fam Xeno: Top-3 Gaps | 62,13% | 61,07% | 61,60% | +0,53 pp vs control |
| Diag. 7-Fam Xeno: External (100) | 70,04% | 69,56% | 70,28% | +0,72 pp |
| Diag. 7-Fam Xeno: Emerald (20) | 78,40% | 78,80% | 80,00% | +1,20 pp |

| Pasadas N | 1 (10L) | 2 (16L) | 3 (22L) | 4 (28L) | 6 (40L) | 12 (76L) |
|---|---:|---:|---:|---:|---:|---:|
| `val_general` | 19,76 | 18,42 | 18,20 | 18,13 | 18,13 | 18,14 |
| `val_math` | 4,29 | 4,02 | 3,98 | 3,97 | 3,97 | 3,98 |
| `val_easy` | 2,69 | 2,61 | 2,60 | 2,60 | 2,60 | 2,60 |
| `val_reasoning` | 1,51 | 1,51 | 1,51 | 1,51 | 1,51 | 1,51 |

## Requisitos de hardware
- VRAM estimada para inferencia en FP16/BF16: aproximadamente 2,1 GB de pesos (el repo ocupa 2,1 GB), mas la memoria de activaciones y del estado de atencion.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,7-0,9 GB de pesos; en 4 bits, aproximadamente 0,4-0,5 GB (estimacion por tamano, sin datos del autor).
- Con 520M de parametros cabe en GPU de consumo como RTX 3090, RTX 4090, RTX 4070, RTX 3060 de 12 GB y tambien en GPUs integradas o Apple Silicon con memoria unificada.
- GPU recomendadas para investigacion y mayor throughput: A100, H100 o L40S, aunque el modelo es pequeno y no las requiere.
- Opciones de despliegue: el autor proporciona un binario nativo en C++ (`choir_cli`) para evaluacion; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La latencia escala con el numero de pasadas configuradas (N=1 a 12).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| Braid Toroid 520M Surgical | 520,2M | no disponible | 0,763 BPB en `val_math`; 0,900 BPB en `val_general` | Apache 2.0 |
| Choir Toroid 520M (base, Step 80k) | 520,2M | no disponible | 3,99 en `val_math`; 18,25 en `val_general` | Apache 2.0 |
| LFM3-1,7B | 1,7B | no disponible | 0,767 BPB en `val_math`; Analogy/World 75,0% | no disponible |

Nota: las cifras de LFM3-1,7B provienen de referencias incluidas en la model card del autor (0,767 BPB superado por el 0,763 de este modelo y +15 pp en Analogy/World). No se dispone de comparativas adicionales con modelos de la misma categoria.

## Limitaciones y advertencias
- Es un checkpoint base preentrenado, no ajustado por instrucciones: no es adecuado para uso conversacional directo sin fine-tuning.
- Solo soporta ingles; la model card no documenta otros idiomas.
- Riesgo de alucinacion propio de un modelo de 520M entrenado sobre corpus web, sin filtros RLHF.
- La seleccion de datos se limita a tres dominios concretos; el rendimiento fuera de ellos depende del preentrenamiento base.
- No se documenta la longitud de contexto maxima del modelo, lo que limita su uso en tareas de ventana amplia.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos de los datos originales (FineWeb-Edu) en produccion.
- El modelo es experimental y poco utilizado (50 descargas, 0 likes en el Hub), sin validacion comunitaria amplia.
- El repositorio incluye dos ramas de pesos; es necesario elegir con cuidado `model.safetensors` (Surgical) frente a `uniform_control/model.safetensors` (control).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Multiqueue/braid-toroid-520m-surgical
- Modelo base: https://huggingface.co/Multiqueue/choir-toroid-520m
- Articulo del autor: https://azoa.online/writing/an-fmri-for-llms.html
