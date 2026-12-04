# lensetek/asadeltek-indo-tax-moe-5b

## Resumen

Asadeltek Indo Tax & Audit MoE es un modelo especializado en contabilidad, auditoría y fiscalidad indonesia desarrollado por lensetek. Se construye sobre el modelo base Qwen/Qwen3-1.7B y se distribuye en un repositorio que contiene dos variantes de despliegue: un archivo MoE fusionado de aproximadamente 5.000 millones de parámetros (Qwen3MoeForCausalLM) y cuatro adaptadores LoRA especializados de 34 MB cada uno que se aplican sobre el modelo base de 1.700 millones de parámetros.

El objetivo del modelo es resolver tareas concretas del dominio contable y fiscal de Indonesia: asientos contables bajo normas SAK, SAK-EP y PSAP, cálculos de PPN (IVA), PPh 21/22/23/4(2), correcciones fiscales, ratios de auditoría, materialidad SA 320 y reconciliaciones bancarias. Está diseñado para ejecutarse íntegramente en local, sin GPU, sobre CPU de portátil o VPS, lo que lo hace adecuado para despachos contables con requisitos de confidencialidad de datos.

La relevancia actual del modelo radica en su enfoque de especialización vertical mediante LoRA conmutables en caliente sobre un modelo pequeño, y en que el propio autor reconoce que la variante MoE de este repositorio es experimental y recomienda para producción su modelo Unified 3B (lensetek/asadeltek-indo-tax-3b). El repositorio declara licencia Apache 2.0 y soporte para indonesio e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre Qwen3MoeForCausalLM, derivada del transformer denso Qwen3-1.7B |
| Parametros totales | 4.891.698.176 (dato real de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (configuracion de ejemplo en llama-server; no se declara maximo nativo) |
| Tipos de cuantizacion | GGUF; el archivo MoE se distribuye en cuantizacion unica de ~2,82 GiB; el modelo base recomendado se usa en Q4_K_M |
| Idiomas soportados | Indonesio (id) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo MoE fusionado y adaptadores LoRA en GGUF); el modelo base Qwen3-1.7B esta disponible en safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer denso de 1.700 millones de parámetros, y se presenta en dos configuraciones. La primera es una variante MoE fusionada que combina cuatro "expertos" en un único archivo GGUF de ~2,82 GiB con arquitectura Qwen3MoeForCausalLM; el número de parámetros activos por token no se especifica en la información disponible. La segunda configuración, que el autor recomienda dentro de este repositorio, mantiene el modelo base Qwen3-1.7B en Q4_K_M (~1,1 GB) y añade cuatro adaptadores LoRA especializados de 34 MB cada uno, conmutables en caliente mediante llama-server.

Los cuatro adaptadores cubren dominios diferenciados: contabilidad y asientos (SAK, SAK-EP, PSAP/BUMD), auditoría y ratios financieros (EBITDA, DSCR, materialidad SA 320), fiscalidad indonesia (PPN 12% con DPP 11/12, PPh 23, PPh 4(2), PPh 21 TER, corrección fiscal del 22%) y un experto agéntico con llamada a herramientas JSON y cálculo en Python. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es el uso de múltiples LoRA aislados con hot-swap por tarea y la posibilidad de combinarlos con escalado ponderado (0,25 cada uno) para un comportamiento agregado.

## Capacidades

- Generación de texto especializada en contabilidad, auditoría y fiscalidad indonesia.
- Asientos contables: LPP loket, rekap DRD, jurnal majemuk PPN+PPh 23, inventario a crédito, alquiler pagado por anticipado, depreciación de activos fijos, nóminas y BPJS, CKPN de cuentas por cobrar, reclasificación de CapEx y gastos acumulados.
- Auditoría y análisis financiero: EBITDA, márgenes, análisis de variaciones RKAP, proyecciones proforma, reconciliación bancaria (DIT/OSC/jasa giro), current ratio, DER, DSCR, eficiencia de cobro en BUMD y materialidad SA 320.
- Fiscalidad: PPN 12% con DPP valor otro 11/12, PPh 23 con y sin NPWP, PPh 4(2) final, PPh 22 de compras, PPh 21 TER (categorías A/B/C), corrección fiscal del impuesto de sociedades al 22% y ecualización de facturación PPN-PPh.
- Llamada a herramientas (tool calling) mediante JSON seguro: list_client_files, inspect_excel_template, write_excel_preserving_template, read_document_or_ocr, run_sqlite_query, verify_accounting_balance, build_non_html_dashboard y run_python_calc.
- Capacidades agénticas de múltiples pasos orientadas a flujos contables y de auditoría.
- Cálculo en Python para verificación de operaciones numéricas.
- Capacidades multilingües limitadas a indonesio e inglés.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Automatización de asientos contables en despachos: el adaptador de contabilidad genera jurnal majemuk con PPN y PPh 23 a partir de descripciones de operaciones, adecuado por su entrenamiento específico en SAK y PSAP.
- Cálculo fiscal de PPN y PPh en facturación: el adaptador fiscal aplica el DPP 11/12 y las retenciones PPh 21/22/23 sobre datos de factura, útil para validación masiva de facturas antes de su presentación.
- Reconciliación bancaria y auditoría interna: el adaptador de auditoría calcula DIT/OSC, ratios y materialidad SA 320 sobre extractos y libros, permitiendo detectar partidas no conciliadas en un VPS sin GPU.
- Generación de informes de variación presupuestaria (RKAP): el modelo produce análisis de desviaciones y proyecciones proforma en formato estructurado, apropiado para equipos de control de gestión de BUMD.
- Agente de escritorio para contabilidad: el adaptador agéntico encadena list_client_files, inspect_excel_template y write_excel_preserving_template para rellenar plantillas Excel conservando el formato original.
- Extracción y verificación documental: combinación de read_document_or_ocr y verify_accounting_balance para comprobar que los asientos cuadran antes de exportar.
- Despliegue en local para datos sensibles: al ejecutarse 100% offline en CPU con ~1,3 GB de RAM en la variante Multi-LoRA, encaja en entornos donde no se permite enviar datos fiscales a la nube.
- Asistente de consulta normativa: responde sobre UU HPP, PMK 131/2024 y PP 58/2023 en indonesio para formación interna de equipos contables.

