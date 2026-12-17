# keyvan-ai/belegant-4b

## Resumen

Belegant-4B es un modelo de visión-lenguaje especializado en la extracción estructurada de datos de documentos financieros (facturas, tickets, recordatorios de pago, albaranes y facturas electrónicas) de Suiza, Alemania y Austria. Lo desarrolla el usuario keyvan-ai y se construye como un ajuste fino del modelo base Qwen/Qwen3.5-4B, manteniendo la arquitectura de este último y añadiendo un entrenamiento específico para tareas de OCR documental y extracción de campos en JSON.

El modelo resuelve un problema concreto: convertir documentos contables impresos o fotografiados en JSON estructurado de 45 campos sin inventar información. Los campos que no aparecen en el documento se devuelven como `null`, lo que lo hace adecuado para flujos contables y de pagos donde solo se puede utilizar lo que está impreso. Se publica bajo licencia Apache 2.0, con pesos en safetensors (bf16) y en múltiples cuantizaciones GGUF, y puede ejecutarse localmente con llama.cpp, Ollama o vLLM desde 2,3 GB.

Su relevancia actual radica en que cubre un nicho muy específico (documentos de la región DACH) con métricas declaradas por el autor muy altas en su propio benchmark, BelegBench v3, y con soporte nativo para formatos como ZUGFeRD/Factur-X, códigos QR suizos (QR-Bill) y códigos EPC-QR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de Qwen/Qwen3.5-4B |
| Parametros totales | No disponible de forma verificada; el nombre del modelo indica 4B y el peso bf16 ocupa 9,1 GB |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 16 384 tokens (configuración recomendada en llama.cpp y vLLM) |
| Tipos de cuantizacion | GGUF: Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0; además bf16 en safetensors |
| Idiomas soportados | de, fr, it |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16), GGUF (cuantizado), mmproj GGUF f16 para la parte visual |

## Arquitectura y entrenamiento

Belegant-4B parte de Qwen/Qwen3.5-4B, un modelo multimodal de tipo image-text-to-text, y se ajusta específicamente para la extracción de datos de documentos. El modelo recibe el system prompt incluido en `system_prompt.txt`, una o varias imágenes (para documentos de varias páginas) y la instrucción `Extrahiere alle Felder dieses Belegs als JSON nach dem Schema.`, y devuelve un JSON con 45 campos. La inferencia se realiza con temperatura 0 y sin modo de razonamiento (etiquetas think desactivadas mediante `enable_thinking: False`).

El entrenamiento se ha realizado sobre documentos de Suiza, Alemania y Austria, cubriendo tickets de caja, facturas, notas de crédito, recordatorios de pago, albaranes, facturas parciales y finales, facturas de varias páginas, facturas electrónicas ZUGFeRD/Factur-X y fotografías de móvil de documentos A4. El autor indica que ni los documentos ni los proveedores del conjunto de test de BelegBench v3 están incluidos en el entrenamiento. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable es el enfoque en "no alucinar": el modelo se evalúa con una métrica explícita de tasa de alucinación, donde cualquier campo rellenado sin base en el documento cuenta como error. Se ofrecen cuantizaciones GGUF con muy poca pérdida de precisión respecto a bf16 en el benchmark del autor.

## Capacidades

- Extracción de datos de documentos en JSON con 45 campos a partir de imágenes de documentos financieros.
- Procesamiento de tickets de caja con datos TSE (Alemania), código RKSV (Austria), redondeo en céntimos (Suiza), método de pago, importe entregado y cambio, número de caja y transacción, y tipo impositivo por línea.
- Procesamiento de facturas y notas de crédito con QR suizo, EPC-QR (GiroCode), números de identificación fiscal y UID, desglose de IVA, descuentos por pronto pago, inversión del sujeto pasivo y divisas extranjeras.
- Procesamiento de recordatorios de pago, albaranes, facturas parciales y finales, incluyendo cargos por demora, facturas reclamadas y albaranes sin importes.
- Procesamiento de facturas de varias páginas en una sola petición (hasta 6 imágenes por prompt en la configuración de vLLM indicada).
- Procesamiento de facturas electrónicas ZUGFeRD / Factur-X y fotografías de móvil de documentos A4.
- Capacidad conversacional multimodal (pipeline image-text-to-text).
- Soporte multilingüe en alemán, francés e italiano.
- Compatible con endpoints OpenAI (chat completions) a través de llama.cpp, Ollama y vLLM.
- No se indica soporte de tool calling, function calling ni capacidades de agente en la información disponible.

