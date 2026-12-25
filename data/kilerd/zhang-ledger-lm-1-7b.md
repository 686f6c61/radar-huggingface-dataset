# Kilerd/zhang-ledger-lm-1.7b

## Resumen

`zhang-ledger-lm-1.7b` es un modelo de lenguaje especializado en contabilidad por partida doble, desarrollado por Kilerd y basado en la arquitectura `Qwen3-1.7B`. Su objetivo principal es la extracción estructurada de datos financieros desde entradas no estructuradas (texto libre, correos electrónicos, transacciones bancarias o imágenes OCR) hacia formatos compatibles con Zhang Accounting y Beancount. El modelo destaca por su capacidad para adaptarse dinámicamente a cualquier "Plan de Cuentas" (Chart of Accounts - CoA) personalizado del usuario durante la inferencia, utilizando decodificación restringida por esquema JSON/GBNF.

Es relevante para desarrolladores que buscan soluciones locales y offline para automatización financiera, ya que ofrece una precisión superior a modelos más grandes en tareas específicas de contabilidad. A pesar de su tamaño compacto de 1.7 mil millones de parámetros, logra una generalización casi perfecta sobre planes de cuentas nunca vistos durante el entrenamiento, superando significativamente a los enfoques zero-shot de modelos base más grandes como Qwen3-4B. Soporta trilingüismo nativo (inglés, chino, japonés) y está diseñado para operar con latencia baja en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Decoder-only (base Qwen3) |
| Parametros totales | 1.720.574.976 (~1.72 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens (configurable vía vLLM), ventana de inferencia típica <4096 |
| Tipos de cuantizacion | BF16 (Safetensors), Q4_K_M (GGUF) |
| Idiomas soportados | Inglés (en), Chino (zh), Japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (BF16), GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de la base densa `Qwen/Qwen3-1.7B`, manteniendo su arquitectura transformer estándar pero ajustando finamente los pesos para tareas de razonamiento estructurado y extracción de entidades financieras. Una innovación clave en su entrenamiento es el uso de datos sintéticos procedurales multilingües que incluyen "CoA-Shuffling" (barajado de planes de cuentas) en estructuras de 2, 3 y 4 niveles jerárquicos. Esto permite al modelo aprender patrones abstractos de asignación de cuentas sin depender de taxonomías fijas, lo que explica su alta tasa de generalización en entornos desconocidos.

El dataset de entrenamiento fue curado estrictamente bajo licencias comerciales permisivas (CDLA-Permissive-2.0, MIT, CC-BY-4.0), incluyendo fuentes como Overture Maps Places, SROIE, CORD-v2 y datos sintéticos abiertos. No se utilizó ningún dato personal de libros contables reales. La estrategia de entrenamiento enfatiza la salida estructurada precisa mediante instrucciones de sistema estrictas y desactivación explícita del modo "thinking" (`enable_thinking=False`) para garantizar respuestas deterministas y JSON válidos.

## Capacidades

*   **Extracción de contabilidad por partida doble:** Genera registros balanceados automáticamente, manejando múltiples líneas de débito/crédito, impuestos, propinas, gastos de envío y divisiones de gastos compartidos.
*   **Soporte multi-moneda:** Maneja conversiones FX nativas con sintaxis específica (`@` / `@@`) para registrar transacciones en monedas extranjeras.
*   **Adaptación dinámica al Plan de Cuentas (CoA):** Puede aceptar cualquier lista de cuentas activas proporcionada en el prompt del sistema y restringir sus salidas exclusivamente a esas cuentas o a marcadores de excepción (`__UNCERTAIN__`, `__PROPOSE_NEW__`).
*   **Robustez ante OCR ruidoso:** Alta precisión en la interpretación de recibos escaneados, capturas de pantalla de pagos móviles (WeChat Pay, Alipay, PayPay) y facturas electrónicas imperfectas.
*   **Salida estructurada garantizada:** Diseñado para emitir JSON válido compatible con esquemas GBNF, minimizando errores de formato que romperían pipelines de integración.
*   **Refusal inteligente fuera de taxonomía:** Capaz de identificar cuando una transacción no encaja en las cuentas disponibles y proponer nuevas categorías o marcar incertidumbre con alta precisión.
*   **Trilingüismo financiero:** Rendimiento consistente en inglés, chino y japonés, lenguajes dominantes en mercados de comercio electrónico y fintech asiáticos.

## Casos de uso

*   **Automatización de captura de recibos en apps móviles:** Integrar el modelo en aplicaciones iOS/Android usando la versión GGUF Q4_K_M (1.05 GB) para procesar localmente fotos de tickets de restaurante o transporte, convirtiendo texto OCR crudo en entradas de libro mayor sin necesidad de conexión a internet ni envío de datos privados a servidores externos.
*   **Ingesta de feeds bancarios en sistemas ERP ligeros:** Utilizar el modelo vía API (vLLM/TGI) para parsear descripciones ambiguas de transacciones bancarias ("STARBUCKS #1234", "ALIPAY TRANSFER") y asignarlas automáticamente a las cuentas de gastos correctas según el plan de cuentas específico de cada empresa cliente.
*   **Generación de informes fiscales multilingües:** Procesar facturas y recibos en chino o japonés para empresas internacionales, extrayendo fechas, importes exactos y clasificaciones de IVA/impuestos con precisión numérica del 98.8%, reduciendo la carga manual de los departamentos de contabilidad.
*   **Chatbots de asistencia contable interna:** Desplegar el modelo en un servidor local para permitir que empleados pregunten sobre el estado de sus reembolsos o categoricen gastos via chat, aprovechando la capacidad conversacional de Qwen3 pero restringida a salidas JSON estructuradas para integrarse con bases de datos SQL.
*   **Validación de datos en pipelines ETL financieros:** Usar el modelo como un filtro de calidad previo a la inserción en bases de datos, verificando que cada transacción cumpla con la regla de partida doble (débitos = créditos) antes de commit, gracias a su tasa de aprobación de balance del 99.75%.
*   **Prototipado rápido de herramientas FinTech:** Desarrolladores pueden descargar los pesos BF16 y usar `transformers` para experimentar con nuevos formatos de entrada (como emails de confirmación de viaje) ajustando el prompt del sistema para definir nuevas reglas de categorización sin reentrenar el modelo.

## Benchmarks y rendimiento

Los resultados provienen de la evaluación interna `OpenLedger-Bench v1` (N=2,000 transacciones ciegas + N=371 estrés OCR). Se comparan con los modelos base sin fine-tuning.

| Modelo | Top-1 Global | Visto CoA | No visto CoA | Refusal F1 | Split Multi-leg F1 | Dirty OCR Top-1 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Qwen3-1.7B (Zero-shot) | 3.35% | 3.57% | 2.83% | 0.00% | — | — |
| Qwen3-4B (Zero-shot) | 43.90% | 46.64% | 37.50% | 1.20% | 29.20% | — |
| **zhang-ledger-lm-1.7b** | **89.15%** | **89.43%** | **88.50%** | **87.54%** | **82.45%** | **91.91%** |

*Nota: El modelo supera al baseline Qwen3-4B en precisión global por +45.25 puntos porcentuales y muestra una brecha de generalización mínima (-0.93 pp) entre planes de cuentas vistos y no vistos.*

## Requisitos de hardware

*   **VRAM estimada (Inferencia):**
    *   BF16 (Safetensors): ~3.5 - 4 GB VRAM. Requiere GPU dedicada moderna (RTX 3060 12GB, RTX 4060, etc.).
    *   Q4_K_M (GGUF): ~1.2 - 1.5 GB VRAM/RAM. Cabe en GPUs de gama baja (GTX 1060, RTX 2060) o incluso en CPUs con RAM suficiente (>4 GB libres).
*   **GPU recomendadas:** Cualquier GPU NVIDIA con >4 GB VRAM para BF16. Para producción local en dispositivos móviles o laptops ligeras, la versión GGUF funciona eficientemente en Apple Silicon (M1/M2/M3) o CPUs x86 modernas usando llama.cpp.
*   **Despliegue:** Compatible con `vLLM` (para alto throughput en servidores), `llama.cpp` (para edge/on-device), `Transformers` (Python nativo) y `Text Generation Inference` (TGI).
*   **Latencia:** Al ser un modelo pequeño (1.7B) y estar optimizado para salida corta (JSON), la latencia de primer token (TTFT) es muy baja. En hardware consumer, puede generar respuestas completas en menos de 1 segundo para prompts típicos de recibo.

## Comparativa con modelos similares

| Característica | zhang-ledger-lm-1.7b | Qwen3-4B (Base) | Llama-3.2-3B-Instruct | Phi-3.5-mini |
| :--- | :--- | :--- | :--- | :--- |
| **Parámetros** | 1.7 B | 4.0 B | 3.2 B | 3.8 B |
| **Enfoque** | Contabilidad estructurada (Zhang/Beancount) | Propósito general | Propósito general | Razonamiento lógico/Código |
| **Precisión CoA Unseen** | 88.50% | 37.50% | no disponible | no disponible |
| **Soporte OCR Recibos** | Nativo (fine-tuned) | Limitado (zero-shot) | Limitado | Limitado |
| **Licencia** | Apache-2.0 | Apache-2.0 | Meta Community License | MIT |
| **Tamaño GGUF (Q4)** | ~1.05 GB | ~2.5 GB | ~2.0 GB | ~2.2 GB |
| **Idiomas Principales** | EN, ZH, JA | Multilingüe amplio | Multilingüe | Inglés principalmente |

*El modelo supera ampliamente a alternativas de tamaño similar o ligeramente mayor en tareas específicas de contabilidad debido a su fine-tuning dirigido, aunque pierde versatilidad generalista frente a los modelos base.*

## Limitaciones y advertencias

*   **Especialización extrema:** El modelo está optimizado exclusivamente para contabilidad por partida doble. No debe usarse para generación creativa, resumen general o preguntas de conocimiento abierto; sus respuestas fuera de dominio pueden ser incoherentes o seguir patrones rígidos de JSON.
*   **Dependencia del Prompt System:** La precisión depende críticamente de que el usuario proporcione correctamente la lista `ACTIVE_ACCOUNTS` en el mensaje de sistema. Si esta lista está incompleta o mal formateada, el modelo fallará en asignar cuentas válidas.
*   **Sin "Thinking Mode":** A diferencia de otros modelos Qwen3, este requiere `enable_thinking=False`. Intentar habilitar el razonamiento encadenado visible puede degradar la estructura de la salida JSON esperada.
*   **Limitaciones de idioma:** Aunque soporta EN/ZH/JA, el rendimiento en otros idiomas (español, francés, alemán) no ha sido evaluado y probablemente sea inferior o nulo para la tarea específica de contabilidad local.
*   **Riesgo de alucinación numérica menor:** Aunque la precisión numérica es del 98.8%, en casos extremadamente ambiguos o con OCR muy degradado (<90% calidad), puede haber errores de redondeo o transcripción de dígitos que requieren revisión humana en auditorías finales.
*   **No apto para cálculos complejos:** El modelo extrae y clasifica datos, pero no realiza cálculos matemáticos avanzados (como amortizaciones complejas o proyecciones financieras). Solo registra transacciones existentes.

## Enlaces

*   [Página Hugging Face del modelo](https://huggingface.co/Kilerd/zhang-ledger-lm-1.7b)
*   [Repositorio GitHub Zhang Accounting](https://github.com/zhang-accounting/zhang)
*   [Modelo base Qwen3-1.7B](https://huggingface.co/Qwen/Qwen3-1.7B)
*   [Versión ultraligera 0.6B (opcional)](https://huggingface.co/Kilerd/zhang-ledger-lm-0.6b-zhjaen24k)
