# EspenJD/NemoChonk-Flash-422B-A24B-Preview-TrellisMX

## Resumen

NemoChonk-Flash 422B-A24B-Preview-TrellisMX es una cuantización del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por el usuario EspenJD. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 422.000 millones de parámetros totales y 24.000 millones activos, diseñado para ejecutarse íntegramente en la VRAM de dos GPU NVIDIA Blackwell de 96 GB, incluyendo visión, un drafter integrado para decodificación especulativa y más de 1,5 millones de tokens de caché KV.

La relevancia de esta ficha radica en que demuestra que un modelo MoE de 422B puede desplegarse en hardware de estación de trabajo de gama alta (dos RTX PRO 6000 Blackwell) mediante cuantización agresiva por expertos (2,83 bits de media) y técnicas de corrección de error. El repositorio ocupa 180,8 GB y contiene únicamente los pesos cuantizados; la ejecución requiere el paquete FLARE y el motor HyperFlare de NVIDIA, y no es compatible con Transformers, vLLM, SGLang ni llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con capas Gated DeltaProduct y encoder de visión |
| Parámetros totales | 422B |
| Parámetros activos | 24B (A24B) |
| Longitud de contexto | Más de 1,5 millones de tokens de caché KV (contexto máximo no especificado) |
| Tipos de cuantización | TrellisMX P8 (2,5, 3 o 4 bits por experto, 2,83 bits de media); MXFP8 con GPTQ para pesos compartidos y proyecciones; capas Gated DeltaProduct, routers, encoder de visión, embeddings y cabeza de salida sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | TrellisMX (formato propio de HyperFlare), dividido en `trellismx_tp2/` para dos GPU |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 422B parámetros totales y 24B activos, complementado con capas Gated DeltaProduct (una variante de atención lineal) y un encoder de visión que habilita la pipeline image-text-to-text. La cuantización TrellisMX asigna bits por experto de forma adaptativa: los expertos más relevantes reciben más bits (hasta 4), con una asignación independiente por capa, mientras que los expertos compartidos, las capas feed-forward densas y las proyecciones de query y output de atención se cuantizan a 8 bits MXFP8 redondeado con GPTQ. Los 18.944 expertos enrutados de 36 capas y el drafter se cuantizan con TrellisMX P8.

El proceso de cuantización incluye eliminación de neuronas muertas (pesos exactamente cero en cinco capas, sin cambio en la salida), calibración con texto en el formato de chat propio del modelo (incluyendo modo thinking, llamadas a herramientas y documentos largos) y una fase de corrección de error en la que los pesos sin cuantizar y los de 8 bits se reentrenan brevemente para imitar al modelo original, con el resultado fusionado en los pesos sin coste adicional de memoria o velocidad. El modelo base es una versión preview de Mistral.

## Capacidades

- Generación de texto y razonamiento de alto esfuerzo (modo thinking con etiquetas think).
- Razonamiento matemático avanzado: resuelve problemas de competición (AIME, HMMT, MathArena, ArXivMath) y tareas de programación competitiva (AtCoder).
- Generación y comprensión de código.
- Visión e image-text-to-text mediante encoder de visión integrado.
- Tool calling / function calling: 95 de 100 puntos en tool-eval-bench con 92 escenarios.
- Decodificación especulativa con drafter integrado para acelerar la inferencia.
- Procesamiento de documentos largos: recuperación de hechos en textos de hasta 945.000 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto extenso gracias a su caché KV de más de 1,5 millones de tokens, manteniendo coherencia en hilos largos con llamadas a herramientas para consultar sistemas internos.
- Generación de código en producción: con 95/100 en tool-eval-bench y capacidad de razonamiento sobre problemas de programación competitiva, puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y corrección automática de errores.
- Análisis de documentos extensos: la recuperación verificada de hechos ocultos en textos de 107K a 945K tokens lo hace adecuado para auditoría legal, análisis de contratos o revisión de informes técnicos de gran volumen.
- Razonamiento matemático y científico: sus resultados en AIME 2026, HMMT, GPQA Diamond y ArXivMath lo sitúan para asistencia en investigación, verificación de demostraciones y resolución de problemas cuantitativos.
- Procesamiento de imagen y texto combinados: la pipeline image-text-to-text permite extracción de información de capturas, diagramas o documentos escaneados junto con instrucciones textuales.
- Agentes multi-paso con herramientas: la combinación de tool calling, modo thinking y decodificación especulativa permite construir agentes que planifican, ejecutan llamadas y razonan sobre resultados intermedios.
- Despliegue en estación de trabajo de dos GPU: laboratorios y equipos con dos RTX PRO 6000 Blackwell pueden servir el modelo con hasta 16 peticiones concurrentes y 2 de imagen según la receta de exportación.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Divergencia KL en respuestas de 101 chats (4.017 posiciones) | 0,013 media; 0,002 mediana |
| Mismo token más probable que el original, mismo texto | 95,8 % |
| Divergencia KL en documentos planos (2.400 posiciones, media de tres ejecuciones) | 0,041 |
| Divergencia KL en texto que el modelo solo lee en chat (809 posiciones) | 0,37 media; 0,03 mediana |
| 200 problemas difíciles (AIME 2026, HMMT feb 2026, MathArena Apex, ArXivMath sep 2026, GPQA Diamond, AtCoder vía LiveCodeBench) | 179 correctos frente a 177 del original en la API de Mistral (+1,0 puntos, IC 95 % de -1,5 a +4,0) |
| GSM8K (1.319 problemas, temperatura 0) | 97,9 % (IC 95 % de 96,9 a 98,5 %) |
| Tool calls (92 escenarios, tool-eval-bench) | 95 de 100 puntos |
| Tres hechos y una suma en texto de 8K tokens, 500 repeticiones | 500 de 500 correctos |
| Cinco códigos ocultos en textos de 107K, 231K, 562K y 945K tokens (build anterior de los mismos pesos) | todos encontrados |