## Casos de uso

- Contabilidad automatizada de pymes en la región DACH: el modelo convierte facturas y tickets en JSON de 45 campos listo para importar en el ERP, con la ventaja de que los campos ausentes se devuelven como `null` en lugar de inventarse, lo que reduce errores en asientos contables.
- Gestión de gastos por empleados: a partir de fotografías de móvil de tickets y facturas A4, el modelo extrae importes, impuestos y método de pago; el autor declara un 99,3 % de Field-EM en la categoría de fotografías de móvil.
- Procesamiento de facturas electrónicas ZUGFeRD/Factur-X: el modelo cubre este formato con un 99,1 % de Field-EM declarado, lo que permite integrarlo en flujos de facturación electrónica europea.
- Conciliación de pagos con QR-Bill suizo y EPC-QR: la extracción de datos de códigos QR suizos y GiroCode facilita la conciliación bancaria y la generación de pagos.
- Gestión de cobros y recordatorios: el modelo procesa recordatorios de pago extrayendo cargos por demora y la factura reclamada, útil en departamentos de cuentas a cobrar.
- Digitalización de archivos contables históricos: el procesamiento de facturas de varias páginas en una sola petición permite digitalizar lotes de documentos sin segmentar manualmente las páginas.
- Verificación de tickets de caja en comercio minorista: la extracción de datos TSE/RKSV y de desglose impositivo por línea sirve para auditorías fiscales y controles internos.
- Despliegue local en entornos con requisitos de privacidad: al poder ejecutarse con llama.cpp u Ollama desde 2,3 GB, el modelo es adecuado para gestorías y despachos que no pueden enviar documentos financieros a servicios en la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor en BelegBench v3 (10 000 documentos de CH, DE y AT, modo `verified`), comparados con el modelo base sin el ajuste de Belegant:

| Pais | Belege | Belegant-4B Field-EM | Belegant-4B Halluzination | Modelo base Field-EM | Modelo base Halluzination |
|---|---|---|---|---|---|
| DE | 3 668 | 98,3 % | 1,5 % | 89,6 % | 11,2 % |
| AT | 3 217 | 99,2 % | 0,9 % | 90,7 % | 11,5 % |
| CH | 3 115 | 98,8 % | 0,4 % | 89,1 % | 7,4 % |
| Total | 10 000 | 98,7 % | 0,9 % | 89,8 % | 10,1 % |

Desglose por tipo de documento (Belegant-4B):

| Tipo | Belege | Field-EM | Tasa de alucinacion |
|---|---|---|---|
| Tickets de caja | 3 000 | 99,0 % | < 0,1 % |
| Recordatorios, albaranes, facturas parciales y finales | 2 000 | 97,5 % | 0,9 % |
| Facturas de varias paginas | 1 000 | 98,9 % | 1,9 % |
| Casos especiales | 1 000 | 98,4 % | 1,8 % |
| Fotografias de movil | 2 000 | 99,3 % | 1,2 % |
| Facturas electronicas (ZUGFeRD / Factur-X) | 1 000 | 99,1 % | 2,3 % |

Otras versiones de BelegBench:

