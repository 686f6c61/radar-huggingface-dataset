# heartandkarma/customs-hs-auditor-1.5b-GGUF

## Resumen

customs-hs-auditor-1.5b es un modelo de lenguaje especializado en la auditoría de documentación aduanera, desarrollado por el usuario heartandkarma. Se trata de un ajuste fino mediante LoRA del modelo base Qwen2.5-1.5B-Instruct, orientado a una tarea muy concreta: recibir un conjunto de documentos de comercio internacional (factura comercial, conocimiento de embarque o bill of lading, y lista de empaque) y emitir un veredicto estructurado en JSON sobre si la documentación es correcta para el despacho de aduanas o si contiene algún tipo de discrepancia.

El modelo resuelve un problema recurrente en logística y comercio exterior: la verificación manual de la coherencia entre documentos (códigos HS, origen, cantidades, pesos, Incoterms y valoración) es lenta y propensa a errores. El modelo clasifica cada caso en una de cuatro categorías: documentación limpia y lista para aduanas, conflicto de código HS u origen, desajuste de cantidad/peso/Incoterms, o problemas de valoración o campos obligatorios ausentes.

Con solo 1.5 mil millones de parámetros, el modelo está diseñado para ejecutarse en CPU mediante llama.cpp u Ollama, lo que lo hace adecuado para despliegues ligeros en entornos de logística sin infraestructura de GPU dedicada. Se distribuye en formato GGUF con cuantizaciones Q4_K_M y Q8_0, y su licencia Apache-2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con ajuste fino LoRA |
| Parametros totales | 1.5B (según nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configurado en los ejemplos de la model card) |
| Tipos de cuantizacion | Q4_K_M (986 MB) y Q8_0 (1647 MB) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de la familia Qwen2.5 con licencia Apache-2.0. Sobre esta base se aplicó un ajuste fino mediante LoRA durante 3 épocas sobre 1208 filas de datos sintéticos con "zero-leakage" (sin filtración entre entrenamiento y evaluación), tras lo cual los pesos se fusionaron a bf16 y se cuantizaron con llama.cpp versión b13171.

El entrenamiento consistió en 225 pasos, con una duración de 8 minutos en una única NVIDIA A100 y una pérdida final de 0.0332. Los datos de entrenamiento son sintéticos y están orientados a la auditoría documental aduanera, cubriendo las cuatro clases de veredicto. El modelo está diseñado para producir salida estrictamente en JSON con la forma `{"verdict": "<clase>"}`, y la model card reporta un 100% de validez de esquema JSON en el conjunto de evaluación retenido. No se menciona el uso de RLHF o DPO en la información disponible.

## Capacidades

- Clasificación de documentación aduanera en cuatro clases de veredicto: `clean_customs_ready`, `hs_code_misclassification_or_origin_conflict`, `quantity_weight_or_incoterms_mismatch` y `valuation_or_missing_mandatory_field`.
- Generación de salida estructurada en JSON estricto, con un único objeto `{"verdict": "<clase>"}`.
- Verificación de coherencia entre factura comercial, bill of lading y lista de empaque: valor, cantidad, código HS, origen e Incoterms.
- Detección de desajustes de cantidad, peso y cartones entre documentos.
- Detección de conflictos de Incoterms entre documentos.
- Detección de campos obligatorios ausentes y de totales que no cuadran con las líneas de detalle.
- Capacidad de ejecución en CPU mediante llama.cpp y Ollama.
- No se mencionan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Auditoría previa al despacho aduanero: el modelo recibe el conjunto de documentos de un envío y emite un veredicto que permite al operador logístico identificar discrepancias antes de presentar la declaración, reduciendo retenciones en aduana.
- Triaje automatizado en plataformas de comercio exterior: integrado en un pipeline que procesa facturas, BOL y packing lists, el modelo clasifica cada expediente y enruta los casos defectuosos a revisión humana, mientras que los casos limpios continúan el flujo automático.
- Validación de proveedores y freight forwarders: permite comprobar de forma sistemática si los documentos emitidos por terceros son coherentes entre sí, detectando conflictos de origen o de código HS que podrían generar sanciones.
- Control de calidad en sistemas de gestión documental: el modelo puede actuar como capa de verificación sobre documentos extraídos por OCR, comprobando que los campos críticos (valor, cantidad, Incoterms) coinciden entre documentos.
- Formación y simulación: con datos sintéticos como los del conjunto de evaluación, el modelo puede usarse para generar casos de prueba y validar reglas de negocio en sistemas de compliance aduanero.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU con la cuantización Q4_K_M (986 MB), puede integrarse en estaciones de trabajo de oficina o en servidores sin GPU dedicada, con llama.cpp u Ollama como runtime.
- Pre-filtrado en procesos de auditoría fiscal o de comercio internacional: el modelo puede priorizar qué expedientes requieren revisión detallada por un especialista, reduciendo el volumen de revisión manual.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el model-index y en la model card, sobre 200 filas retenidas del conjunto `heartandkarma/customs-bol-hs-eval-200-sample`, son los siguientes:

