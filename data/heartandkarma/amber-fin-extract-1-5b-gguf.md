# heartandkarma/amber-fin-extract-1.5b-GGUF

## Resumen

`amber-fin-extract-1.5b-GGUF` es la versión cuantizada en formato GGUF de un ajuste fino de Qwen2.5-1.5B-Instruct, publicado por el usuario `heartandkarma` bajo licencia Apache-2.0. El modelo está especializado en una tarea muy concreta: convertir documentos financieros con ruido de OCR (extractos bancarios, confirmaciones de tarifas de transporte, facturas de transportistas y recibos) en un único objeto JSON estricto con importes expresados en céntimos enteros. No es un modelo de propósito general, sino un extractor de campos orientado a flujos contables y de auditoría.

El modelo deriva de Qwen2.5-1.5B-Instruct (1.543.714.304 parámetros) y se ha entrenado sobre el dataset sintético `heartandkarma/amber-fin-extract-2k`. La relevancia actual radica en su tamaño reducido (986 MB en Q4_K_M), que permite ejecutarlo íntegramente en CPU o en GPU de consumo, y en su enfoque de salida determinista (temperatura 0, JSON con céntimos enteros) pensado para integrarse en pipelines de contabilidad sin necesidad de post-procesado.

Conviene señalar que la model card del autor mezcla la ficha técnica con promoción comercial de kits de evaluación de pago (USDC, bundles de eval) y remite a otro modelo distinto (un auditor de 3B) para las cifras de benchmark. Para este checkpoint concreto no se publica ninguna métrica de precisión sobre documentos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card (el ejemplo de `llama-server` usa `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M (986,0 MB) y Q8_0 (1646,6 MB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (convertido con `convert_hf_to_gguf.py` y `llama-quantize`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (fine-tune) supervisado de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5B parámetros con atención estándar. No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO adicionales sobre el ajuste fino. El dataset declarado es `heartandkarma/amber-fin-extract-2k`, de naturaleza sintética según la propia model card, que advierte explícitamente de que los objetivos de entrenamiento son generados sintéticamente y que cualquier puntuación refleja el techo del generador más que la precisión en documentos reales.

La innovación técnica principal no está en la arquitectura sino en el formato de salida: el modelo está entrenado para emitir un único objeto JSON con importes en céntimos enteros (evitando errores de coma flotante en aritmética financiera) y para manejar entradas con ruido de OCR. La conversión a GGUF se realizó con las herramientas estándar de `llama.cpp`, lo que habilita su despliegue con `llama-cli`, `llama-server` y Ollama. No se mencionan técnicas como decodificación especulativa, atención lineal ni arquitecturas híbridas.

## Capacidades

- Extracción de campos estructurados de documentos financieros (facturas, recibos, extractos bancarios, confirmaciones de tarifas de transporte) a JSON estricto.
- Normalización de importes a céntimos enteros para evitar errores de redondeo en cálculos contables.
- Tolerancia a texto con ruido de OCR en la entrada.
- Generación determinista con temperatura 0, orientada a pipelines reproducibles.
- Comprensión de instrucciones en inglés (idioma único soportado).
- No se documenta soporte de tool calling, function calling, modo agente, razonamiento multi-paso, visión, audio ni modo de pensamiento (etiquetas think).

## Casos de uso

- Extracción de líneas de facturas de transportistas: el modelo recibe el texto OCR de una factura de transporte y devuelve un JSON con los importes en céntimos, listo para conciliar contra el sistema de cuentas por pagar sin conversiones intermedias.
- Conciliación de extractos bancarios: a partir del texto de un extracto con ruido de OCR, se obtienen los movimientos estructurados para cruzar saldos y detectar cargos duplicados en un flujo contable automatizado.
- Procesamiento de recibos en pipelines de gastos: integrado vía `llama-server` en un servicio interno que recibe el texto de un recibo y persiste el JSON resultante en una base de datos de gastos.
- Auditoría de sobrefacturación: el JSON de céntimos enteros permite comprobar aritméticamente si la suma de líneas coincide con el total declarado, algo que un modelo de propósito general con salida en texto libre no garantiza.
- Despliegue en entornos sin GPU: al caber en 986 MB en Q4_K_M, el modelo puede ejecutarse en CPU en servidores modestos o en el propio puesto de trabajo del contable, sin enviar documentos financieros a la nube.
- Prototipado de flujos de extracción documental: sirve como base rápida para validar un pipeline JSON antes de invertir en modelos mayores o en kits de evaluación etiquetados.
- Automatización de la entrada de datos en ERP: el JSON de salida se mapea directamente a los campos de un asiento contable, reduciendo la transcripción manual de documentos.

## Benchmarks y rendimiento

La model card incluye una única métrica medida sobre el propio artefacto Q4_K_M, ejecutado con `llama-server` en modo greedy sobre 24 documentos reservados (held-out):

| Metrica | Q4_K_M GGUF |
|---|---|
| JSON valido | 100,0% |

No se publican métricas de precisión de extracción (exactitud de campos, F1, etc.) para este checkpoint. La model card indica explícitamente que no hay cifra de precisión publicada para este checkpoint concreto y que las cifras destacadas (90,0% de veredicto exacto, macro-F1 88,7, 13/13 dominios) corresponden a otro modelo, `amber-enterprise-auditor-3b-GGUF`, no a este. Tampoco se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB con Q4_K_M (986 MB de pesos más overhead de contexto) y alrededor de 1,7-2 GB con Q8_0 (1646,6 MB de pesos).
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM; funciona en RTX 3060, RTX 4090, A100, H100, aunque el modelo es tan pequeño que no aprovecha las GPU de gama alta.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de consumo; también en CPU sin GPU dedicada.
- Opciones de despliegue: Ollama (`ollama run hf.co/heartandkarma/amber-fin-extract-1.5b-GGUF:Q4_K_M`), `llama-cli`, `llama-server` (ejemplo con `-c 4096 --port 8099`), y en general cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La model card solo indica que la evaluación se hizo con decodificación greedy y `-n 768` como límite de tokens generados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amber-fin-extract-1.5b-GGUF | 1,54B | No disponible | Extracción JSON financiera (fine-tune) | Apache-2.0 | GGUF en HF, Ollama |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,54B | 32K (según ficha de Qwen2.5) | Instrucciones generales | Apache-2.0 | HF, múltiples formatos |
| amber-enterprise-auditor-3b-GGUF | ~3B | 4.096 en evaluación | Auditoría empresarial, 13 dominios | Apache-2.0 | GGUF en HF, Ollama |

La comparación con el modelo base es la más relevante: el ajuste fino sacrifica generalidad para ganar adherencia al formato JSON de céntimos enteros en documentos financieros, pero no se han publicado métricas que cuantifiquen esa ganancia en este checkpoint. Frente al auditor de 3B del mismo autor, este modelo es más pequeño y especializado en extracción, no en clasificación de veredictos.

## Limitaciones y advertencias

- No se publica ninguna cifra de precisión de extracción para este checkpoint; la model card advierte que los datos de entrenamiento son sintéticos y que cualquier evaluación refleja el techo del generador, no el rendimiento en documentos reales.
- Riesgo de alucinación en campos ausentes o ilegibles: al forzar una salida JSON estricta, el modelo podría inventar importes o campos cuando el OCR es deficiente; se recomienda validar aritméticamente la salida.
- Solo soporta inglés; no hay evidencia de rendimiento en documentos en castellano u otros idiomas.
- La model card mezcla la ficha técnica con promoción comercial de kits de evaluación de pago en USDC y bundles de eval; las cifras de benchmark destacadas pertenecen a otro modelo y no deben atribuirse a este.
- La licencia Apache-2.0 permite uso comercial, pero el autor vende por separado los conjuntos de evaluación etiquetados y los graders, que no están incluidos en los pesos.
- El contexto máximo no está documentado en la model card; el ejemplo de servidor usa 4096 tokens, por lo que documentos muy largos pueden requerir troceado.
- Es un extractor de campos, no una herramienta de redacción ni de razonamiento general; no debe usarse como sustituto de un modelo de propósito general.

## Enlaces

- Modelo GGUF: https://huggingface.co/heartandkarma/amber-fin-extract-1.5b-GGUF
- Modelo base del ajuste fino: https://huggingface.co/heartandkarma/amber-fin-extract-1.5b
- Modelo base original: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/heartandkarma/amber-fin-extract-2k
- Demo en vivo: https://huggingface.co/spaces/heartandkarma/amber-finance-auditor-live
- Arena de benchmarks (13 modelos): https://heartandkarma-amber-gguf-benchmark-arena.static.hf.space/
- Modelo auditor 3B del mismo autor: https://huggingface.co/heartandkarma/amber-enterprise-auditor-3b-GGUF
- Servidor MCP de evaluación: https://amberprotocol.org/mcp
- Tienda de kits de evaluación: https://amberprotocol.org/store