| Config | Belege | Belegant-4B Field-EM | Belegant-4B Halluzination | Modelo base Field-EM | Modelo base Halluzination |
|---|---|---|---|---|---|
| v2 `ch` | 300 | 98,7 % | 1,7 % | 94,1 % | 6,5 % |
| v2 `de` | 300 | 96,8 % | 6,6 % | 90,9 % | 17,0 % |
| v2 `at` | 300 | 98,8 % | 3,1 % | 93,8 % | 19,6 % |
| v1 `ch-v1` | 300 | > 99,9 % | 0,0 % | 99,4 % | 3,0 % |

Comparativa de cuantizaciones sobre 900 documentos de v3 (300 por país, seed 1; GGUF con llama.cpp y `--image-max-tokens 4096`):

| Version | Field-EM | Tasa de alucinacion |
|---|---|---|
| bf16 | 98,7 % | 1,0 % |
| Q8_0 | 98,7 % | 1,0 % |
| Q6_K | 98,7 % | 0,9 % |

No se han publicado resultados de benchmarks en la información disponible para métricas generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3 GB con Q3_K_M, 2,8 GB con Q4_K_M, 3,2 GB con Q5_K_M, 3,6 GB con Q6_K (recomendada) y 4,6 GB con Q8_0, más 0,7 GB del mmproj f16 para la parte visual. En bf16, el peso safetensors ocupa 9,1 GB.
- GPU recomendadas: cualquier GPU con al menos 4-5 GB de VRAM para las cuantizaciones GGUF; para bf16 con vLLM se recomienda una GPU de 16 GB o superior. No se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, con cuantizaciones GGUF desde Q3_K_M (2,3 GB) en adelante, lo que permite ejecutarlo en GPUs de gama media y en equipos con poca VRAM.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (mediante `Modelfile` incluido) y vLLM (`vllm serve`). Todas exponen una API compatible con OpenAI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Belegant-4B | ~4B (no verificado) | 16 384 tokens | Extraccion de documentos DACH (CH, DE, AT) en JSON | Apache 2.0 | Hugging Face, GGUF + safetensors |
| Qwen/Qwen3.5-4B (modelo base) | 4B | No disponible | Multimodal general image-text-to-text | No disponible | Hugging Face |
| Otros modelos OCR/document AI | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada. La única comparación directa disponible es frente al modelo base Qwen/Qwen3.5-4B, donde Belegant-4B mejora el Field-EM de 89,8 % a 98,7 % y reduce la tasa de alucinación de 10,1 % a 0,9 % en BelegBench v3.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en documentos financieros de Suiza, Alemania y Austria; su uso fuera de ese dominio o de esa región geográfica no está validado.
- Los idiomas soportados son alemán, francés e italiano; no se indica soporte para español ni otros idiomas.
- El modelo espera un system prompt específico (`system_prompt.txt`) y una instrucción concreta; usarlo con otros prompts puede degradar el rendimiento.
- La inferencia debe realizarse con temperatura 0 y sin modo de razonamiento (etiquetas think desactivadas); otras configuraciones no han sido evaluadas.
- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false` en el model-index); el benchmark BelegBench v3 es propiedad del mismo autor, por lo que puede existir sesgo de evaluación.
- Riesgo de alucinación: aunque la tasa declarada es baja (0,9 % en v3), existe y es mayor en facturas electrónicas (2,3 %) y facturas de varias páginas (1,9 %).
- La longitud de contexto recomendada es de 16 384 tokens; documentos muy extensos o con muchas páginas pueden exceder ese límite.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que debe verificarse antes de su uso en producción.
- El tamaño del repositorio (59,4 GB) incluye múltiples cuantizaciones y artefactos; no debe inferirse el tamaño real del modelo a partir de ese dato.
- No se indica soporte de tool calling, function calling ni capacidades de agente, por lo que no es adecuado para flujos que requieran esas funciones.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/keyvan-ai/belegant-4b
- Dataset BelegBench: https://huggingface.co/datasets/keyvan-ai/belegbench
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
