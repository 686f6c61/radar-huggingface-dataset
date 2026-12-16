# nbKPS/Inkling-2-Mini-Lean-GGUF

## Resumen

Inkling-2-Mini-Lean-GGUF es una derivación cuantizada y ligeramente afinada del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario nbKPS (Kith Precision Services) bajo licencia Apache 2.0. Se trata de una mezcla de expertos (MoE) de 26.976.354.816 parámetros totales con 24 capas, 128 expertos por capa y 8 activos por token, cuya característica principal es haber sido cuantizada a aproximadamente 3,30 bits por peso para que el modelo completo —sin podar ningún experto— quepa en una sola GPU de 24 GB.

El modelo es solo texto: la torre de visión del original no está incluida. Además de la cuantización IQ2_S/IQ3_S en los expertos y Q8_0 en atención, embeddings y salida, incorpora un pequeño ajuste fino con LoRA de rango 8 sobre las proyecciones de salida de atención de las capas 20-23, entrenado con respuestas generadas por el propio modelo. El contexto entrenado alcanza 1 millón de tokens.

Su relevancia práctica reside en que permite ejecutar un MoE de casi 27.000 millones de parámetros en hardware de consumo (RTX 3090, Strix Halo o Apple Silicon) con decodificación especulativa sin modelo borrador, mediante el servidor Annul, y con soporte en llama.cpp previa aplicación de un parche para el ancho de experto rellenado con ceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), 24 capas (capas 6-17 repetidas tres veces), 128 expertos por capa, 8 activos por token |
| Parametros totales | 26.976.354.816 |
| Parametros activos | No disponible (8 expertos activos por token; el numero exacto de parametros activos no se indica) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | IQ2_S, IQ3_S (expertos); Q8_0 (atención, embeddings y salida); F32 (cuatro salidas de atención afinadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (10.748.822.880 bytes, 3,30 bits por peso) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos con 24 capas, donde las capas 6 a 17 se aplican tres veces en bucle, con 128 expertos por capa y 8 activos por token. Los pesos de los expertos están cuantizados de forma mixta: IQ2_S para las proyecciones gate y up de las capas 0-19 e IQ3_S para las capas 20-23; en las proyecciones down, IQ3_S para las capas 0-5 y 20-23, e IQ2_S para las capas 6-19. Atención, embeddings y salida usan Q8_0, mientras que las cuatro salidas de atención afinadas se mantienen en F32. La matriz de importancia para la cuantización se calculó sobre texto general y sobre texto generado por el propio modelo.

El ajuste fino consistió en un LoRA de rango 8 sobre la proyección de salida de atención de las capas 20-23, entrenado con 73 prompts de programación, ingeniería de software, uso de herramientas agénticas, razonamiento y formato de respuesta, conservando únicamente las respuestas correctas y completas generadas por el propio modelo base. El LoRA se fusionó en los pesos a precisión completa. Una innovación técnica destacable es el relleno con ceros del ancho de experto: los expertos tienen un ancho de 1152 y los bloques IQ2_S/IQ3_S son de 256, por lo que las proyecciones down se rellenan con columnas de ceros hasta 1280 y la activación se rellena en tiempo de ejecución, de modo que el producto es exactamente el mismo que sin relleno. Esto requiere un parche en llama.cpp (etiqueta b12800) o el servidor Annul. La perplejidad en texto general (ventanas de 2048 tokens, 69 fragmentos) es de 6,128 ± 0,057, frente a 5,959 antes de la cuantización (+2,8 %).

## Capacidades

- Generación de texto en modo conversacional, con etiquetas think para razonamiento explícito.
- Programación y tareas de ingeniería de software, según los dominios del ajuste fino.
- Uso de herramientas y function calling en escenarios agénticos.
- Razonamiento multi-paso y planificación de agentes.
- Capacidades multilingües: no disponibles (los idiomas no están documentados).
- Contexto largo de hasta 1 millón de tokens, entrenado para esa longitud.
- Solo texto: no incluye visión ni audio (la torre de visión del original fue eliminada).

## Casos de uso

- Asistente de programación en local: el modelo puede generar y revisar código en un portátil o estación con GPU de 24 GB, gracias a su cuantización de 3,30 bits por peso y a su contexto de 1M tokens para incluir repositorios completos en la ventana.
- Agentes autónomos de uso de herramientas: su entrenamiento en uso agéntico y su soporte de tool calling lo hacen adecuado para bucles de planificación y ejecución con múltiples pasos, ejecutados en un servidor Annul con decodificación especulativa sin borrador.
- Análisis de documentos extensos: con 1M de tokens de contexto puede procesar contratos, informes técnicos o libros completos en una sola pasada, sin fragmentación.
- Atención al cliente con historial largo: conversaciones multi-turno con memoria extensa, desplegado en hardware de consumo como RTX 3090 o Strix Halo con 8 a 24 carriles concurrentes.
- Servicio de inferencia de bajo coste: al caber en una GPU de 24 GB y soportar lotes de hasta 16 peticiones concurrentes en Strix Halo (191 tok/s agregados), es viable para equipos pequeños o entornos de desarrollo.
- Evaluación e investigación de MoE cuantizados: útil para estudiar el impacto de la cuantización IQ2_S/IQ3_S y del relleno de ancho de experto en calidad y rendimiento, con perplejidad documentada.
- Generación de código en pipelines de CI/CD: integrado vía API compatible con endpoints (el repositorio está marcado como endpoints_compatible) para revisión automática de cambios o generación de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de calidad son de perplejidad:

| Metrica | Valor |
|---|---|
| Perplejidad en texto general (2048 tokens, 69 fragmentos) | 6,128 ± 0,057 |
| Perplejidad antes de cuantizar | 5,959 |
| Incremento por cuantización | +2,8 % |

Rendimiento medido con Annul (SoloSpec sin borrador, KV TQ4, contexto 1M):

| Hardware | Configuracion | Resultado |
|---|---|---|
| RTX 3090 (24 GB, sm_86, 8 carriles) | C=1 greedy thinking | 80,08 tok/s (B=6/N=5); 76,14 tok/s (B=8/N=6) |
| RTX 3090 | C=1 directo greedy / muestreo (t=0,7) | 68,38 / 67,73 tok/s |
| RTX 3090 | Prefill 2.716 tokens | 2.392,4 tok/s (TTFT 1,13 s) |
| RTX 3090 | C=4 greedy / muestreo | 125,80 / 112,83 tok/s agregados |
| RTX 3090 | C=8 greedy / muestreo | 249,34 / 243,56 tok/s agregados (+21,2 % sobre borrador separado) |
| AMD Ryzen AI Max+ 395 (128 GB, gfx1151, 24 carriles) | C=1 greedy thinking | 38,68 tok/s |
| AMD Ryzen AI Max+ 395 | Prefill 2.716 tokens | 1.547,4 tok/s (TTFT 1,75 s) |
| AMD Ryzen AI Max+ 395 | C=4 greedy / muestreo | 79,55 / 70,48 tok/s agregados |
| AMD Ryzen AI Max+ 395 | C=8 greedy / muestreo | 130,25 / 133,31 tok/s agregados (+32,7 % sobre borrador separado) |
| AMD Ryzen AI Max+ 395 | C=16 greedy / muestreo | 191,89 / 191,42 tok/s agregados (12,0 tok/s por carril) |

## Requisitos de hardware

- VRAM estimada: aproximadamente 10,7 GB de pesos (3,30 bits por peso), más caché KV; con cuantización TQ4 de KV cabe holgadamente en 24 GB para contexto de 1M.
- GPU recomendadas: NVIDIA RTX 3090 (24 GB, sm_86), AMD Ryzen AI Max+ 395 / Strix Halo (128 GB de memoria unificada, gfx1151) y Apple Silicon (arm64, Catalyst-Metal).
- Cabe en GPU de consumo: sí, en RTX 3090 de 24 GB; no se documentan pruebas en GPUs de menos memoria.
- Opciones de despliegue: servidor Annul (Apache 2.0, decodificación especulativa SoloSpec sin borrador, compresión KV TQ4) y llama.cpp con el parche `patches/inkling2-expert-pad-b12800.patch` sobre la etiqueta b12800 (tres cambios: cuantizador, cargador `inkling2` y grafo MoE).
- Latencia y throughput: ver tabla de benchmarks (TTFT de 1,13 s en RTX 3090 y 1,75 s en Strix Halo para prefill de 2.716 tokens; hasta 249 tok/s agregados en RTX 3090 con C=8).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural, el propio modelo base thinkingmachines/Inkling-2-Mini comparte arquitectura y parámetros (26.976.354.816) pero no está cuantizado, incluye torre de visión y no tiene el ajuste fino LoRA; su perplejidad antes de cuantizar es 5,959 frente a 6,128 de esta versión.

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini-Lean-GGUF | 26.976.354.816 (MoE) | 1M | No | Apache 2.0 | GGUF (3,30 bpw) |
| thinkingmachines/Inkling-2-Mini | 26.976.354.816 (MoE) | 1M | Si | No disponible | No disponible |

## Limitaciones y advertencias

- Es una derivación independiente de Kith Precision Services, no hecha ni avalada por Thinking Machines Lab.
- Solo texto: no incluye la torre de visión del modelo original.
- La cuantización a 3,30 bits por peso degrada la perplejidad un 2,8 % respecto a los pesos sin cuantizar.
- Los archivos con ancho de experto rellenado no se cargan en llama.cpp estándar: requieren el parche indicado o el servidor Annul.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un ajuste fino sobre respuestas propias del modelo, puede heredar y amplificar sesgos del base.
- Idiomas soportados no documentados; no hay garantía de cobertura multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero al ser un derivado conviene verificar las condiciones del modelo base.
- El ajuste fino se realizó con solo 73 prompts, por lo que su efecto es limitado y específico de los dominios cubiertos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nbKPS/Inkling-2-Mini-Lean-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Servidor Annul: https://github.com/Kith-Precision-Services/annul
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