| Metrica | Base Qwen2.5-1.5B-Instruct | Modelo ajustado (3 epocas) |
|---|---|---|
| Exactitud de veredicto exacto | 25.0% | 96.5% |
| Macro-F1 (4 clases) | 0.1000 | 0.9648 |
| Veredicto extraído | 100.0% | 100.0% |
| JSON válido según esquema | 0.0% | 100.0% |
| Tasa de falso "limpio" en filas defectuosas | 100.0% | 0.0% |
| Tasa de falsa alarma en filas limpias | 0.0% | 0.0% |

La model card incluye además un desglose por clase de F1 y recall, aunque la información proporcionada se interrumpe en la tabla de F1 por clase. Los datos están marcados como no verificados (`verified: false`) en el model-index.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso de CPU; para GPU, la cuantización Q4_K_M (986 MB) requiere aproximadamente 1-2 GB de VRAM, y la Q8_0 (1647 MB) aproximadamente 2-3 GB, sin contar el contexto.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU consumer con 4 GB o más de VRAM podría ejecutar las cuantizaciones disponibles.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4 GB de VRAM; el modelo está diseñado principalmente para ejecución en CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-cpp-python), Ollama (mediante el Modelfile incluido).
- Latencia y throughput estimados: no disponibles en la información proporcionada. El entrenamiento reportado es de 8 minutos en una A100, pero no se aportan métricas de inferencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo es un ajuste fino especializado de Qwen2.5-1.5B-Instruct, por lo que la comparación natural sería contra el modelo base, cuyos resultados se incluyen en la sección de benchmarks (25.0% de exactitud frente al 96.5% del ajuste). No se han identificado en la información disponible otras alternativas especializadas en auditoría aduanera con las que comparar parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- El modelo solo soporta inglés (`en`) según la model card; no se declara soporte multilingüe, lo que limita su uso con documentación en otros idiomas.
- La tarea está restringida a una clasificación de cuatro clases; no genera explicaciones ni informes detallados, solo un veredicto JSON.
- Los datos de entrenamiento son sintéticos, lo que puede no cubrir toda la variabilidad de documentos reales (formatos, terminología, ruido de OCR).
- Los resultados de benchmarks están marcados como no verificados por el autor y proceden de un conjunto de evaluación publicado por el mismo autor, por lo que no han sido validados de forma independiente.
- Riesgo de alucinación: aunque el modelo está entrenado para emitir JSON estricto, no se documentan pruebas de robustez ante entradas fuera de distribución o documentos mal formados.
- No se documentan sesgos conocidos en la información proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct también es Apache-2.0, por lo que no se identifican restricciones adicionales.
- El contexto está configurado en 4096 tokens en los ejemplos; documentos muy extensos podrían requerir truncamiento o fragmentación.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heartandkarma/customs-hs-auditor-1.5b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Conjunto de evaluación: https://huggingface.co/datasets/heartandkarma/customs-bol-hs-eval-200-sample
