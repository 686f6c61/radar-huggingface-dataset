# abenzerps/Inkling-2-Mini-GSQ-RCO-GGUF

## Resumen

Inkling-2-Mini es un modelo multimodal de tipo Looped Sparse MoE desarrollado por Thinking Machines, distribuido en este repositorio como cuantizaciones GGUF de precisión mixta (esquema GSQ-RCO) para su uso con `llama.cpp`. El modelo combina entrada de imagen y texto (pipeline `image-text-to-text`) con generación de texto y razonamiento, y cuenta con 26.070.385.536 parámetros totales según los pesos en safetensors del modelo base, de los cuales aproximadamente 3,4B son activos en bruto y 5,4B efectivos, distribuidos en 128 expertos con enrutamiento top-8.

La relevancia de esta ficha concreta reside en el trabajo de cuantización: el autor ofrece tres variantes (IQ2_XS, IQ3_XS e IQ4_XS) que comprimen el modelo desde los 52,23 GB del BF16 de referencia hasta 8,48 GB en el caso más agresivo, manteniendo una fidelidad alta respecto al original. Según los datos de la model card, la variante IQ3_XS alcanza una puntuación global de 87,80 frente a los 87,66 del BF16 en el conjunto de evaluación del autor, lo que la convierte en la opción recomendada para equipos con 16 GB de VRAM.

El modelo soporta una ventana de contexto de hasta 1M de tokens mediante una combinación de atención deslizante híbrida y atención global, e incluye add-ons opcionales para proyección visual (`mmproj`) y decodificación especulativa (`dspark`). La licencia es Apache 2.0 y el repositorio acumula 39.350 descargas y 56 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Looped Sparse MoE (mezcla de expertos con bucle de capas), multimodal visión + texto |
| Parámetros totales | 26.070.385.536 (26,1B) |
| Parámetros activos | 3,4B en bruto / 5,4B efectivos; 128 expertos, top-8 |
| Longitud de contexto | Hasta 1M tokens (atención deslizante híbrida + atención global) |
| Tipos de cuantización | GGUF: IQ2_XS (2,60 bpw), IQ3_XS (3,55 bpw), IQ4_XS (4,15 bpw); referencia BF16 (16,00 bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para `llama.cpp`); add-ons `mmproj` (BF16, Q8_0) y `dspark` (Q8_0, BF16) |

## Arquitectura y entrenamiento

La arquitectura es un Looped Sparse MoE, es decir, una mezcla de expertos dispersa en la que las capas se recorren en bucle (48 pasadas de router según la documentación de benchmarks del autor). El modelo cuenta con 128 expertos y activa los 8 mejores por token (top-8), lo que da lugar a 3,4B parámetros activos en bruto y 5,4B efectivos sobre un total de 26,1B. Esta configuración permite un coste de inferencia muy inferior al de un modelo denso del mismo tamaño, a cambio de una mayor complejidad en el enrutamiento. El modelo es multimodal: procesa imagen y texto, con un proyector visual separado (`mmproj`) que se carga opcionalmente.

