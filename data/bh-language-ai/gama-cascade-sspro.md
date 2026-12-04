# BH-Language-AI/gama-cascade-sspro

## Resumen

GAMA Cascade es un sistema de composición de modelos orientado a GUI grounding y computer use, publicado por BH-Language-AI. No se trata de un modelo monolítico entrenado desde cero, sino de una cascada de decisión que orquesta tres modelos base: Qwen3.5-27B (con un adaptador LoRA propio de rango 64 entrenado durante 320 pasos), Indeed-UI-32B y KV-Ground-8B, junto con un juez de 32B para Set-of-Mark (SoM). El objetivo es localizar el elemento de interfaz correcto (texto o icono) a partir de una instrucción en lenguaje natural y una captura de pantalla.

El sistema se evaluó sobre ScreenSpot-Pro, el benchmark de referencia para grounding en pantallas de alta resolución, alcanzando un 85,71 % de precisión media (92,9 % en texto, 74,0 % en iconos) sobre 1.581 anotaciones con cero fallos de parseo. La entrada `GAMA-Cascade` figura en el leaderboard oficial del benchmark. La relevancia actual reside en que demuestra que una arquitectura de composición con puertas de desacuerdo y verificación por logprobs puede superar a modelos individuales más grandes sin reentrenamiento masivo.

La licencia del artefacto es Apache-2.0, pero la cascada incorpora un componente (KV-Ground-8B) bajo CC-BY-NC-SA, lo que condiciona el uso comercial del conjunto. Los idiomas declarados son bosnio, croata, serbio e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada de decisión sobre transformers multimodales (image-text-to-text); base Qwen3.5-27B + LoRA r64, Indeed-UI-32B, KV-Ground-8B, juez SoM 32B |
| Parametros totales | No disponible como cifra única; componentes de 27B, 32B y 8B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (evaluado en bf16) |
| Idiomas soportados | bs, hr, sr, en |
| Licencia | Apache-2.0 (con componente KV-Ground bajo CC-BY-NC-SA) |
| Formato de pesos | No disponible (librería transformers; se mencionan predicciones JSON, no pesos publicados) |

## Arquitectura y entrenamiento

La cascada aplica una política de decisión en cuatro niveles. Primero, el Qwen3.5-27B con LoRA propio evalúa cuatro recortes de la imagen (factores 1,0 / 0,70 / 0,50 / 0,35); si los cuatro coinciden dentro de 5/1000, se acepta su punto. En caso contrario, Indeed-UI-32B evalúa dos recortes (0,50 / 0,70) y, si coinciden dentro de 10/1000, se acepta su punto. Si tampoco, se recurre al fallback KV-Ground-8B. Por último, un mecanismo Set-of-Mark con juez de 32B marca puntos candidatos con insignias numeradas y líneas guía, y decide entre el punto del juez y el candidato previo según acuerdo (≤5/1000) o según la confianza PACE.

El adaptador LoRA (r64, 320 pasos) se entrenó sobre Qwen3.5-27B y aporta +0,57 pp sobre el modelo base con zoom (78,05 % frente a 77,48 %). La receta de zoom (recorte del 50 % con reescalado BICUBIC al tamaño original) aporta +6,3 pp frente a no aplicar zoom. PACE es una media ponderada del logprob de los dígitos de coordenadas, con peso creciente según el valor posicional (centenas > decenas > unidades), y alcanza un AUROC de 0,777 para predecir acierto sobre 400 muestras (correctas −0,50 frente a incorrectas −0,74). No se documentan datos de preentrenamiento propios ni etapas de RLHF/DPO; el sistema reutiliza modelos ya entrenados.

## Capacidades

- GUI grounding: localización de elementos de interfaz (texto e iconos) a partir de instrucción y captura de pantalla.
- Computer use (CUA): base para agentes que operan interfaces gráficas mediante clics coordinados.
- Decodificación greedy con modo thinking desactivado (etiquetas think no empleadas en la evaluación).
- Verificación de desacuerdo entre múltiples modelos y recortes como mecanismo de autoconfianza.
- Set-of-Mark con juez de 32B para desambiguación de candidatos.
- Confianza por logprobs de dígitos (PACE) para detectar coordenadas poco fiables.
- Capacidades multilingües limitadas a bs, hr, sr, en.
- No se documentan capacidades de tool calling, agentes multi-paso, audio ni generación de código.

## Casos de uso

- Automatización de pruebas de interfaz: la cascada localiza botones y campos por instrucción en lenguaje natural, permitiendo generar clics sintéticos en pipelines de QA sobre aplicaciones de escritorio.
- Agentes de operación de escritorio: integrado como módulo de grounding en un agente CUA que traduce tareas de usuario en coordenadas de clic sobre capturas de pantalla de alta resolución.
- Asistencia a accesibilidad: localización de controles de interfaz para usuarios que dictan acciones por voz, con la ventana de zoom compensando pantallas de alta densidad.
- RPA sobre aplicaciones legacy: sustitución de selectores frágiles por grounding visual, útil cuando el DOM no es accesible o la app es una imagen.
- Evaluación comparativa de modelos de grounding: la receta de zoom y el harness reproducible permiten medir modelos propios contra los cinco baselines publicados.
- Investigación en composición de modelos: la puerta de desacuerdo y PACE sirven como referencia para diseñar sistemas de enrutado entre modelos con verificación de confianza.
- Grounding multilingüe en bosnio, croata y serbio: aplicable a interfaces localizadas en esas lenguas, con el inglés como caso principal.

