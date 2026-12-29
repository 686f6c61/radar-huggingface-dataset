# IvGeniy04/Ornith-1.5-9B-Heretic-NPU2

## Resumen
Ornith-1.5-9B-Heretic-NPU2 es una cuantización en formato `q4nx` de FastFlowLM del modelo abliterado (eliminación de conductas de rechazo) DanMurdoch/Ornith-1.5-9B-Heretic, a su vez derivado de ornith-ai/Ornith-1.5-9B. Lo publica el usuario IvGeniy04 y está pensado para ejecutarse en la NPU integrada de procesadores AMD Ryzen AI (XDNA 2 / `aie2p`) mediante FastFlowLM (`flm`) ≥ v1.0.17.

El modelo base es un transformer híbrido de 9B parámetros con 24 capas de atención lineal Gated DeltaNet y 8 capas de atención completa, un vocabulario de 248k tokens y una torre de visión idéntica a la de Qwen3.5-9B. Es multimodal (texto e imagen), soporta tool calling y razonamiento previo a la respuesta mediante etiquetas think, y admite contextos largos (8192 por defecto, verificado hasta 32 768).

Su relevancia radica en que empaqueta un modelo de 9B multimodal y "uncensored" en un formato optimizado para NPU, un nicho con pocas alternativas de código abierto, e incorpora compatibilidad sin cambios con un borrador de decodificación especulativa (DFlash) que acelera la inferencia manteniendo la salida del modelo principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 24 capas Gated DeltaNet (atencion lineal) + 8 capas de atencion completa, torre de vision tipo Qwen3.5-9B |
| Parametros totales | ~7,13 GB de pesos cuantizados (modelo nominal de 9B; cifra de parametros exacta no disponible) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 8192 por defecto; verificado hasta 32 768 |
| Tipos de cuantizacion | q4nx: mayoritariamente Q4_K, cabeza de salida Q8_0, proyecciones alpha/beta de DeltaNet en Q8_0 + copia BF16 para prefill, embeddings/normas/torre de vision en BF16 |
| Idiomas soportados | en, uk |
| Licencia | apache-2.0 |
| Formato de pesos | q4nx (FastFlowLM; no cargable por otros runtimes). Existe el GGUF de origen Q4_K_M |

## Arquitectura y entrenamiento
La arquitectura es un transformer híbrido: 24 capas con Gated DeltaNet (atención lineal con estado recurrente) más 8 capas de atención completa, un vocabulario de 248k tokens y una torre de visión igual a la de Qwen3.5-9B. Se elimina el bloque MTP/nextn (`blk.32`), de modo que el motor q4nx ejecuta 32 capas decodificadoras. Los detalles de datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La conversión parte de `Ornith-1.5-9B-Heretic-Q4_K_M.gguf` (Q4_K con matriz de importancia calibrada sobre `calibration_datav5.txt`) usando ROCm/FLM_Q4NX_Converter con parches de Qwen3.5-9B (packing Q4_K, copias BF16 de prefill para alpha/beta). Los embeddings se toman exactos del checkpoint BF16 original, la cabeza de salida se recuantiza a Q8_0 desde Q6_K y la torre de visión (`vision_weight.q4nx`) es bit a bit idéntica a la build oficial. Se verificó tensor a tensor contra FastFlowLM/Qwen3.5-9B-NPU2 (475 tensores, 7 132 498 128 bytes) con conversión determinista. El finetune Heretic es una ablación ARA que retira el comportamiento de rechazo manteniendo calidad; según el autor del modelo de origen (medido sobre Q8_0, no remedido en esta build): tasa de rechazo 3/100, KL frente al base 0,0200, HumanEval 87,80 %, IFEval 73,94 %, MBPP 74,20 % y TruthfulQA 63,53 %.

## Capacidades
- Generación de texto conversacional con modo de razonamiento previo (etiquetas think).
- Comprensión de imagen junto con texto (pipeline image-text-to-text).
- Tool calling y function calling; ejecución de agentes y razonamiento multi-paso.
- Codificación y tareas de instrucción (datos del autor en el modelo de origen: HumanEval 87,80 %, IFEval 73,94 %, MBPP 74,20 %).
- Contexto largo: 8192 por defecto, hasta 32 768 verificado.
- Multilingüe limitado a inglés y ucraniano (en, uk).
- Sin comportamiento de rechazo (abliterated/heretic), orientado a uso sin filtros.
- Decodificación especulativa compatible con el borrador DFlash oficial (7 tokens propuestos por paso).

