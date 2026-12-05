# Cold-ServeLabs/Kessan-15B-A2.5B-LoRA

## Resumen
Kessan-15B-A2.5B (決算) es un adaptador LoRA de tipo PEFT desarrollado por Cold-ServeLabs sobre el modelo base `openbmb/MiniCPM5-15B-A2.5B`, una arquitectura MoE de 15B parametros totales y 2.5B activos. El adaptador esta especializado en la lectura de informes financieros corporativos japoneses (`有価証券報告書`, presentados via EDINET) y en analisis fundamental de acciones: cribado deep-value, calculo de NCAV net-net, FCF yield y DCF a cinco anos. Resuelve cuatro problemas concretos del modelo base en este dominio: filtracion de caracteres chinos simplificados en prosa japonesa, bucles de razonamiento excesivamente largos, invencion de cifras de mercado (PER/PBR, precios objetivo) y manejo poco fiable de cifras contables en yenes de 13-14 digitos.

El adaptador es deliberadamente ligero: 16,48 MB en formato GGUF y 33 MB en formato PEFT, lo que permite anadirlo a una instancia del modelo base ya desplegada sin reentrenar ni redistribuir los pesos completos. Se distribuye junto con un toolkit Python de calculo y datos de mercado (`tools/kessan_mcp_tools.py`) y con un dataset SFT de 1.060 filas verificadas. Su relevancia actual reside en que habilita el analisis de filings japoneses en local sobre una unica GPU de consumo (12-16 GB VRAM), con velocidades de decodificacion de 83-90 tok/s gracias a los 2.5B parametros activos por token.

La licencia es Apache 2.0 y los idiomas declarados son japones e ingles, lo que lo hace adecuado tanto para inversores internacionales que estudian acciones japonesas como para inversores individuales japoneses que quieren procesar EDINET sin enviar datos privados a APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre MoE transformer `openbmb/MiniCPM5-15B-A2.5B` |
| Parametros totales | 8.626.176 (adaptador LoRA); 15B en el modelo base |
| Parametros activos | 2.5B por token en el modelo base (MoE) |
| Longitud de contexto | 524K nativa en el modelo base; benchmarks locales medidos a 4.096-8.192 tokens |
| Tipos de cuantizacion | GGUF (variante fusionada Q4_K_M de 8,5 GiB); adaptador PEFT en safetensors |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (adaptador de 16,48 MB y modelo fusionado de 9,02 GiB) |

## Arquitectura y entrenamiento
El adaptador es un LoRA aplicado sobre `openbmb/MiniCPM5-15B-A2.5B`, un modelo Mixture-of-Experts con 15B parametros totales y 2.5B activos por token. El entrenamiento se realizo mediante SFT supervisado sobre un dataset propio de 1.060 filas verificadas (publicado como `Cold-ServeLabs/Kessan-EDINET-Quant-SFT`), centrado en la lectura de informes anuales de valores japoneses y en tareas de analisis fundamental. El autor indica que el adaptador deja intactos los expertos enrutados y los embeddings del modelo base, preservando asi la ventana de contexto larga (524K tokens nativos) y el soporte nativo de tool calling en XML con etiquetas `function`.

Entre las innovaciones tecnicas destacadas por el autor figuran: la correccion de la filtracion de caracteres chinos simplificados en prosa japonesa (0/50 fugas en JFinQA frente a un 40,0% en el modelo base sobre EDINET-Bench), la reduccion de la longitud de las respuestas (3x-5,8x mas cortas), la preservacion del tool calling nativo (6/6 en pruebas de invocacion, con 34 invocaciones sobre 37 tareas de valoracion y 0 errores de ejecucion) y la integracion con un toolkit Python determinista para calculos contables y de valoracion, evitando que el modelo tenga que realizar aritmetica de 13-14 digitos en prosa.

## Capacidades
- Generacion de texto en japones e ingles con prosa financiera limpia y sin fugas de caracteres chinos simplificados.
- Comprension y extraccion de datos de informes anuales de valores japoneses (EDINET) y tablas financieras (JFinQA).
- Analisis fundamental: cribado deep-value, calculo de NCAV net-net, FCF yield y DCF a cinco anos.
- Tool calling nativo en XML con etiquetas `function`, preservado del modelo base.
- Integracion con el toolkit Python `tools/kessan_mcp_tools.py` para calculos deterministas y datos de mercado.
- Razonamiento multi-paso y flujos agente para investigacion financiera extendida.
- Capacidad multilingue limitada a japones e ingles.
- Modo de razonamiento con etiquetas think heredado del modelo base.