## Benchmarks y rendimiento

Resultados sobre ScreenSpot-Pro (1.581 anotaciones: 977 texto, 604 icono), métrica point-in-bbox inclusiva sin tolerancia, greedy, sin thinking.

| Modelo / version | avg | text | icon |
|---|---|---|---|
| GAMA Cascade v7 | 85,71 % | 92,9 % | 74,0 % |
| GAMA Cascade v6 | 85,58 % | 92,7 % | 74,0 % |
| GAMA Cascade v5 | 84,63 % | 91,4 % | 73,7 % |
| Indeed-UI-32B + zoom 50 % (medición propia) | 82,61 % | no disponible | no disponible |
| GUI-Owl-1.5-32B + zoom 50 % (medición propia) | 81,09 % | no disponible | no disponible |
| Indeed-UI-8B + zoom 50 % (medición propia) | 80,33 % | no disponible | no disponible |
| KV-Ground-8B + zoom 50 % (medición propia) | 80,20 % | no disponible | no disponible |
| Qwen3.5-27B stock + zoom 50 % | 77,48 % | 86,49 % | 62,91 % |
| Qwen3.5-27B + LoRA propio (r64, 320 pasos) | 78,05 % | 87,10 % | 63,41 % |
| Qwen3.5-27B stock sin zoom | 71,73 % | 83,01 % | 53,48 % |

Split-half ×20 sobre v7: media 86,00 %, mínimo 84,83 %; v7 ≥ v6 en 20/20 particiones. Distribución de la fuente de decisión en v7: 834 items por el 27B propio (4 recortes de acuerdo), 331 por Indeed-32B (2 recortes), 282 por SoM con acuerdo del 32B, 100 por fallback KV-Ground-8B y 34 por SoM tras caída de PACE. El autor declara explícitamente que no reclama el primer puesto ni un récord mundial, ya que la diferencia con las cifras públicas (85,1 / 85,33) cae dentro del intervalo de confianza.

## Requisitos de hardware

- Evaluación realizada en LUMI-G con 8× AMD MI250X (64 GB por GCD) en bf16.
- VRAM estimada: no disponible de forma agregada; los componentes de 27B y 32B en bf16 requieren del orden de 54-64 GB cada uno, y el de 8B en torno a 16 GB, por lo que la cascada completa no cabe en una GPU de consumo.
- GPU recomendadas: A100 80 GB, H100 80 GB o MI250X para los componentes de 27B/32B; el fallback de 8B puede ejecutarse en RTX 4090 (24 GB) con cuantización.
- No cabe en GPU de consumo en su configuración completa; solo el componente de 8B es viable en consumer.
- Opciones de despliegue: transformers con el harness oficial `likaixin2000/ScreenSpot-Pro-GUI-Grounding` (ruta Qwen-VL); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la cascada implica múltiples pasadas (hasta 4 recortes del 27B, 2 del 32B y el juez SoM), lo que multiplica el coste frente a una inferencia única.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-Pro (avg) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GAMA Cascade v7 | 27B + 32B + 8B (composición) | No disponible | 85,71 % | Apache-2.0 + componente CC-BY-NC-SA | Pesos no publicados; predicciones y verify.py sí |
| Indeed-UI-32B | 32B | No disponible | 82,61 % (medición propia) | Apache-2.0 | Hugging Face |
| GUI-Owl-1.5-32B | 32B | No disponible | 81,09 % (medición propia) | Apache-2.0 | Hugging Face |
| KV-Ground-8B | 8B | No disponible | 80,20 % (medición propia) | CC-BY-NC-SA | Hugging Face |

## Limitaciones y advertencias

- Point-in-bbox no equivale a usabilidad: un punto dentro de la caja no garantiza que el clic produzca la acción correcta en la aplicación.
- Los iconos son el punto débil: 74,0 % frente a 92,9 % en texto; toda la brecha se concentra ahí.
- Licencia mixta: KV-Ground-8B es CC-BY-NC-SA, lo que restringe el uso comercial de la cascada completa pese a que el artefacto se declare Apache-2.0.
- No se publican pesos del sistema ni del adaptador LoRA; solo predicciones y scripts de verificación.
- Riesgo de alucinación de coordenadas mitigado parcialmente por PACE y la puerta de desacuerdo, pero no eliminado.
- Idiomas limitados a bs, hr, sr, en; sin cobertura documentada de castellano.
- El propio autor reconoce que la ventaja frente a las cifras públicas (85,1 / 85,33) está dentro del intervalo de confianza y que el mínimo split-half (84,83 %) queda por debajo.
- El coste computacional de la cascada (múltiples pasadas de modelos de 27B y 32B) es elevado para producción en tiempo real.
- Corrección documentada: la cifra previa de GUI-Owl (80,86 %) fue retirada y sustituida por 81,09 % al publicarse el fichero de predicciones.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Leaderboard oficial ScreenSpot-Pro: https://gui-agent.github.io/grounding-leaderboard
- Predicciones y herramientas de verificación: https://github.com/gamai-io/cua/tree/main/predictions
- Harness de evaluación: https://github.com/likaixin2000/ScreenSpot-Pro-GUI-Grounding
- Modelo base Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B
- Modelo base Indeed-UI-32B: https://huggingface.co/intelligence-indeed/Indeed-UI-32B
- Modelo base KV-Ground-8B: https://huggingface.co/vocaela/KV-Ground-8B-BaseGuiOwl1.5-0315