## Benchmarks y rendimiento

El autor publica una prueba propia sobre 8 preguntas ocultas con formato JSON estricto:

| Variante | Aciertos | Precision |
|---|---|---|
| Qwen/Qwen3-1.7B sin ajuste | 0 / 8 | 0,0% |
| Qwen2.5-Coder-3B-Instruct sin ajuste | 0 / 8 | 0,0% |
| MoE 5B (este repositorio) | 2 / 8 | 25,0% |
| Multi-LoRA 1.7B (este repositorio) | 6 / 8 | 75,0% (100% en auditoría y fiscalidad) |
| Unified 3B (lensetek/asadeltek-indo-tax-3b) | 8 / 8 | 100,0% (+ 9/12 en prueba Python AST) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores proceden de una evaluación interna del autor con 8 preguntas, por lo que su valor estadístico es limitado.

## Requisitos de hardware

- VRAM: no requiere GPU; la variante Multi-LoRA consume ~1,3 GB de RAM total (base Q4_K_M ~1,1 GB más 4 adaptadores de 34 MB). La variante MoE fusionada ocupa ~2,82 GiB en disco y requiere al menos esa cantidad de RAM para cargarse.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU. Cualquier GPU con 4 GB o más de VRAM puede alojar la variante Multi-LoRA, aunque no es el escenario objetivo.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4060, etc.) e incluso en CPU de portátil.
- Opciones de despliegue: llama.cpp / llama-server (documentado por el autor), con soporte de --lora, --lora-init-without-apply y --lora-scaled para hot-swap. No se documenta soporte para vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles. El autor configura 4 hilos (-t 4) y contexto de 4096 tokens en los ejemplos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Asadeltek Indo Tax & Audit MoE 5B (este repo) | 4.891.698.176 | 4096 en ejemplos | Apache 2.0 | Fiscalidad y auditoría indonesia, MoE fusionado | GGUF en Hugging Face |
| Asadeltek Indo Tax 3B (lensetek) | no disponible | no disponible | Apache 2.0 (presumible, mismo autor) | Misma especialidad, archivo único, 100% en prueba interna | GGUF en Hugging Face |
| Qwen/Qwen3-1.7B | 1.700 millones | no disponible en la informacion | Apache 2.0 | Modelo generalista base | Safetensors y GGUF |
| Qwen2.5-Coder-3B-Instruct | 3.000 millones | no disponible en la informacion | Apache 2.0 | Código generalista | Safetensors y GGUF |

La comparación directa con modelos especializados en fiscalidad indonesia no está disponible en la información proporcionada. El propio autor sitúa su Unified 3B por encima de esta variante MoE en su prueba interna.

## Limitaciones y advertencias

- El autor califica esta variante MoE como experimental y recomienda el modelo Unified 3B para producción; la variante MoE obtuvo solo 2/8 en la prueba interna frente a 8/8 del Unified 3B.
- La evaluación se basa en 8 preguntas ocultas, muestra demasiado pequeña para inferir robustez estadística.
- Riesgo de alucinación en cálculos fiscales y normativos: cualquier salida debe validarse contra la normativa vigente (UU HPP, PMK 131/2024, PP 58/2023) y contra un profesional colegiado.
- Idiomas limitados a indonesio e inglés; no se declara soporte de español ni de otras lenguas.
- Contexto de 4096 tokens en los ejemplos de despliegue, insuficiente para documentos fiscales extensos sin troceado previo.
- No se documentan sesgos específicos, pero al entrenarse sobre normativa indonesia puede reflejar sesgos regulatorios y de formato propios de ese marco.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre exactitud fiscal; la responsabilidad legal recae en el usuario.
- El repositorio no documenta el proceso de entrenamiento ni los datos utilizados, lo que dificulta auditar la procedencia del conocimiento fiscal.
- El tamaño del repositorio (3,2 GB) incluye tanto el archivo MoE como los adaptadores y el modelo base referenciado, no un único artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lensetek/asadeltek-indo-tax-moe-5b
- Modelo Unified 3B recomendado por el autor: https://huggingface.co/lensetek/asadeltek-indo-tax-3b
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- GGUF del modelo base (unsloth): https://huggingface.co/unsloth/Qwen3-1.7B-GGUF
- llama.cpp (runtime documentado): https://github.com/ggerganov/llama.cpp