## Casos de uso
- Cribado masivo de filings EDINET: procesar en local 50-200 informes anuales japoneses y reducirlos a 3-5 finalistas con NCAV, multiplos y DCF auditados por Python, aprovechando el coste marginal cero y la privacidad del despliegue local.
- Analisis fundamental de acciones japonesas: extraer cifras contables exactas de informes de valores y combinarlas con el toolkit Python para calcular ratios y valoraciones sin que el modelo invente cifras de mercado.
- Inversores internacionales en renta variable japonesa: obtener resumenes estructurados en ingles de disclosures en japones, con el matiz de que el modelo responde en ingles pero lee el original japones.
- Inversores individuales japoneses: analizar tablas financieras y filings directamente en japones limpio sobre una unica GPU de consumo, sin enviar listas de seguimiento privadas a APIs en la nube.
- Flujo hibrido local-nube: usar Kessan localmente para el cribado cuantitativo y entregar solo las fichas limpias de los finalistas a un modelo frontier en la nube para analisis cualitativo de moat y redaccion de tesis.
- Investigacion agente multi-paso: sesiones extendidas de research financiero aprovechando la ventana de contexto larga del modelo base y el tool calling nativo.
- Automatizacion de due diligence: pipelines que combinan la comprension de filings con calculos deterministas para generar informes auditables de valoracion.

## Benchmarks y rendimiento
El autor reporta los siguientes datos en la model card. No se dispone de resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

| Metrica | Modelo base | Kessan-15B-A2.5B |
|---|---|---|
| Fugas de caracteres chinos en EDINET-Bench | 40,0% de los filings | no disponible |
| Fugas de caracteres chinos en JFinQA | no disponible | 0/50 |
| Longitud media de respuesta en preguntas financieras | 794-1.092+ tokens | 3x-5,8x mas corta |
| Timeouts en filings de prevision de resultados (EDINET-Bench) | 32,5% | no disponible |
| Tool calling nativo preservado | no disponible | 6/6 |
| Invocaciones de herramientas en 37 tareas de valoracion | no disponible | 34 (0 errores de ejecucion) |
| Decodificacion (iGPU AMD Radeon 8060S, Vulkan llama.cpp) | no disponible | 83-90 tok/s |
| Prefill de prompt | no disponible | hasta 1.585 tok/s |

## Requisitos de hardware
- VRAM estimada: aproximadamente 11,5 GiB en total a contexto de 8K, compuesto por 8,5 GiB del modelo base Q4_K_M (9,12 GB) mas 16,48 MB del adaptador LoRA.
- GPU recomendadas: RTX 4070, RTX 4080, RTX 5070 (12-16 GB VRAM) para escritorio; portatiles con memoria unificada de 16 GB o mas (Apple Silicon, AMD Strix Halo).
- Cabe en GPU de consumo: si, en tarjetas de 12-16 GB VRAM con cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp con backend Vulkan (medido por el autor), variante GGUF fusionada de 9,02 GiB sin necesidad de flag `--lora`, o PEFT sobre el modelo base con frameworks compatibles.
- Latencia y throughput: 83-90 tok/s de decodificacion y hasta 1.585 tok/s de prefill en iGPU AMD Radeon 8060S con Vulkan llama.cpp.

## Comparativa con modelos similares
No se dispone de datos de benchmarks comparativos con modelos alternativos en la informacion proporcionada. La comparativa cualitativa se limita al modelo base del que deriva el adaptador.

| Modelo | Parametros | Contexto | Especializacion | Licencia |
|---|---|---|---|---|
| Kessan-15B-A2.5B-LoRA | 8,6M en adaptador (15B base) | 524K (base) | Finanzas japonesas / EDINET | Apache 2.0 |
| openbmb/MiniCPM5-15B-A2.5B | 15B totales / 2.5B activos | 524K | Proposito general | no disponible |

## Limitaciones y advertencias
- El adaptador esta especializado exclusivamente en finanzas japonesas; su uso fuera de ese dominio puede degradar el rendimiento respecto al modelo base.
- Solo soporta japones e ingles; no se declaran otros idiomas.
- Los benchmarks locales del autor se midieron a contexto de 4.096-8.192 tokens, muy por debajo de la ventana nativa de 524K del modelo base; el rendimiento a contextos largos no esta verificado en la informacion disponible.
- El modelo base tiende a inventar cifras de mercado (PER/PBR, precios objetivo DCF) cuando no se le proporcionan; el adaptador mitiga esto parcialmente, pero la model card recomienda usar el toolkit Python para calculos deterministas en produccion.
- La aritmetica de cifras contables de 13-14 digitos no debe delegarse en prosa al modelo; requiere el calculador Python adjunto.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en tareas de valoracion sin datos de entrada completos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base subyacente debe verificarse por separado.
- El adaptador tiene solo 30 descargas y 0 likes en el momento de la ficha, lo que indica validacion externa limitada.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Enlaces
- Hugging Face del adaptador: https://huggingface.co/Cold-ServeLabs/Kessan-15B-A2.5B-LoRA
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- GGUF fusionado: https://huggingface.co/Cold-ServeLabs/Kessan-15B-A2.5B-GGUF
- Dataset SFT: https://huggingface.co/datasets/Cold-ServeLabs/Kessan-EDINET-Quant-SFT
- Coleccion Kessan: https://huggingface.co/collections/Cold-ServeLabs/kessan-6b12f752aebd9f0def6d16bd
- Sitio del autor: https://coldservelabs.com
- X del autor: https://x.com/Coldservelabs
- GitHub del autor: https://github.com/Cold-Serve-Labs
- Ko-fi del autor: https://ko-fi.com/coldservelabs