Nota: las respuestas de chat para la divergencia KL fueron escritas por una versión anterior de la cuantización; el modelo original no se ejecutó en GSM8K ni en la prueba de herramientas. La divergencia KL se mide en el servidor contra el modelo original (menor es mejor, 0 es idéntico).

## Requisitos de hardware

- VRAM: el modelo ocupa 181 GB y está pensado para ejecutarse íntegramente en la VRAM de dos GPU de 96 GB (192 GB totales), sin offload a CPU.
- GPU recomendadas: dos NVIDIA Blackwell de 96 GB. Se ha probado con una RTX PRO 6000 Blackwell Workstation Edition y una Max-Q Workstation Edition; dos tarjetas iguales no han sido probadas.
- Consumer GPU: no cabe en ninguna GPU de consumo (RTX 4090, 5090, etc.); requiere hardware de estación de trabajo o servidor.
- Despliegue: exclusivamente mediante HyperFlare (NVIDIA) y el paquete prepared EspenJD/NemoChonk-Flash-422B-A24B-Preview-TrellisMX-FLARE, que no necesita Python ni compilación de kernels. Transformers, vLLM, SGLang y llama.cpp no pueden cargar estos pesos.
- Construcción propia: receta `nemochonk-flash-trellismx` en el repositorio EspenJD/hyperflare-recipes (rama nemochonk-flash), con Linux (Ubuntu 24.04), uv, CUDA toolkit y ambas GPU libres; parámetros de exportación `--max-concurrency 16 --image-concurrency 2 --prefill-chunk-size 3200`.
- Latencia y throughput: no disponibles; la receta indica concurrencia máxima de 16 peticiones de texto y 2 de imagen, y decodificación especulativa con drafter integrado.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash 422B-A24B-Preview-TrellisMX (esta ficha) | 422B | 24B | >1,5M tokens de caché KV | Mistral 5 Ecosystem Open-Weight License | Pesos TrellisMX en HF; requisito HyperFlare |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (original) | 422B | 24B | no disponible en la información | Mistral 5 Ecosystem Open-Weight License | Pesos sin cuantizar en HF |
| Alternativas de misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada; la única comparación directa disponible es con el modelo original, con +1,0 puntos en los 200 problemas difíciles y divergencia KL de 0,013 en chats.

## Limitaciones y advertencias

- La cuantización no es sin pérdida: la divergencia KL frente al original es de 0,013 en chats y 0,041 en documentos planos, y el texto que el modelo solo lee en chat muestra 0,37 de media.
- El modelo base es una versión preview de Mistral, por lo que su comportamiento y disponibilidad pueden cambiar.
- Compatibilidad restringida: solo funciona con HyperFlare; no es cargable en Transformers, vLLM, SGLang ni llama.cpp.
- Hardware validado parcialmente: probado con una RTX PRO 6000 Blackwell Workstation Edition y una Max-Q Workstation Edition; dos tarjetas iguales no han sido probadas.
- Licencia: Mistral 5 Ecosystem Open-Weight License. La sección 2 exige licencia separada de Mistral para negocios de model-as-a-service y para empresas con más de 1.000 millones de dólares de ingresos en 12 meses.
- Idiomas soportados no disponibles en la información; no se puede evaluar cobertura multilingüe.
- No se han publicado datos de sesgos, tasas de alucinación ni latencias; el riesgo de alucinación debe asumirse como el del modelo base preview.
- Los resultados de GSM8K y tool-eval-bench se obtuvieron con la cuantización, no con el modelo original, lo que impide una comparación directa.

## Enlaces

- Repositorio de pesos cuantizados: https://huggingface.co/EspenJD/NemoChonk-Flash-422B-A24B-Preview-TrellisMX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Paquete listo para ejecutar: https://huggingface.co/EspenJD/NemoChonk-Flash-422B-A24B-Preview-TrellisMX-FLARE
- Motor HyperFlare: https://github.com/NVIDIA/hyperflare-inference
- Recetas de cuantización: https://github.com/EspenJD/hyperflare-recipes (rama nemochonk-flash)
- Notas de la receta: https://github.com/EspenJD/hyperflare-recipes/blob/nemochonk-flash/docs/models/mistral.md
- Licencia: LICENSE.md en el repositorio de pesos
- Créditos: CREDITS.md en el repositorio de pesos