## Casos de uso
- Asistente local en portátiles o mini-PC con Ryzen AI: ejecuta el modelo en la NPU (XDNA 2) liberando la GPU, útil para aplicaciones de escritorio sensibles a la privacidad.
- Análisis de documentos e imágenes sin conexión: su pipeline image-text-to-text permite extraer información de capturas, formularios o diagramas con 8192 tokens de contexto.
- Agente de automatización de tareas: el soporte de tool calling y de razonamiento previo (etiquetas think) facilita encadenar llamadas a funciones en flujos multi-paso.
- Generación de código en entornos locales: con HumanEval 87,80 % (cifra del modelo de origen) y tool calling puede integrarse en editores o scripts de desarrollo sin depender de la nube.
- Prototipado de modelos sin censura para investigación: al no presentar rechazos, es adecuado para estudiar seguridad, sesgos y alineación (con las advertencias legales y éticas correspondientes).
- Servicio HTTP local vía `flm serve` o Lemonade Server: expone el modelo como endpoint compatible con clientes OpenAI, integrable en pipelines internos.
- Aceleración con DFlash: en cargas interactivas, el borrador especulativo (7 tokens, 747 MB) reduce el tiempo por token sin alterar las respuestas del modelo principal.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks medidos específicamente para esta build q4nx. El autor del modelo de origen (DanMurdoch/Ornith-1.5-9B-Heretic) reporta las siguientes cifras sobre Q8_0, no remedidas aquí:

| Benchmark | Resultado (Q8_0, modelo de origen) | Nota |
|---|---|---|
| Refusal rate | 3/100 | Medida del autor |
| KL vs base | 0,0200 | Divergencia frente a Ornith-1.5-9B |
| HumanEval | 87,80 % | No remedido en q4nx |
| IFEval | 73,94 % | No remedido en q4nx |
| MBPP | 74,20 % | No remedido en q4nx |
| TruthfulQA | 63,53 % | No remedido en q4nx |

No hay datos de la build q4nx ni comparativas de throughput o latencia en la información disponible.

## Requisitos de hardware
- NPU AMD Ryzen AI con arquitectura XDNA 2 (`aie2p`), obligatoria para este formato.
- Disco: ~8,2 GB para el repositorio (model.q4nx 7,13 GB + vision_weight.q4nx 1,03 GB + tokenizador/configuración).
- No utilizable en GPU consumer convencionales ni en CPU: `q4nx` solo se carga con FastFlowLM ≥ v1.0.17.
- Software: FastFlowLM (`flm`) ≥ v1.0.17 con kernels Qwen3.5-9B (`xclbin_folder: Qwen3.5-9B-NPU2`); opcionalmente Lemonade Server.
- Registro manual necesario: no está en el catálogo por defecto de FLM; hay que clonar la entrada `ornith1.5` → `9b` en `~/.config/flm/model_list.json` y enlazar la carpeta.
- Decodificación especulativa opcional con IvGeniy04/Ornith-1.5-9B-DFlash-NPU2 (747 MB).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidades | Licencia | Estado |
|---|---|---|---|---|---|
| Ornith-1.5-9B-Heretic-NPU2 (este) | 9B nominales, q4nx | 8192 (32 768 verificado) | Texto, imagen, tool calling, razonamiento, sin rechazos | apache-2.0 | Publicado (66 descargas al consultar) |
| FastFlowLM/Ornith-1.5-9B-NPU2 | 9B nominales, q4nx | No disponible | Mismo base sin ablación; texto, imagen, tool calling | No disponible | Oficial de FLM |
| DanMurdoch/Ornith-1.5-9B-Heretic | 9B nominales, GGUF | No disponible | Heretic en GGUF, sin formato NPU | No disponible | Base del modelo |
| ornith-ai/Ornith-1.5-9B | 9B nominales | No disponible | Modelo original con rechazos | No disponible | Base original |

## Limitaciones y advertencias
- La cuantización reduce precisión: los benchmarks del modelo de origen son Q8_0 y no se han vuelto a medir en q4nx.
- Al ser abliterated (sin rechazos), el modelo puede producir contenido sensible; el despliegue exige moderación y controles propios.
- Riesgo de alucinación inherente a modelos de 9B, especialmente en contextos largos y razonamientos encadenados.
- Idiomas limitados a inglés y ucraniano; el castellano no está entre los idiomas declarados.
- Dependencia estricta de hardware y software: solo FastFlowLM ≥ 1.0.17 en Ryzen AI (XDNA 2); no es portable a otros runtimes ni GPUs.
- El bloque MTP eliminado y otros cambios de conversión pueden afectar a la calidad; la verificación se hizo en tensores, no en rendimiento.
- Requiere registro manual en el catálogo de FLM y la ruta de `xclbin_folder` correcta; errores de configuración impiden el arranque.
- Contexto máximo dependiente de memoria NPU: 32 768 está verificado según el autor, pero no se documentan degradaciones en ese régimen.
- Licencia apache-2.0: consta para esta build, pero la licencia del modelo base original no está indicada; verificar antes de uso comercial.

## Enlaces
- https://huggingface.co/IvGeniy04/Ornith-1.5-9B-Heretic-NPU2
- https://huggingface.co/DanMurdoch/Ornith-1.5-9B-Heretic
- https://huggingface.co/DanMurdoch/ornith-1.5-9b-heretic-GGUF
- https://huggingface.co/ornith-ai/Ornith-1.5-9B
- https://huggingface.co/FastFlowLM/Ornith-1.5-9B-NPU2
- https://huggingface.co/FastFlowLM/Qwen3.5-9B-NPU2
- https://huggingface.co/IvGeniy04/Ornith-1.5-9B-DFlash-NPU2
- https://github.com/ROCm/FastFlowLM
- https://github.com/ROCm/FLM_Q4NX_Converter
- https://github.com/lemonade-sdk/lemonade