El contexto se gestiona mediante una combinación de atención deslizante por ventanas y atención global, lo que permite alcanzar hasta 1M de tokens. El autor de la cuantización documenta una métrica específica de fidelidad del router ("48-Pass Router Overlap") que mide la coincidencia de selección de expertos top-8 con el BF16 a lo largo de las 48 pasadas de capas bucleadas; los valores oscilan entre el 80,15% de IQ2_XS y el 83,69% de IQ4_XS. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento, con soporte de modo de razonamiento (`--reasoning-format auto`, `reasoning_effort=high` en la evaluación del autor).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), mediante el proyector visual opcional `mmproj`.
- Generación de código: evaluado con HumanEval+ en la model card.
- Matemáticas y código: evaluado en el desglose de fidelidad por dominio (Code+Math).
- Tool calling / function calling: evaluado con BFCL Multiple en la model card.
- Razonamiento multi-paso y uso agéntico: evaluado en el dominio Tool/Agentic del desglose de fidelidad.
- Capacidad de contexto largo: evaluado con la prueba Needle a 32k/64k.
- Decodificación especulativa mediante el add-on `dspark` (cabeza Markov en BF16, sin pérdida según el autor).
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia conversacional multi-turno con documentos extensos: gracias a su ventana de hasta 1M tokens y a la atención híbrida, el modelo puede mantener el hilo de conversaciones con historiales muy largos o con corpus de referencia completos sin truncar.
- Generación de código en pipelines de desarrollo: el modelo obtiene un 94,5% en HumanEval+ en las variantes IQ3_XS e IQ4_XS según la model card, y puede integrarse en flujos de autocompletado o revisión de código con `llama-server`.
- Automatización de tareas agénticas con llamadas a herramientas: la evaluación BFCL Multiple (82,0% en IQ3_XS, 87,0% en IQ4_XS) indica que el modelo es adecuado para orquestar funciones y APIs en flujos multi-paso.
- Análisis de documentos con imágenes: al ser multimodal, puede procesar capturas, diagramas o formularios escaneados junto con texto, usando el proyector `mmproj` en BF16 (642 MB) o Q8_0 (346 MB).
- Despliegue en estaciones de trabajo con GPU de consumo: la variante IQ2_XS (8,48 GB) permite servir 128k de contexto con tan solo 11,0 GiB de VRAM, según la tabla de hardware del autor, lo que habilita prototipos locales en tarjetas de 12 GB.
- Servicio de inferencia con throughput mejorado: el add-on `dspark` (Q8_0, 504 MB) añade decodificación especulativa sin pérdida sobre `llama.cpp` mainline, útil para reducir la latencia en producción.
- Evaluación de instrucciones y cumplimiento de formato: con un 95,0% en IFEval en IQ3_XS, el modelo es adecuado para tareas de extracción estructurada y generación con formato estricto.

## Benchmarks y rendimiento

Resultados publicados en la model card del autor, evaluados con `llama.cpp b12717`, `-fa on`, `-ctk f16 -ctv f16`, `--jinja`, `--reasoning-format auto`, `temp=1.0`, `top_p=1.0`, `reasoning_effort=high` y sin recuperación en salidas truncadas. La puntuación global es la media macro equiponderada de las 5 tareas.

| Modelo | bpw | Tamaño | IFEval | 32k/64k Needle | HumanEval+ | BFCL Multiple | MMLU-Pro | Global | vs BF16 |
|---|---|---|---|---|---|---|---|---|---|
| BF16 (referencia) | 16,00 | 52,23 GB | 92,0% | 100,0% | 93,3% | 84,5% | 68,5% | 87,66 | 100,0% |
| IQ4_XS | 4,15 | 13,58 GB | 89,0% | 100,0% | 94,5% | 87,0% | 69,5% | 88,00 | 100,4% |
| IQ3_XS (recomendado) | 3,55 | 11,64 GB | 95,0% | 100,0% | 94,5% | 82,0% | 67,5% | 87,80 | 100,2% |
| IQ2_XS | 2,60 | 8,48 GB | 91,0% | 95,8% | 92,1% | 78,5% | 62,5% | 83,98 | 95,8% |

Desglose de fidelidad por dominio (KLD, Same Top Token, perplejidad y solapamiento del router en 48 pasadas):

| Modelo | Tamaño | Wiki KLD (Top-1 / PPL) | Code+Math KLD (Top-1 / PPL) | Tool KLD (Top-1 / PPL) | Router overlap |
|---|---|---|---|---|---|
| IQ4_XS | 13,58 GB | 0,0159 (94,90% / 6,86) | 0,0052 (97,85% / 2,32) | 0,0052 (98,01% / 1,95) | 83,69% |
| IQ3_XS | 11,64 GB | 0,0336 (92,28% / 6,96) | 0,0134 (96,63% / 2,35) | 0,0126 (96,43% / 1,96) | 82,76% |
| IQ2_XS | 8,48 GB | 0,1178 (86,15% / 7,49) | 0,0382 (94,39% / 2,42) | 0,0393 (93,96% / 1,98) | 80,15% |

Fidelidad global de la cuantización (media sobre WikiText-2, Code+Math y Tool/Agentic, 120 × 512 fragmentos frente a BF16):

| Fichero | bpw | Tamaño | KLD medio | Same Top Token |
|---|---|---|---|---|
| IQ2_XS | 2,60 | 8,48 GB | 0,0651 | 91,5% |
| IQ3_XS | 3,55 | 11,64 GB | 0,0199 | 95,1% |
| IQ4_XS | 4,15 | 13,58 GB | 0,0088 | 96,9% |

## Requisitos de hardware

- VRAM estimada para 128k de contexto (según tabla del autor):
  - IQ2_XS (8,48 GB): 11,0 GiB con caché KV `q4_0` y `-ub 96`; indicado para GPU de 12 GB o Mac de 16 GB.
  - IQ3_XS (11,64 GB): 14,9 GiB con caché KV `q8_0` y `-ub 96`; indicado para GPU de 16 GB o Mac de 24 GB.
  - IQ4_XS (13,58 GB): 16,7 GiB con caché KV `q8_0` y `-ub 256`; indicado para GPU de 24 GB o Mac de 32 GB.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible; las cifras de VRAM permiten inferir compatibilidad con tarjetas de consumo de 12, 16 y 24 GB.
- Cabe en GPU de consumo: sí, las tres variantes según los umbrales anteriores.
- Opciones de despliegue: `llama.cpp` (binario `llama-server` con `-hf`), con soporte de `--jinja`, `-fa on`, caché KV cuantizada (`-ctk`/`-ctv`), `--reasoning-format auto` y decodificación especulativa con `-md` para el drafter `dspark`.
- Add-ons: `mmproj-Inkling-2-Mini-BF16.gguf` (642 MB, codificación de imagen en GPU ~9× más rápida) o `mmproj-Inkling-2-Mini-Q8_0.gguf` (346 MB); `dspark-Inkling-2-Mini-Q8_0.gguf` (504 MB) o `dspark-Inkling-2-Mini-BF16.gguf` (749 MB).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la información proporcionada. La comparación disponible se limita a las distintas cuantizaciones del propio modelo frente a su referencia BF16:

| Versión | bpw | Tamaño | Global | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BF16 (referencia) | 16,00 | 52,23 GB | 87,66 | Apache 2.0 | Pesos del modelo base |
| IQ4_XS | 4,15 | 13,58 GB | 88,00 | Apache 2.0 | GGUF en este repo |
| IQ3_XS | 3,55 | 11,64 GB | 87,80 | Apache 2.0 | GGUF en este repo |
| IQ2_XS | 2,60 | 8,48 GB | 83,98 | Apache 2.0 | GGUF en este repo |

## Limitaciones y advertencias

- La variante IQ2_XS pierde fidelidad de forma apreciable: KLD medio de 0,0651 frente a 0,0199 de IQ3_XS, Same Top Token del 91,5% y caída al 62,5% en MMLU-Pro. No es recomendable para tareas que requieran razonamiento complejo.
- El solapamiento del router MoE con BF16 se sitúa entre el 80,15% y el 83,69%, lo que implica que en torno a un 16-20% de las selecciones de expertos difieren del modelo original; el impacto es mayor en contextos de código y herramientas.
- Los benchmarks publicados son del autor de la cuantización, no de Thinking Machines; las cifras de BF16 incluidas como referencia proceden de la misma evaluación y deben interpretarse en ese marco.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos en la documentación disponible.
- El uso comercial está permitido por la licencia Apache 2.0, pero conviene verificar las condiciones del modelo base `thinkingmachines/Inkling-2-Mini` por si añade restricciones adicionales.
- El contexto de 1M tokens requiere caché KV cuantizada para caber en VRAM de consumo; sin ella, los requisitos de memoria aumentan significativamente.
- La decodificación especulativa con `dspark` requiere una versión de `llama.cpp` mainline compatible; el autor indica que la cabeza Markov es sin pérdida en BF16, pero no se detallan pruebas de regresión en todas las configuraciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abenzerps/Inkling-2-Mini-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Solicitud de modelos del autor: https://abenzerps.com/request-a-model/
- GitHub del autor: https://github.com/abenzerps
- Paper de referencia citado en los tags: arxiv:2604.18556
- Paper de referencia citado en los tags: arxiv:2605.00649
